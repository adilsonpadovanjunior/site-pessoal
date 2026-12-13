"""Pesquisa de literatura com evidência textual e referências controladas."""
import os, re, requests, datetime as dt
from urllib.parse import quote
from validacao import TextoInvalido

def resumo(inv):
    if not inv: return ''
    return ' '.join(w for _,w in sorted((i,w) for w,positions in inv.items() for i in positions))[:6500]

def buscar(query):
    params={'search':query[:300],'per-page':20,'filter':'type:article,is_retracted:false,has_doi:true'}
    if os.getenv('OPENALEX_API_KEY'): params['api_key']=os.environ['OPENALEX_API_KEY']
    try:
        r=requests.get('https://api.openalex.org/works',params=params,timeout=35); r.raise_for_status(); works=r.json()['results']
    except (requests.RequestException,ValueError,KeyError):
        print('OpenAlex indisponível; pauta sem literatura verificável.'); return {}
    refs={}
    for w in works:
        doi=(w.get('doi') or '').removeprefix('https://doi.org/'); abstract=resumo(w.get('abstract_inverted_index'))
        if not doi or not abstract or w.get('is_retracted'): continue
        try:
            r=requests.get('https://api.crossref.org/works/'+quote(doi,safe='/'),timeout=20); r.raise_for_status(); m=r.json()['message']
            if m.get('DOI','').lower()!=doi.lower() or m.get('type')!='journal-article' or m.get('update-to') or m.get('relation',{}).get('is-retracted-by'): continue
            title=m['title'][0]; authors=m['author']; year=m['issued']['date-parts'][0][0]; journal=m['container-title'][0]
            if not authors or not title or not journal or not all(a.get('family') for a in authors): continue
            if re.sub(r'\W','',title.casefold())!=re.sub(r'\W','',(w.get('display_name') or '').casefold()): continue
            refs[f'R{len(refs)+1}']=dict(title=title,authors=authors,year=year,journal=journal,doi=doi,abstract=abstract,volume=m.get('volume',''),issue=m.get('issue',''),page=m.get('page',m.get('article-number','')))
            if len(refs)>=6: break
        except (requests.RequestException,ValueError,KeyError,IndexError,TypeError): continue
    return refs

def citation(r):
    names=[a['family'].title() if a['family'].isupper() else a['family'] for a in r['authors']]; return ('; '.join(names) if len(names)<=3 else names[0]+' et al.')+', '+str(r['year'])

def formatar(body,refs,source=None):
    if re.search(r"(?im)^\s*#{1,6}\s*(referências|bibliografia)\b",body) or re.search(r"\([^()]*[A-Za-zÀ-ÿ][^()]*,\s*(?:19|20)\d{2}[a-z]?\s*\)",body):
        raise TextoInvalido("Use somente marcadores bibliográficos autorizados")
    used=[]
    def sub(m):
        k=m[1]
        if k not in refs: raise TextoInvalido('Referência não autorizada: '+k)
        if k not in used: used.append(k)
        return '('+citation(refs[k])+')'
    body=re.sub(r'\[\[ref:([A-Z0-9]+)\]\]',sub,body)
    if '[[ref:' in body: raise TextoInvalido('Marcador bibliográfico inválido')
    if not used: raise TextoInvalido('Nenhuma referência científica citada')
    lines=[]
    for k in used:
        r=refs[k]; names='; '.join(a['family'].upper()+', '+a.get('given','') for a in r['authors'])
        extra=', '.join(f'{label} {r[key]}' for label,key in [('v.','volume'),('n.','issue'),('p.','page')] if r.get(key))
        lines.append(f"{names}. {r['title']}. **{r['journal']}**, {extra+', ' if extra else ''}{r['year']}. DOI: [{r['doi']}](https://doi.org/{r['doi']}).")
    if source: lines.append(source)
    return body, '\n\n## Referências\n\n'+'\n\n'.join(sorted(lines,key=str.casefold))
