import 'package:material_ui/material_ui.dart';

import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/trokim_logo.dart';

/// Resultado do onboarding: quer ir direto importar o primeiro extrato?
typedef OnboardingFinished = void Function({required bool importFirst});

class _Page {
  const _Page(this.icon, this.title, this.text);
  final IconData icon;
  final String title;
  final String text;
}

const _pages = [
  _Page(
    Icons.savings_outlined,
    'Entenda e planeje o seu dinheiro',
    'O Trokim lê seus extratos e faturas, mostra para onde o dinheiro foi e '
        'ajuda a simular cortes sem prever preço nem rendimento. Os números '
        'são calculados por código; a IA só explica, com base em fontes oficiais.',
  ),
  _Page(
    Icons.lock_outline_rounded,
    'Seus dados ficam com você',
    'Os extratos são lidos na API do seu próprio computador e a biblioteca '
        'fica cifrada neste aparelho. Nada é enviado a terceiros, e uma foto '
        'só vai a um modelo remoto se você ligar isso em Ajustes e consentir.',
  ),
  _Page(
    Icons.upload_file_rounded,
    'Comece importando um extrato',
    'Na aba Extratos, toque em Importar extrato, escolha o banco e siga o '
        'passo a passo para exportar o arquivo (OFX ou PDF). Antes, confira em '
        'Ajustes se o endereço da API está certo e use Testar conexão.',
  ),
];

/// Três telas curtas na primeira abertura, puláveis (#131).
class OnboardingScreen extends StatefulWidget {
  const OnboardingScreen({super.key, required this.onFinished});

  final OnboardingFinished onFinished;

  @override
  State<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends State<OnboardingScreen> {
  final _controller = PageController();
  int _index = 0;

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  bool get _last => _index == _pages.length - 1;

  void _next() {
    if (_last) {
      widget.onFinished(importFirst: true);
    } else {
      _controller.nextPage(
        duration: const Duration(milliseconds: 250),
        curve: Curves.easeOut,
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(20, 12, 8, 0),
              child: Row(
                children: [
                  const TrokimLogo(size: 30),
                  const Spacer(),
                  TextButton(
                    onPressed: () => widget.onFinished(importFirst: false),
                    child: const Text('Pular'),
                  ),
                ],
              ),
            ),
            Expanded(
              child: PageView.builder(
                controller: _controller,
                itemCount: _pages.length,
                onPageChanged: (i) => setState(() => _index = i),
                itemBuilder: (context, i) {
                  final page = _pages[i];
                  return Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 28),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Icon(page.icon, size: 56, color: AppTheme.gold),
                        const SizedBox(height: 24),
                        Semantics(
                          header: true,
                          child: Text(
                            page.title,
                            style: Theme.of(context).textTheme.headlineMedium,
                          ),
                        ),
                        const SizedBox(height: 12),
                        Text(
                          page.text,
                          style: TextStyle(
                            fontSize: 16,
                            height: 1.45,
                            color: c.muted,
                          ),
                        ),
                      ],
                    ),
                  );
                },
              ),
            ),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                for (var i = 0; i < _pages.length; i++)
                  Container(
                    margin: const EdgeInsets.symmetric(horizontal: 4),
                    width: i == _index ? 22 : 8,
                    height: 8,
                    decoration: BoxDecoration(
                      color: i == _index ? AppTheme.gold : c.line,
                      borderRadius: BorderRadius.circular(4),
                    ),
                  ),
              ],
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(24, 20, 24, 24),
              child: SizedBox(
                width: double.infinity,
                child: FilledButton(
                  onPressed: _next,
                  style: FilledButton.styleFrom(
                    backgroundColor: AppTheme.gold,
                    foregroundColor: AppTheme.forest,
                    padding: const EdgeInsets.symmetric(vertical: 16),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(16),
                    ),
                  ),
                  child: Text(
                    _last ? 'Importar meu primeiro extrato' : 'Próximo',
                    style: const TextStyle(fontWeight: FontWeight.w800),
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
