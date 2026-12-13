import sys, unittest, datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from elementos import validar_elementos,inserir_elementos,data_abnt,nome_fonte
from validacao import TextoInvalido
class Elementos(unittest.TestCase):
    def test_posicao(self):
        a=dict(body='Veja Gráfico 1.\n\n[[GRAFICO_1]]\n\nDiscussão.\n\nVeja Tabela 1.\n\n[[TABELA_1]]\n\nConclusão.',chart=True,table=True)
        validar_elementos(a)
        self.assertIn('GRÁFICO\n\nDiscussão',inserir_elementos(a['body'],{'GRAFICO_1':'GRÁFICO','TABELA_1':'TABELA'}))
    def test_rejeita_final(self):
        with self.assertRaises(TextoInvalido): validar_elementos(dict(body='Gráfico 1.\n\nConclusão.\n\n[[GRAFICO_1]]',chart=True))
    def test_sem_dados(self):
        with self.assertRaises(TextoInvalido): validar_elementos(dict(body='[[GRAFICO_1]]',chart=False))
    def test_abnt(self):
        self.assertEqual(data_abnt(datetime.date(2026,12,13)),'13 dez. 2026')
        self.assertEqual(nome_fonte({'series':1}),'Banco Central do Brasil')
