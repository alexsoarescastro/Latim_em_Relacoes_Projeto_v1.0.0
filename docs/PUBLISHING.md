# Colocar no GitHub e apresentar o projeto

## Publicar os arquivos

1. Extraia o ZIP. A pasta `latim-em-relacoes` é a raiz do projeto.
2. Crie um repositório com o nome `latim-em-relacoes`. Use o README e os arquivos
   deste pacote; não gere outro README ou licença automaticamente no formulário.
3. Envie **o conteúdo da pasta**, mantendo `index.html`, `README.md`, `src/`,
   `content/` e as demais pastas na raiz. Não envie apenas o ZIP como arquivo único.
4. Inclua também `.github`, `.gitattributes`, `.gitignore` e `.nojekyll`. No Finder,
   `Command + Shift + .` alterna a exibição de arquivos ocultos. GitHub Desktop ou
   Git preservam essa estrutura com menos risco de omissões.
5. Verifique a aba **Actions**: o fluxo `Build and checks` deverá executar os testes
   de estrutura e lógica. Isso acontecerá depois do envio; não há resultado remoto
   registrado nesta edição.

Descrição sugerida para o campo *About*:

> Offline Latin learning software with worked syntactic analyses, interactive
> practice, a reproducible static build and transparent AI provenance.

Tópicos sugeridos: `educational-software`, `latin`, `language-learning`, `offline`,
`javascript`, `python`, `digital-humanities`.

## Abrir a página como site

No repositório, acesse **Settings → Pages**. Em **Build and deployment**, escolha
**Deploy from a branch**, selecione `main` e `/(root)` e salve. O arquivo `.nojekyll`
permite servir o projeto como conteúdo estático. A interface mostrará o endereço
quando a publicação terminar. Veja a
[orientação oficial do GitHub](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

Coloque o endereço real no campo *Website* do repositório e, se desejar, no início
do README. Nenhum endereço de usuário, repositório ou site foi inventado neste pacote.

## Antes de usar como portfólio

Abra o site publicado em computador e celular. Na aba Actions, execute manualmente
o fluxo `Optional browser checks` e registre o resultado em `docs/VALIDATION.md`.
Esse teste ainda estava pendente nesta entrega. Uma revisão por professor de latim
é uma etapa diferente da validação técnica.

Para um leitor externo, envie o link do repositório e o link do site. O README em
inglês encaminha para o estudo de caso, arquitetura, autoria/IA e reprodução.
O estudo de caso contém um roteiro de demonstração de cinco minutos.

Apresente sua contribuição como direção do projeto, definição das necessidades
pedagógicas e construção com assistência de IA. Não descreva o código como
inteiramente escrito à mão, os modelos históricos como integralmente identificados
ou a eficácia pedagógica como comprovada. Os documentos já preservam essas distinções.

O pacote não foi enviado ao GitHub nem submetido à NYU por esta preparação.
