import sys, unittest, datetime as dt
from pathlib import Path
from unittest.mock import patch, Mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from validacao import resolver, TextoInvalido
from fontes import focus
class V23(unittest.TestCase):
    def test_year(self):
        a=dict(title='IPCA em 2026',summary='Dados de 2025',body='Taxa {{fact:latest}}% em 2026')
        self.assertIn('10,5%',resolver(a,dict(latest='10,5',start_date='01/01/2025'),dt.date(2026,12,13))['body'])
    def test_contextual_numbers(self):
        a=dict(title='Python 3',summary='Exemplo',body='1 unidade em 12 meses')
        self.assertEqual(resolver(a,{})['body'],a['body'])
    @patch('fontes.requests.get')
    def test_focus(self,get):
        bad=Mock(); import requests
        bad.raise_for_status.side_effect=requests.HTTPError('400')
        good=Mock(); good.json.return_value={'value':[dict(Indicador='IPCA',DataReferencia='2026',Data='2026-12-10',Mediana=4,baseCalculo=0),dict(Indicador='IPCA',DataReferencia='2026',Data='2026-12-11',Mediana=5,baseCalculo=0),dict(Indicador='IPCA',DataReferencia='2026',Data='2026-12-11',Mediana=9,baseCalculo=1)]}
        get.side_effect=[bad,good]; self.assertEqual(len(focus(dt.date(2026,12,13),dt.date(2026,1,1))),2)
        self.assertIn('%20',get.call_args.args[0])
