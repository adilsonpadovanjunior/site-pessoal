"""Metadados e feeds estáticos, sem chamadas externas."""
from datetime import datetime, timezone
from email.utils import format_datetime
from urllib.parse import quote
import xml.etree.ElementTree as ET
import re

def url(cfg,path):
    return cfg.SITE_URL.rstrip('/')+'/'+('' if path=='index.html' else quote(path))

def metadata(cfg,path,titulo,artigo=None,lista=None):
    canonical=url(cfg,path)
    person={'@type':'Person','@id':url(cfg,'sobre.html')+'#autor','name':cfg.NOME,'url':url(cfg,'sobre.html'),'jobTitle':'Economista e professor'}
    profiles=[x for x in (cfg.LATTES,cfg.ORCID,cfg.YOUTUBE,cfg.GITHUB,cfg.LINKEDIN,cfg.INSTAGRAM) if x]
    if profiles: person['sameAs']=profiles
    site={'@type':'WebSite','@id':url(cfg,'index.html')+'#site','url':url(cfg,'index.html'),'name':cfg.NOME,'inLanguage':'pt-BR','publisher':{'@id':person['@id']}}
    desc=artigo['summary'] if artigo else {'index.html':'Análises de economia, finanças, commodities, econometria e inteligência artificial por '+cfg.NOME+'.','sobre.html':'Formação e atuação profissional de '+cfg.NOME+'.','privacidade.html':'Informações sobre privacidade e preferências de audiência.','politica-editorial.html':'Metodologia, fontes e critérios editoriais do portal.'}.get(path,'Artigos e materiais sobre '+titulo+' no portal de '+cfg.NOME+'.')
    noindex=bool(artigo and artigo.get('demo')) or (lista is not None and not any(not a.get('demo') for a in lista))
    graph=[person,site]; img=None
    if artigo:
        img=url(cfg,'assets/imagens/'+artigo['image'])
        graph.append({'@type':'Article','headline':artigo['title'],'description':desc,'image':[img],'datePublished':artigo.get('published_at') or artigo['date'],'author':{'@id':person['@id']},'publisher':{'@id':person['@id']},'mainEntityOfPage':canonical,'articleSection':artigo['category'],'inLanguage':'pt-BR'})
    return dict(canonical=canonical,description=desc,image=img,noindex=noindex,schema={'@context':'https://schema.org','@graph':graph},analytics=cfg.GOOGLE_ANALYTICS_ID if re.fullmatch(r'G-[A-Z0-9]+',cfg.GOOGLE_ANALYTICS_ID) else '')

def feeds(cfg,out,pages,artigos):
    root=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for path,meta in pages:
        if not meta['noindex']: ET.SubElement(ET.SubElement(root,'url'),'loc').text=meta['canonical']
    ET.ElementTree(root).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
    (out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+url(cfg,'sitemap.xml')+'\n',encoding='utf-8')
    rss=ET.Element('rss',version='2.0'); ch=ET.SubElement(rss,'channel')
    for k,v in [('title',cfg.NOME),('link',url(cfg,'index.html')),('description',cfg.SUBTITULO),('language','pt-BR')]: ET.SubElement(ch,k).text=v
    for a in [a for a in artigos if not a.get('demo')][:50]:
        item=ET.SubElement(ch,'item'); link=url(cfg,'artigos/'+a['slug']+'.html')
        for k,v in [('title',a['title']),('link',link),('guid',link),('description',a['summary']),('category',a['category']),('pubDate',format_datetime(datetime.fromtimestamp(a['publication_order'],timezone.utc),usegmt=True))]: ET.SubElement(item,k).text=v
    ET.ElementTree(rss).write(out/'rss.xml',encoding='utf-8',xml_declaration=True)
