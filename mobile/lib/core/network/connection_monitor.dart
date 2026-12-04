import 'dart:async';

import 'package:flutter/widgets.dart';
import 'package:http/http.dart' as http;

import 'api_health.dart';

/// Acompanha se a API responde, para o banner de aviso (#131). Consulta ao
/// abrir o app, a cada [interval] (se informado) e quando o usuário pede.
class ConnectionMonitor extends ChangeNotifier {
  ConnectionMonitor({required this.baseUrl, http.Client? client, this.interval})
    : _client = client ?? http.Client();

  final String Function() baseUrl;
  final http.Client _client;
  final Duration? interval;

  ApiHealth? _health;
  bool _checking = false;
  Timer? _timer;
  bool _disposed = false;

  /// Último resultado; `null` até a primeira consulta terminar.
  ApiHealth? get health => _health;
  bool get checking => _checking;

  /// Só avisa depois de uma consulta que falhou, nunca antes de saber.
  bool get offline => _health != null && !_health!.reachable;

  void start() {
    check();
    final every = interval;
    if (every != null) _timer ??= Timer.periodic(every, (_) => check());
  }

  Future<void> check() async {
    if (_checking) return;
    _checking = true;
    _notify();
    final result = await ApiHealth.probe(_client, baseUrl());
    _checking = false;
    _health = result;
    _notify();
  }

  void _notify() {
    if (!_disposed) notifyListeners();
  }

  @override
  void dispose() {
    _disposed = true;
    _timer?.cancel();
    _client.close();
    super.dispose();
  }
}
