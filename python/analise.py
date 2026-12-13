import statistics

def fatos(rows):
    if not rows: return {}
    d,v=rows[-1]; p,w=rows[-2]; vals=[x for _,x in rows]
    fmt=lambda x: f'{x:.4f}'.rstrip('0').rstrip('.').replace('.',',')
    out=dict(latest=fmt(v),previous=fmt(w),difference=fmt(v-w),latest_date=d.strftime('%d/%m/%Y'),previous_date=p.strftime('%d/%m/%Y'),minimum=fmt(min(vals)),maximum=fmt(max(vals)),start_date=rows[0][0].strftime('%d/%m/%Y'),first=fmt(vals[0]),mean=fmt(statistics.mean(vals)),median=fmt(statistics.median(vals)),std=fmt(statistics.stdev(vals)),count=str(len(vals)),total_change=fmt(v-vals[0]))
    return out
