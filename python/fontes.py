"""Consulta Focus com janela limitada e fallback de filtro local."""
import datetime as dt
import requests
from urllib.parse import urlencode, quote
URL='https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/ExpectativasMercadoAnuais'

def focus(hoje, inicio):
    common=f"Indicador eq 'IPCA' and Data ge '{inicio}' and Data le '{hoje}' and DataReferencia eq '{hoje.year}'"
    errors=[]
    for filtro in (common+' and baseCalculo eq 0',common):
        params={'$filter':filtro,'$format':'json','$top':1000}
        try:
            r=requests.get(URL+'?'+urlencode(params,quote_via=quote),timeout=45)
            r.raise_for_status()
            payload=r.json(); records=payload['value']
            if payload.get('@odata.nextLink'): raise ValueError('Resposta Focus truncada')
            rows=[(dt.date.fromisoformat(x['Data'][:10]),float(x['Mediana'])) for x in records if x.get('Indicador')=='IPCA' and str(x.get('DataReferencia'))==str(hoje.year) and str(x.get('baseCalculo'))=='0' and x.get('Mediana') is not None]
            if len(rows)<2: raise ValueError('Focus sem observações suficientes')
            return rows
        except (requests.RequestException,ValueError,KeyError) as e:
            response=getattr(e,'response',None)
            errors.append(str(e)[:300]+(' | '+response.text[:250] if response is not None else ''))
    raise RuntimeError('Focus: '+ ' / '.join(errors))


def fred(code, inicio, hoje):
    """CSV público FRED; datas de referência, não datas de divulgação."""
    import csv, io
    r=requests.get('https://fred.stlouisfed.org/graph/fredgraph.csv',params={'id':code,'cosd':str(inicio),'coed':str(hoje)},timeout=45)
    r.raise_for_status()
    reader=csv.DictReader(io.StringIO(r.text))
    if not reader.fieldnames or code not in reader.fieldnames: raise ValueError('CSV FRED inválido')
    datekey=reader.fieldnames[0]
    return [(dt.date.fromisoformat(row[datekey]),float(row[code])) for row in reader if row.get(code) not in ('','.','NA',None)]
