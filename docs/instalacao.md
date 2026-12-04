# Instalar o Trokim no Android

O Trokim é instalado por APK. O aplicativo roda no celular, e a API que processa os arquivos e
calcula os valores roda no seu computador. A demonstração usa dados fictícios e pode ser
experimentada sem extratos seus e sem instalar o Ollama.

## O que você precisa

- Celular com **Android 7.0 ou superior** e um computador na mesma rede Wi-Fi ou cabeada.
- Docker em execução com Compose e um terminal com `make`. No Windows, use o terminal do
  WSL 2 com a integração do Docker Desktop habilitada. [Instalação do Docker Compose](https://docs.docker.com/compose/install/)
- Internet para baixar o APK, o código-fonte e os componentes usados na construção da API.

## 1. Instale o aplicativo

1. Abra a página de [releases do Trokim](https://github.com/moonshinerd/trokim/releases) no
   celular. Em **Assets**, baixe o arquivo `.apk` da versão **1.0.0**.
2. Abra o arquivo baixado. Se o Android pedir permissão, toque em **Configurações** e habilite
   **Permitir desta fonte** para o navegador ou gerenciador de arquivos que abriu o APK.
3. Volte à instalação, toque em **Instalar** e abra o **Trokim**. Em
   **Ajustes → Sobre o Trokim**, confira a versão. Após instalar, você pode desativar a
   permissão da fonte nas configurações do Android. [Instalação a partir de outras fontes no Android](https://support.google.com/pixelphone/answer/7391672?hl=pt-BR)

## 2. Inicie a API no computador

1. Na mesma página da release, baixe **Source code (zip)** da versão do APK e extraia
   o arquivo. Abra o terminal na pasta extraída, onde está o `Makefile`.
2. Descubra o IPv4 do computador nos detalhes da rede. Deve ser um endereço como
   `192.168.1.20`. No Windows com WSL, use o endereço da conexão do **Windows**.
3. Se estiver no Linux ou macOS, rode o comando abaixo com o seu IPv4. No Windows com
   Docker Desktop, use `LIBRARY_PERSISTENCE=false API_BIND=0.0.0.0 make up` e permita a porta TCP 8000 no firewall
   apenas para a rede privada. A API é de uso pessoal. Use uma rede de confiança.

   ```bash
   LIBRARY_PERSISTENCE=false API_BIND=192.168.1.20 make up
   ```

   A primeira execução baixa dependências e pode levar alguns minutos. Para ver o estado,
   rode `docker compose -f deploy/docker-compose.yml ps` e aguarde o serviço `api` ficar
   saudável. Com essa configuração, o app guarda a biblioteca cifrada no celular e a API
   a usa em memória. Para parar a API depois do uso, execute `make down`.

## 3. Conecte o celular e abra a demonstração

1. No navegador do celular, abra `http://192.168.1.20:8000/v1/health`, trocando o IP pelo
   do computador. Se aparecer um texto com o estado da API, a rede funciona.
2. No Trokim, em **Ajustes → Conexão**, cole `http://192.168.1.20:8000/v1` com o IP
   correto. Toque em **Salvar endereço** e depois em **Testar conexão**.
3. Em **Ajustes → Demonstração**, toque em **Carregar demonstração**. Confira as duas contas,
   as parcelas, a transferência própria e o comprovante Pix.
4. Toque em **Conversar com o assistente** e selecione **Parcelas a pagar**. O assistente
   consulta os lançamentos fictícios. Você pode conferir o cálculo em **Como cheguei a essa
   resposta**.
5. Toque em **Limpar demonstração** para fechar a sessão e descartar a conversa de exemplo.
   Extratos, ajustes e conversas pessoais permanecem no aplicativo.

## 4. Faça a primeira importação

1. Exporte um extrato OFX ou uma fatura PDF pelo seu banco. Se preferir testar com um arquivo
   fictício, use `research/synthetic_data/extrato_nubank_sintetico.ofx` do código-fonte
   baixado e copie-o para **Downloads** no celular.
2. Na aba **Extratos**, toque em **Importar extrato**. Escolha o banco para ver o tutorial
   ou toque em **Já tenho o arquivo** e selecione-o.
3. Confira a conta, o dono e o período quando o aplicativo pedir e confirme a importação.
   Veja os totais em **Resumo**. Os formatos por banco e a importação por foto estão no
   [guia de uso](guia-de-uso.md#82-importar-por-banco-e-bancos-suportados-rf29).

## Problemas comuns

| O que aconteceu | O que conferir |
| --- | --- |
| O Android bloqueou a instalação | Confira a permissão **Permitir desta fonte** para o app que abriu o arquivo e baixe o APK da release oficial. Se houver conflito de assinatura com uma instalação de teste, exporte um backup em **Ajustes → Backup** antes de desinstalar a versão antiga. |
| O celular não abre `/v1/health` | Confira se ambos os aparelhos estão na mesma rede, se o IP do computador continua o mesmo e se a porta está liberada na rede privada. Redes de convidados podem bloquear a comunicação entre dispositivos. |
| **Testar conexão** falha, mas o navegador abre o health check | Confira se o endereço salvo começa com `http://`, usa a porta publicada e termina em `/v1`. |
| O aplicativo conecta, mas a demonstração fica indisponível | Use o código-fonte da mesma release do APK e repita o comando do passo 2. |
| O modelo de linguagem aparece indisponível | A demonstração e as consultas sobre parcelas funcionam em modo degradado. A [configuração do Ollama](guia-de-uso.md#3-sintese-generativa-local-litellm-e-ollama) é necessária para a redação generativa. |
| Um extrato foi recusado | Confira o [formato aceito pelo seu banco](guia-de-uso.md#tabela-de-bancos-suportados) e tente exportar o arquivo novamente. |

[Checklist de homologação em aparelho limpo](instalacao-validacao.md)
