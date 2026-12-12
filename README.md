<p align="center">
  <img src="docs/assets/readme/capa.webp" width="100%" alt="Trokim — Entenda seu dinheiro. Decida com calma. Finanças pessoais, privacidade e educação.">
</p>

<p align="center">
  <a href="https://github.com/moonshinerd/trokim/actions/workflows/ci.yml"><img src="https://github.com/moonshinerd/trokim/actions/workflows/ci.yml/badge.svg" alt="CI — análise e testes"></a>
  <a href="https://github.com/moonshinerd/trokim/actions/workflows/docs.yml"><img src="https://github.com/moonshinerd/trokim/actions/workflows/docs.yml/badge.svg" alt="Publicação da documentação"></a>
  <a href="https://github.com/moonshinerd/trokim/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/vers%C3%A3o-1.0.0-DAA520?style=flat-square&amp;labelColor=1B3232" alt="Versão 1.0.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-2F4F4F?style=flat-square" alt="Licença MIT"></a>
  <img src="https://img.shields.io/badge/arquitetura-local--first-2F4F4F?style=flat-square" alt="Arquitetura local-first">
</p>

<p align="center">
  <a href="https://moonshinerd.github.io/trokim/">Documentação</a> ·
  <a href="docs/instalacao.md">Instalação no Android</a> ·
  <a href="docs/guia-de-uso.md">Guia de uso</a> ·
  <a href="docs/pesquisa/resultados.md">Resultados</a> ·
  <a href="docs/seguranca-e-riscos.md">Segurança e riscos</a> ·
  <a href="https://github.com/moonshinerd/trokim/releases/tag/v1.0.0">Release v1.0.0</a>
</p>

## Finanças mais claras, sob seu controle

O **Trokim** é um assistente financeiro pessoal para Android. Reúne lançamentos de extratos e faturas para ajudar você a compreender receitas, despesas e hábitos de consumo — com processamento local e orientações apoiadas em materiais do **BCB, CVM e CFPB**.

<p align="center">
  <img src="docs/assets/app/resumo.png" width="245" alt="Resumo do aplicativo: saldo, receitas, despesas e categorias com dados sintéticos">
  &nbsp;&nbsp;
  <img src="docs/assets/app/extratos.png" width="245" alt="Extratos no aplicativo: importação de OFX e PDF e identificação de duplicatas">
</p>
<p align="center"><sub>Telas reais do aplicativo com dados sintéticos. Resumo financeiro e importação de extratos.</sub></p>

| Organize | Compreenda | Aprenda |
| :--- | :--- | :--- |
| Importe OFX, PDF, CSV ou fotografe comprovantes, gerencie contas e identifique duplicatas. | Consulte saldo, despesas, parcelamentos e transferências calculados pelo backend, com backup cifrado `.trokim`. | Converse com o assistente multiagente sobre educação financeira e suas contas, com fontes citadas e trilha de validação. |

## Engenharia por trás da experiência

- **Cálculos determinísticos:** totais e indicadores financeiros são computados em Python; a LLM atua na explicação e é auditada pelo Validation Agent.
- **Respostas com evidências:** busca híbrida semântica e textual, citações de órgãos oficiais e abstenção quando falta evidência ou o tema está fora do escopo.
- **Privacidade por arquitetura:** biblioteca cifrada no aparelho (AES-256-GCM), API na máquina do usuário, embeddings e OCR locais (RapidOCR) e inferência via Ollama. Provedores remotos (texto ou visão) são opcionais e exigem consentimento explícito.
- **Evolução com rastreabilidade:** backend em camadas, provedores de LLM/OCR/visão desacoplados, prompts versionados, auditoria de segurança, testes e decisões registradas em ADRs.

| Camada | Stack e versões |
| :--- | :--- |
| Aplicativo | **Flutter 3.50.0** no CI · Dart **≥3.13.0 e <4.0.0** |
| Backend | Python **≥3.12** · FastAPI **0.162.0** · Pydantic **2.14.2** · Uvicorn **0.54.0** |
| Dados | SQLite (embutido no ambiente Python) · sqlite-vec **0.1.9** · SQLAlchemy **2.1.8** · Alembic |
| IA, recuperação e OCR | FastEmbed **0.9.1** · LiteLLM **1.108.0** · Ollama (versão não fixada) · RapidOCR (extra `ocr`) |
| Qualidade | pytest **9.2.0** · Ruff **0.17.3** |

Versões das bibliotecas fixadas em [`api/uv.lock`](api/uv.lock); requisitos dos SDKs em [`api/pyproject.toml`](api/pyproject.toml) e [`mobile/pubspec.yaml`](mobile/pubspec.yaml). O gerenciador **uv** não tem versão fixada no projeto.

[Arquitetura e fluxo de dados](docs/arquitetura/mapa-do-sistema.md) · [Decisões técnicas](docs/adr/index.md) · [Benchmarks reproduzíveis](docs/pesquisa/resultados.md) · [Segurança e riscos](docs/seguranca-e-riscos.md)

## Instale e experimente

O [guia de instalação](docs/instalacao.md) mostra como instalar o APK, subir a API com
Docker e abrir **Ajustes → Demonstração**. O exemplo inclui três meses de lançamentos,
duas contas, um comprovante Pix e um chat separado da biblioteca pessoal.

## Execute localmente

**Pré-requisitos:** Python **3.12+**, [uv](https://docs.astral.sh/uv/) (ou Docker) e, para o app Android, Flutter **3.50.0** (mesma versão do CI), JDK **17** e Android SDK **36**. Veja a [configuração completa](docs/guia-de-uso.md#1-pré-requisitos).

```bash
git clone https://github.com/moonshinerd/trokim.git
cd trokim
make build
make api-run
```

Se preferir subir a API empacotada com OCR local em contêiner Docker (e Ollama opcional via perfil `ollama`):

```bash
make up       # cria deploy/.env de deploy/.env.example se não existir e sobe em 127.0.0.1:8000
make down     # para os contêineres preservando os volumes
```

Em outro terminal, na raiz do projeto:

```bash
make mobile-run
```

A API oferece [Swagger](http://127.0.0.1:8000/docs) e [health check](http://127.0.0.1:8000/v1/health). O emulador Android usa `http://10.0.2.2:8000/v1`.

Para respostas generativas, configure o Ollama conforme o [guia de uso](docs/guia-de-uso.md#3-síntese-generativa-local-litellm-e-ollama). A primeira consulta RAG fora do Docker pode baixar o modelo de embeddings. Use `make synthetic-data` para gerar extratos e faturas fictícios para testar a importação; configuração, conexão com aparelho físico, leitura de documentos e importação estão no guia.

> **Estágio atual:** aplicação integrada ponta a ponta (Entregas 1 a 6 e Semana 7 de testes e refinamento concluídas, [versão 1.0.0](https://github.com/moonshinerd/trokim/releases/tag/v1.0.0) publicada em 07/12/2026), voltada à execução local. Veja o [relatório final](docs/relatorio-final.md) e o [guia de instalação](docs/instalacao.md). No aplicativo, a biblioteca do usuário fica **cifrada no aparelho** (AES-256-GCM, com chave no armazenamento seguro do sistema) e é restaurada à API ao abrir; em uso direto da API sem o app, a persistência em SQLite local é controlada por `LIBRARY_PERSISTENCE` e há exportação/restauração em backup cifrado `.trokim`. Veja o [planejamento](docs/planejamento.md) e as ADRs [0024](docs/adr/0024-persistencia-local-e-backup-criptografado.md) e [0025](docs/adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md).

## Qualidade e contribuição

O CI verifica API, pesquisa, aplicativo e documentação. Para validar alterações:

```bash
make lint          # Ruff e análise Flutter, quando instalado
make test          # API, pesquisa e benchmark RAG
make docs-build    # Documentação em modo estrito
(cd mobile && flutter test)
```

Consulte as [issues](https://github.com/moonshinerd/trokim/issues), siga as [regras de contribuição](AGENTS.md) e abra uma PR vinculada à issue, com testes e documentação atualizados. Utilize somente dados sintéticos nos exemplos e testes.

---

Desenvolvido no **Challenge 2 · TIC-IA 2026**, com foco em qualidade de vida e educação financeira. [Equipe e contribuições](https://github.com/moonshinerd/trokim/graphs/contributors) · [Créditos de arte e referências](docs/referencias.md#6-créditos-de-arte).

<sub>Código sob a [licença MIT](LICENSE). A arte e as fontes têm licenças próprias (CC0 e SIL OFL 1.1), descritas nos [créditos de arte](docs/referencias.md#6-créditos-de-arte).</sub>
