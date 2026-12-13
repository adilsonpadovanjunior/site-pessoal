import base64, io, os, requests
from PIL import Image, ImageOps

def verificar_resposta(r, etapa):
    if r.ok: return
    try:
        err=r.json().get('error',{})
        detail=' | '.join(f'{k}={str(err.get(k))[:1000]}' for k in ('message','code','type','param'))
    except (ValueError, AttributeError): detail='Resposta sem erro JSON estruturado'
    key=os.environ.get('OPENAI_API_KEY','')
    if key: detail=detail.replace(key,'[REDACTED]')
    raise RuntimeError(f'API {etapa}: HTTP {r.status_code} | request_id={r.headers.get("x-request-id", "-")} | {detail}')

def gerar_imagem(root,cfg,budget,description,dest):
    budget.reserve('image')
    prompt=(root/'prompts/imagens.txt').read_text(encoding='utf-8')+'\nTema: '+description[:1500]
    r=requests.post('https://api.openai.com/v1/images/generations',headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY']},json=dict(model=cfg['image_model'],prompt=prompt,size='1536x1024',quality=cfg['image_quality'],n=1),timeout=240)
    verificar_resposta(r, 'imagem '+cfg['image_model'])
    im=Image.open(io.BytesIO(base64.b64decode(r.json()['data'][0]['b64_json']))).convert('RGB')
    im=ImageOps.fit(im,(1200,675),centering=(.5,.5)); im.save(dest,'WEBP',quality=83)
