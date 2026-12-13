import re
import datetime as dt

class TextoInvalido(ValueError): pass

NUM = re.compile(r'(?<!\w)[+-]?\d+(?:[.,/\-]\d+)*(?!\w)')

def resolver(article, facts, today=None):
    out=dict(article)
    today=today or dt.date.today()
    years={str(today.year)}
    for key,value in facts.items():
        if key.endswith('_date'):
            try: years.add(str(dt.datetime.strptime(value,'%d/%m/%Y').year))
            except (ValueError,TypeError): pass
    if 'reference_year' in facts: years.add(str(facts['reference_year']))
    allowed={str(v) for k,v in facts.items() if not k.endswith('_date') and k!='reference_year'}
    dates={str(v) for k,v in facts.items() if k.endswith('_date')}
    for key in ('title','summary','body'):
        raw=out.get(key)
        if not isinstance(raw,str) or not raw.strip(): raise TextoInvalido('Campo vazio: '+key)
        if re.search(r'<\s*/?\s*[a-zA-Z]|https?://|!\[|\]\s*\(|\]\s*\[|^\s*\[[^\]]+\]:',raw,re.M): raise TextoInvalido('HTML, link ou imagem não autorizado: '+key)
        def replace(m):
            if m[1] not in facts: raise TextoInvalido('Marcador desconhecido: '+m[1])
            return str(facts[m[1]])
        raw=re.sub(r'\{\{fact:([a-z_]+)\}\}',replace,raw)
        if '{{' in raw or '}}' in raw: raise TextoInvalido('Marcador malformado')
        scan=re.sub(r'^\s*\d+[.)]\s+', '',raw,flags=re.M) if key=='body' else raw
        for m in NUM.finditer(scan):
            n=m.group(); before=scan[:m.start()]; after=scan[m.end():]
            if n in allowed or n in dates: continue
            if n in years and not re.match(r'\s*(?:%|pontos\b|reais\b|dólares\b|mil\b|milhões\b|bilhões\b)',after,re.I) and not re.search(r'(?:R\$|US\$|\$)\s*$',before): continue
            raise TextoInvalido('Número sem suporte: '+n+' ('+key+'). Use marcador de fato ou referência temporal disponível.')
        out[key]=raw
    return out
