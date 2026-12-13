import re
from decimal import Decimal

class TextoInvalido(ValueError): pass

def resolver(article, facts):
    out=dict(article)
    allowed={str(v) for v in facts.values()}
    for key in ('title','summary','body'):
        raw=out.get(key)
        if not isinstance(raw,str) or not raw.strip(): raise TextoInvalido('Campo vazio: '+key)
        if re.search(r'<\s*/?\s*[a-zA-Z]|https?://|!\[|\]\s*\(|\]\s*\[|^\s*\[[^\]]+\]:',raw,re.M): raise TextoInvalido('HTML, link ou imagem não autorizado: '+key)
        def replace(m):
            if m[1] not in facts: raise TextoInvalido('Marcador desconhecido: '+m[1])
            return str(facts[m[1]])
        raw=re.sub(r'\{\{fact:([a-z_]+)\}\}',replace,raw)
        if '{{' in raw or '}}' in raw: raise TextoInvalido('Marcador malformado')
        # Listas numeradas são estrutura, não afirmações quantitativas.
        scan=re.sub(r'^\s*\d+[.)]\s+', '',raw,flags=re.M) if key=='body' else raw
        for n in re.findall(r'(?<!\w)[+-]?\d+(?:[.,/]\d+)*',scan):
            if n not in allowed: raise TextoInvalido('Número sem suporte: '+n+' ('+key+')')
        out[key]=raw
    return out
