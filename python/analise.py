def fatos(rows):
    if not rows: return {}
    d,v=rows[-1]; p,w=rows[-2]
    fmt=lambda x: f'{x:.4f}'.rstrip('0').rstrip('.').replace('.',',')
    return dict(latest=fmt(v),previous=fmt(w),difference=fmt(v-w),latest_date=d.strftime('%d/%m/%Y'),previous_date=p.strftime('%d/%m/%Y'),minimum=fmt(min(x for _,x in rows)),maximum=fmt(max(x for _,x in rows)),start_date=rows[0][0].strftime('%d/%m/%Y'))
