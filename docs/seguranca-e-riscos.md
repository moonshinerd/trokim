# Segurança, Privacidade (LGPD) e Matriz de Riscos

Registro da revisão sistemática de segurança, privacidade e dependências executada em **04/12/2026** (issue [#129](https://github.com/moonshinerd/trokim/issues/129), Semana 7), cobrindo o código-fonte, o histórico Git, a configuração da API, o armazenamento no aplicativo, as dependências de terceiros e o estado final dos riscos do projeto **Trokim**.

---

## 1. Resumo Executivo

- **Segredos e dados reais no repositório e no histórico:** **nenhum achado**. Todas as ocorrências de padrão de CPF correspondem exclusivamente a valores sintéticos de teste (`000.000.000-00`, `123.456.789-00` e `123.456.789-09`); nenhum segredo (`sk-`, `sk-or-v1-`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY`, chaves privadas) ou extrato real foi encontrado na árvore atual nem no histórico Git.
- **Achados críticos ou altos abertos:** **0**.
- **Achados médios e baixos registrados:** 5 itens (1 dependência transitiva Python com CVEs em `filelock 3.32.7`, política de CORS permissiva para uso local, ausência de teto explícito de bytes em `/v1/transactions/upload`, `flutter pub outdated` indisponível no ambiente da auditoria e ausência de arquivo `LICENSE` na raiz, corrigida em 12/12/2026 com a licença MIT). Todos estão detalhados na [Seção 3](#3-achados-e-severidade).
- **Fronteira de privacidade:** verificada conforme as [ADRs 0002](adr/0002-fastapi-sqlite-local.md), [0021](adr/0021-visao-e-ocr-modulares.md), [0023](adr/0023-contexto-do-usuario-no-chat.md), [0024](adr/0024-persistencia-local-e-backup-criptografado.md) e [0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md).

---

## 2. Varredura Executada e Comandos Reproduzíveis

Todas as checagens abaixo foram executadas na raiz do repositório em **04/12/2026** (sobre a branch a partir da `main` em `929f497`):

### 2.1. Segredos, CPFs e e-mails na árvore atual

```bash
# Chaves e atribuições de variáveis de segredo na árvore versionada
git grep -n -E "(sk-[A-Za-z0-9_-]{16,}|sk-or-v1-[A-Za-z0-9]{16,}|OPENAI_API_KEY\s*=\s*[^[:space:]#]|OPENROUTER_API_KEY\s*=\s*[^[:space:]#]|LLM_API_KEY\s*=\s*[^[:space:]#]|VISION_API_KEY\s*=\s*[^[:space:]#])"

# Padrão de CPF (000.000.000-00) — contagem de valores distintos
git grep -h -o -E "[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}" | sort | uniq -c

# Padrão de e-mail na árvore versionada
git grep -n -E "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
```

**Resultado na árvore atual:**
- **Chaves/tokens:** apenas 2 referências documentais/de leitura de variável de ambiente (`OPENROUTER_API_KEY=...` em `mobile/VALIDACAO_CHAT_GENERATIVO.md` e `os.environ["OPENROUTER_API_KEY"]` em `mobile/homologacao/roteiro_web.py`). Nenhum valor real de chave.
- **CPFs:** apenas 3 padrões fictícios de teste (`000.000.000-00` em 206 ocorrências no gabarito/resultados sintéticos de `research/`, `123.456.789-00` em 6 testes unitários e `123.456.789-09` em 1 teste de remoção de CPF). Nenhum CPF real.
- **E-mails:** apenas 1 exemplo genérico de máquina (`aluno1@PBIA01.local`) em `AGENTS.md`. Nenhum e-mail pessoal ou corporativo real em arquivos versionados.

### 2.2. Varredura no histórico Git completo

```bash
# Chaves sk-, tokens OpenRouter, chaves Google/GitHub, blocos PRIVATE KEY e atribuições diretas
git log -p --all | grep -E "^\+" | grep -vE "^\+\+\+" \
  | grep -E "(sk-[A-Za-z0-9_-]{16,}|AIza[0-9A-Za-z_-]{35}|ghp_[A-Za-z0-9]{36}|gho_[A-Za-z0-9]{36}|BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY|OPENAI_API_KEY=[A-Za-z0-9]|OPENROUTER_API_KEY=[A-Za-z0-9])"

# CPFs distintos em todo o histórico
git log -p --all -G "[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}" \
  | grep -o -E "[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}" | sort | uniq -c

# Verificação de regras do .gitignore para arquivos de ambiente
git check-ignore -v .env api/.env deploy/.env
```

**Resultado no histórico Git:**
- **Chaves/segredos:** 0 ocorrências em todos os commits.
- **CPFs:** apenas os mesmos 3 valores fictícios de teste (`000.000.000-00`, `123.456.789-00` e `123.456.789-09`).
- **`.gitignore`:** `.env`, `api/.env` e `deploy/.env` são ignorados pela regra `.env` (`.gitignore`, linha 2), assim como `*.env.local`, `*.db`, `*.sqlite`, `*.sqlite3` e `api/data/`. Os arquivos `api/.env.example` e `deploy/.env.example` não contêm segredos e mantêm `VISION_ALLOW_REMOTE=false`.

### 2.3. Auditoria de dependências (`api/` e `mobile/`)

```bash
# Auditoria de vulnerabilidades Python no ambiente travado de api/
cd api && uv run --with pip-audit pip-audit
cd api && uv pip tree --invert --package filelock

# Auditoria Flutter (verificação de disponibilidade no ambiente)
which flutter && (cd mobile && flutter pub outdated)
```

**Resultado:**
- **Backend (`api/`):** `pip-audit` identificou **13 CVEs em 1 dependência transitiva** (`filelock 3.32.7`), trazida por `huggingface-hub 1.33.0` (via `fastembed 0.9.1` e `litellm 1.108.0`) e diretamente por `litellm 1.108.0`. Todas as 13 CVEs (`CVE-2026-112907` a `CVE-2026-112913`, `CVE-2026-112915`, `CVE-2026-112935`, `CVE-2026-112936`, `CVE-2026-112938` a `CVE-2026-112940`) têm correção em **`filelock 4.2.1`** (sendo `CVE-2026-112936` corrigida em `4.0.9`). Nenhuma outra dependência de `api/` apresentou vulnerabilidade conhecida.
- **Mobile (`mobile/`):** o SDK `flutter` não estava instalado na máquina desta auditoria (`flutter: command not found`), impossibilitando a execução local de `flutter pub outdated`. As dependências declaradas em `mobile/pubspec.yaml` e travadas em `mobile/pubspec.lock` foram inspecionadas manualmente (sem segredos, sem chaves embutidas e com pacotes criptográficos oficiais `cryptography` e `flutter_secure_storage`).

---

## 3. Achados e Severidade

| ID | Área | Achado | Severidade | Evidência | Estado / Recomendação |
|:---:|---|---|:---:|---|---|
| **SEC-01** | Dependências (`api/`) | `filelock 3.32.7` possui 13 CVEs conhecidas relacionadas a permissões de diretórios de lock (`StrictSoftFileLock` sob `umask 000` em hosts multiusuário) | **Média** | `uv run --with pip-audit pip-audit` (dependência transitiva de `huggingface-hub 1.33.0` e `litellm 1.108.0`) | **Aberto (mitigado no uso local/contêiner):** no uso monousuário ou no contêiner Docker com usuário dedicado `trokim`, o vetor local de outro usuário não se aplica. Recomendação: atualizar `filelock>=4.2.1` em `api/uv.lock`; ficou fora da `v1.0.0` como limitação aceita no prazo do projeto. |
| **SEC-02** | API (`CORS`) | `CORSMiddleware` configurado com `allow_origins=["*"]` e `allow_credentials=True` em `api/app/main.py` | **Média** | `api/app/main.py` (linhas 38–44) | **Corrigido em 04/12/2026 (parcial):** `allow_credentials` passou a `False` (o app não usa cookies). `allow_origins=["*"]` segue aceito para execução local: a API faz bind padrão em `127.0.0.1:8000` (tanto em `make api-run` quanto em `deploy/docker-compose.yml`). Caso seja exposta em rede local ou servidor compartilhado, restringir `allow_origins` às origens confiáveis e desabilitar `allow_credentials` quando `*` estiver ativo. |
| **SEC-03** | API (uploads de extratos) | `POST /v1/transactions/upload` e `POST /v1/transactions/inspect` chamam `await file.read()` sem limite explícito de tamanho em bytes, e repassam `str(e)` no HTTP 400 em erros de parser | **Baixa** | `api/app/routers/v1/transactions.py` (linhas 97, 104, 134, 145) | **Corrigido em 04/12/2026:** `/transactions/upload` e `/transactions/inspect` leem com teto de 20 MiB (HTTP 413) e devolvem mensagem padronizada, sem `str(e)`, com testes em `api/tests/test_e2e_fluxo_completo.py`. Antes: mitigado pela operação local-first. Recomenda-se aplicar teto explícito de bytes (ex.: 20 MiB, como em `/v1/documents/extract`) e mensagem padronizada de erro sem expor detalhes internos de exceção. |
| **SEC-04** | Dependências (`mobile/`) | `flutter pub outdated` rodado em 04/12/2026 (Flutter 3.50.0): 14 dependências com versão mais nova que a travada em `pubspec.lock` (patches e minors, como `xml` 7.0.1 → 7.2.0), nenhuma marcada como descontinuada; a ferramenta não consulta bases de vulnerabilidade | **Baixa** | Saída de `cd mobile && flutter pub outdated` | **Aceito:** sem atualização forçada na semana de congelamento; revisar as 14 antes de uma versão pública. |
| **SEC-05** | Licenciamento | Ausência de arquivo `LICENSE` na raiz do repositório | **Baixa** | Raiz do repositório sem `LICENSE`; arte da mascote sob **CC0** e fonte *Plus Jakarta Sans* sob **SIL OFL 1.1** ([Referências](referencias.md#6-creditos-de-arte), RNF11 atendido) | **Corrigido em 12/12/2026:** o código passou a ser distribuído sob a [licença MIT](https://github.com/moonshinerd/trokim/blob/main/LICENSE), por decisão da equipe; a arte e as fontes mantêm suas licenças próprias. O arquivo entrou na tag `v1.0.0` na atualização de 12/12/2026. |
| **SEC-06** | Segredos e PII | Varredura na árvore e no histórico Git por chaves de API, tokens, CPFs e e-mails reais | **Informativa (Limpo)** | Comandos da Seção 2; `.gitignore` cobre `.env`, `api/.env`, `deploy/.env` e `*.db` | **Concluído:** 0 segredos e 0 dados pessoais reais encontrados. |

---

## 4. Controles de Privacidade e Segurança Verificados

| Controle | Implementação verificada | Referência |
|---|---|---|
| **Isolamento local e sem rede no boot** | A API não abre conexão externa ao iniciar (cópia local da tabela de custos do LiteLLM em `api/app/__init__.py`, verificada por `api/tests/test_sem_rede_na_abertura.py`). No Docker, os embeddings já vêm baixados na imagem (`deploy/Dockerfile`) e o processo roda como usuário sem privilégios (`trokim`). | [ADR 0002](adr/0002-fastapi-sqlite-local.md), [ADR 0021](adr/0021-visao-e-ocr-modulares.md), RNF01 |
| **Armazenamento cifrado no aparelho** | A biblioteca do usuário é gravada na pasta privada do app cifrada em **AES-256-GCM**, com a chave protegida no armazenamento seguro do sistema (`flutter_secure_storage`). Arquivo adulterado ou sem chave é posto em quarentena (`biblioteca.trokim.corrompido`) sem sobrescrever. Backup automático do Android desabilitado. | [ADR 0025](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md), `mobile/lib/core/storage/` |
| **Backup criptografado `.trokim`** | Exportação e restauração via `POST /v1/backup/export` e `POST /v1/backup/import` com **AES-256-GCM** e derivação de chave por **scrypt** (senha mínima de 8 caracteres, nunca gravada), com limites de **50 MiB** comprimido e **200 MiB** descomprimido (proteção contra *zip bomb*). | [ADR 0024](adr/0024-persistencia-local-e-backup-criptografado.md), `api/app/services/backup_service.py` |
| **Validação de documentos e consentimento remoto** | `POST /v1/documents/extract` valida o tipo por *magic bytes* (JPEG, PNG, PDF), impõe teto de **20 MiB**, limite de pixels (`MAX_PIXELS`) e **10 páginas** (`MAX_PAGES`). `VISION_PROVIDER=none` e `VISION_ALLOW_REMOTE=false` por padrão; provedor remoto sem consentimento explícito retorna `403 REMOTE_CONSENT_REQUIRED` e, quando autorizado, recebe a imagem com CPF, CNPJ, agência e conta tarjados. | [ADR 0021](adr/0021-visao-e-ocr-modulares.md), `api/app/routers/v1/documents.py`, RNF12 |
| **Logs sem conteúdo financeiro** | Inspeção de chamadas de log e `print` em `api/app/` confirmou que nenhuma transação, descrição, imagem, texto OCR ou resposta de modelo é gravada em log. | RNF01, RNF12 |
| **Arte e fontes com licença livre** | Mascote onça-pintada baseada em vetor **CC0** (domínio público) e tipografia *Plus Jakarta Sans* sob **SIL OFL 1.1**, embarcada localmente sem requisição ao Google Fonts. | [ADR 0012](adr/0012-mascote-onca-e-arte-de-marca-livre.md), [Referências](referencias.md#6-creditos-de-arte), RNF11 |

---

## 5. Estado Final dos Riscos da Matriz

A tabela abaixo consolida o estado final de cada risco catalogado em [Matrizes de Risco e Mitigação](pesquisa/matrizes.md):

| Risco | Severidade original | Estado final | Justificativa e evidência |
|---|:---:|:---:|---|
| **Vazamento de dados financeiros (LGPD)** | Alta | <span class="badge-must">Mitigado</span> | Processamento local-first, biblioteca cifrada em AES-256-GCM no aparelho (ADR 0025), backup `.trokim` cifrado (ADR 0024), varredura de árvore e histórico limpa (SEC-06) e zero logs com conteúdo financeiro. |
| **Alucinação em somatórios e saldos** | Alta | <span class="badge-must">Mitigado</span> | Cálculos 100% determinísticos em Python (`calculation_service.py` e `financial_query_service.py`) auditados pelo Validation Agent: 32 de 32 valores corretos e 0 números inventados entregues no benchmark da Semana 5. |
| **Recomendações financeiras inadequadas** | Alta | <span class="badge-must">Mitigado</span> | Base RAG restrita a 20 documentos oficiais (BCB, CVM, CFPB, ANPD), 100% de abstenção ética na Semana 2 e 5 de 5 armadilhas barradas na Semana 4. Limitação residual acompanhada na [#105](https://github.com/moonshinerd/trokim/issues/105) (previsão de preço C27 e paráfrase verificada). |
| **Erros de parsing em extratos OFX/PDF** | Média | <span class="badge-must">Mitigado</span> *(validados)* / <span class="badge-should">Aceito</span> *(experimentais)* | Nubank e Banco do Brasil validados com arquivos reais, conciliação de totais e edição manual no app. Os 5 bancos experimentais (PicPay, Mercado Pago, Inter, C6 e Itaú) exibem selo **Experimental** e aviso explícito até validação com arquivo real (`make validar-banco`). |
| **Transcrição incorreta ou campo invisível inferido em imagem** | Alta | <span class="badge-must">Mitigado</span> | Porteiro de qualidade com 7 de 7 abstenções em fotos ilegíveis, 61 de 61 acertos em valores e datas no OCR e revisão humana obrigatória antes de `POST /v1/documents/confirm` (ADR 0026). Erros de espaçamento/acento em nomes ficam destacados para edição humana. |
| **VLM remoto sem consentimento ou exposição de imagem** | Alta | <span class="badge-must">Mitigado</span> | Visão desligada por padrão (`VISION_PROVIDER=none`, `VISION_ALLOW_REMOTE=false`), bloqueio `403 REMOTE_CONSENT_REQUIRED` sem consentimento explícito em Ajustes e tarja automática de CPF, CNPJ, agência e conta antes do envio remoto (ADR 0021). |
| **Falha técnica confundida com recusa segura** | Alta | <span class="badge-must">Mitigado</span> | Orquestrador, API e scripts de benchmark separam explicitamente falhas técnicas (ex.: modelo indisponível ou timeout) de abstenção/rejeição do Validation Agent, registrando trilha e latência por passo. |
| **Escopo incorreto na resposta sobre contas e dívidas** | Alta | <span class="badge-must">Mitigado</span> | Filtros `account_id`, `owner` e `period` explícitos no app e na API, esclarecimento automático em caso de ambiguidade ou conflito (ADR 0023) e validação dos números contra o `CalculationService`. |
| **Sobrecarga de escopo com Open Finance** | Alta | <span class="badge-must">Mitigado</span> | Integração via Open Finance descartada no escopo do projeto (ADR 0005); adoção exclusiva de importação local de arquivos exportados pelo usuário e captura documental com revisão. |
| **Viés contra rendas variáveis** | Média | <span class="badge-should">Aceito</span> | Nenhuma regra rígida (como 50-30-20) é imposta pelo assistente, e a base RAG trata metas flexíveis conforme BCB e CFPB. A evolução de cenários orçamentários personalizáveis no app permanece no roadmap da Semana 7. |
