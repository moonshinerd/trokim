# Validação da entrega final (Semana 7, #127)

Registro da homologação do aplicativo em **aparelho Android real** e no Chrome
emulando um Pixel 7. Segue o roteiro de [`VALIDACAO_CHAT_GENERATIVO.md`](VALIDACAO_CHAT_GENERATIVO.md),
estendido aos fluxos da Semana 7. Só dados sintéticos (`research/synthetic_data/`).

## Ambiente

| Item | Valor |
|---|---|
| Data | 04/12/2026 |
| Aparelho | Samsung Galaxy, modelo `SM-S721B`, tela 1080 × 2340, Android com One UI |
| Build | `flutter build apk --release` (assinado com a chave de debug; a chave não vai ao repositório) |
| API | Local, no computador de desenvolvimento, alcançada por `adb reverse tcp:8000 tcp:8000` |
| Modelo | `ollama/qwen2.5:1.5b`; no teste do modo degradado, o endereço do modelo apontava para uma porta sem serviço |
| Chrome | Flutter Web, Pixel 7 emulado, por `homologacao/roteiro_web.py` (fase `entrega_final`) |

O build de release falhava no *lint* do Android (`lintVitalAnalyzeRelease`, um
`NoSuchMethodError` dentro do analisador do AGP, nos plugins `image_picker_android` e
`url_launcher_android`). A verificação `lintVital*` ficou desligada em
`android/build.gradle.kts`; a análise estática segue no `flutter analyze` do CI.

## Resultados no aparelho real

| Fluxo | Procedimento | Resultado |
|---|---|---|
| Abertura e tema escuro | Abrir o APK com o aparelho em tema escuro | Aprovado: segue o tema do sistema |
| Importação OFX | `extrato_nubank_sintetico.ofx` e `extrato_sintetico_novembro.ofx` pelo seletor de arquivos | Aprovado: "Detectei: Nubank, extrato da conta", pergunta pessoal ou empresa, extrato de novembro marcado como parcial |
| Cenários, 1 mês | Abrir Cenários só com outubro | Aprovado: aviso de histórico insuficiente, nenhum número |
| Cenários, 2 meses | Outubro e novembro | Aprovado: sobra de R$ 1.491,59 (média) e R$ 1.641,59 (corte de 20% em Moradia), mesmos valores do Chrome |
| Meta de reserva | Digitar `5000.50` (ponto decimal) | Aprovado: 4 meses na média e com o corte |
| Chat, API fora | Desligar a API e perguntar | Aprovado: "Erro de conexão" amigável e **Tentar novamente** |
| Chat, nova tentativa | Religar a API e tocar em Tentar novamente | Aprovado: resposta fundamentada com cartões do Banco Central; a pergunta não duplicou |
| Modo degradado | Modelo de linguagem indisponível, modo multiagente ligado, "Quanto gastei em outubro de 2026?" | Aprovado: aviso "Modo sem modelo de linguagem" e o gasto calculado (R$ 116,33) |
| PDF de fatura | `D05.pdf` pelo OCR local | Aprovado: campos com confiança; o campo vazio bloqueia a confirmação |
| Tema claro e reduzir animações | Alternar em Ajustes | Acionados sem erro; o visual do tema claro não foi conferido em captura |
| Backup | Exportar com senha de 8+ caracteres para a pasta de testes | Aprovado: arquivo `.trokim` de 1.344 bytes, sem nome de banco legível |
| Restauração | Restaurar o mesmo arquivo | Aprovado: "0 lançamentos novos, 10 no total" (não duplica) |

## Não coberto no aparelho

- **Foto de documento** (câmera ou imagem): o seletor de fotos do Android lista fotos
  pessoais, então não foi usado; a leitura foi validada com PDF no aparelho e com
  imagem no Chrome (Semana 5).
- **PicPay e Mercado Pago com extratos reais**: não há extrato real; os leitores
  seguem **Experimentais**.
- **Modo avião no aparelho**: não executado. Sem internet, a API local segue
  funcionando; a verificação foi feita no computador na Semana 5.
- **Chat multiagente com trilha ao importar foto**: a trilha foi vista com PDF e
  OFX, não com foto no aparelho.
- **Defeitos encontrados no aparelho**: nenhum no app. Um incidente de teste: a tecla
  Voltar do Android tirou o Trokim de foco e alguns toques caíram em outro app do
  aparelho; nada do app foi afetado.

## Reproduzir

```bash
cd mobile
flutter build apk --release --dart-define=API_BASE_URL=http://127.0.0.1:8000/v1
adb install -r build/app/outputs/flutter-apk/app-release.apk
adb reverse tcp:8000 tcp:8000      # a API local, ligada no computador
```
