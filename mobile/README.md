# Trokim — Aplicativo Mobile (Flutter)

Módulo cliente Android do projeto Trokim, desenvolvido em Flutter (Dart).

---

## Estrutura do App

```text
mobile/
├── pubspec.yaml              # Dependências do Flutter
├── lib/
│   ├── main.dart             # Inicialização e barra de navegação
│   ├── core/
│   │   ├── constants/        # URLs da API e constantes
│   │   ├── network/          # Cliente HTTP REST
│   │   ├── settings/         # Preferências locais (SettingsController/Scope)
│   │   ├── sharing/          # Arquivo recebido por "Compartilhar" (canal com o MainActivity)
│   │   ├── storage/          # Biblioteca cifrada no aparelho e sincronia com a API (ADR 0025)
│   │   ├── theme/            # Design System: paleta, claro/escuro, AppColors
│   │   ├── widgets/          # Moeda 3D, mascote, movimento e cabeçalhos
│   │   └── format.dart       # Datas e valores no formato brasileiro
│   └── features/
│       ├── dashboard/        # Resumo calculado pela API (receitas, despesas, poupança e categorias)
│       ├── transactions/     # Importação por seletor de arquivos e lista de extratos OFX/PDF
│       ├── documents/        # Captura, prévia, leitura pela API e revisão de comprovantes (extract/confirm, motor e trilha)
│       ├── finance/          # Modelos, repositório e controlador do resumo e da importação
│       ├── chat_assistant/   # Chat com contexto (conta, dono, período), perguntas sugeridas, cards de cálculo e histórico no aparelho
│       ├── agents/           # Contratos Dart estritos para resposta e trilha multiagente
│       ├── import_guide/     # Fluxo guiado de importação (banco, dono, tipo, tutoriais, detector e resumo)
│       ├── categories/       # Revisão das categorias dos gastos (regra por estabelecimento)
│       ├── transfers/        # Transferências entre contas próprias (sugestões, confirmar, desfazer)
│       ├── installments/     # Parcelamentos e projeção mensal
│       ├── budget_scenarios/ # Simulador e comparador de cenários
│       ├── backup/           # Exportar e restaurar o backup cifrado .trokim (ADR 0024)
│       ├── demo/             # Sessão de demonstração com dados fictícios, isolada da biblioteca (ADR 0028)
│       ├── onboarding/       # Três telas curtas na primeira abertura, puláveis (#131)
│       └── settings/         # Aba Ajustes: tema, animações, modo multiagente, endereço da API e conexão
├── assets/
│   ├── brand/                # Arte do mascote (ver LEIA-ME.md, licença CC0)
│   └── fonts/                # Plus Jakarta Sans (OFL)
```

---

## Execução

Requer Flutter **3.50.0** (mesma versão do CI) e, para gerar o APK, JDK 17 e Android SDK 36 (ver
[Validação local](#validacao-local)). Se o Flutter não estiver no `PATH`, use o
caminho completo do executável nos comandos abaixo.

### Backend local

Na raiz do repositório, em um terminal separado:

```bash
make setup
make api-run
```

Antes de iniciar a API, disponibilize o modelo local em outro terminal:

```bash
ollama serve
```

Com o servidor Ollama ativo, prepare o modelo uma vez:

```bash
ollama pull qwen2.5
```

O download inicial do modelo exige internet. Durante a demonstração, configure
`LLM_PROVIDER=ollama`, `LLM_MODEL=qwen2.5` e
`LLM_API_BASE=http://localhost:11434` no ambiente do backend. O timeout padrão do
modelo é `LLM_TIMEOUT=60` segundos. Prepare também o corpus/embeddings locais
conforme as instruções da API antes da demonstração.

A tela usa `POST /v1/chat/generate`, enviando `message` e `mode: grounded`.
O aplicativo recebe `query`, `answered`, `status`, `mode`, `answer`, `model` e
`evidences`. Modos experimentais e respostas incompatíveis são rejeitados com
mensagem amigável, sem fallback para `/ask`. O endpoint extrativo permanece
disponível na API, mas não é usado pelo fluxo normal do chat.

As evidências preservam instituição, título, seção, trecho, relevância e URL;
`document_id` e `source_url` podem estar ausentes ou nulos no cliente.

O modo **Multiagente (experimental)** fica em Ajustes, desligado por padrão e
salvo no aparelho. Ligado, o chat usa `POST /v1/agents/ask`; cada resposta traz
trilha tipada dos agentes, duração, cálculos e validações. O botão **Como
cheguei a essa resposta** abre as etapas e explica abstenções/rejeições em
linguagem simples. Desligado, o fluxo configurado de chat continua igual.

Com o modo multiagente, o chat ganha o **contexto das contas**: dois seletores
acima da conversa escolhem a conta e o dono (**Tudo**, **Pessoal**, **Empresas**
ou uma conta de `GET /v1/accounts`) e o período (mês, fatura aberta ou fatura
fechada), enviados como `account_id`, `owner` e `period` no corpo do `ask`.
A resposta exibe **cartões de cálculo** com os números de `calculations` e link
para os lançamentos de origem, e **perguntas sugeridas** montadas a partir dos
dados importados. Sem nenhum dado importado, o chat mostra o **estado vazio**:
explica o que importar e oferece o atalho para o fluxo de importação, em vez de
enviar a pergunta.

### Importação por documento (foto ou PDF)

**Extratos → Fotografar ou escolher documento** (também no primeiro passo de
**Importar extrato**) abre a captura. A câmera só é aberta depois do toque; a
seleção de imagem e PDF usa os seletores do sistema. **Ler documento** envia o
arquivo a `POST /v1/documents/extract` com o `engine` escolhido em Ajustes e
`allow_remote` — este último é sempre `false`, a menos que exista
**consentimento explícito salvo** para o provedor remoto (o texto do
consentimento avisa que a imagem sai do aparelho, RNF12). As opções de motor
vêm de `GET /v1/documents/engines`: o OCR local (padrão) sempre aparece; o
modelo de visão só aparece quando a API o oferece.

A revisão mostra os campos com confiança e a trilha da leitura (`document.engine`
e `steps`, por exemplo "lido por OCR local"). **Confirmar** envia
`POST /v1/documents/confirm` com `origin: "documento"` (campos revisados) ou
`"manual"` (digitados após abstenção). Abstenção por documento ilegível pede
nova foto e nada é criado. Erros `403`, `413`, `415`, `422`, `503` e falha de
rede viram mensagem clara com **Tentar novamente**, que reenvia o mesmo arquivo
(`detail` dos documentos é o objeto `{code, message}`, tratado em
`ApiClient._detailOf`).

### Importação guiada e bancos suportados (RF29, ADR 0022)

**Extratos → Importar extrato** abre a tela de **Bancos suportados** (`features/import_guide/`):
lista com os bancos homologados, seus respectivos selos de suporte (**Validado** ou
**Experimental**), formatos aceitos (OFX, PDF) e botão **Ver como exportar**.
Os bancos atualmente suportados são:

- **Nubank (Validado):** OFX para cartão e conta corrente, cobrindo pessoa física e Nubank Empresas.
- **Banco do Brasil (Validado):** fatura Ourocard em PDF pelo app do cartão e extrato da conta corrente em OFX.
- **PicPay (Experimental):** extrato da carteira e fatura do PicPay Card em PDF, baseado em layouts públicos (sem arquivo real para conciliar).
- **Mercado Pago (Experimental):** extrato da conta em PDF (fatura do cartão ainda não), baseado em layout público (sem arquivo real para conciliar).
- **Banco Inter (Experimental):** extrato em OFX e fatura em PDF, baseado na ajuda oficial (não testado em conta real).
- **C6 Bank (Experimental):** extrato em OFX e fatura em CSV (separador `;`), baseado na ajuda oficial (não testado em conta real).
- **Itaú (Experimental):** extrato em OFX e fatura em PDF, baseado na ajuda oficial (não testado em conta real).

Em toda tela há o atalho **Pular tutorial**, e na tela inicial de bancos o botão
**Já tenho o arquivo** vai direto ao seletor de arquivos. Caso o banco do usuário não
esteja na lista, a opção **Outro banco** permite importar via parser genérico, e o card de
ajuda traz o link **Pedir suporte a um banco** direcionando para a abertura de issues no repositório.

No último passo do tutorial, **Não mostrar este tutorial de novo** (e o interruptor
**Tutorial ao importar extratos** em Ajustes) controla `showImportTutorial`, salvo no
aparelho; desligado, o app abre o seletor na hora. O resumo mostra o banco detectado pela API,
lançamentos lidos, repetidos ignorados, movimentações fora dos totais e gastos sem categoria.
Testes: `test/import_flow_test.dart`, `test/supported_banks_test.dart` e `test/nubank_summary_test.dart`.

### Como acrescentar o guia de um banco novo

Para adicionar o passo a passo de exportação e suporte a uma nova instituição financeira:

1. **Adicionar o identificador no enum:**
   Em `mobile/lib/features/import_guide/domain/import_guides.dart`, acrescente o banco no enum `GuideBank` (ex.: `santander`).

2. **Registrar no catálogo `supportedBanks`:**
   Adicione uma entrada `SupportedBankInfo` na lista `supportedBanks`, definindo:
   - `bank`: o valor do enum.
   - `name`: o nome amigável do banco exibido na interface.
   - `supportLevel`: `BankSupportLevel.validated` (se testado em arquivos de conta real) ou `BankSupportLevel.experimental` (se baseado em documentação oficial de ajuda).
   - `acceptedFormats`: formatos aceitos (ex.: `'OFX (conta) e PDF (fatura)'`).
   - `description`: descrição curta das fontes.
   - `experimentalNotice`: aviso obrigatório para bancos experimentais (ex.: `'Suporte experimental: passos baseados na ajuda oficial do banco, ainda não testados em conta real.'`).
   - `icon`: ícone representativo (`Icons.account_balance_rounded`, etc.).

3. **Escrever a função de passos do tutorial:**
   Crie a função `meuBancoGuide(NubankStatementKind kind)` retornando `List<GuideStep>` com 3 a 5 passos curtos. Cada passo deve especificar `icon`, `title` e `description` orientando onde encontrar o botão de exportar no app do banco e qual formato selecionar.
   Nenhum tutorial pode prometer que um banco experimental foi validado.

4. **Integrar no seletor central:**
   Conecte a nova função no switch de `getGuideForBank(...)` em `import_guides.dart` e nos textos contextuais de `_KindStep` em `import_flow_screen.dart`.

5. **Testes e documentação:**
   - Crie testes de widget em `mobile/test/supported_banks_test.dart` conferindo a exibição do card, selo correto, navegação do tutorial e o aviso experimental.
   - Atualize a tabela e tutoriais em `docs/guia-de-uso.md`.

### Várias contas, Banco do Brasil e categorias (ADR 0018)

- **Bancos e donos:** Nubank (pessoal e Empresas) e Banco do Brasil (fatura Ourocard em PDF e
  conta em OFX), cada um com seu tutorial. Antes de importar, o app pede à API a análise do
  arquivo (`/transactions/inspect`) e só pergunta o dono ou mostra um aviso quando é preciso.
- **Situação do período:** o resumo da importação mostra se a fatura está aberta ou fechada (ou o
  extrato parcial) e permite confirmar ou configurar o período; em Extratos, cada arquivo tem a
  situação e uma folha para ajustá-la, além de avisos de lacunas e a lista de contas com dono
  editável.
- **Transferências e parcelamentos:** telas próprias, abertas pelos atalhos de Extratos e pelo
  resumo da importação. O Resumo filtra por dono (Tudo, Pessoal, Empresas), alterna Gastos e
  Caixa e mostra o total por conta.
- **Categorias:** tocar numa categoria do Resumo, ou em **Categorizar agora** no resumo da
  importação, abre `features/categories/`. A escolha vale para o estabelecimento todo e para os
  próximos arquivos (a API guarda a regra).
- **Compartilhar:** no Android, OFX e PDF enviados por "Compartilhar" ou "Abrir com" abrem o
  fluxo com o arquivo já escolhido (`MainActivity.kt` e `lib/core/sharing/`).

Testes: `test/import_flow_contas_test.dart`, `test/library_screens_test.dart`,
`test/category_review_test.dart` e `test/shared_file_test.dart`.

### Timeout da geração

A geração tem prazo próprio de **90 segundos**, independente dos 15 segundos
usados pelas demais chamadas. O prazo inclui recuperação, geração e comunicação;
ajuste-o ao equipamento e mantenha margem sobre `LLM_TIMEOUT` do backend:

```bash
flutter run --dart-define=CHAT_GENERATE_TIMEOUT_SECONDS=120
```

Use um valor inteiro positivo em segundos. Assim como `API_BASE_URL`, essa
configuração é definida na compilação e exige reiniciar a execução do app.

O prazo é aplicado ao transporte HTTP completo, inclusive à leitura do corpo.
Ao expirar, o cliente aborta a requisição e só devolve o erro quando o transporte
confirma o cancelamento. Fechar o cliente também aborta gerações pendentes.
A API monitora a desconexão, cancela a operação associada e aguarda sua limpeza;
o cliente HTTP do provedor local é encerrado durante esse cancelamento.
Isso não constitui confirmação de que o Ollama já interrompeu seu processamento
interno: esse comportamento precisa ser conferido no ambiente de demonstração.

### Emulador Android

Com o emulador iniciado, na pasta `mobile/`:

```bash
flutter pub get
flutter run
```

O endereço padrão é `http://10.0.2.2:8000/v1`: `10.0.2.2` aponta para o host no
emulador Android padrão. A plataforma Android inclui permissão de internet e
tráfego HTTP habilitado para esse backend local. Essa configuração de transporte
é para desenvolvimento; um serviço remoto de produção deve usar HTTPS.

### Celular físico

Na importação por documento, a câmera só é aberta depois que a pessoa toca em
**Fotografar**; nenhum acesso é solicitado na inicialização. No Android, a
câmera e os seletores de imagem/PDF são abertos por intents e seletores do
sistema, sem permissão ampla de armazenamento no app. A foto fica no dispositivo
no cache temporário criado pelo seletor; o app não a adiciona à biblioteca.
O arquivo é enviado à sua API para a leitura (`extract`) e os lançamentos só são
criados depois da revisão humana (`confirm`); provedor remoto de visão exige
consentimento salvo (veja
[Importação por documento](#importação-por-documento-foto-ou-pdf)).

Conecte o celular e o computador à mesma rede confiável. Como `make api-run`
escuta apenas em `127.0.0.1`, para permitir acesso pela rede inicie o backend
com o comando abaixo, em vez de manter os dois servidores na mesma porta:

```bash
cd api
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Na pasta `mobile/`, substitua `<ip>` pelo endereço local do computador e execute:

```bash
flutter run --dart-define=API_BASE_URL=http://<ip>:8000/v1
```

Autorize a porta 8000 no firewall somente na rede confiável, se necessário.
`API_BASE_URL` é definido na compilação; mudar o endereço exige executar o app
novamente com o parâmetro, não apenas hot reload. O mesmo parâmetro permite usar
uma porta diferente se 8000 estiver ocupada.

## Chat e tratamento de falhas

A funcionalidade separa modelos em `domain/`, acesso à API em `data/` e estado/
interface em `presentation/`. O controlador mantém as conversas carregadas do
armazenamento do aparelho (`ConversationStore`), impede envios simultâneos e
preserva as boas-vindas. Mensagens podem ter até 1000
caracteres. Respostas fundamentadas exibem cartões expansíveis com instituição,
título, relevância, trecho recuperado e link para o documento oficial. O controle
**Auditoria** mostra a origem da resposta com RAG e explica por que não apresenta
uma resposta alternativa sem evidências. Abstenções aparecem com aviso e perguntas
rápidas para temas permitidos, sem cartões de evidência. Falha de conexão, timeout
da geração ou erro HTTP geram mensagem amigável e a ação **Tentar novamente**,
que repete a última pergunta com erro sem duplicar seu balão.

O histórico de conversas fica no aparelho, em JSON nas preferências do app
(`PrefsConversationStore`, SharedPreferences), com no máximo 200 conversas e
título dado pelo LLM local; sem o armazenamento, o chat funciona só em memória.
Cada requisição envia a pergunta atual (e, no modo multiagente, os filtros de
conta, dono e período escolhidos), sem mensagens anteriores, extratos ou saldos
no corpo — os dados consultados já estão na biblioteca da API. O modelo não realiza os
cálculos financeiros. A resposta é exibida integralmente após a geração, sem
streaming. `grounded` indica uso de evidências recuperadas, sem certificar cada
afirmação ou citação. Abrir um link oficial no navegador é um acesso externo
voluntário, separado do processamento local da pergunta.

Para demonstrar no emulador, inicie Ollama e a API e rode `flutter run`; pergunte, por
exemplo, **Como montar uma reserva de emergência?**. Ative **Auditoria** e expanda
um cartão para conferir a seção original e abrir a fonte oficial.

Para o roteiro de homologação e o registro das verificações desta integração,
consulte [Validação do chat generativo](VALIDACAO_CHAT_GENERATIVO.md).

## Verificações no CI

O job **mobile (análise + testes)** usa Flutter 3.50.0, instala as dependências
com `--enforce-lockfile` e executa a checagem de formatação, `flutter analyze` e
`flutter test`. A versão efetivamente instalada aparece no log do job. Esse job
não substitui a homologação com Android e Ollama reais.

## Validação local

Na pasta `mobile/`:

```bash
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test
flutter build apk --debug
```

Os testes usam `MockClient`, sem backend ativo nem rede. Cobrem conversão de
respostas, metadados opcionais, erros HTTP/conexão/timeout, concorrência e ciclo
de vida do controlador, cartões expansíveis, abertura de URL, comparação de
auditoria, abstenção, perguntas rápidas, carregamento e nova tentativa.
O fluxo multiagente também cobre resposta aprovada, abstenção, rejeição,
payload inválido, falha de rede, exibição da trilha e persistência do
interruptor em Ajustes. O contrato de documentos (motores, `extract` com
`engine`/`allow_remote` e `confirm` com `origin`, além dos erros `{code,
message}`) é coberto em `test/api_documents_contract_test.dart`; testes de
widget cobrem os filtros de contexto, o estado vazio do chat, a revisão e a
nova tentativa de erros de documento e o consentimento remoto.
Testes e análise podem ser executados sem instalar plataformas ou aceitar
licenças do SDK. O build do APK exige:

- JDK 17 (`flutter config --jdk-dir <caminho>`);
- Android SDK com `platforms;android-36`, `build-tools;36.0.0` e
  `ndk;28.2.13676358`, com licenças aceitas (`flutter doctor --android-licenses`);
- acesso a `dl.google.com` e ao Maven Central na primeira execução, para o Gradle
  baixar as dependências (as execuções seguintes usam o cache).

Sem Android Studio, basta instalar as command-line tools em uma pasta do usuário
e apontar o Flutter com `flutter config --android-sdk <caminho>`. O APK de debug
fica em `build/app/outputs/flutter-apk/app-debug.apk`.

Não versionar `build/`, `.dart_tool/`, `android/local.properties` ou demais
artefatos excluídos pelos arquivos `.gitignore` do Flutter.
