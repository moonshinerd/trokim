# Homologação da instalação sem loja

Roteiro da [issue #133](https://github.com/moonshinerd/trokim/issues/133) para validar a
instalação num Android sem instalação anterior do Trokim, com o APK de release da
[issue #127](https://github.com/moonshinerd/trokim/issues/127). Quem executa o roteiro usa apenas
o [guia de instalação](instalacao.md).

!!! warning "Não executado na versão 1.0.0 (limitação aceita)"
    A execução por uma pessoa de fora do projeto, num aparelho limpo, não coube nas sete semanas
    e ficou registrada como limitação aceita no [relatório final](relatorio-final.md) e em
    [Segurança, privacidade e riscos](seguranca-e-riscos.md), sem issue aberta. O mais próximo
    disso foi a homologação da #127, feita pela equipe em 04/12/2026 num Galaxy `SM-S721B` com o
    APK de release ([registro](https://github.com/moonshinerd/trokim/blob/main/mobile/VALIDACAO_ENTREGA_FINAL.md)),
    e a verificação local abaixo. O roteiro fica como está para quem quiser repeti-lo.

| Registro | Estado |
| --- | --- |
| Data, modelo do aparelho e versão do Android | Não executado |
| Arquivo e versão do APK | Não executado |
| Pessoa sem participação no projeto | Não executado |

- [ ] Baixar e instalar o APK, conceder a permissão solicitada pelo Android e abrir o Trokim.
- [ ] Conferir o nome, o ícone, a versão 1.0.0 e a tela de licenças.
- [ ] Subir a API com `make up`, abrir `/v1/health` pelo celular e testar a conexão no app.
- [ ] Carregar a demonstração e conferir os três meses, as duas contas, as parcelas, a
  transferência própria e o comprovante.
- [ ] Abrir o chat da demonstração, perguntar pelas parcelas e verificar a trilha.
- [ ] Limpar a sessão e verificar que a conversa fictícia foi descartada.
- [ ] Importar outro arquivo sintético como se fosse um extrato pessoal. Registrar a quantidade de
  lançamentos e os totais exibidos.
- [ ] Carregar e limpar a demonstração novamente. Conferir que os lançamentos e os totais
  da biblioteca pessoal são os mesmos.
- [ ] Registrar o resultado por passo e qualquer trecho do guia que exigiu ajuda.

**Resultado deste roteiro:** não executado na versão 1.0.0.

## Verificação local em 04/12/2026

- O APK de teste compilou com o nome Trokim, o ícone da onça, `versionName=1.0.0` e
  Android mínimo 7.0.
- O `make up` iniciou a API em um projeto Docker isolado. O health check respondeu,
  e a API serviu o cenário com 18 lançamentos e o comprovante Pix. Com o Ollama
  indisponível, o chat calculou R$ 95,00 em parcelas a pagar.
- Os testes verificaram que as rotas de demonstração preservam o retrato pessoal e que
  limpar a sessão no aplicativo descarta a conversa.
