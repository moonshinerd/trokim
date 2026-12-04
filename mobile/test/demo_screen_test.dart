import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:material_ui/material_ui.dart';
import 'package:trokim/features/demo/presentation/demo_screen.dart';

void main() {
  testWidgets('chat consulta a demonstração e limpar descarta a sessão', (
    tester,
  ) async {
    tester.view.devicePixelRatio = 1;
    tester.view.physicalSize = const Size(375, 680);
    addTearDown(tester.view.resetDevicePixelRatio);
    addTearDown(tester.view.resetPhysicalSize);
    final demoPath = <String>[];
    final fixture = jsonDecode(
      File('../research/synthetic_data/demo_snapshot.json').readAsStringSync(),
    ) as Map<String, dynamic>;

    await http.runWithClient(
      () async {
        await tester.pumpWidget(
          MaterialApp(
            home: Builder(
              builder: (context) => Scaffold(
                body: TextButton(
                  onPressed: () => Navigator.of(context).push(
                    MaterialPageRoute<void>(
                      builder: (_) => const DemoScreen(
                        apiBaseUrl: 'http://api.trokim.local/v1',
                      ),
                    ),
                  ),
                  child: const Text('Abrir demonstração'),
                ),
              ),
            ),
          ),
        );

        Future<void> openChat() async {
          await tester.tap(find.text('Abrir demonstração'));
          await tester.pumpAndSettle();
          expect(find.text('Dados fictícios'), findsOneWidget);
          expect(find.text('Ver comprovante de exemplo'), findsOneWidget);
          await tester.tap(find.text('Conversar com o assistente'));
          await tester.pumpAndSettle();
        }

        await openChat();
        await tester.tap(find.text('Parcelas a pagar'));
        await tester.pumpAndSettle();
        expect(
          find.text(r'Falta uma parcela de R$ 95,00.', findRichText: true),
          findsOneWidget,
        );
        await tester.tap(find.text('Limpar demonstração'));
        await tester.pumpAndSettle();
        expect(find.text('Dados fictícios'), findsNothing);

        await openChat();
        expect(
          find.text(r'Falta uma parcela de R$ 95,00.', findRichText: true),
          findsNothing,
        );
        expect(demoPath, [
          'GET /v1/demo',
          'POST /v1/demo/agents/ask',
          'GET /v1/demo',
        ]);
      },
      () => MockClient((request) async {
        final path = '${request.method} ${request.url.path}';
        demoPath.add(path);
        final body = switch (path) {
          'GET /v1/demo' => {
            'summary': {
              'total_income': 11400,
              'total_expenses': 4900,
              'net_balance': 6500,
              'savings_rate': 57,
              'expenses_by_category': <String, num>{},
              'transaction_count': 16,
            },
            'accounts': ['Conta de demonstração', 'Cartão de demonstração'],
            'transactions': fixture['transactions'],
            'installments': {
              'plans': [],
              'active_count': 0,
              'finished_count': 0,
              'total_remaining': 95,
              'monthly_projection': [],
            },
            'transfers': [],
          },
          'POST /v1/demo/agents/ask' => {
            'query': 'Quanto falta das parcelas?',
            'answer': r'Falta uma parcela de R$ 95,00.',
            'status': 'answered',
            'evidences': [],
            'steps': [
              {
                'agent': 'validation',
                'status': 'ok',
                'summary': 'Cálculo conferido.',
                'duration_ms': 1,
              },
            ],
            'calculations': [
              {
                'key': 'installments_remaining',
                'label': 'Total a pagar',
                'source': 'Biblioteca sintética',
                'value': 95,
                'unit': 'BRL',
              },
            ],
            'validation_issues': [],
            'total_ms': 1,
          },
          _ => throw StateError('Requisição inesperada: $path'),
        };
        return http.Response.bytes(utf8.encode(jsonEncode(body)), 200);
      }),
    );
  });
}
