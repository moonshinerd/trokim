import 'package:material_ui/material_ui.dart';

import '../../../core/format.dart';
import '../../../core/network/api_client.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/app_motion.dart';
import '../../../core/widgets/screen_header.dart';
import '../../categories/domain/categories.dart';
import '../../finance/presentation/finance_controller.dart';
import '../domain/scenario_models.dart';

/// "E se eu mudasse?": compara a média dos últimos meses importados com um corte em uma
/// categoria. Os números vêm da API (cálculo determinístico, RF08); o app só mostra.
class ScenariosScreen extends StatefulWidget {
  const ScenariosScreen({super.key});

  @override
  State<ScenariosScreen> createState() => _ScenariosScreenState();
}

enum _Load { idle, loading, ready, failed }

class _ScenariosScreenState extends State<ScenariosScreen> {
  String? _category;
  double _cut = 20;
  final _goal = TextEditingController();
  _Load _load = _Load.idle;
  ScenarioComparison? _result;
  String? _error;
  int _request = 0;
  bool _started = false;

  @override
  void dispose() {
    _goal.dispose();
    super.dispose();
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final categories = _categories(context);
    if (_category == null && categories.isNotEmpty) {
      _category = categories.first;
    }
    if (!_started && FinanceScope.read(context) != null) {
      _started = true;
      WidgetsBinding.instance.addPostFrameCallback((_) => _simulate());
    }
  }

  /// Categorias com gasto no resumo atual, da maior para a menor.
  List<String> _categories(BuildContext context) {
    final summary = FinanceScope.of(context).summary;
    if (summary == null) return const [];
    final entries = summary.expensesByCategory.entries.toList()
      ..sort((a, b) => b.value.compareTo(a.value));
    return [for (final e in entries) e.key];
  }

  num? get _goalValue {
    final text = _goal.text.trim().replaceAll('.', '').replaceAll(',', '.');
    final value = num.tryParse(text);
    return value != null && value > 0 ? value : null;
  }

  Future<void> _simulate() async {
    final finance = FinanceScope.read(context);
    if (finance == null) return;
    final ticket = ++_request;
    setState(() => _load = _Load.loading);
    try {
      final result = await finance.compareScenarios(
        cuts: _category == null || _cut == 0 ? const {} : {_category!: _cut},
        emergencyGoal: _goalValue,
      );
      if (!mounted || ticket != _request) return;
      setState(() {
        _result = result;
        _load = _Load.ready;
      });
    } on Object catch (error) {
      if (!mounted || ticket != _request) return;
      setState(() {
        _error = error is ApiException && error.detail != null
            ? error.detail
            : 'Não consegui calcular agora. Confira a conexão em Ajustes.';
        _load = _Load.failed;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final categories = _categories(context);
    return Scaffold(
      body: SafeArea(
        bottom: false,
        child: ListView(
          padding: const EdgeInsets.only(bottom: 24),
          children: [
            const Reveal(
              child: ScreenHeader(
                title: 'E se eu mudasse?',
                subtitle: 'Compare a sua média dos últimos meses com um corte, sem prever preço nem rendimento.',
              ),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(20, 12, 20, 12),
              child: Reveal(index: 1, child: _controls(context, categories)),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 20),
              child: Reveal(index: 2, child: _body(context)),
            ),
          ],
        ),
      ),
    );
  }

  Widget _controls(BuildContext context, List<String> categories) {
    final c = context.colors;
    if (categories.isEmpty) {
      return Text(
        'Importe um extrato para simular um cenário.',
        style: TextStyle(color: c.muted),
      );
    }
    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: c.surface,
        borderRadius: BorderRadius.circular(22),
        border: Border.all(color: c.line),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('Quanto cortar em', style: TextStyle(color: c.muted)),
          const SizedBox(height: 8),
          DropdownButton<String>(
            key: const Key('scenario-category'),
            value: _category,
            isExpanded: true,
            items: [
              for (final key in categories)
                DropdownMenuItem(
                  value: key,
                  child: Text(categoryInfo(key).name),
                ),
            ],
            onChanged: (value) {
              setState(() => _category = value);
              _simulate();
            },
          ),
          const SizedBox(height: 8),
          Semantics(
            label: 'Corte de ${_cut.round()} por cento',
            child: Slider(
              key: const Key('scenario-cut'),
              value: _cut,
              max: 50,
              divisions: 10,
              label: '${_cut.round()}%',
              onChanged: (value) => setState(() => _cut = value),
              onChangeEnd: (_) => _simulate(),
            ),
          ),
          Text('Corte de ${_cut.round()}%', style: TextStyle(color: c.ink)),
          const SizedBox(height: 12),
          TextField(
            key: const Key('scenario-goal'),
            controller: _goal,
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
            decoration: const InputDecoration(
              labelText: 'Meta de reserva (opcional)',
              prefixText: 'R\$ ',
            ),
            onSubmitted: (_) => _simulate(),
          ),
        ],
      ),
    );
  }

  Widget _body(BuildContext context) {
    final c = context.colors;
    switch (_load) {
      case _Load.idle:
        return const SizedBox.shrink();
      case _Load.loading:
        return const Center(
          child: Padding(
            padding: EdgeInsets.all(24),
            child: CircularProgressIndicator(),
          ),
        );
      case _Load.failed:
        return Text(
          _error ?? 'Erro ao simular.',
          style: TextStyle(color: c.muted),
        );
      case _Load.ready:
        final result = _result!;
        if (!result.ok) {
          return Text(
            result.warnings.isEmpty
                ? 'Histórico insuficiente para simular.'
                : result.warnings.first,
            key: const Key('scenario-insufficient'),
            style: TextStyle(color: c.muted),
          );
        }
        return _Result(result: result);
    }
  }
}

class _Result extends StatelessWidget {
  const _Result({required this.result});
  final ScenarioComparison result;

  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    final delta12 = result.number('delta_12m') ?? 0;
    final delta6 = result.number('delta_6m') ?? 0;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        _Card(
          title: 'Média atual (A)',
          income: result.number('a_income'),
          expenses: result.number('a_expenses'),
          net: result.number('a_net'),
        ),
        const SizedBox(height: 12),
        _Card(
          title: 'Com o corte (B)',
          income: result.number('b_income'),
          expenses: result.number('b_expenses'),
          net: result.number('b_net'),
          highlight: true,
        ),
        const SizedBox(height: 12),
        Container(
          key: const Key('scenario-delta'),
          padding: const EdgeInsets.all(18),
          decoration: BoxDecoration(
            color: c.tint,
            borderRadius: BorderRadius.circular(22),
          ),
          child: Text(
            'Diferença acumulada: ${brl.format(delta6)} em 6 meses e '
            '${brl.format(delta12)} em 12 meses.',
            style: TextStyle(color: c.ink, height: 1.45),
          ),
        ),
        if (result.values.containsKey('a_months_to_goal')) ...[
          const SizedBox(height: 12),
          Text(
            'Meses para a meta de reserva: ${_months(result.values['a_months_to_goal'])} '
            'na média atual e ${_months(result.values['b_months_to_goal'])} com o corte.',
            key: const Key('scenario-goal-result'),
            style: TextStyle(color: c.ink),
          ),
        ],
        for (final warning in result.warnings) ...[
          const SizedBox(height: 8),
          Text(warning, style: const TextStyle(color: Color(0xFFB0712F))),
        ],
        const SizedBox(height: 12),
        for (final note in result.assumptions)
          Padding(
            padding: const EdgeInsets.only(bottom: 4),
            child: Text(note, style: TextStyle(color: c.muted, fontSize: 12)),
          ),
      ],
    );
  }

  static String _months(Object? value) =>
      value is num ? '${value.toInt()}' : 'não se atinge';
}

class _Card extends StatelessWidget {
  const _Card({
    required this.title,
    required this.income,
    required this.expenses,
    required this.net,
    this.highlight = false,
  });
  final String title;
  final double? income;
  final double? expenses;
  final double? net;
  final bool highlight;

  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    final fg = highlight ? Colors.white : c.ink;
    final sub = highlight ? Colors.white.withValues(alpha: 0.7) : c.muted;
    Widget row(String label, double? value, {bool strong = false}) => Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(
        children: [
          Expanded(
            child: Text(label, style: TextStyle(color: strong ? fg : sub)),
          ),
          Text(
            value == null ? '—' : brl.format(value),
            style: TextStyle(
              color: fg,
              fontWeight: strong ? FontWeight.w800 : FontWeight.w600,
            ),
          ),
        ],
      ),
    );
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: highlight ? AppTheme.emerald : c.surface,
        borderRadius: BorderRadius.circular(26),
        border: Border.all(color: highlight ? AppTheme.emerald : c.line),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            style: TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.w800,
              color: fg,
            ),
          ),
          const SizedBox(height: 10),
          row('Renda mensal', income),
          row('Despesas mensais', expenses),
          row('Sobra mensal', net, strong: true),
        ],
      ),
    );
  }
}
