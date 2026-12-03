import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from analisador import analisar, exportar

class TestAnalisador(unittest.TestCase):
    def test_exemplo(self):
        registros = analisar(Path(__file__).resolve().parents[1] / 'data/exemplo.csv')
        self.assertEqual([r['frequencia'] for r in registros], [95, 75, 62.5])
        self.assertEqual([r['situacao'] for r in registros], ['Regular', 'Regular', 'Atenção'])
    def test_invalido(self):
        with TemporaryDirectory() as pasta:
            arq = Path(pasta) / 'dados.csv'
            arq.write_text('aluno,aulas,faltas\nTeste,10,11\n')
            with self.assertRaises(ValueError):
                analisar(arq)
    def test_exportacao(self):
        with TemporaryDirectory() as pasta:
            arq = Path(pasta) / 'saida.csv'
            exportar([], arq)
            self.assertIn('frequencia', arq.read_text(encoding='utf-8-sig'))
    def test_limite(self):
        with self.assertRaises(ValueError):
            analisar('inexistente.csv', 101)
