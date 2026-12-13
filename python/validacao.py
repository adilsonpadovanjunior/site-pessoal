import re
import datetime as dt

class TextoInvalido(ValueError): pass

NUM = re.compile(r'(?<!\w)[+-]?\d+(?:[.,/\-]\d+)*(?!\w)')

def resolver(article, facts, today=None):
    out=dict(article)
    for key in ('title','summary','body'):
        raw=out.get(key)
        if not isinstance(raw,str) or not raw.strip(): raise TextoInvalido('Campo vazio: '+key)
        if re.search(r'<\s*/?\s*[a-zA-Z]|https?://|!\[|\]\s*\(|\]\s*\[|^\s*\[[^\]]+\]:',raw,re.M): raise TextoInvalido('HTML, link ou imagem não autorizado: '+key)
        def replace(m):
            if m[1] not in facts: raise TextoInvalido('Marcador desconhecido: '+m[1])
            return str(facts[m[1]])
        raw=re.sub(r'\{\{fact:([a-z_]+)\}\}',replace,raw)
        if '{{' in raw or '}}' in raw: raise TextoInvalido('Marcador malformado')
        out[key]=raw
    return out
