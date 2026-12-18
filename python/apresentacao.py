"""Seleção de apresentações calculadas exclusivamente a partir da série original."""
from collections import defaultdict
from statistics import mean, median, stdev
from validacao import TextoInvalido


def numero(v, topic):
    casas = 4 if topic['id']=='cambio' else 2
    return f'{v:,.{casas}f}'.translate(str.maketrans(',.','.,'))


def opcoes(rows, topic):
    if not rows: return {}, {}
    unit=topic['unit']; label=topic['label']; fmt=lambda v:numero(v,topic)
    date=lambda d:d.strftime('%d/%m/%Y')
    groups=defaultdict(list)
    for d,v in rows: groups[(d.year,d.month)].append((d,v))
    monthly=[g[-1] for g in groups.values()]
    averages=[(g[-1][0],mean(v for _,v in g)) for g in groups.values()]
    changes=[(d,v,v-rows[i-1][1]) for i,(d,v) in enumerate(rows) if i and v!=rows[i-1][1]]
    tables={}; charts={}
    def table(key,title,headers,values):
        tables[key]=dict(title=title,headers=headers,rows=values)
    def series(key,title,points,style='line'):
        charts[key]=dict(title=title,points=[(str(d),v) for d,v in points],style=style)
    vals=[v for _,v in rows]
    table('resumo','Síntese do período: '+label,['Indicador','Valor ('+unit+')'],[[k,fmt(v)] for k,v in [('Inicial',vals[0]),('Final',vals[-1]),('Mínimo',min(vals)),('Máximo',max(vals)),('Média das observações',mean(vals)),('Mediana',median(vals)),('Desvio-padrão dos níveis',stdev(vals) if len(vals)>1 else 0)]])
    delta_unit='p.p.' if unit.startswith('%') else unit
    table('comparacao','Comparação entre as pontas do período: '+label,['Indicador','Valor','Unidade'],[[date(rows[0][0]),fmt(vals[0]),unit],[date(rows[-1][0]),fmt(vals[-1]),unit],['Variação absoluta',fmt(vals[-1]-vals[0]),delta_unit]])
    if len(monthly)>1:
        table('estatisticas_mensais','Estatísticas mensais das observações: '+label,['Mês','Média ('+unit+')','Mínimo','Máximo'],[[g[-1][0].strftime('%m/%Y'),fmt(mean(v for _,v in g)),fmt(min(v for _,v in g)),fmt(max(v for _,v in g))] for g in groups.values()])
        table('mensal','Última observação disponível por mês: '+label,['Mês',unit],[[d.strftime('%m/%Y'),fmt(v)] for d,v in monthly])
        series('mensal','Última observação disponível por mês: '+label,monthly,'step' if topic['id']=='selic' else 'line')
        if topic['id'] not in ('selic','ipca'):
            table('media_mensal','Média das observações disponíveis por mês: '+label,['Mês',unit],[[d.strftime('%m/%Y'),fmt(v)] for d,v in averages])
            series('media_mensal','Média das observações disponíveis por mês: '+label,averages)
    if len(set(vals[-6:]))>1 and topic['id']!='selic':
        table('recentes','Observações recentes: '+label,['Data',unit],[[date(d),fmt(v)] for d,v in rows[-6:]])
    if topic['id']=='selic' and changes:
        table('alteracoes','Alterações observadas da meta Selic',['Data','Meta (% a.a.)','Variação (p.p.)'],[[date(rows[0][0]),fmt(vals[0]),'—']]+[[date(d),fmt(v),fmt(delta)] for d,v,delta in changes])
    series('integral','Evolução no período: '+label,rows,'step' if topic['id']=='selic' else ('bar' if topic['id']=='ipca' else 'line'))
    return tables,charts


def selecionar(article,tables,charts):
    if not charts: return None,None
    chart=article.get('chart_type','integral')
    table=article.get('table_type') if article.get('table') else None
    if chart not in charts: raise TextoInvalido('Escolha chart_type entre as opções disponíveis.')
    if article.get('table') and table not in tables: raise TextoInvalido('Escolha table_type entre as opções disponíveis.')
    return tables.get(table),charts[chart]


def markdown_tabela(table):
    headers=table['headers']; rows=table['rows']
    align=[':---']+['---:' if h!='Unidade' else ':---' for h in headers[1:]]
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(align)+' |']+['| '+' | '.join(r)+' |' for r in rows])
