import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from validacao import resolver, TextoInvalido
class Validacao(unittest.TestCase):
    def test_valid(self):
        a=dict(title='Taxa 10,5%',summary='Dados',body='1. **Taxa** {{fact:latest}}\n2. Contexto')
        self.assertIn('10,5',resolver(a,{'latest':'10,5'})['body'])
    def test_invalid(self):
        for body in ['Taxa 99%', '{{fact:missing}}','[link](https://example.com)','<script>']:
            with self.assertRaises(TextoInvalido): resolver(dict(title='Taxa',summary='Dados',body=body),{'latest':'10,5'})
if __name__=='__main__': unittest.main()
