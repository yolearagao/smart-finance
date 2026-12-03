import argparse
import csv
from pathlib import Path


def analisar(origem, limite=75):
    if not 0 <= limite <= 100:
        raise ValueError('Limite deve estar entre 0 e 100.')
    resultados = []
    with open(origem, encoding='utf-8-sig', newline='') as arquivo:
        leitor = csv.DictReader(arquivo)
        if not {'aluno', 'aulas', 'faltas'}.issubset(leitor.fieldnames or []):
            raise ValueError('CSV deve conter aluno, aulas e faltas.')
        for linha in leitor:
            try:
                nome = linha['aluno'].strip()
                aulas, faltas = int(linha['aulas']), int(linha['faltas'])
                if not nome or aulas <= 0 or not 0 <= faltas <= aulas:
                    raise ValueError()
            except (ValueError, TypeError, AttributeError):
                raise ValueError(f'Registro inválido na linha {leitor.line_num}.') from None
            percentual = 100 * (aulas - faltas) / aulas
            resultados.append({'aluno': nome, 'aulas': aulas, 'faltas': faltas, 'frequencia': round(percentual, 2), 'situacao': 'Atenção' if percentual < limite else 'Regular'})
    return resultados


def exportar(registros, destino):
    with open(destino, 'w', encoding='utf-8-sig', newline='') as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=['aluno', 'aulas', 'faltas', 'frequencia', 'situacao'])
        escritor.writeheader()
        escritor.writerows(registros)


def main():
    parser = argparse.ArgumentParser(description='Analisador de frequência escolar')
    parser.add_argument('origem', type=Path)
    parser.add_argument('--saida', type=Path, default=Path('relatorio.csv'))
    parser.add_argument('--limite', type=float, default=75)
    args = parser.parse_args()
    try:
        if args.origem.resolve() == args.saida.resolve():
            raise ValueError('Escolha uma saída diferente da origem.')
        registros = analisar(args.origem, args.limite)
        exportar(registros, args.saida)
    except (OSError, ValueError, csv.Error) as erro:
        parser.exit(1, f'Erro: {erro}\n')
    print(f'Registros: {len(registros)} | Em atenção: {sum(r["situacao"] == "Atenção" for r in registros)}')
    if registros:
        print(f'Média individual: {sum(r["frequencia"] for r in registros)/len(registros):.2f}%')
    print(f'Relatório: {args.saida}')


if __name__ == '__main__':
    main()
