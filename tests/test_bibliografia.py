import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from bibliografia import formatar,resumo
from validacao import TextoInvalido
class Bibliografia(unittest.TestCase):
    def test_refs(self):
        r=dict(title='Teste',authors=[dict(family='Silva',given='A.')],year=2020,journal='Revista',doi='10.0/teste')
        body,refs=formatar('Texto [[ref:R1]]',{'R1':r,'R2':dict(r,title='Não citado')})
        self.assertIn('(Silva, 2020)',body); self.assertIn('**Revista**',refs); self.assertNotIn('Não citado',refs)
    def test_unknown(self):
        with self.assertRaises(TextoInvalido): formatar('[[ref:R9]]',{})
    def test_abstract(self): self.assertEqual(resumo({'b':[1],'a':[0]}),'a b')
