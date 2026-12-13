import base64, io, os, requests
from PIL import Image, ImageOps

def gerar_imagem(root,cfg,budget,description,dest):
    budget.reserve('image')
    prompt=(root/'prompts/imagens.txt').read_text(encoding='utf-8')+'\nTema: '+description[:1500]
    r=requests.post('https://api.openai.com/v1/images/generations',headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY']},json=dict(model=cfg['image_model'],prompt=prompt,size='1536x1024',quality=cfg['image_quality'],n=1),timeout=240)
    r.raise_for_status()
    im=Image.open(io.BytesIO(base64.b64decode(r.json()['data'][0]['b64_json']))).convert('RGB')
    im=ImageOps.fit(im,(1200,675),centering=(.5,.5)); im.save(dest,'WEBP',quality=83)
