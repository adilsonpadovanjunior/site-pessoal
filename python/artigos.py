from pathlib import Path
import re, math
import yaml, mistune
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
        a.update(slug=p.stem,date=str(a["date"]),minutes=max(1,math.ceil(len(partes[2].split())/200)),html=mistune.create_markdown(escape=True,plugins=["table"])(partes[2]))
        artigos.append(a)
    return sorted(artigos,key=lambda a:(a["date"],a["slug"]),reverse=True)
