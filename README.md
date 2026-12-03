# Python Lab — Analisador de frequência escolar

Projeto demonstrativo de automação e análise de registros escolares com Python, desenvolvido com apoio de IA para estudo e portfólio. Os dados são fictícios; não há vínculo com sistemas institucionais.

## Funcionalidades
- Leitura de CSV e validação de registros.
- Cálculo de frequência: (aulas - faltas) / aulas × 100.
- Classificação por limite configurável (75% por padrão; critério demonstrativo).
- Exportação de relatório CSV e resumo no terminal.

## Execução
Requer Python 3.10+; não necessita de bibliotecas externas.

```bash
python3 analisador.py data/exemplo.csv --saida relatorio.csv --limite 75
python3 -m unittest discover -s tests -v
```

Formato de entrada: `aluno,aulas,faltas`. Cada linha representa um estudante em um período. A média exibida é a média aritmética das frequências individuais. A classificação utiliza o valor antes do arredondamento.

## Exemplo
Os três registros fictícios têm frequência de 95%, 75% e 62,5%; um fica abaixo do limite padrão.

## Escopo
Ferramenta local de linha de comando, sem autenticação, banco de dados ou integração institucional. Não utilizar dados pessoais reais no repositório público.
