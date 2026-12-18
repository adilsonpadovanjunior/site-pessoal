"""Pipeline editorial sem agentes ou banco de dados."""
import argparse, datetime as dt, json, os, re, unicodedata
from pathlib import Path
from zoneinfo import ZoneInfo
import requests, yaml
from gerar_site import ROOT, gerar
from artigos import carregar

CFG=json.loads((ROOT/'config/editorial.json').read_text(encoding='utf-8'))

def ia(stage, payload):
    BUDGET.reserve("text", stage=stage)
    key=os.environ.get('OPENAI_API_KEY')
    if not key: raise RuntimeError('Configure OPENAI_API_KEY.')
    r=requests.post('https://api.openai.com/v1/chat/completions',headers={'Authorization':'Bearer '+key},json={'model':CFG['models'][stage],'reasoning_effort':CFG['reasoning_effort'][stage],'max_completion_tokens':6500,'response_format':{'type':'json_object'},'messages':[{'role':'system','content':(ROOT/'prompts/editorial.txt').read_text(encoding='utf-8')+'\n'+(ROOT/f'prompts/{stage}.txt').read_text(encoding='utf-8')},{'role':'user','content':json.dumps(payload,ensure_ascii=False,default=str)}]},timeout=120)
    from imagens import verificar_resposta
    verificar_resposta(r, 'texto')
    return json.loads(r.json()['choices'][0]['message']['content'])

def coletar(t, hoje):
    if t.get('educational'): return []
    inicio=hoje-dt.timedelta(days=400)
    if t.get('focus'):
        from fontes import focus
        rows=focus(hoje,inicio)
    elif 'fred' in t:
        from fontes import fred
        rows=fred(t['fred'],inicio,hoje)
    elif 'series' in t:
        r=requests.get(f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{t['series']}/dados",params={'formato':'json','dataInicial':inicio.strftime('%d/%m/%Y'),'dataFinal':hoje.strftime('%d/%m/%Y')},timeout=45);r.raise_for_status()
        rows=[(dt.datetime.strptime(x['data'],'%d/%m/%Y').date(),float(x['valor'])) for x in r.json()]
    else:
        import yfinance as yf
        df=yf.Ticker(t['ticker']).history(start=str(inicio),end=str(hoje),auto_adjust=False)
        rows=[(d.date(),float(v)) for d,v in df['Close'].dropna().items()]
    import math
    rows=sorted({d:v for d,v in rows if d<=hoje and math.isfinite(v)}.items())
    if len(rows)<2 or (hoje-rows[-1][0]).days>t['max_age']: raise ValueError('Dados insuficientes ou desatualizados: '+t['id'])
    return rows

def slugify(s):
    return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')[:80].strip('-')

from validacao import resolver, TextoInvalido
from custos import Budget
from analise import fatos
from apresentacao import opcoes, selecionar, markdown_tabela
from bibliografia import buscar, formatar
from elementos import validar_elementos, inserir_elementos, data_abnt, nome_fonte, validar_quadros, exigir_tabela
from imagens import gerar_imagem
from avisos import mensagem, classificar
import shutil

def registrar_rejeicao(topic, attempt, article, reason):
    path=ROOT/'rascunhos'/'diagnostico.jsonl'
    path.parent.mkdir(exist_ok=True)
    with path.open('a',encoding='utf-8') as f: f.write(json.dumps(dict(topic=topic,attempt=attempt+1,article=article,reason=reason),ensure_ascii=False)+'\n')

def run(publish=False, fixture=False, count=1, category='', subject='', images=True, scheduled=False):
    global BUDGET
    hoje=dt.datetime.now(ZoneInfo(CFG['timezone'])).date()
    if scheduled and not CFG['schedule_enabled']: print('Agenda desativada'); return
    if scheduled:
        from politica_editorial import agenda_permitida
        if not agenda_permitida(CFG,os.environ.get('SCHEDULE_CRON','')): print('Horário fora da agenda configurada'); return
        publish=CFG['auto_publish']
    publish=publish and not fixture
    BUDGET=Budget(ROOT,CFG,hoje,fixture)
    history=carregar(ROOT/'artigos')
    ledger=ROOT/'registros/historico.jsonl'
    if ledger.exists() and not fixture:
        history += [json.loads(line) for line in ledger.read_text(encoding='utf-8').splitlines()]
        history.sort(key=lambda x:x['date'],reverse=True)
    if scheduled and any(not a.get('draft') and a.get('automated') and a['date']==str(hoje) for a in history): return
    candidates=[]; data={}
    for t in CFG['topics']:
        if category and t['category']!=category: continue
        if ('ticker' in t or t.get('restricted')) and os.environ.get('ALLOW_MARKET_DATA')!='true': continue
        if any(a.get('topic_id')==t['id'] and (hoje-dt.date.fromisoformat(a['date'])).days<CFG['topic_interval_days'] for a in history): continue
        try:
            rows=[] if t.get('educational') else ([(hoje-dt.timedelta(days=1),10.),(hoje,11.)] if fixture else coletar(t,hoje))
            data[t['id']]=rows
            values=fatos(rows)
            if t.get('focus'): values['reference_year']=str(hoje.year)
            candidates.append(dict(t,facts=values))
        except Exception as e: print('Fonte indisponível:',t['id'],type(e).__name__, getattr(getattr(e,'response',None),'status_code',''), str(e)[:300])
    produced=0
    attempted=0
    while produced<count and candidates and attempted<count+2:
        attempted+=1
        if not candidates: break
        hist=[{k:a.get(k) for k in ('title','summary','category','date','topic_id','angle','visual')} for a in history[:CFG['max_history']]]
        from politica_editorial import prioridades
        weights=prioridades(history,CFG['category_weights'])
        plan=dict(topic_id=candidates[0]['id'],angle='Teste sintético') if fixture else ia('planejamento',dict(topics=candidates,history=hist,subject=subject,category_priority=weights))
        if not plan.get('topic_id'): break
        t=next((x for x in candidates if x['id']==plan['topic_id']),None)
        if t is None: raise ValueError('Pauta inválida')
        candidates.remove(t); rows=data[t['id']]; facts=dict(topic=t,angle=str(plan.get('angle',''))[:300],facts=t['facts'],history=hist,current_date=str(hoje))
        refs={} if fixture else buscar(str(plan.get('literature_query') or plan.get('angle') or t['label']))
        if not fixture and not refs:
            print('Pauta adiada: nenhuma literatura verificável',t['id']); continue
        facts['literature']=refs
        tables, charts=opcoes(rows,t)
        facts['table_options']=tables
        facts['table_required']=bool(tables)
        print('Elementos disponíveis:', t['id'], 'tabelas=', list(tables), 'gráficos=', list(charts))
        facts['chart_options']={k:dict(title=v['title'],style=v['style'],count=len(v['points']),first=v['points'][0],last=v['points'][-1]) for k,v in charts.items()}
        facts['series_sample']=[(str(d),v) for d,v in rows[-60:]]
        feedback=''; anterior=None
        for attempt in range(CFG['max_attempts']):
            a=dict(title='Teste sintético '+t['id'],summary='Não publicar',body='Teste {{fact:latest}}' if rows else 'Teste educacional',chart=bool(rows),table=bool(rows),visual='Teste') if fixture else ia('redacao',dict(facts,feedback=feedback,previous_article=anterior))
            anterior=a
            try:
                a=resolver(a,t['facts'],hoje)
                a['chart']=bool(rows)
                a['table']=bool(rows) and a.get('table') is True
                if fixture:
                    a['table_type']='resumo'; a['chart_type']='integral'
                    if a['chart']: a['body']+='\n\nGráfico 1.\n\n[[GRAFICO_1]]'
                    if a['table']: a['body']+='\n\nTabela 1.\n\n[[TABELA_1]]'
                    if not rows: a['body']+='\n\nQuadro 1: teste de estrutura.\n\n**Quadro 1 – Exemplo sintético**\n\n| Item | Descrição |\n| --- | --- |\n| A | Teste |\n| B | Teste |\n\nFonte: referência simulada [[ref:R1]].'
                exigir_tabela(a,tables)
                selected_table, selected_chart=selecionar(a,tables,charts)
                quadros=validar_quadros(a['body'], required=not rows)
                validar_elementos(a)
                if not fixture and (not 800<=len(a['body'].split())<=1500 or len(a['title'])>150 or len(a['summary'])>350): raise TextoInvalido('Extensão inválida')
                if any(slugify(x['title'])==slugify(a['title']) for x in history): raise TextoInvalido('Título repetido')
            except TextoInvalido as e:
                feedback=str(e); print('Validação rejeitou:',feedback); registrar_rejeicao(t['id'],attempt,a,feedback); continue
            if not fixture:
                try: formatar(a['body'],refs)
                except TextoInvalido as e:
                    feedback=str(e); registrar_rejeicao(t['id'],attempt,a,feedback); continue
            a['chart']=bool(rows)
            review={'approved':True} if fixture else ia('revisao',dict(article=a,facts=facts))
            if review.get('approved') is True: break
            feedback=str(review.get('reason','Revisão rejeitou'))[:4000]; print('Revisão rejeitou:',feedback); registrar_rejeicao(t['id'],attempt,a,feedback)
        else:
            print('Pauta descartada após cinco tentativas:',t['id']); continue
        slug=f'{hoje}-{slugify(a["title"])}'; dest=ROOT/'rascunhos'/slug; dest.mkdir(parents=True,exist_ok=True)
        (dest/'aprovado.json').write_text(json.dumps(dict(article=a,topic=t,facts=facts,rows=rows),ensure_ascii=False,default=str,indent=2),encoding='utf-8')
        cover=t['image']; body=a['body']; elementos={}; fonte=nome_fonte(t); visual=str(a.get('visual',a['title']))[:1500]
        if images and CFG['image_enabled'] and not fixture:
            visual_result=ia('visual',dict(title=a['title'],summary=a['summary'],suggestion=visual,angle=facts['angle'],result_context=a['body'][:9000],history=[h.get('visual') for h in hist]))
            visual=str(visual_result.get('visual') or visual)[:1000]
            visual=f'Assunto obrigatório: {a["title"]}. Subtítulo: {a["summary"]}. Descrição visual: {visual}'[:1500]
            cover=slug+'.webp'; gerar_imagem(ROOT,CFG,BUDGET,visual,dest/cover)
            if a.get('illustration') is True:
                inner=slug+'-ilustracao.webp'; gerar_imagem(ROOT,CFG,BUDGET,'Ilustração complementar diretamente relacionada ao assunto: '+a['title']+'. '+a['summary'],dest/inner); body+=f'\n\n![Ilustração gerada por IA](../assets/imagens/{inner})'
        else: shutil.copy2(ROOT/'assets/imagens'/cover,dest/cover)
        if rows and a.get('chart') is True:
            import matplotlib; matplotlib.use('Agg')
            import matplotlib.pyplot as plt
            plt.rcParams['font.family']='serif'; plt.rcParams['font.serif']=['Times New Roman','Liberation Serif','DejaVu Serif']
            points=selected_chart['points']; dates=[dt.date.fromisoformat(d) for d,v in points]; vals=[v for d,v in points]
            fig,ax=plt.subplots(figsize=(9,4))
            if selected_chart['style']=='step': ax.step(dates,vals,where='post',color='#173d65')
            elif selected_chart['style']=='bar': ax.bar(dates,vals,width=18,color='#173d65')
            else: ax.plot(dates,vals,color='#173d65')
            ax.set_ylabel(t['unit']); ax.grid(axis='y',alpha=.2); fig.autofmt_xdate(); fig.tight_layout(); chart=slug+'.png'; fig.savefig(dest/chart,dpi=150); plt.close(fig)
            elementos['GRAFICO_1']=f'**Gráfico 1 – {selected_chart["title"]} ({t["unit"]})**\n\n![{selected_chart["title"]}](../assets/imagens/{chart})\n\nFonte: elaboração própria com dados de {fonte} ({hoje.year}).'
        if selected_table:
            elementos['TABELA_1']=f'**Tabela 1 – {selected_table["title"]}**\n\n'+markdown_tabela(selected_table)+f'\n\nFonte: elaboração própria com dados de {fonte} ({hoje.year}).'
        body=inserir_elementos(body,elementos)
        print(f"Elementos inseridos: gráficos={int(bool(selected_chart))}, tabelas={int(bool(selected_table))}, quadros={quadros}; tipo de tabela={a.get('table_type', 'nenhum')}")
        source_ref=None
        source_note=''
        if rows:
            source='https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/ExpectativasMercadoAnuais' if t.get('focus') else (f'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{t["series"]}/dados' if 'series' in t else 'https://finance.yahoo.com/')
            source_author='YAHOO FINANCE' if 'ticker' in t else 'BANCO CENTRAL DO BRASIL'
            if 'fred' in t:
                source='https://fred.stlouisfed.org/series/'+t['fred']
                source_author=t['source_author'].upper()+' (VIA FRED)' 
            source_ref=f'{source_author}. **{t["label"]}**. Base de dados. Disponível em: [consulta original]({source}). Acesso em: {data_abnt(hoje)}.'
            source_note=f'\n\nDados da análise: ({fonte}, {hoje.year}). Última observação: {rows[-1][0]:%d/%m/%Y}.'
        if not fixture:
            body, references=formatar(body,refs,source_ref)
            body+=source_note+references
        elif source_note: body+=source_note
        if fixture: body=body.replace('[[ref:R1]]','(referência fictícia para teste; não publicar)')
        meta=dict(published_at=dt.datetime.now(ZoneInfo(CFG["timezone"])).isoformat(timespec="microseconds") if publish else None,title=a['title'],summary=a['summary'],date=str(hoje),category=t['category'],image=cover,featured=True,draft=not publish,automated=True,topic_id=t['id'],angle=facts['angle'],visual=visual)
        meta['aviso_editorial']=classificar(dict(meta,aviso_editorial=a.get('aviso_editorial')))
        meta['capa_ilustrativa']=True
        body+='\n\n'+mensagem(meta)+'\n'
        path=dest/(slug+'.md'); path.write_text('---\n'+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False)+'---\n\n'+body,encoding='utf-8')
        if publish:
            folder={'Economia':'economia','Finanças':'financas','IA e Dados':'inteligencia_artificial','Commodities':'commodities'}[t['category']]; target=ROOT/'artigos'/folder/path.name
            if target.exists(): raise ValueError('Artigo já existe')
            for f in dest.iterdir():
                if f.suffix in ('.webp','.png','.jpg'): shutil.copy2(f,ROOT/'assets/imagens'/f.name)
            target.parent.mkdir(exist_ok=True); shutil.copy2(path,target)
        if not fixture and not publish:
            with ledger.open('a',encoding='utf-8') as f: f.write(json.dumps(meta,ensure_ascii=False)+'\n')
        produced+=1; history.insert(0,meta); print('Artigo gerado:',path.relative_to(ROOT))
    if publish and produced: gerar()
    print(f'Resultado: {produced}/{count} artigos gerados; publicação solicitada={publish}.')
    if not produced and not scheduled: raise RuntimeError('Nenhum artigo aprovado; consulte o diagnóstico.')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--image-test',action='store_true'); p.add_argument('--publish',action='store_true'); p.add_argument('--fixture',action='store_true'); p.add_argument('--scheduled',action='store_true'); p.add_argument('--count',type=int,choices=range(1,6),default=1); p.add_argument('--category',default='',choices=['','Economia','Finanças','IA e Dados','Commodities']); p.add_argument('--subject',default=''); p.add_argument('--no-images',action='store_true'); a=p.parse_args()
    if a.image_test:
        if a.fixture: raise ValueError('Teste de imagem real incompatível com teste sem API')
        dest=ROOT/'rascunhos'/'teste-imagem.webp'; dest.parent.mkdir(exist_ok=True)
        gerar_imagem(ROOT,CFG,Budget(ROOT,CFG,dt.datetime.now(ZoneInfo(CFG['timezone'])).date()),'Fotografia editorial de arquitetura financeira contemporânea',dest)
        print('Imagem de teste gerada; nenhuma publicação.')
    else: run(a.publish,a.fixture,a.count,a.category,a.subject,not a.no_images,a.scheduled)
