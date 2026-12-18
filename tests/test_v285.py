import sys, unittest, ast
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'python'))
from elementos import validar_quadros, exigir_tabela
from validacao import TextoInvalido

class V285(unittest.TestCase):
    def test_sem_quadro(self):
        self.assertEqual(validar_quadros('Texto conceitual sem quadro.'), 0)
    def test_fluxo_nao_exige_quadro(self):
        tree = ast.parse((ROOT / 'python/automacao.py').read_text())
        calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'validar_quadros']
        self.assertTrue(calls)
        for call in calls:
            self.assertTrue(any(k.arg == 'required' and isinstance(k.value, ast.Constant) and k.value.value is False for k in call.keywords))
    def test_tabela_empirica_preservada(self):
        with self.assertRaises(TextoInvalido):
            exigir_tabela({'table': False}, {'resumo': {}})
