# Roteiro e plano B da apresentação final

[Apresentação navegável](apresentacao.md) · [Issue #135](https://github.com/moonshinerd/trokim/issues/135)

A apresentação dura **15 minutos**, incluindo cerca de 40 segundos de margem no encerramento. O vídeo da
demonstração fica no último slide e não conta nesse tempo. O deck tem 25 slides: 1 a 20 são a
apresentação, 21 a 24 são apoio para perguntas e o 25 é o vídeo. A fala completa e a fonte de cada
número estão nas notas do apresentador.

Victor, líder, apresenta a arquitetura, interpreta as métricas e conduz as respostas técnicas à
banca. Gabriel, vice-líder, opera a demonstração e aciona o plano B se necessário.

| Tempo | Slides | Pessoa | Fala e ação |
| --- | :---: | --- | --- |
| 0:00–1:10 | 1 a 3 | Rebeca | Apresente a equipe e o problema: “Quem usa várias contas e cartões precisa juntar informações antes de decidir o que pode gastar.” Leia a Essential Question na tela. |
| 1:10–2:50 | 4 e 5 | Victor | Mostre a solução e a arquitetura: a biblioteca fica cifrada no celular, a API local processa em memória, o código calcula, o RAG recupera trechos institucionais e o validador verifica se os números têm suporte. |
| 2:50–3:55 | 6 | Gabriel | “Vou consultar as parcelas da biblioteca fictícia. Aqui está a trilha do cálculo.” |
| 3:55–5:50 | 7 e 8 | Luiz | “O app lê o Pix sintético e abre a revisão. Quando a foto está ilegível, ele pede outra.” Narre os dois casos enquanto Gabriel opera o aparelho. |
| 5:50–6:50 | 9 | Victor | Explique [por que estas métricas](apresentacao.md#por-que-estas-metricas): cada uma cobre um jeito diferente de errar, e as metas são escolhas da equipe. |
| 6:50–7:20 | 10 | Zaine | Resuma os ensaios: 61 perguntas de busca, 30 comparadas, 20 cenários multiagente, 40 documentos, 20 perguntas com extrato e 120 respostas revisadas. |
| 7:20–8:50 | 11 e 12 | Victor | A recuperação passou da meta e a leitura exata dos campos do OCR ficou abaixo. A regra de escopo levou a recusa correta de 35% para 100%. |
| 8:50–10:20 | 13 e 14 | Gabriel | O sistema calculou 32 de 32 valores, 25 chegaram às respostas e nenhum foi inventado. Com fontes e regras, a inconsistência caiu de 76,7% para 39,1%; o multiagente não superou o fluxo estruturado. |
| 10:20–11:05 | 15 | Rebeca | Conte a revisão de 120 respostas e avise que a amostra concentra casos já sinalizados, portanto não é taxa geral de erro. |
| 11:05–11:45 | 16 | Luiz | Valor, total, data e vencimento acertaram todos; os erros estão nos nomes de banco e favorecido. |
| 11:45–12:30 | 17 | Victor | Mostre os três defeitos que o próprio benchmark achou e as correções. |
| 12:30–13:20 | 18 | Rebeca | Das seis hipóteses, três se sustentam, uma tem ressalva e duas não se sustentam. |
| 13:20–14:20 | 19 | Zaine | Limites e próximos passos: chat e OCR medidos só com dados sintéticos, sem avaliação com usuários e sem revisão humana das três rodadas finais. |
| 14:20–15:00 | 20 | Gabriel | Encerre, use a margem para absorver atrasos e passe a palavra à banca. |

Se houver atraso, pule primeiro o slide 17 e depois o 12.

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
| 2:50–3:55 | Em **Ajustes → Demonstração**, toque em **Carregar demonstração**, **Conversar com o assistente** e **Parcelas a pagar**. Abra **Como cheguei a essa resposta**. | A sessão mostra **Dados fictícios**. A resposta esperada no cenário registrado é R$ 95,00 em parcelas, com a trilha do cálculo. [Verificação da instalação](instalacao-validacao.md#verificacao-local-em-04122026) |
| 3:55–5:05 | Feche a trilha, toque em **Voltar aos dados de demonstração** e em **Limpar demonstração**. Abra o leitor em **Extratos → Fotografar ou escolher documento**. Selecione `D02.png`, mantenha **OCR local** e toque em **Ler documento**. | Mostre R$ 546,40 e revise o favorecido para “Pessoa Exemplo Alfa” caso o OCR junte os espaços. Termine na revisão. [Homologação do OCR](planejamento.md#75-homologacao-da-entrega-5-100) |
| 5:05–5:50 | Volte ao leitor e selecione `D32.png` com **OCR local**. | O app pede nova foto, sem campos para confirmar. [Homologação do OCR](planejamento.md#75-homologacao-da-entrega-5-100) |

Os passos demonstram consulta por texto, cálculo com trilha, revisão de foto e abstenção
(RF27, RF28, RF30 e RF35). A abertura explica o problema
(GQ01), o RAG fundamenta as explicações (GQ05), a conversa expõe a consulta (GQ10) e a conclusão
delimita a avaliação de planejamento (GQ13). [Requisitos](requisitos.md) ·
[Questões de pesquisa](pesquisa/guiding-questions.md)

## Plano B

- **Internet indisponível.** Continue com o APK, o contêiner pré-construído, OCR local e chat
  em modo degradado. Confirme que o endereço salvo é o da rede local.
- **API, espelhamento ou passo bloqueado por 15 segundos.** Abra o MP4 local, ou o slide 25, já posicionado no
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
desligando a API durante a demonstração. Cronometre da primeira fala ao encerramento. O limite é de 15 minutos em cada ensaio, sem contar o vídeo.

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
