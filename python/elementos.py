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
