"""Posicionamento determinístico dos elementos produzidos em Python."""
import re
from validacao import TextoInvalido


def nome_fonte(topic):
    if 'fred' in topic: return topic['source_author'] + ' (via FRED)'
    return 'Yahoo Finance' if 'ticker' in topic else 'Banco Central do Brasil'


def data_abnt(d):
    meses='jan. fev. mar. abr. maio jun. jul. ago. set. out. nov. dez.'.split()
    return f'{d.day} {meses[d.month-1]} {d.year}'


def validar_elementos(article):
    body=article['body']
    for key, label, flag in [('GRAFICO_1','Gráfico 1','chart'),('TABELA_1','Tabela 1','table')]:
        token=f'[[{key}]]'
        if not article.get(flag):
            if token in body: raise TextoInvalido(f'{token} sem dados ou recurso habilitado')
            continue
        if body.count(token)!=1 or not re.search(r'(?m)^'+re.escape(token)+r'\s*$',body):
            raise TextoInvalido(f'Insira {token} uma única vez em linha própria, após o parágrafo da primeira menção a {label}.')
        before=body.split(token)[0].rstrip()
        first=re.search(re.escape(label)+r'\b',before,re.I)
        if not first or '\n\n' in before[first.end():]:
            raise TextoInvalido(f'Posicione {token} imediatamente após o parágrafo da primeira menção a {label}.')
    if re.search(r'\[\[(?:GRAFICO|TABELA|QUADRO)_[^\]]+\]\]',re.sub(r'\[\[(?:GRAFICO_1|TABELA_1)\]\]','',body)):
        raise TextoInvalido('Marcador de elemento desconhecido')


def inserir_elementos(body, elementos):
    for key, value in elementos.items():
        body=body.replace(f'[[{key}]]',value)
    if re.search(r'\[\[(?:GRAFICO|TABELA|QUADRO)_',body):
        raise TextoInvalido('Elemento não gerado')
    return body


def exigir_tabela(article, tables):
    if tables and article.get('table') is not True:
        raise TextoInvalido('Série disponível: inclua table=true, escolha table_type complementar e discuta a Tabela 1 com [[TABELA_1]].')


def validar_quadros(body, required=False):
    # Quadros qualitativos em Markdown, com título, linhas e fonte bibliográfica.
    import mistune
    html=mistune.create_markdown(escape=True,plugins=['table'])(body)
    blocks=re.findall(r'(?m)^\*\*Quadro (\d+) [–-] [^\n]+\*\*\s*\n\s*((?:\|[^\n]+\n)+)\s*Fonte:[^\n]*\[\[ref:R\d+\]\][^\n]*',body)
    if html.count('<table>') != len(blocks):
        raise TextoInvalido('Use apenas quadros qualitativos Markdown com título **Quadro 1 – ...**, tabela válida e Fonte: ... [[ref:R1]]. Tabelas numéricas são geradas pelo Python.')
    if required and not blocks:
        raise TextoInvalido('Inclua um quadro qualitativo útil, fundamentado na literatura, com título, discussão e fonte.')
    for i,(n,grid) in enumerate(blocks,1):
        if int(n)!=i or len(grid.strip().splitlines())<4:
            raise TextoInvalido('Numere os quadros em sequência e inclua pelo menos duas linhas de conteúdo.')
        if not re.search(r'Quadro '+n+r'\b',body.split('**Quadro '+n,1)[0],re.I):
            raise TextoInvalido('Discuta o quadro antes de apresentá-lo.')
    return len(blocks)
