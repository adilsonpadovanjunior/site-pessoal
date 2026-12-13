from pathlib import Path
import shutil, tempfile
from jinja2 import Environment, FileSystemLoader, select_autoescape
import config as cfg
from artigos import carregar
ROOT=Path(__file__).resolve().parents[1]
CATEGORIAS=[dict(nome="Economia",slug="economia",icone="▥"),dict(nome="Finanças",slug="financas",icone="◉"),dict(nome="IA e Dados",slug="ia-e-dados",icone="⌘")]
def gerar():
    artigos=carregar(ROOT/"artigos")
    for a in artigos:
        if a["category"] not in [c["nome"] for c in CATEGORIAS]: raise ValueError("Categoria desconhecida: "+a["category"])
        if not (ROOT/"assets/imagens"/a["image"]).is_file(): raise ValueError("Imagem ausente: "+a["image"])
    env=Environment(loader=FileSystemLoader(ROOT/"templates"),autoescape=select_autoescape(["html"]))
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        out=Path(tmp)/"site";out.mkdir()
        shutil.copytree(ROOT/"assets",out/"assets")
        def render(path,template,titulo,**kw):
            p=out/path;p.parent.mkdir(parents=True,exist_ok=True)
            prefix="../"*(len(Path(path).parts)-1)
            p.write_text(env.get_template(template).render(cfg=cfg,categorias=CATEGORIAS,prefix=prefix,titulo=titulo,**kw),encoding="utf-8")
        destaque=next((a for a in artigos if a.get("featured")),artigos[0] if artigos else None)
        render("index.html","index.html","Início",destaque=destaque,destaques=([destaque]+[a for a in artigos if a!=destaque][:2]) if destaque else [],lista=[a for a in artigos if a!=destaque][:6])
        render("artigos.html","categoria.html","Todos os artigos",lista=artigos)
        for c in CATEGORIAS: render("categorias/"+c["slug"]+".html","categoria.html",c["nome"],lista=[a for a in artigos if a["category"]==c["nome"]])
        for a in artigos: render("artigos/"+a["slug"]+".html","artigo.html",a["title"],artigo=a)
        for p in ("sobre","materiais","contato"): render(p+".html",p+".html",p.capitalize())
        (out/".nojekyll").touch()
        old=ROOT/"docs"
        if (old/"CNAME").exists(): shutil.copy2(old/"CNAME",out/"CNAME")
        if old.exists(): shutil.rmtree(old)
        shutil.copytree(out,old)
    print(f"Site gerado: {len(artigos)} artigos. Pasta docs.")
if __name__=="__main__": gerar()
