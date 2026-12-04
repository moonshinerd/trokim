import 'dart:async';
import 'dart:convert';

import 'package:http/http.dart' as http;

import '../constants/api_constants.dart';

/// Retrato do `GET /health`: a API responde? O modelo de linguagem e o OCR
/// estão disponíveis? Serve ao teste de conexão em Ajustes e ao banner de
/// aviso (#131).
class ApiHealth {
  const ApiHealth({
    required this.reachable,
    this.languageModel,
    this.ocr,
    this.languageModelDetail,
    this.ocrDetail,
  });

  /// A API nem respondeu (desligada, endereço errado, sem rede).
  const ApiHealth.unreachable() : this(reachable: false);

  final bool reachable;

  /// `true` disponível, `false` fora do ar, `null` desconhecido (a API não disse).
  final bool? languageModel;
  final bool? ocr;
  final String? languageModelDetail;
  final String? ocrDetail;

  bool get modelDown => reachable && languageModel == false;
  bool get ocrDown => reachable && ocr == false;

  /// API no ar e sem nada fora do ar.
  bool get allOk => reachable && !modelDown && !ocrDown;

  /// Interpreta a resposta de `/health`. Uma API antiga, sem `components`,
  /// conta como no ar e sem restrições conhecidas.
  factory ApiHealth.fromJson(Object? json) {
    if (json is! Map) return const ApiHealth(reachable: true);
    final components = json['components'];
    bool? available(Map components, String name) {
      final item = components[name];
      if (item is! Map) return null;
      return switch (item['status']) {
        'unavailable' => false,
        'ok' => true,
        // Desligado ou não sondado: não afirma que está disponível.
        _ => null,
      };
    }

    String? detail(Map components, String name) {
      final item = components[name];
      return item is Map ? item['detail'] as String? : null;
    }

    if (components is! Map) return const ApiHealth(reachable: true);
    return ApiHealth(
      reachable: true,
      languageModel: available(components, 'language_model'),
      ocr: available(components, 'ocr'),
      languageModelDetail: detail(components, 'language_model'),
      ocrDetail: detail(components, 'ocr'),
    );
  }

  /// Consulta a API. Nunca lança: qualquer falha vira [ApiHealth.unreachable].
  static Future<ApiHealth> probe(
    http.Client client,
    String baseUrl, {
    Duration timeout = const Duration(seconds: 4),
  }) async {
    try {
      final response = await client
          .get(Uri.parse('$baseUrl${ApiConstants.healthEndpoint}'))
          .timeout(timeout);
      if (response.statusCode != 200) return const ApiHealth.unreachable();
      try {
        return ApiHealth.fromJson(jsonDecode(utf8.decode(response.bodyBytes)));
      } on FormatException {
        return const ApiHealth(reachable: true);
      }
    } on Object {
      return const ApiHealth.unreachable();
    }
  }
}
