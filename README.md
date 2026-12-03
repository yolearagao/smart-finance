# Smart Finance

Aplicação web demonstrativa de controle financeiro pessoal, criada para estudo e portfólio com apoio de inteligência artificial. Interface em tons de areia, verde-sálvia e verde profundo.

## Funcionalidades
- Cadastro e exclusão de receitas e despesas.
- Indicadores de saldo, receitas e despesas, com filtro mensal.
- Distribuição de despesas por categoria.
- Exportação CSV do período selecionado.
- Persistência no LocalStorage e restauração de dados fictícios.
- Layout responsivo, sem bibliotecas externas.

## Executar
Abra `index.html` em um navegador moderno ou sirva a pasta com `python3 -m http.server 8000` e acesse `http://localhost:8000`.

## Publicação
No GitHub Pages, selecione Deploy from a branch, branch `main`, pasta `/ (root)`.

## Limitações
Protótipo local, sem autenticação, servidor, sincronização ou integração bancária. Não use dados financeiros confidenciais. Limpar os dados do navegador pode apagar registros. Não constitui aconselhamento financeiro.

## Validação manual sugerida
1. Verifique o saldo inicial: R$ 2.980,00 (receitas R$ 5.100,00; despesas R$ 2.120,00).
2. Adicione uma despesa de R$ 100,00 no mês atual: saldo esperado R$ 2.880,00.
3. Recarregue a página e confira a persistência.
4. Exclua a despesa, filtre outro mês, exporte CSV e teste em tela estreita.

## Autoria
Projeto de portfólio de Yole Aragão, desenvolvido com apoio de IA. Revisão e evolução pela autora são etapas recomendadas antes de apresentar o código como evidência de proficiência.
