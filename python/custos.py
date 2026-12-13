import json, datetime as dt
from pathlib import Path
class Budget:
    def __init__(self, root, cfg, today, fixture=False):
        self.path=root/'registros'/f'{today:%Y-%m}.jsonl'; self.cfg=cfg; self.fixture=fixture
        self.path.parent.mkdir(exist_ok=True)
    def reserve(self, kind, stage=None):
        if self.fixture: return
        rows=[json.loads(x) for x in self.path.read_text().splitlines()] if self.path.exists() else []
        cost=self.cfg['estimated_image_usd' if kind=='image' else 'estimated_text_call_usd']
        if kind=='text': cost=self.cfg.get('estimated_text_stage_usd',{}).get(stage,cost)
        if sum(x['usd'] for x in rows)+cost>self.cfg['monthly_budget_usd']+1e-9: raise RuntimeError('Limite estimado mensal atingido')
        if kind=='image' and sum(x['kind']=='image' for x in rows)>=self.cfg['max_images_month']: raise RuntimeError('Limite mensal de imagens atingido')
        with self.path.open('a',encoding='utf-8') as f: f.write(json.dumps(dict(kind=kind,stage=stage,usd=cost,time=dt.datetime.now(dt.timezone.utc).isoformat()))+'\n')
