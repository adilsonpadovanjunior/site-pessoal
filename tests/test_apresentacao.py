import sys, unittest
from pathlib import Path
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from apresentacao import opcoes, selecionar, markdown_tabela
from validacao import TextoInvalido
class Apresentacao(unittest.TestCase):
    def test_selic(self):
        rows=[(date(2026,1,1),15),(date(2026,1,2),15),(date(2026,2,1),13.75),(date(2026,2,2),13.75)]
        tables,charts=opcoes(rows,dict(id='selic',label='Meta Selic',unit='% a.a.'))
        self.assertNotIn('recentes',tables)
        self.assertEqual(tables['alteracoes']['rows'][-1],['01/02/2026','13,75','-1,25'])
        self.assertEqual(charts['integral']['style'],'step')
        self.assertIn('13,75',markdown_tabela(tables['alteracoes']))
        self.assertEqual(selecionar(dict(table=True,table_type='alteracoes'),tables,charts)[0],tables['alteracoes'])
        with self.assertRaises(TextoInvalido): selecionar(dict(table=True,table_type='recentes'),tables,charts)
    def test_cambio(self):
        rows=[(date(2026,1,1),5),(date(2026,1,2),6),(date(2026,2,1),7)]
        t,c=opcoes(rows,dict(id='cambio',label='Dólar',unit='R$/US$'))
        self.assertEqual(t['media_mensal']['rows'][0],['01/2026','5,5000'])
        self.assertEqual(t['mensal']['rows'][0],['01/2026','6,0000'])
    def test_ipca(self):
        t,c=opcoes([(date(2026,1,1),.2),(date(2026,2,1),.3)],dict(id='ipca',label='IPCA',unit='%'))
        self.assertEqual(c['integral']['style'],'bar')
        self.assertNotIn('media_mensal',t)
    def test_sem_dados(self):
        self.assertEqual(opcoes([],{}),({},{}))
