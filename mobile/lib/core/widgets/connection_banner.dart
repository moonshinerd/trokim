import 'package:material_ui/material_ui.dart';

import '../network/connection_monitor.dart';
import '../theme/app_theme.dart';

/// Faixa no topo que explica, em pt-BR, quando a API ou o modelo de linguagem
/// estão fora do ar (#131). Some sozinha quando tudo volta.
class ConnectionBanner extends StatelessWidget {
  const ConnectionBanner({super.key, required this.monitor, this.onSettings});

  final ConnectionMonitor monitor;

  /// Leva o usuário a Ajustes, onde fica o endereço da API.
  final VoidCallback? onSettings;

  @override
  Widget build(BuildContext context) => ListenableBuilder(
    listenable: monitor,
    builder: (context, _) {
      final health = monitor.health;
      final String? message;
      if (monitor.offline) {
        message =
            'Sem conexão com a API. Seus extratos, contas e parcelas seguem '
            'disponíveis com o que já foi carregado; o chat e a leitura de '
            'documentos precisam da API ligada.';
      } else if (health != null && health.modelDown) {
        message =
            'Modelo de linguagem fora do ar: o chat responde só com as '
            'fontes oficiais e os cálculos, sem texto explicativo.';
      } else {
        message = null;
      }
      if (message == null) return const SizedBox.shrink();
      final c = context.colors;
      return Semantics(
        liveRegion: true,
        container: true,
        child: Container(
          width: double.infinity,
          padding: const EdgeInsets.fromLTRB(16, 10, 8, 10),
          decoration: BoxDecoration(
            color: c.surface,
            border: Border(
              bottom: BorderSide(
                color: monitor.offline ? AppTheme.negative : AppTheme.gold,
                width: 2,
              ),
            ),
          ),
          child: SafeArea(
            bottom: false,
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Padding(
                  padding: const EdgeInsets.only(top: 2),
                  child: Icon(
                    monitor.offline
                        ? Icons.cloud_off_rounded
                        : Icons.info_outline_rounded,
                    size: 20,
                    color: monitor.offline ? AppTheme.negative : AppTheme.gold,
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(message, style: const TextStyle(fontSize: 13)),
                      Wrap(
                        children: [
                          TextButton(
                            onPressed: monitor.checking ? null : monitor.check,
                            child: Text(
                              monitor.checking
                                  ? 'Verificando…'
                                  : 'Tentar de novo',
                            ),
                          ),
                          if (onSettings != null)
                            TextButton(
                              onPressed: onSettings,
                              child: const Text('Abrir Ajustes'),
                            ),
                        ],
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      );
    },
  );
}
