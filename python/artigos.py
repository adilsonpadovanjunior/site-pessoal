from pathlib import Path
import re, math, subprocess
from datetime import datetime, date, timezone
from zoneinfo import ZoneInfo

MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()

def data_publicacao(a, p):
    dia = date.fromisoformat(str(a["date"]))
    valor = a.get("published_at")
    if not valor and a.get("automated"):
        try:
            r = subprocess.run(["git", "log", "--diff-filter=A", "--format=%aI", "--", p.name], cwd=p.parent, capture_output=True, text=True, timeout=5)
            valor = r.stdout.strip().splitlines()[-1] if r.returncode == 0 and r.stdout.strip() else None
        except (OSError, subprocess.TimeoutExpired): pass
    if valor:
        instante = datetime.fromisoformat(str(valor).replace("Z", "+00:00"))
        if instante.tzinfo is None: instante = instante.replace(tzinfo=ZoneInfo("America/Sao_Paulo"))
        return instante.timestamp()
    return datetime.combine(dia, datetime.min.time(), ZoneInfo("America/Sao_Paulo")).timestamp()

def ordenar(a):
    return (a["date"], not a.get("demo", False), a["publication_order"], bool(a.get("automated")), a["slug"])
import yaml, mistune
from avisos import atualizar_legado
def renderizar_markdown(body):
    html = mistune.create_markdown(escape=True, plugins=["table"])(body)
    # Identifica apenas a tabela imediatamente posterior ao título de um quadro.
    html = re.sub(r'(<p>\s*(?:<strong>)?Quadro\s+\d+\s*[-–—:]\s*[^<\n]+(?:</strong>)?\s*</p>\s*)<table>',
                  r'\1<table class="quadro-academico">', html, flags=re.I)
    html = re.sub(r'(<table(?: class="quadro-academico")?>.*?</table>)', r'<div class="table-scroll">\1</div>', html, flags=re.S)
    return re.sub(r'<p>(Fonte:)', r'<p class="table-source">\1', html)

def carregar(pasta):
    artigos=[]
    usados=set()
    for p in sorted(pasta.rglob("*.md")):
        partes=p.read_text(encoding="utf-8").split("---",2)
        if len(partes)!=3 or partes[0].strip(): raise ValueError(f"Metadados inválidos: {p}")
        a=yaml.safe_load(partes[1])
        if a.get("draft",False): continue
        for k in ("title","date","category","image","summary"):
            if k not in a: raise ValueError(f"{p}: falta {k}")
        if not re.fullmatch(r"[a-z0-9-]+",p.stem) or p.stem in usados: raise ValueError(f"Nome inválido ou duplicado: {p}")
        usados.add(p.stem)
        a.update(slug=p.stem,date=str(a["date"]),minutes=max(1,math.ceil(len(partes[2].split())/200)),html=renderizar_markdown(atualizar_legado(partes[2], a)))
        dia=date.fromisoformat(a["date"])
        a["date_display"]=f"{dia.day} de {MESES[dia.month-1]} de {dia.year}"
        a["publication_order"]=data_publicacao(a,p)
        artigos.append(a)
    return sorted(artigos,key=ordenar,reverse=True)
