#!/usr/bin/env python3
"""Impara dai dati: legge un metrics.csv (una riga per reel pubblicato) e dice quali scelte rendono di piu'.
Uso: python3 tools/learn.py metrics.csv [--min-n 3]
Colonne (le vuote si ignorano): date,post_id,slot,file,duration_s,hook,hook_type,hook_words,thumb_offset_ms,thumb_type,cta_type,voice,fx,topic,angle,
 views,reach,likes,comments,saves,shares,avg_watch_s,er   (er in percentuale; se manca = (likes+comments+saves+shares)/views*100)
Le colonne di scelta (variabili): slot, hook_type, thumb_type, cta_type, voice, fx, topic, duration_bucket (calcolata), hook_words_bucket (calcolata).
Metrica principale: ER mediano; secondarie: commenti, salvataggi+condivisioni, tempo medio di visione. Gruppi con meno di --min-n video = IPOTESI.
Non inventa nulla: se mancano dati lo dice."""
import csv, sys, statistics as st
def num(x):
    try: return float(str(x).replace(',','.').replace('%',''))
    except: return None
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; minn=3
    if '--min-n' in sys.argv: minn=int(sys.argv[sys.argv.index('--min-n')+1]); a=[x for x in a if x!=str(minn)]
    rows=list(csv.DictReader(open(a[0],encoding='utf-8'))); rows=[r for r in rows if num(r.get('views')) ]
    if not rows: print('Nessun dato con views: niente da concludere.'); return
    for r in rows:
        v=num(r['views']); r['_er']=num(r.get('er')) if num(r.get('er')) is not None else sum(num(r.get(k)) or 0 for k in('likes','comments','saves','shares'))/v*100
        d=num(r.get('duration_s')); r['duration_bucket']='' if d is None else ('<20s' if d<20 else '20-30s' if d<=30 else '30-40s' if d<=40 else '>40s')
        w=num(r.get('hook_words')); r['hook_words_bucket']='' if w is None else ('<=5' if w<=5 else '6-8' if w<=8 else '>8')
    ers=[r['_er'] for r in rows]; med=st.median(ers)
    print(f'# Lettura dei dati ({len(rows)} video con metriche)\nER mediano generale: {med:.2f}%  |  migliore: {max(ers):.2f}%  |  peggiore: {min(ers):.2f}%\n')
    srt=sorted(rows,key=lambda r:-r['_er'])
    print('Top 3:',' | '.join(f"{r.get('file') or r.get('post_id')} ER {r['_er']:.2f}% (hook: {r.get('hook','?')[:40]})" for r in srt[:3]))
    print('Flop 3:',' | '.join(f"{r.get('file') or r.get('post_id')} ER {r['_er']:.2f}%" for r in srt[-3:]),'\n')
    VARS=['format','visual_style','cluster','hook_type','hook_words_bucket','thumb_type','thumb_offset_ms','cta_type','voice','fx','duration_bucket','slot','topic']
    untested=[]
    for var in VARS:
        g={}
        for r in rows:
            k=(r.get(var) or '').strip()
            if k: g.setdefault(k,[]).append(r)
        if len(g)<2: untested.append(var); continue
        print(f'## {var}\n| valore | n | ER mediano | commenti medi | salv+cond medi | visione media (s) | affidabilita\' |\n|---|---|---|---|---|---|---|')
        for k,l in sorted(g.items(),key=lambda kv:-st.median(r['_er'] for r in kv[1])):
            m=lambda f:[num(r.get(f)) for r in l if num(r.get(f)) is not None]
            c=m('comments'); s=[(num(r.get('saves')) or 0)+(num(r.get('shares')) or 0) for r in l]; w=m('avg_watch_s')
            print(f"| {k} | {len(l)} | {st.median(r['_er'] for r in l):.2f}% | {st.mean(c) if c else 0:.1f} | {st.mean(s):.1f} | {st.mean(w) if w else 0:.1f} | {'solido (n>=8)' if len(l)>=8 else 'indicativo' if len(l)>=minn else 'IPOTESI (n<'+str(minn)+')'} |")
        print()
    if untested: print('Variabili con un solo valore o senza dati (da testare): '+', '.join(untested))
if __name__=='__main__': main()
