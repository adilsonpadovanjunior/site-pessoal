import sys, unittest, datetime as dt
from pathlib import Path
from unittest.mock import patch, Mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from fontes import fred
from politica_editorial import agenda_permitida, prioridades
from elementos import nome_fonte
from artigos import carregar
from gerar_site import CATEGORIAS
class V27(unittest.TestCase):
    def test_fred(self):
        response=Mock(text='observation_date,DCOILBRENTEU\n2026-01-01,.\n2026-01-02,70.2\n2026-01-03,71\n')
        with patch('fontes.requests.get',return_value=response):
            self.assertEqual(fred('DCOILBRENTEU',dt.date(2026,1,1),dt.date(2026,1,3)),[(dt.date(2026,1,2),70.2),(dt.date(2026,1,3),71.)])
    def test_schedule(self):
        self.assertTrue(agenda_permitida({'schedule_mode':'weekday'},'0 11 * * 1,3,5'))
        self.assertFalse(agenda_permitida({'schedule_mode':'weekday'},'0 11 * * 0,2,4,6'))
        self.assertTrue(agenda_permitida({'schedule_mode':'fixed','fixed_hour':8},'0 11 * * 0,2,4,6'))
    def test_balance(self):
        p=prioridades([{'category':'Economia'}]*10,{'Economia':.3,'Commodities':.25})
        self.assertGreater(p['Commodities'],p['Economia'])
    def test_category_source(self):
        self.assertIn('Commodities',[c['nome'] for c in CATEGORIAS])
        self.assertEqual(nome_fonte({'fred':'DCOILBRENTEU','source_author':'EIA'}),'EIA (via FRED)')
    def test_table_render(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'teste.md'; p.write_text('---\ntitle: Teste\ndate: 2026-01-01\ncategory: Commodities\nimage: mercados.jpg\nsummary: Teste\n---\n\n| A | B |\n| --- | ---: |\n| x | 2 |\n\nFonte: teste',encoding='utf-8')
            html=carregar(Path(d))[0]['html']; self.assertIn('<table>',html); self.assertIn('Fonte: teste',html); self.assertNotIn('\x01',html)
