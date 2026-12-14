# conic + extra diagrams for 11.3-13.3
import re as _re
def iso(c): return _re.sub(r'[A-Za-z0-9(\[|√−+](?:[^\u0600-\u06FF،]*[^\s\u0600-\u06FF،:(])?',lambda m:'\u2066'+m.group(0)+'\u2069',c)
def fig(cap,s): return f'<figure class="pl"><figcaption>{html.escape(iso(cap))}</figcaption>{s}</figure>'
_tf=texfig
def texfig(cap,*ts): return _tf(iso(cap),*ts)
def csvg(xr,yr,curves=(),lines=(),pts=(),segs=(),W=460,maxH=380,step=1,lab=True,extra=''):
    P=26; xs=xr[1]-xr[0]; ys=yr[1]-yr[0]
    s=min((W-2*P)/xs,(maxH-2*P)/ys); W2=xs*s+2*P; H=ys*s+2*P
    X=lambda x:P+(x-xr[0])*s; Y=lambda y:H-P-(y-yr[0])*s
    o=''
    for t in range(math.ceil(xr[0]),math.floor(xr[1])+1):
        if t%step==0: o+=f'<line x1="{X(t):.1f}" y1="{P}" x2="{X(t):.1f}" y2="{H-P:.1f}" stroke="#23262b" stroke-width="1"/>'
    for t in range(math.ceil(yr[0]),math.floor(yr[1])+1):
        if t%step==0: o+=f'<line x1="{P}" y1="{Y(t):.1f}" x2="{W2-P:.1f}" y2="{Y(t):.1f}" stroke="#23262b" stroke-width="1"/>'
    if yr[0]<=0<=yr[1]: o+=ar(P-6,Y(0),W2-P+8,Y(0),'#5b6068',1.3)
    if xr[0]<=0<=xr[1]: o+=ar(X(0),H-P+6,X(0),P-8,'#5b6068',1.3)
    if lab:
        for t in range(math.ceil(xr[0]),math.floor(xr[1])+1):
            if t and t%step==0 and yr[0]<=0<=yr[1]: o+=tx(X(t),Y(0)+14,str(t).replace('-','−'),MUT,sz=10)
        for t in range(math.ceil(yr[0]),math.floor(yr[1])+1):
            if t and t%step==0 and xr[0]<=0<=xr[1]: o+=tx(X(0)-5,Y(t)+4,str(t).replace('-','−'),MUT,'end',10)
    for (x1,y1,x2,y2,c,l) in lines:
        o+=ln(X(x1),Y(y1),X(x2),Y(y2),c,1.4,True)
        if l: o+=tx(X(x2)-4,Y(y2)-6,l,c,'end',11)
    for (x1,y1,x2,y2,c,w) in segs: o+=ln(X(x1),Y(y1),X(x2),Y(y2),c,w)
    for (f,t0,t1,c,d) in curves:
        n=240; pp=[f(t0+(t1-t0)*i/n) for i in range(n+1)]
        o+=f'<path d="M'+' L'.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in pp)+f'" fill="none" stroke="{c}" stroke-width="2.4"'+(' stroke-dasharray="6 5"' if d else '')+'/>'
    for (x,y,l,c,dx,dy) in pts:
        o+=dot(X(x),Y(y),c,4.2)
        if l: o+=tx(X(x)+dx,Y(y)+dy,l,c,'start' if dx>0 else ('end' if dx<0 else 'middle'),11.5)
    return f'<svg viewBox="0 0 {W2:.0f} {H:.0f}" class="dg" role="img">{o}{extra}</svg>'
def grid2(*ss): return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px 14px">'+''.join(f'<div>{a}<div style="text-align:center;color:#c9c8c3;font-size:12.5px;margin-top:2px" dir="ltr">{html.escape(b)}</div></div>' for a,b in ss)+'</div>'
RED='#ff8fb1'
# ----- 12.1
def f121a():
    p=1; Px=2.6; Py=Px*Px/4
    s=csvg((-4.5,4.5),(-2,4.5),curves=[(lambda t:(t,t*t/4),-4.2,4.2,ACC,False)],
      lines=[(-4.5,-1,4.5,-1,BLU,'directrix y = −p')],
      segs=[(0,1,Px,Py,GRN,2),(Px,Py,Px,-1,GRN,2)],
      pts=[(0,1,'F(0, p)',GRN,-8,-6),(0,0,'V(0, 0)',INK,8,14),(Px,Py,'P(x, y)',ACC,8,-6),(Px,-1,'M',BLU,6,16)])
    return fig('التعريف: أي نقطة P على القطع بعدها عن البؤرة F = بعدها عن الدليل (FP = PM)، والبؤرة داخل القطع',s)
def f121b():
    up=csvg((-3,3),(-2,3),curves=[(lambda t:(t,t*t/4),-3,3,ACC,False)],lines=[(-3,-1,3,-1,BLU,'')],pts=[(0,1,'F',GRN,8,4)],W=230,maxH=200,lab=False)
    dn=csvg((-3,3),(-3,2),curves=[(lambda t:(t,-t*t/4),-3,3,ACC,False)],lines=[(-3,1,3,1,BLU,'')],pts=[(0,-1,'F',GRN,8,4)],W=230,maxH=200,lab=False)
    rt_=csvg((-2,3),(-3,3),curves=[(lambda t:(t*t/4,t),-3,3,ACC,False)],lines=[(-1,-3,-1,3,BLU,'')],pts=[(1,0,'F',GRN,0,-10)],W=230,maxH=200,lab=False)
    lf=csvg((-3,2),(-3,3),curves=[(lambda t:(-t*t/4,t),-3,3,ACC,False)],lines=[(1,-3,1,3,BLU,'')],pts=[(-1,0,'F',GRN,0,-10)],W=230,maxH=200,lab=False)
    return fig('اتجاه القطع حسب المتغير المربع وإشارة p، والخط المتقطع هو الدليل',grid2((up,'x² = 4py, p > 0: up'),(dn,'x² = 4py, p < 0: down'),(rt_,'y² = 4px, p > 0: right'),(lf,'y² = 4px, p < 0: left')))
def f121c():
    s=csvg((-7,7),(-1,13.5),curves=[(lambda t:(t,12-t*t/3),-6,6,ACC,False)],
      segs=[(-3,9,3,9,GRN,2.4)],pts=[(0,12,'(0, 12)',INK,8,-6),(-6,0,'(−6, 0)',INK,-6,-8),(6,0,'(6, 0)',INK,6,-8),(3,9,'(3, 9)',GRN,8,-4),(-3,9,'(−3, 9)',GRN,-8,-4)],step=3,maxH=360,lab=False)
    return fig('مثال القوس x² = −3(y − 12): على ارتفاع 9 أقدام النقطتين (−3, 9) و (3, 9)، فالعرض 6 أقدام',s)
D['12.1']=[f121a(),f121b(),f121c()]
# ----- 12.2
def f122a():
    a,b,c=5,3,4; Pt=(3,2.4)
    s=csvg((-6.5,6.5),(-4,4.5),curves=[(lambda t:(a*math.cos(t),b*math.sin(t)),0,2*math.pi,ACC,False)],
      segs=[(-c,0,Pt[0],Pt[1],BLU,2),(c,0,Pt[0],Pt[1],GRN,2),(-a,0,a,0,'#8b9097',1.2),(0,-b,0,b,'#8b9097',1.2)],
      pts=[(-c,0,'F′(−c, 0)',BLU,0,18),(c,0,'F(c, 0)',GRN,0,18),(-a,0,'V′',INK,-8,-6),(a,0,'V',INK,8,-6),(0,b,'(0, b)',INK,8,-8),(0,-b,'(0, −b)',INK,8,14),Pt+('P',ACC,8,-6)],lab=False)
    return fig('القطع الناقص: مجموع بعدي أي نقطة P عن البؤرتين ثابت = 2a، والبؤرتين على المحور الأكبر',s)
def f122b():
    h,k,a,b,c=2,-3,3,2,math.sqrt(5)
    s=csvg((-2,6),(-6,1),curves=[(lambda t:(h+a*math.cos(t),k+b*math.sin(t)),0,2*math.pi,ACC,False)],
      segs=[(h-a,k,h+a,k,'#8b9097',1.2),(h,k-b,h,k+b,'#8b9097',1.2)],
      pts=[(h,k,'C(2, −3)',INK,6,-8),(h-a,k,'(−1, −3)',INK,-6,-8),(h+a,k,'(5, −3)',INK,6,-8),(h-c,k,'',GRN,0,0),(h+c,k,'',GRN,0,0),(h,k+b,'(2, −1)',BLU,6,-6),(h,k-b,'(2, −5)',BLU,6,14)])
    return fig('مثال الملف: (x − 2)²/9 + (y + 3)²/4 = 1، أفقي، والبؤرتين (2 ± √5, −3) بالأخضر',s)
def f122c():
    s=csvg((-6,6),(-3,3),curves=[(lambda t:(5*math.cos(t),2*math.sin(t)),0,math.pi,ACC,False),(lambda t:(5*math.cos(t),2*math.sin(t)),math.pi,2*math.pi,'#5b6068',True)],
      pts=[(-5,0,'(−5, 0)',INK,-6,-8),(5,0,'(5, 0)',INK,6,-8),(0,2,'(0, 2)',INK,8,-6)],lab=False)
    return fig('النص الفوقي بس، لأن y/2 = √(1 − x²/25) يعني y ≥ 0',s)
D['12.2']=[f122a(),f122b(),f122c()]
# ----- 12.3
def hyp(a,b,h=0,k=0,vert=False,c=ACC,t=2.0):
    if not vert: return [(lambda u:(h+a*math.cosh(u),k+b*math.sinh(u)),-t,t,c,False),(lambda u:(h-a*math.cosh(u),k+b*math.sinh(u)),-t,t,c,False)]
    return [(lambda u:(h+b*math.sinh(u),k+a*math.cosh(u)),-t,t,c,False),(lambda u:(h+b*math.sinh(u),k-a*math.cosh(u)),-t,t,c,False)]
def f123a():
    a,b=3,2;c=math.sqrt(13);u=1.0;Pt=(a*math.cosh(u),b*math.sinh(u))
    s=csvg((-7,7),(-5,5),curves=hyp(a,b,t=1.75),lines=[(-7,-14/3,7,14/3,BLU,''),(-7,14/3,7,-14/3,BLU,'')],
      segs=[(-a,-b,a,-b,'#5b6068',1),(-a,b,a,b,'#5b6068',1),(-a,-b,-a,b,'#5b6068',1),(a,-b,a,b,'#5b6068',1),(-c,0,Pt[0],Pt[1],GRN,1.8),(c,0,Pt[0],Pt[1],GRN,1.8)],
      pts=[(-c,0,'F′',GRN,-6,16),(c,0,'F',GRN,6,16),(-a,0,'V′(−a, 0)',INK,-6,-8),(a,0,'V(a, 0)',INK,6,-8),Pt+('P',ACC,8,4)],lab=False)
    return fig('القطع الزائد: |PF′ − PF| = 2a. والخطوط المتقطعة = خطوط التقارب y = ±(b/a)x وتمر بالمركز',s)
def f123b():
    h,k,a,b=1,2,2,3;c=math.sqrt(13)
    s=csvg((-5,7),(-4,8),curves=hyp(a,b,h,k,t=1.5),lines=[(-3,-4,5,8,BLU,''),(-3,8,5,-4,BLU,'')],
      pts=[(h,k,'(1, 2)',INK,6,-8),(-1,2,'(−1, 2)',INK,-6,-8),(3,2,'(3, 2)',INK,6,-8),(h-c,k,'F₁',GRN,0,16),(h+c,k,'F₂',GRN,0,16)],step=2)
    return fig('مثال الملف: (x − 1)²/4 − (y − 2)²/9 = 1، وخطوط التقارب 3x − 2y + 1 = 0 و 3x + 2y − 7 = 0',s)
def f123c():
    s=csvg((-7,7),(-6,6),curves=[(lambda u:(4*math.sinh(u),3*math.cosh(u)),-1.3,1.3,ACC,False),(lambda u:(4*math.sinh(u),-3*math.cosh(u)),-1.3,1.3,'#5b6068',True)],
      lines=[(-7,-21/4,7,21/4,BLU,''),(-7,21/4,7,-21/4,BLU,'')],pts=[(0,3,'(0, 3)',INK,8,-6)],step=2)
    return fig('الفرع الفوقي بس، لأن y/3 = √(1 + x²/16) يعني y ≥ 0',s)
D['12.3']=[f123a(),f123b(),f123c()]
# ----- matrices
D['11.3']=[texfig('طريقة إيجاد المعكوس: نحوّل اليسار إلى I بعمليات صفوف، واليمين يصير A⁻¹',
 r"\left[\,A\;\middle|\;I_n\,\right]\ \xrightarrow{\ \text{row operations}\ }\ \left[\,I_n\;\middle|\;A^{-1}\,\right]")]
D['11.4']=[texfig('طريقة الأقطار للـ 3×3: انسخ أول عمودين، الأقطار النازلة (+) والطالعة (−)',
 r"\begin{matrix}a&m&u&\color{#8b9097}{a}&\color{#8b9097}{m}\\b&n&v&\color{#8b9097}{b}&\color{#8b9097}{n}\\c&r&w&\color{#8b9097}{c}&\color{#8b9097}{r}\end{matrix}",
 r"\color{#7ee0a8}{+anw+mvc+ubr}",r"\color{#ff8fb1}{-unc-avr-mbw}"),
 texfig('إشارة العامل المرافق حسب المكان: (−1)^(i+j)',r"\begin{bmatrix}+&-&+\\-&+&-\\+&-&+\end{bmatrix}\qquad\begin{bmatrix}+&-&+&-\\-&+&-&+\\+&-&+&-\\-&+&-&+\end{bmatrix}")]
# ----- sequences
D['13.1']=[texfig('رمز المجموع Σ: نعوّض k = 1, 2, …, n في العبارة ونجمع، وهذا مثال الملف',
 r"\sum_{k=1}^{n}a_k=a_1+a_2+\cdots+a_n",r"\sum_{k=1}^{5}k^2=1^2+2^2+3^2+4^2+5^2",r"\sum_{i=1}^{6}2=2(6)")]
D['13.2']=[texfig('فكرة Gauss: نكتب المجموع مرة عادي ومرة بالعكس ونجمع',
 r"\begin{array}{rcl}S&=&1+2+\cdots+100\\S&=&100+99+\cdots+1\\\hline2S&=&\underbrace{101+101+\cdots+101}_{100}\end{array}",r"S=\frac{100(101)}2=5050")]
def f133():
    W,H=460,96;x0,x1=20,440;o='';x=x0;cols=[ACC,BLU,GRN,'#f2b84b','#c79bff','#ff8fb1','#8b9097']
    for i in range(7):
        w=(x1-x0)/2**(i+1); o+=f'<rect x="{x:.1f}" y="22" width="{w:.1f}" height="34" fill="{cols[i]}" opacity="0.85"/>'
        if i<4: o+=tx(x+w/2,44,f'1/{2**(i+1)}','#0c0d0f',sz=12,b=True)
        x+=w
    o+=f'<rect x="{x0}" y="22" width="{x1-x0}" height="34" fill="none" stroke="{INK}" stroke-width="1.4"/>'+tx(x0,78,'0',MUT,'start',11)+tx(x1,78,'1',MUT,'end',11)+tx((x0+x1)/2,82,'S₁ = 1/2,  S₂ = 3/4,  S₃ = 7/8,  S₄ = 15/16  → 1',INK,sz=12)
    return fig('الكيكة: كل مرة ناكل نص الباقي، والمجموع يقرب من 1 ولا يتعداه',svg(W,H,o))
D['13.3']=[f133()]
