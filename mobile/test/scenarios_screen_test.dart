import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:material_ui/material_ui.dart';
import 'package:trokim/core/settings/settings_controller.dart';
import 'package:trokim/features/budget_scenarios/domain/scenario_models.dart';
import 'package:trokim/features/budget_scenarios/presentation/scenarios_screen.dart';
import 'package:trokim/features/finance/presentation/finance_controller.dart';

import 'support/finance_fixtures.dart';

Map<String, Object?> _calc(String key, Object value) => {
  'key': key,
  'label': key,
  'value': value,
  'unit': 'BRL',
  'source': 'ScenarioService.compare',
};

http.Response _ok(http.Request request) => jsonResponse({
  'status': 'ok',
  'months_used': ['2026-10', '2026-11', '2026-12'],
  'calculations': [
    _calc('a_income', 5066.67),
    _calc('a_expenses', 1883.33),
    _calc('a_net', 3183.33),
    _calc('b_income', 5066.67),
    _calc('b_expenses', 1746.67),
    _calc('b_net', 3320.0),
    _calc('delta_6m', 820.0),
    _calc('delta_12m', 1640.0),
    _calc('a_months_to_goal', 11),
    _calc('b_months_to_goal', 10),
  ],
  'assumptions': [
    'Estimativa pela média; não prevê preço, juros nem rendimento.',
  ],
  'warnings': <String>[],
});

Future<FakeFinanceApi> _open(
  WidgetTester tester,
  http.Response Function(http.Request) onScenarios,
) async {
  final api = FakeFinanceApi()..onScenarios = onScenarios;
  final finance = api.controller();
  final settings = SettingsController.memory()..setReduceMotion(true);
  addTearDown(settings.dispose);
  addTearDown(finance.dispose);
  await tester.pumpWidget(
    SettingsScope(
      controller: settings,
      child: FinanceScope(
        controller: finance,
        child: const MaterialApp(home: ScenariosScreen()),
      ),
    ),
  );
  await tester.runAsync(finance.load);
  await tester.pumpAndSettle();
  return api;
}

void main() {
  test('interpreta a simulação da API e trata valor indisponível', () {
    final result = ScenarioComparison.fromJson({
      'status': 'ok',
      'calculations': [
        {'key': 'a_net', 'value': 10.5},
        {'key': 'a_months_to_goal', 'value': 'indisponível'},
      ],
    });
    expect(result.ok, isTrue);
    expect(result.number('a_net'), 10.5);
    expect(result.number('a_months_to_goal'), isNull);
  });

  test('rejeita simulação malformada', () {
    expect(
      () => ScenarioComparison.fromJson({'status': 'ok', 'calculations': 3}),
      throwsFormatException,
    );
  });

  testWidgets('mostra os números calculados pela API', (tester) async {
    final api = await _open(tester, _ok);
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 100)),
    );
    await tester.pumpAndSettle();
    expect(find.text('Média atual (A)'), findsOneWidget);
    expect(find.text('Com o corte (B)'), findsOneWidget);
    expect(find.textContaining('820'), findsOneWidget);
    expect(find.byKey(const Key('scenario-delta')), findsOneWidget);
    final sent = api.requests.where(
      (r) => r.url.path.endsWith('/scenarios/compare'),
    );
    expect(sent, isNotEmpty);
    final body = jsonDecode(sent.last.body) as Map<String, dynamic>;
    expect(body['category_cuts'], isA<Map<String, dynamic>>());
  });

  testWidgets('histórico insuficiente mostra o aviso e nenhum número', (
    tester,
  ) async {
    await _open(
      tester,
      (_) => jsonResponse({
        'status': 'insufficient_history',
        'months_used': ['2026-11'],
        'calculations': <Object>[],
        'assumptions': <String>[],
        'warnings': [
          'Preciso de pelo menos 2 meses com lançamentos para simular um cenário; importe mais extratos.',
        ],
      }),
    );
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 100)),
    );
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('scenario-insufficient')), findsOneWidget);
    expect(find.text('Média atual (A)'), findsNothing);
  });

  testWidgets('falha da API vira mensagem em português', (tester) async {
    await _open(tester, (_) => http.Response('erro', 500));
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 100)),
    );
    await tester.pumpAndSettle();
    expect(find.textContaining('Não consegui calcular'), findsOneWidget);
  });
}
