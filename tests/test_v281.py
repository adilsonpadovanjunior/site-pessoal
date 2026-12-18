import sys, unittest
from pathlib import Path
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from elementos import exigir_tabela, validar_quadros, inserir_elementos, validar_elementos
from apresentacao import opcoes, selecionar, markdown_tabela
from validacao import TextoInvalido
import mistune

class V281(unittest.TestCase):
    def test_required(self):
        with self.assertRaises(TextoInvalido): exigir_tabela({'table':False},{'resumo':{}})
        exigir_tabela({'table':True},{'resumo':{}})
        exigir_tabela({}, {})
    def test_quadro(self):
        body='O Quadro 1 compara métodos.\n\n**Quadro 1 – Métodos**\n\n| Método | Uso |\n| --- | --- |\n| A | Descrição |\n| B | Previsão |\n\nFonte: elaboração própria com base em [[ref:R1]].\n'
        self.assertEqual(validar_quadros(body,True),1)
        with self.assertRaises(TextoInvalido): validar_quadros(body.replace('Fonte:', 'Origem:'),True)
        with self.assertRaises(TextoInvalido): validar_quadros('Texto sem quadro',True)
    def test_insertion(self):
        tables,charts=opcoes([(date(2026,1,1),10),(date(2026,1,2),12),(date(2026,2,1),15)],dict(id='brent',label='Brent',unit='USD'))
        self.assertEqual(tables['estatisticas_mensais']['rows'][0],['01/2026','11,00','10,00','12,00'])
        a=dict(table=True,chart=True,table_type='estatisticas_mensais',body='Gráfico 1.\n\n[[GRAFICO_1]]\n\nTabela 1.\n\n[[TABELA_1]]')
        exigir_tabela(a,tables); validar_elementos(a)
        t,c=selecionar(a,tables,charts)
        body=inserir_elementos(a['body'],{'GRAFICO_1':'Gráfico','TABELA_1':markdown_tabela(t)})
        self.assertIn('<table>',mistune.create_markdown(plugins=['table'])(body))
