import json, math, re, html
import os
SRC=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(SRC)
def _load(p): exec(open(os.path.join(SRC,p),encoding='utf-8').read(),globals())
for f in ['lessons/chapter_05_trigonometric_functions_of_angles','lessons/chapter_06_trigonometric_functions_of_real_numbers',
          'lessons/chapter_07_analytic_trigonometry','lessons/chapter_09_vectors','lessons/chapter_10_systems_of_equations',
          'lessons/chapter_11_matrices','lessons/chapter_11_inverses_and_determinants','lessons/chapter_12_conic_sections',
          'lessons/chapter_13_sequences','diagrams/diagrams_chapters_05_to_11','diagrams/diagrams_chapters_11_to_13',
          'lesson_order','lesson_overviews','english_translation','summary_page']: _load(f+'.py')
ALL=L5+L6+L7+L9+L10+L11+L12+L13
COL=['#ff6a3d','#6fb3ff','#7ee0a8']
NS={k:getattr(math,k) for k in ['sin','cos','tan','asin','acos','atan','sqrt']}; NS['abs']=abs
def pi_lbl(k):  # k multiples of pi/2
    if k==0: return '0'
    s='−' if k<0 else ''; k=abs(k)
    if k%2==0: n=k//2; return s+('π' if n==1 else f'{n}π')
    return s+('π/2' if k==1 else f'{k}π/2')
_CLIP=[0]
def plot(g):
    _CLIP[0]+=1; cid=f'clip{_CLIP[0]}'
    W,H,P=560,280,34
    raw=g.get('raw'); x0,x1=g['x']; y0,y1=g['y']
    if not raw: x0,x1=x0*math.pi,x1*math.pi
    X=lambda x:P+(x-x0)/(x1-x0)*(W-2*P); Y=lambda y:H-P-(y-y0)/(y1-y0)*(H-2*P)
    o=[f'<svg viewBox="0 0 {W} {H}" class="plot" role="img" aria-label="{html.escape(g["t"])}">']
    # grid + ticks
    if raw:
        span=x1-x0; st=1 if span<=12 else 2
        xs=[(t,str(t).replace('-','−')) for t in range(math.ceil(x0),math.floor(x1)+1) if t%st==0]
    else:
        xs=[(k*math.pi/2,pi_lbl(k)) for k in range(math.ceil(x0/(math.pi/2)),math.floor(x1/(math.pi/2))+1)]
    ys=[(t,str(t).replace('-','−')) for t in range(math.ceil(y0),math.floor(y1)+1)]
    if len(ys)>10: ys=[y for y in ys if y[0]%2==0]
    for t,l in xs:
        o.append(f'<line x1="{X(t):.1f}" y1="{P}" x2="{X(t):.1f}" y2="{H-P}" class="gl"/>')
        if t!=0: o.append(f'<text class="tk" x="{X(t):.1f}" y="{min(max(Y(0)+16,P+12),H-P+16):.1f}" text-anchor="middle">{l}</text>')
    for t,l in ys:
        o.append(f'<line x1="{P}" y1="{Y(t):.1f}" x2="{W-P}" y2="{Y(t):.1f}" class="gl"/>')
        if t!=0: o.append(f'<text class="tk" x="{min(max(X(0)-6,P+10),W-P):.1f}" y="{Y(t)+4:.1f}" text-anchor="end">{l}</text>')
    if y0<=0<=y1: o.append(f'<line x1="{P}" y1="{Y(0):.1f}" x2="{W-P}" y2="{Y(0):.1f}" class="ax"/>')
    if x0<=0<=x1: o.append(f'<line x1="{X(0):.1f}" y1="{P}" x2="{X(0):.1f}" y2="{H-P}" class="ax"/>')
    for hy,hl in g.get('h',[]):
        o.append(f'<line x1="{P}" y1="{Y(hy):.1f}" x2="{W-P}" y2="{Y(hy):.1f}" stroke="#c9c8c3" stroke-width="1.3" stroke-dasharray="5 4"/><text x="{W-P}" y="{Y(hy)-5:.1f}" text-anchor="end" fill="#c9c8c3">{hl}</text>')
    o.append(f'<clipPath id="{cid}"><rect x="{P}" y="{P}" width="{W-2*P}" height="{H-2*P}"/></clipPath>')
    leg=[]
    for i,(e,lab) in enumerate(g['f']):
        fn=eval('lambda x:'+e.replace('Math.',''),NS)
        d=[];prev=None;N=420
        for j in range(N+1):
            x=x0+(x1-x0)*j/N
            try: y=fn(x)
            except Exception: y=None
            if y is None or y!=y or abs(y)>(y1-y0)*6: prev=None; continue
            if prev is not None and abs(y-prev)>(y1-y0)*1.5: prev=None
            d.append(('M' if prev is None else 'L')+f'{X(x):.1f},{Y(y):.1f}'); prev=y
        o.append(f'<path d="{"".join(d)}" stroke="{COL[i]}"{" stroke-dasharray=\"7 6\"" if i in g.get("dash",[]) else ""} clip-path="url(#{cid})"/>')
        leg.append(f'<span class="dot" style="--c:{COL[i]}">{html.escape(lab)}</span>')
    for px,py,pl in g.get('pts',[]):
        if not raw: px*=math.pi
        o.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="4.5" fill="#f1f0ec"/><text x="{X(px)+(8 if raw else 0):.1f}" y="{Y(py)-9:.1f}" text-anchor="{'start' if raw else 'middle'}" fill="#f1f0ec" font-size="11.5">{html.escape(pl)}</text>')
    o.append('</svg>')
    return f'<figure class="pl"><figcaption>{html.escape(g["t"])}</figcaption>{"".join(o)}<div class="legend">{"".join(leg)}</div></figure>'
INFO={'5.1':['Common angles','Standard position','Quadrantal angles','Types of angles'],'5.2':['Elevation = Depression'],'5.3':['Signs (ASTC)'],
'6.2':['Quadrantal values','Domain of sin, cos','Domain of tan, sec','Domain of cot, csc'],'6.3':['sin x','cos x'],'6.4':['tan x','cot x','sec x','csc x','Guide function'],
'6.5':['sin⁻¹ x','cos⁻¹ x','tan⁻¹ x','cot⁻¹ x','sec⁻¹ x','csc⁻¹ x'],'7.4–7.5':['Sign → quadrant','Multiple angle','Range check'],
'10.1':['One solution','No solution','Infinitely many','Reciprocal substitution'],'10.4':['One linear equation','Squares in both','xy term','After factoring'],
'11.1':['Dimension','No solution','Infinitely many'],'11.2':['Equality','Addition','Not commutative'],
'11.3':['No inverse','Cancellation'],'11.4':['Only 3×3','Minor','Expansion','Determinant = 0','Swap two rows','Rows ↔ columns','Multiply a row by k','Add a multiple of a row'],
'12.1':['Focus inside','Up / down','Right / left'],'12.2':['Not a function','Type'],'12.3':['Asymptotes','Type','a² and b²'],'13.2':['Is it arithmetic?'],'13.3':['Diverges']}
TXT=re.compile(r'\\text\{([^{}]*)\}')
def mixed(s):
    out=[];pos=0
    def mathpart(p):
        q=p.strip()
        if not q: return ' ' if p else ''
        if re.fullmatch(r'[,\s\\]*(quad|qquad)?[,\s\\]*',q): return ', ' if ',' in q else ' '
        lead=''
        if q.startswith(','): lead=', '; q=re.sub(r'^,\s*(\\(?=\s|$))?\s*','',q)
        trail=''
        if re.search(r',\s*\\?$',q): trail=', '; q=re.sub(r',\s*\\?$','',q)
        return lead+('$'+q+'$' if q else '')+trail
    for m_ in TXT.finditer(s):
        out.append(mathpart(s[pos:m_.start()])); out.append(' '+m_.group(1)+' '); pos=m_.end()
    out.append(mathpart(s[pos:]))
    r=''.join(out)
    r=re.sub(r'\s+',' ',r).strip(); r=r.replace('$ -','$-').replace('\\ ($ ','$ (').replace('($ ','$ (').replace(' $)',') $').replace('$$','').replace('$ $',' '); return re.sub(r' ([,:)])',r'\1',r).replace('( ','(')
for l in ALL:
    names=INFO.get(l['s'],[]); rows=[[r[0],r[1],''] for r in l.pop('extra',[])]+l['key']
    l['info']=[[r[0],mixed(r[1]).replace(',\\ ','$, $').replace(',\\quad ','$, $'),(mixed(r[2]) if r[2] and '$' not in r[2] and '\\' in r[2] else r[2])] for r in rows if r[0] in names]
    for e in l['ex']:
        for st in e.get('s',[]):
            if any(len(x.split())>=3 for x in TXT.findall(st[0])): st[0]='§'+re.sub(r'\$\s*\$','',mixed(st[0]).replace(',\\ ','$, $')).replace(' ,',',')
    l['key']=[r for r in rows if r[0] not in names]
    for r in l['info']:
        if r[0]=='One solution' and l['s']=='10.1': r[1]='$(\\text{nonzero})\\cdot y=$ a number, so $y$ has one value'
        if r[0]=='No solution' and l['s']=='10.1': r[1]='$0$ = nonzero'
AR=re.compile('[\u0600-\u06FF]')
for l in ALL:
    for r in l['key']:
        if r[2] and '$' not in r[2] and '\\' in r[2] and not AR.search(r[2]): r[2]='$'+r[2]+'$'
EXTRA={
'6.3':[dict(t="y = sin x and y = cos x", f=[["Math.sin(x)","sin x"],["Math.cos(x)","cos x"]], x=[-2,2], y=[-1.5,1.5], pre=1)],
'6.4':[dict(t="y = cot x", f=[["Math.cos(x)/Math.sin(x)","cot x"]], x=[-1,1], y=[-4,4]),dict(t="y = csc x with y = sin x as a guide", f=[["1/Math.sin(x)","csc x"],["Math.sin(x)","sin x"]], x=[-1,2], y=[-4,4])],
'6.5':[dict(t="y = sin x is 1-1 only on [−π/2, π/2]", f=[["Math.sin(x) if abs(x)<=PI/2+1e-9 else NaN","restricted sin x"],["Math.sin(x) if abs(x)>PI/2 else NaN","rest of sin x"]], x=[-1.5,1.5], y=[-1.5,1.5], pre=1)],
'7.4–7.5':[dict(t="cos 2x = sin x → sin x = 1/2 or sin x = −1 on [0, 2π)", f=[["Math.sin(x)","sin x"]], x=[0,2], y=[-1.5,1.5], h=[[0.5,"y = 1/2"],[-1,"y = −1"]], pts=[[1/6,0.5,"π/6"],[5/6,0.5,"5π/6"],[1.5,-1,"3π/2"]])],
'10.1':[dict(t="Intersect: 2x − y = 2, x + y = −2 → one solution (0, −2)", f=[["2*x-2","2x − y = 2"],["-x-2","x + y = −2"]], x=[-4,4], y=[-6,4], raw=True, pts=[[0,-2,"(0, −2)"]]),
 dict(t="Parallel: 3x + 2y = 3, 3x + 2y = −4 → no solution", f=[["(3-3*x)/2","3x + 2y = 3"],["(-4-3*x)/2","3x + 2y = −4"]], x=[-4,4], y=[-6,6], raw=True),
 dict(t="Same line: x − y = −3, 2x − 2y = −6 → infinitely many", f=[["x+3","x − y = −3"],["x+3","2x − 2y = −6"]], x=[-5,3], y=[-3,6], raw=True, dash=[1])]}
NS['NaN']=float('nan'); NS['PI']=math.pi
for l in ALL:
    ex=EXTRA.get(l['s'],[])
    l['g']=[g for g in ex if g.get('pre')]+l.get('g',[])+[g for g in ex if not g.get('pre')]
    if not l['g']: del l['g']
    if l['s'] in D: l['dg']=D[l['s']]
K={'o':'ov','i':'info','k':'key','s':'steps','e':'ex','m':'mist','d':'diff','f':'dg','g':'g'}
for l in ALL:
    fl=[]
    for tok in ORDER[l['s']].split():
        if tok=='T': fl.append(['T',0]); continue
        t,i=tok[0],int(tok[1:]); assert i<len(l.get(K[t],[])),(l['s'],tok); fl.append([t,i])
    seen={(a,b) for a,b in fl}
    miss=[f'{t}{i}' for t,key in K.items() for i in range(len(l.get(key,[]))) if (t,i) not in seen]
    dup=len(fl)-len(seen)
    if miss or dup: print('CHECK',l['s'],'missing',miss,'dups',dup)
    old=l['ex']; keep=KEEP[l['s']]
    l['ex']=[old[i] for i in keep]
    fl=[[t,keep.index(i)] if t=='e' else [t,i] for t,i in fl if t!='e' or i in keep]
    l['flow']=fl
for l in ALL:
    if 'g' in l: l['gs']=[plot(g) for g in l['g']]; del l['g']
for l in ALL: l['intro']=INTRO[l['s']]
# Give every diagram an accessible name: the text of its caption
def _label(h):
    m_=re.search(r'<figcaption>(.*?)</figcaption>',h)
    return re.sub(r'role="img"(?! aria-label)',f'role="img" aria-label="{m_.group(1)}"',h) if m_ and '<' not in m_.group(1) else h
for l in ALL:
    if 'dg' in l: l['dg']=[_label(h) for h in l['dg']]
# Warn about any Arabic text that has no English translation (it would stay Arabic in English mode)
def _texts(o,key=''):
    if isinstance(o,str):
        if key not in ('ar','dg') and AR.search(o): yield o
    elif isinstance(o,dict):
        for k,v in o.items():
            if k not in ('gs','flow'): yield from _texts(v,k)
    elif isinstance(o,list):
        for v in o: yield from _texts(v,key)
# Captions carry invisible direction marks (U+2066/U+2069); translations are looked up without them
_NB=lambda x:x.replace('\u2066','').replace('\u2069','')
ENGLISH={_NB(k):v for k,v in ENGLISH.items()}
_missing=set()
for l in ALL:
    for x in _texts(l): 
        if x not in ENGLISH: _missing.add((l['s'],x))
    for d in l.get('dg',[]):
        for x in re.findall(r'>([^<>]*[\u0600-\u06FF][^<>]*)<',d):
            if _NB(x) not in ENGLISH: _missing.add((l['s'],x))
for s_,x in sorted(_missing): print('NO ENGLISH',s_,x[:80])
# The Summary page: one explanation per lesson in lecture order (paragraphs, formulas, exam notes);
# the English of every Arabic sentence goes into the translations
S=[dict(ch=c['ch'],t=c['t'],parts=[dict(s=p['s'],t=p['t'],flow=[[k,a,b] if k in('f','d') else [k,a] for k,a,b in p['flow']]) for p in c['parts']]) for c in SUMMARY]
for c in SUMMARY:
    for p in c['parts']:
        for k,a,b in p['flow']:
            if k in('p','x'): ENGLISH[a]=b
data=json.dumps(ALL,ensure_ascii=False).replace('</','<\\/')
en=json.dumps(ENGLISH,ensure_ascii=False).replace('</','<\\/')
# The page (index.html), styles (Assets/CSS/Main.css) and app code (Assets/JS/App.js) are edited directly.
# This script only regenerates the three data files the page loads.
JS=os.path.join(ROOT,'Assets','JS')
open(os.path.join(JS,'LessonsData.js'),'w',encoding='utf-8').write('const L='+data+';\n')
open(os.path.join(JS,'SummaryData.js'),'w',encoding='utf-8').write('const S='+json.dumps(S,ensure_ascii=False).replace('</','<\\/')+';\n')
open(os.path.join(JS,'EnglishTranslations.js'),'w',encoding='utf-8').write('const EN='+en+';\n')
print(len(data),len(en))
