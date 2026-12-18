import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from artigos import renderizar_markdown

class V282(unittest.TestCase):
    def test_distinction(self):
        table='| A | B |\n| --- | --- |\n| x | y |\n'
        for sep in ['-', '–', '—', ':']:
            html=renderizar_markdown('**Quadro 1 '+sep+' Métodos**\n\n'+table+'\nFonte: Silva.\n\n**Tabela 1 - Dados**\n\n'+table)
            self.assertEqual(html.count('class="quadro-academico"'),1)
            self.assertEqual(html.count('<table>'),1)
            self.assertEqual(html.count('class="table-scroll"'),2)
    def test_prose_preserved(self):
        self.assertIn('(Silva; Santos, 2026)',renderizar_markdown('Texto (Silva; Santos, 2026).'))
