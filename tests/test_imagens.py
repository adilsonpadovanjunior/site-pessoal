import sys, unittest
from pathlib import Path
from unittest.mock import Mock, patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from imagens import verificar_resposta
class Imagens(unittest.TestCase):
    def test_error(self):
        r=Mock(ok=False,status_code=400,headers={'x-request-id':'abc'})
        r.json.return_value={'error':{'message':'modelo indisponível','code':'model_not_found'}}
        with self.assertRaisesRegex(RuntimeError,'modelo indisponível'): verificar_resposta(r,'imagem')
