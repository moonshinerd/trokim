# Roteiro e plano B da apresentação final

[Apresentação navegável](apresentacao.md) · [Issue #135](https://github.com/moonshinerd/trokim/issues/135)

A apresentação dura **7 minutos**, incluindo 20 segundos de margem. Victor, líder, apresenta
a arquitetura, interpreta as métricas e conduz as respostas técnicas à banca. Gabriel,
vice-líder, opera a demonstração e aciona o plano B se necessário.

| Tempo | Pessoa | Fala e ação |
| --- | --- | --- |
| 0:00–0:45 | Rebeca | “Quem usa vários cartões e contas precisa juntar informações antes de decidir o que pode gastar.” Leia a Essential Question na tela e conclua com “O Trokim reúne os lançamentos e ajuda a entender os gastos e planejar o orçamento.” |
| 0:45–2:00 | Victor | “A biblioteca fica cifrada no celular e a API local processa os dados em memória nessa instalação. O código calcula os valores. O RAG recupera trechos institucionais, e o validador verifica se os números da resposta têm suporte.” Explique como a trilha permite conferir cada consulta. |
| 2:00–3:05 | Gabriel | “Vou consultar as parcelas da biblioteca fictícia. Aqui está a trilha do cálculo.” Mostre a consulta em texto e abra a trilha. |
| 3:05–5:00 | Luiz | “O app lê o Pix sintético e abre a revisão. Quando a foto está ilegível, ele pede outra.” Narre os dois casos enquanto Gabriel opera o aparelho. |
| 5:00–6:05 | Victor | “A recuperação superou a meta, mas a leitura exata dos campos do OCR ficou abaixo dela. O sistema calculou corretamente 32 valores no ensaio de chat. Desses, 25 chegaram às respostas.” Explique que o ensaio observou zero números inventados na resposta final e que a taxa de alucinação em uso geral segue em aberto. |
| 6:05–6:40 | Zaine | “Os ensaios usaram dados sintéticos. Aprendemos que vale medir quantos valores chegam à resposta, além de medir quantos o código calcula corretamente. Vamos medir a completude das respostas em mais casos e avaliar com usuários se o app ajuda no planejamento.” |
| 6:40–7:00 | Gabriel | Use a margem para absorver atrasos e passe a palavra à banca. |

## Demonstração

Prepare o APK correspondente ao código em um Android e copie os arquivos
`research/synthetic_data/document_images/D02.png` e `D32.png` para Downloads.
Suba o contêiner antes de ir ao local, siga o [guia de instalação](instalacao.md) e teste
**Ajustes → Conexão → Testar conexão**. Para o ensaio sem internet, desconecte a rede externa
mantendo o enlace local entre o aparelho e o computador. A primeira construção do contêiner
precisa de internet. A consulta de parcelas tem registro em modo degradado sem Ollama. A
[#132](https://github.com/moonshinerd/trokim/issues/132) já foi integrada. Valide a subida e o
modo degradado no mesmo computador e com o mesmo APK que serão usados na banca.

| Tempo | Faça | Confira |
| --- | --- | --- |
| 2:00–3:05 | Em **Ajustes → Demonstração**, toque em **Carregar demonstração**, **Conversar com o assistente** e **Parcelas a pagar**. Abra **Como cheguei a essa resposta**. | A sessão mostra **Dados fictícios**. A resposta esperada no cenário registrado é R$ 95,00 em parcelas, com a trilha do cálculo. [Verificação da instalação](instalacao-validacao.md#verificacao-local-em-04122026) |
| 3:05–4:15 | Feche a trilha, toque em **Voltar aos dados de demonstração** e em **Limpar demonstração**. Abra o leitor em **Extratos → Fotografar ou escolher documento**. Selecione `D02.png`, mantenha **OCR local** e toque em **Ler documento**. | Mostre R$ 546,40 e revise o favorecido para “Pessoa Exemplo Alfa” caso o OCR junte os espaços. Termine na revisão. [Homologação do OCR](planejamento.md#75-homologacao-da-entrega-5-100) |
| 4:15–5:00 | Volte ao leitor e selecione `D32.png` com **OCR local**. | O app pede nova foto, sem campos para confirmar. [Homologação do OCR](planejamento.md#75-homologacao-da-entrega-5-100) |

Os passos demonstram consulta por texto, cálculo com trilha, revisão de foto e abstenção
(RF27, RF28, RF30 e RF35). A abertura explica o problema
(GQ01), o RAG fundamenta as explicações (GQ05), a conversa expõe a consulta (GQ10) e a conclusão
delimita a avaliação de planejamento (GQ13). [Requisitos](requisitos.md) ·
[Questões de pesquisa](pesquisa/guiding-questions.md)

## Plano B

- **Internet indisponível.** Continue com o APK, o contêiner pré-construído, OCR local e chat
  em modo degradado. Confirme que o endereço salvo é o da rede local.
- **API, espelhamento ou passo bloqueado por 15 segundos.** Abra o MP4 local já posicionado no
  primeiro passo que falhou. O vídeo deve caber nos três minutos da demonstração e exibir dados
  sintéticos, versão do APK, chat com trilha, foto legível e recusa da foto ilegível.
- **Vídeo indisponível.** Use, na ordem, as capturas abaixo e descreva o resultado esperado. A
  trilha das parcelas e a foto ilegível vêm da gravação do vídeo da release; a revisão da foto
  legível vem da homologação da Semana 5.
- **Antes de sair para a banca.** Rode `make docs-build` e sirva a pasta `site` com
  `python3 -m http.server 8765 --bind 127.0.0.1 --directory site`. Abra a apresentação pela
  página inicial local. Salve também o vídeo e as capturas em disco e abra os arquivos
  com a internet desligada. Anexe o MP4 à release e registre aqui o link direto após publicar.

[Parcelas da demonstração com a trilha do cálculo](assets/homologacao/semana-7/50-video-trilha.webp) ·
[Revisão de foto](assets/homologacao/semana-5/03-revisao-ocr.webp) ·
[Foto ilegível](assets/homologacao/semana-7/51-video-ilegivel.webp)

## Perguntas da banca

| Pergunta | Resposta curta | Evidência |
| --- | --- | --- |
| Onde ficam os dados? | A biblioteca fica cifrada no aparelho. A instalação recomendada processa a biblioteca na API local, em memória. Visão remota requer consentimento. | [Armazenamento](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md) · [Agente de documento](agentes/document-agent.md) |
| Como lidam com alucinação? | O chat usa cálculos do sistema e trechos recuperados. O validador pode reter respostas. A rodada de chat com dados registrou zero número inventado nas respostas finais e também omissões. | [Tabela final](pesquisa/resultados.md#122-tabela-final-metricas-contra-as-metas) |
| Por que rodar localmente? | A equipe priorizou o controle da biblioteca pelo usuário. O custo é instalar e conectar a API no computador. | [Decisão de arquitetura](adr/0025-armazenamento-no-aparelho-e-api-sem-estado.md) · [Instalação](instalacao.md) |
| O que o sistema deixa fora do escopo? | Previsão de cotação, indicação de investimento, execução de transações e substituição de aconselhamento profissional. | [Requisitos](requisitos.md) · [Riscos](seguranca-e-riscos.md) |

## Registro dos ensaios e da release

Execute o percurso completo duas vezes e preencha uma linha por execução, inclusive
quando houver falha. No segundo ensaio, desligue a internet e force a troca para o plano B
desligando a API durante a demonstração. Cronometre da primeira fala ao encerramento. O limite é de 7 minutos em cada ensaio.

| Ensaio | Condição | Data, equipe, APK e commit | Duração | Resultado e evidência |
| --- | --- | --- | --- | --- |
| 1 | Demonstração ao vivo | A realizar | — | — |
| 2 | Internet desligada e troca para o plano B | A realizar | — | — |

Em 12/12/2026 nem os ensaios nem a apresentação final tinham acontecido. A tabela é preenchida depois de cada execução.

**Vídeo da release:** [`trokim-demonstracao-v1.0.0.mp4`](https://github.com/moonshinerd/trokim/releases/download/v1.0.0/trokim-demonstracao-v1.0.0.mp4)
(2 min 30 s, 07/12/2026). Gravado no Chrome emulando um Pixel 7 com o app web da `main`, não
no APK; o chat usou o Gemini 2.5 Flash Lite pelo OpenRouter. Mostra a versão 1.0.0 em Ajustes,
a demonstração com dados fictícios, as parcelas a pagar (R$ 95,00) com a trilha do cálculo, a
leitura do `D02.png` pelo OCR local (R$ 546,40) e o pedido de nova foto para o `D32.png`. Para
gravar de novo: `mobile/homologacao/preparar_web.sh` e
`uv run --project api --with playwright python mobile/homologacao/roteiro_web.py <pasta> --video`.
