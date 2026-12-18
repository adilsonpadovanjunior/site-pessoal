"""Avisos editoriais, sem consultas externas."""
import re
import unicodedata

BASE = 'Texto elaborado com auxílio de inteligência artificial e submetido a verificações automatizadas.'
LEGADO = '*Texto elaborado com auxílio de IA e verificações automatizadas. Capa ilustrativa. Não constitui recomendação de investimento.*'
TIPOS = {'nenhum', 'investimento', 'operacao_financeira'}

def classificar(meta):
    tipo = meta.get('aviso_editorial')
    if isinstance(tipo, str) and tipo in TIPOS:
        return tipo
    texto = ' '.join(str(meta.get(k, '')) for k in ('title', 'summary'))
    texto = unicodedata.normalize('NFKD', texto.lower()).encode('ascii', 'ignore').decode()
    if re.search(r'\b(derivativos?|contratos? futuros?|mercados? futuros?|risco de base|hedge|trading)\b', texto):
        return 'operacao_financeira'
    if re.search(r'\b(investimentos?|investidores?|carteiras?|ativos financeiros|mercado acionario|acoes|ibovespa|renda fixa|rentabilidade|fundos|diversificacao)\b', texto):
        return 'investimento'
    return 'investimento' if meta.get('category') in ('Finanças', 'Commodities') else 'nenhum'

def mensagem(meta):
    texto = BASE
    if meta.get('image') and meta.get('capa_ilustrativa', True):
        texto += ' Imagem de capa ilustrativa.'
    tipo = classificar(meta)
    if tipo == 'investimento':
        texto += ' O conteúdo possui caráter informativo e educacional e não constitui recomendação de investimento.'
    elif tipo == 'operacao_financeira':
        texto += ' O conteúdo possui caráter informativo e não constitui recomendação de operação financeira.'
    return '*' + texto + '*'

def atualizar_legado(body, meta):
    # Somente o rodapé conhecido, nunca a prosa ou referências.
    if body.rstrip().endswith(LEGADO):
        return body.rstrip()[:-len(LEGADO)] + mensagem(meta) + '\n'
    return body
