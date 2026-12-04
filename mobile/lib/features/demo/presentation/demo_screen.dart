import 'package:material_ui/material_ui.dart';

import '../../../core/format.dart';
import '../../../core/network/api_client.dart';
import '../../categories/domain/ledger_entry.dart';
import '../../chat_assistant/presentation/chat_controller.dart';
import '../../chat_assistant/presentation/chat_screen.dart';
import '../../finance/domain/finance_models.dart';
import '../../finance/domain/library_models.dart';

/// Sessão descartável. A única API acessada é a de consultas sintéticas.
class DemoScreen extends StatefulWidget {
  const DemoScreen({super.key, required this.apiBaseUrl});

  final String apiBaseUrl;

  @override
  State<DemoScreen> createState() => _DemoScreenState();
}

class _DemoScreenState extends State<DemoScreen> {
  late final String _demoUrl = '${widget.apiBaseUrl}/demo';
  late final _chat = ChatController(
    baseUrlProvider: () => _demoUrl,
    multiAgent: true,
  )..hasImportedData = () => true;

  late Future<_DemoData> _data = _load();
  bool _showChat = false;

  Future<_DemoData> _load() async {
    final client = ApiClient(baseUrl: widget.apiBaseUrl);
    try {
      return _DemoData.fromJson(await client.getDemoOverview());
    } finally {
      client.close();
    }
  }

  @override
  void dispose() {
    _chat.dispose();
    super.dispose();
  }

  void _openReceipt() {
    showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Comprovante de demonstração'),
        content: SingleChildScrollView(
          child: Image.network(
            '$_demoUrl/receipt',
            semanticLabel: 'Comprovante Pix fictício sem validade bancária',
            errorBuilder: (_, _, _) =>
                const Text('O comprovante está indisponível.'),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(context).pop(),
            child: const Text('Fechar'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(
      automaticallyImplyLeading: false,
      title: const Text('Demonstração'),
    ),
    body: SafeArea(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16),
            child: Wrap(
              crossAxisAlignment: WrapCrossAlignment.center,
              alignment: WrapAlignment.spaceBetween,
              children: [
                const Text('Dados fictícios'),
                TextButton(
                  onPressed: () => Navigator.of(context).pop(),
                  child: const Text('Limpar demonstração'),
                ),
              ],
            ),
          ),
          Expanded(
            child: FutureBuilder<_DemoData>(
              future: _data,
              builder: (context, snapshot) {
                if (snapshot.connectionState != ConnectionState.done) {
                  return const Center(
                    child: CircularProgressIndicator(
                      semanticsLabel: 'Carregando dados de demonstração',
                    ),
                  );
                }
                final data = snapshot.data;
                if (data == null) {
                  return ListView(
                    padding: const EdgeInsets.all(16),
                    children: [
                      const Text(
                        'Não foi possível carregar a demonstração. Confira '
                        'a conexão e a versão da API em Ajustes.',
                      ),
                      Align(
                        alignment: Alignment.centerLeft,
                        child: TextButton(
                          onPressed: () => setState(() => _data = _load()),
                          child: const Text('Tentar novamente'),
                        ),
                      ),
                    ],
                  );
                }
                return IndexedStack(
                  index: _showChat ? 1 : 0,
                  children: [
                    _Overview(
                      data: data,
                      onReceipt: _openReceipt,
                      onChat: () => setState(() => _showChat = true),
                    ),
                    ChatScreen(
                      controller: _chat,
                      demonstration: true,
                      onOpenEntries: () => setState(() => _showChat = false),
                    ),
                  ],
                );
              },
            ),
          ),
          if (_showChat)
            TextButton(
              onPressed: () => setState(() => _showChat = false),
              child: const Text('Voltar aos dados de demonstração'),
            ),
        ],
      ),
    ),
  );
}

class _DemoData {
  _DemoData.fromJson(Map<String, dynamic> json)
    : summary = FinancialSummary.fromJson(
        json['summary'] as Map<String, dynamic>,
      ),
      accounts = (json['accounts'] as List).cast<String>(),
      entries = LedgerEntry.listFromJson(
        (json['transactions'] as List).cast<Map<String, dynamic>>(),
      ),
      installments = InstallmentsData.fromJson(
        json['installments'] as Map<String, dynamic>,
      ),
      transfers = [
        for (final row
            in (json['transfers'] as List).cast<Map<String, dynamic>>())
          OwnTransfer.fromJson(row),
      ];

  final FinancialSummary summary;
  final List<String> accounts;
  final List<LedgerEntry> entries;
  final InstallmentsData installments;
  final List<OwnTransfer> transfers;
}

class _Overview extends StatelessWidget {
  const _Overview({
    required this.data,
    required this.onReceipt,
    required this.onChat,
  });

  final _DemoData data;
  final VoidCallback onReceipt;
  final VoidCallback onChat;

  @override
  Widget build(BuildContext context) => ListView(
    padding: const EdgeInsets.all(16),
    children: [
      Text(
        'Setembro a novembro de 2026',
        style: Theme.of(context).textTheme.titleLarge,
      ),
      const SizedBox(height: 8),
      Text(data.accounts.join(' · ')),
      const SizedBox(height: 16),
      FilledButton.icon(
        onPressed: onChat,
        icon: const Icon(Icons.chat_bubble_outline_rounded),
        label: const Text('Conversar com o assistente'),
      ),
      const SizedBox(height: 8),
      OutlinedButton.icon(
        onPressed: onReceipt,
        icon: const Icon(Icons.receipt_long_outlined),
        label: const Text('Ver comprovante de exemplo'),
      ),
      ListTile(
        title: const Text('Receitas'),
        subtitle: Text(brl.format(data.summary.totalIncome)),
      ),
      ListTile(
        title: const Text('Despesas'),
        subtitle: Text(brl.format(data.summary.totalExpenses)),
      ),
      ListTile(
        title: const Text('Parcelas a pagar'),
        subtitle: Text(brl.format(data.installments.totalRemaining)),
      ),
      for (final transfer in data.transfers)
        ListTile(
          title: const Text('Transferência entre contas próprias'),
          subtitle: Text(
            '${transfer.fromLabel} → ${transfer.toLabel}\n'
            '${brl.format(transfer.amount)}',
          ),
        ),
      const SizedBox(height: 16),
      Text('Lançamentos', style: Theme.of(context).textTheme.titleMedium),
      for (final entry in data.entries)
        ListTile(
          title: Text(entry.description),
          subtitle: Text(
            '${fullDate(entry.date)} · '
            '${entry.isDebit ? 'Saída' : 'Entrada'} de ${brl.format(entry.amount)}',
          ),
        ),
    ],
  );
}
