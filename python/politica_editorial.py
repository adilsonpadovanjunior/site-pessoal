from collections import Counter

def prioridades(history, weights):
    recent=[a for a in history if not a.get('draft')][:30]
    counts=Counter(a.get('category') for a in recent)
    return {k:round(v-counts[k]/max(1,len(recent)),3) for k,v in weights.items()}

def agenda_permitida(cfg, cron):
    if not cron: return True  # execução local explícita
    weekday={'0 11 * * 1,3,5','0 15 * * 2,4','0 12 * * 6','0 21 * * 0'}
    if cfg.get('schedule_mode','weekday')=='weekday': return cron in weekday
    if cfg.get('schedule_mode')=='fixed':
        hour=int(cfg.get('fixed_hour',8))
        if hour not in (8,9,12,18): raise ValueError('fixed_hour deve ser 8, 9, 12 ou 18')
        return cron.split()[1]==str(hour+3)
    raise ValueError('schedule_mode inválido')
