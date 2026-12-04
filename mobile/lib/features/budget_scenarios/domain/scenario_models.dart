/// Resultado da simulação calculada pela API (RF08): média atual (A) contra o cenário B.
class ScenarioComparison {
  const ScenarioComparison({
    required this.ok,
    required this.values,
    required this.monthsUsed,
    required this.assumptions,
    required this.warnings,
  });

  /// Falso quando o histórico não basta (menos de 2 meses): não há números.
  final bool ok;

  /// Valores por chave da API (`a_net`, `b_net`, `delta_6m`...); texto quando indisponível.
  final Map<String, Object> values;
  final List<String> monthsUsed;
  final List<String> assumptions;
  final List<String> warnings;

  factory ScenarioComparison.fromJson(Map<String, dynamic> json) {
    final status = json['status'];
    final calculations = json['calculations'];
    if (status is! String || calculations is! List) {
      throw const FormatException('Simulação inválida do servidor.');
    }
    final values = <String, Object>{};
    for (final item in calculations) {
      if (item is! Map) {
        throw const FormatException('Simulação inválida do servidor.');
      }
      final key = item['key'];
      final value = item['value'];
      if (key is! String || (value is! num && value is! String)) {
        throw const FormatException('Simulação inválida do servidor.');
      }
      values[key] = value as Object;
    }
    List<String> texts(Object? raw) => [
      if (raw is List)
        for (final text in raw)
          if (text is String) text,
    ];
    return ScenarioComparison(
      ok: status == 'ok',
      values: values,
      monthsUsed: texts(json['months_used']),
      assumptions: texts(json['assumptions']),
      warnings: texts(json['warnings']),
    );
  }

  /// Valor numérico da chave, ou `null` quando ausente ou indisponível.
  double? number(String key) {
    final value = values[key];
    return value is num ? value.toDouble() : null;
  }
}
