import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:trokim/core/network/api_health.dart';
import 'package:trokim/core/network/connection_monitor.dart';
import 'package:trokim/core/settings/settings_controller.dart';
import 'package:trokim/core/widgets/connection_banner.dart';
import 'package:trokim/features/onboarding/presentation/onboarding_screen.dart';
import 'package:trokim/features/settings/presentation/settings_screen.dart';

const _tudoOk =
    '{"status":"healthy","components":{"api":{"status":"ok","detail":"x"},'
    '"language_model":{"status":"ok","detail":"m"},'
    '"ocr":{"status":"ok","detail":"r"}}}';
const _semModelo =
    '{"status":"healthy","components":{"api":{"status":"ok","detail":"x"},'
    '"language_model":{"status":"unavailable","detail":"fora"},'
    '"ocr":{"status":"ok","detail":"r"}}}';
const _semOcr =
    '{"status":"healthy","components":{"language_model":{"status":"ok",'
    '"detail":"m"},"ocr":{"status":"unavailable","detail":"sem"}}}';

Future<SettingsController> _ajustes(WidgetTester tester, http.Client c) async {
  final settings = SettingsController.memory();
  addTearDown(settings.dispose);
  await tester.pumpWidget(
    SettingsScope(
      controller: settings,
      child: MaterialApp(
        home: SettingsScreen(controller: settings, client: c),
      ),
    ),
  );
  await tester.pumpAndSettle();
  await tester.scrollUntilVisible(
    find.text('Testar conexão'),
    300,
    scrollable: find.byType(Scrollable).first,
  );
  await tester.pumpAndSettle();
  return settings;
}

void main() {
  group('ApiHealth', () {
    test('interpreta os componentes de /health', () {
      final ok = ApiHealth.fromJson({
        'components': {
          'language_model': {'status': 'ok'},
          'ocr': {'status': 'ok'},
        },
      });
      expect(ok.allOk, isTrue);
      final fora = ApiHealth.fromJson({
        'components': {
          'language_model': {'status': 'unavailable'},
          'ocr': {'status': 'unknown'},
        },
      });
      expect(fora.modelDown, isTrue);
      expect(fora.ocrDown, isFalse);
      expect(fora.allOk, isFalse);
    });

    test('componente desligado ou não sondado não vira "disponível"', () {
      final h = ApiHealth.fromJson({
        'components': {
          'language_model': {'status': 'unknown'},
          'ocr': {'status': 'disabled'},
        },
      });
      expect(h.languageModel, isNull);
      expect(h.ocr, isNull);
    });

    test('API antiga, sem components, conta como no ar', () {
      expect(ApiHealth.fromJson({'status': 'healthy'}).allOk, isTrue);
      expect(ApiHealth.fromJson(null).allOk, isTrue);
    });

    test('falha de rede, erro HTTP ou timeout viram "fora do ar"', () async {
      final erro = MockClient((_) async => throw Exception('offline'));
      expect((await ApiHealth.probe(erro, 'http://x/v1')).reachable, isFalse);
      final http500 = MockClient((_) async => http.Response('', 500));
      expect(
        (await ApiHealth.probe(http500, 'http://x/v1')).reachable,
        isFalse,
      );
    });
  });

  group('Testar conexão', () {
    testWidgets('tudo ok: Conectado, com modelo e OCR disponíveis', (
      tester,
    ) async {
      await _ajustes(
        tester,
        MockClient((_) async => http.Response(_tudoOk, 200)),
      );
      await tester.tap(find.text('Testar conexão'));
      await tester.pumpAndSettle();
      expect(find.text('Conectado'), findsOneWidget);
      expect(find.text('Modelo de linguagem: disponível.'), findsOneWidget);
      expect(
        find.text('Leitura de fotos e PDFs (OCR): disponível.'),
        findsOneWidget,
      );
    });

    testWidgets('modelo fora: API no ar, com restrições', (tester) async {
      await _ajustes(
        tester,
        MockClient((_) async => http.Response(_semModelo, 200)),
      );
      await tester.tap(find.text('Testar conexão'));
      await tester.pumpAndSettle();
      expect(find.text('API no ar, com restrições'), findsOneWidget);
      expect(
        find.textContaining('Modelo de linguagem: fora do ar'),
        findsOneWidget,
      );
    });

    testWidgets('OCR fora é distinguido do modelo', (tester) async {
      await _ajustes(
        tester,
        MockClient((_) async => http.Response(_semOcr, 200)),
      );
      await tester.tap(find.text('Testar conexão'));
      await tester.pumpAndSettle();
      expect(find.textContaining('OCR): indisponível'), findsOneWidget);
    });

    testWidgets('API fora: explica o que fazer, sem erro técnico', (
      tester,
    ) async {
      await _ajustes(
        tester,
        MockClient((_) async => throw Exception('Connection refused')),
      );
      await tester.tap(find.text('Testar conexão'));
      await tester.pumpAndSettle();
      expect(find.text('Sem conexão com a API'), findsOneWidget);
      expect(find.textContaining('A API não respondeu'), findsOneWidget);
      expect(find.textContaining('Connection refused'), findsNothing);
    });
  });

  group('banner de conexão', () {
    Future<ConnectionMonitor> monta(WidgetTester tester, http.Client c) async {
      final monitor = ConnectionMonitor(
        baseUrl: () => 'http://x/v1',
        client: c,
      );
      addTearDown(monitor.dispose);
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(body: ConnectionBanner(monitor: monitor)),
        ),
      );
      return monitor;
    }

    testWidgets('API fora: avisa que os dados locais seguem e que chat e '
        'documentos precisam da API', (tester) async {
      final monitor = await monta(
        tester,
        MockClient((_) async => throw Exception('offline')),
      );
      expect(
        find.textContaining('Sem conexão'),
        findsNothing,
      ); // antes de saber
      await monitor.check();
      await tester.pump();
      expect(find.textContaining('Sem conexão com a API'), findsOneWidget);
      expect(find.textContaining('seguem disponíveis'), findsOneWidget);
    });

    testWidgets('modelo fora: avisa; tudo ok: some', (tester) async {
      var corpo = _semModelo;
      final monitor = await monta(
        tester,
        MockClient((_) async => http.Response(corpo, 200)),
      );
      await monitor.check();
      await tester.pump();
      expect(
        find.textContaining('Modelo de linguagem fora do ar'),
        findsOneWidget,
      );
      corpo = _tudoOk;
      await monitor.check();
      await tester.pump();
      expect(find.textContaining('fora do ar'), findsNothing);
    });
  });

  group('primeira abertura', () {
    Future<void> abre(WidgetTester tester, void Function(bool) fim) async {
      await tester.pumpWidget(
        MaterialApp(
          home: OnboardingScreen(
            onFinished: ({required importFirst}) => fim(importFirst),
          ),
        ),
      );
    }

    testWidgets('três telas e o último botão leva à importação', (
      tester,
    ) async {
      bool? importar;
      await abre(tester, (v) => importar = v);
      expect(find.text('Entenda e planeje o seu dinheiro'), findsOneWidget);
      await tester.tap(find.text('Próximo'));
      await tester.pumpAndSettle();
      expect(find.text('Seus dados ficam com você'), findsOneWidget);
      await tester.tap(find.text('Próximo'));
      await tester.pumpAndSettle();
      expect(find.text('Comece importando um extrato'), findsOneWidget);
      await tester.tap(find.text('Importar meu primeiro extrato'));
      expect(importar, isTrue);
    });

    testWidgets('pode ser pulada', (tester) async {
      bool? importar;
      await abre(tester, (v) => importar = v);
      await tester.tap(find.text('Pular'));
      expect(importar, isFalse);
    });

    test('quem já tinha preferências salvas não vê as boas-vindas', () async {
      SharedPreferences.setMockInitialValues({'theme_mode': 'dark'});
      final s = await SettingsController.load();
      expect(s.onboardingDone, isTrue);
      s.dispose();
    });

    test('aparece uma única vez: o aviso fica salvo no aparelho', () async {
      SharedPreferences.setMockInitialValues({});
      final primeira = await SettingsController.load();
      expect(primeira.onboardingDone, isFalse);
      primeira.setOnboardingDone(true);
      primeira.dispose();
      final segunda = await SettingsController.load();
      expect(segunda.onboardingDone, isTrue);
      segunda.dispose();
    });
  });
}
