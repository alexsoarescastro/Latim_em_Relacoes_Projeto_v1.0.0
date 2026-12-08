# Latim em relações

Um software educacional para revisar morfossintaxe latina em português, com
análises que começam pelo verbo e reconstroem as relações entre os sintagmas.
Direção do projeto: **Alex Castro**. Conteúdo e implementação produzidos com
assistência de IA, conforme o [registro de autoria e modelos](docs/AI_PROVENANCE.md).

## Usar

Abra `index.html` no navegador. A página já contém conteúdo, estilos e interações.
Não precisa de instalação, chave de API nem internet. Há 8 tópicos, 22 exemplos
analisados, 28 tabelas e 16 questões com explicações. A pontuação não é salva.

Para colocar o projeto no GitHub e publicar a página, siga
[o guia de publicação](docs/PUBLISHING.md).

## Reproduzir

Na pasta do projeto, com Python 3.9 ou superior:

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Para verificar a lógica das interações, com Node.js 20 ou superior:

```sh
node --test tests/logic.test.cjs
```

Não é preciso instalar bibliotecas para esses comandos. No Windows, o comando
`py` pode substituir `python3`. O código usa caminhos relativos ao próprio projeto.

## O que há neste pacote

- Código completo do HTML: conteúdo, template, estilos, comportamento e gerador.
- Testes, instruções de reprodução e verificações automáticas para o GitHub.
- Documentação em inglês para apresentar o projeto como software educacional.
- Gerador histórico, versão reconstruída e registro das alterações.
- Inventário de IA que distingue informações comprovadas de dados não registrados.

Este repositório corresponde ao **guia HTML**, não a uma reconstrução de todos os
PDFs e vídeos produzidos ao longo das aulas. Esses materiais usam outros processos
e não são dependências desta página. O [escopo](docs/PROJECT_SCOPE.md) explicita a diferença.

## Situação da validação

Passaram 11 testes de estrutura/reprodução e 11 testes de lógica JavaScript.
A validação visual e a execução dos cenários em navegador estão pendentes por
restrições do ambiente utilizado para preparar esta edição. O projeto não afirma
eficácia pedagógica medida nem revisão acadêmica integral.

O código pode ser reconstruído integralmente sem IA. Os nomes exatos de todos os
modelos usados nas conversas antigas não foram preservados; não foram inventados
para preencher essa lacuna. Veja [reprodução](docs/REPRODUCIBILITY.md),
[validação](docs/VALIDATION.md) e [o estudo de caso](docs/PORTFOLIO_CASE_STUDY.md).
