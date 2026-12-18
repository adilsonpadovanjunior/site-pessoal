import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from avisos import mensagem, atualizar_legado, LEGADO
class V283(unittest.TestCase):
    def test_conceitual(self):
        self.assertNotIn('recomendação', mensagem(dict(category='Finanças', aviso_editorial='nenhum', image='a.webp')))
    def test_financeiro(self):
        self.assertIn('recomendação de investimento', mensagem(dict(title='Carteiras de ativos', category='Finanças')))
    def test_futuro(self):
        self.assertIn('operação financeira', mensagem(dict(title='Contratos futuros de soja', category='Commodities')))
    def test_legado(self):
        self.assertNotIn('recomendação', atualizar_legado('Texto\n\n'+LEGADO,dict(category='IA e Dados')))
        self.assertEqual(atualizar_legado('Texto',{}),'Texto')
    def test_capa(self):
        self.assertNotIn('capa ilustrativa', mensagem(dict(capa_ilustrativa=False,image='a.webp')))
