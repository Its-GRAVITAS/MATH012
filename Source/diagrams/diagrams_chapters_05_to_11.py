import math, html
INK='#c9c8c3'; ACC='#ff6a3d'; BLU='#6fb3ff'; GRN='#7ee0a8'; MUT='#8b9097'; LN='#3a3e45'
def P(cx,cy,r,a): return cx+r*math.cos(math.radians(a)), cy-r*math.sin(math.radians(a))
def ln(x1,y1,x2,y2,c=INK,w=1.8,d=False): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=\"5 4\"" if d else ""} stroke-linecap="round"/>'
def head(x1,y1,x2,y2,c,s=9):
    a=math.atan2(y2-y1,x2-x1); p1=(x2-s*math.cos(a-0.4),y2-s*math.sin(a-0.4)); p2=(x2-s*math.cos(a+0.4),y2-s*math.sin(a+0.4))
    return f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'
def ar(x1,y1,x2,y2,c=INK,w=2): return ln(x1,y1,x2,y2,c,w)+head(x1,y1,x2,y2,c)
def arc(cx,cy,r,a1,a2,c=ACC,w=1.8,arrow=True,fill=None):
    n=max(8,int(abs(a2-a1)/4)); pts=[P(cx,cy,r,a1+(a2-a1)*i/n) for i in range(n+1)]
    d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    o=''
    if fill: o+=f'<path d="M{cx},{cy} L{d[1:]} Z" fill="{fill}" stroke="none"/>'
    o+=f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    if arrow: o+=head(*pts[-2],*pts[-1],c,7)
    return o
def tx(x,y,s,c=INK,a='middle',sz=13,it=False,b=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" text-anchor="{a}" font-size="{sz}"{" font-style=\"italic\" font-family=\"KaTeX_Math,Times New Roman,serif\"" if it else ""}{" font-weight=\"600\"" if b else ""}>{html.escape(s)}</text>'
def dot(x,y,c=ACC,r=4): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'
def circ(x,y,r,c=LN,w=1.5): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def rt(x,y,sx,sy,c=MUT,s=12): return f'<path d="M{x+sx*s},{y} L{x+sx*s},{y+sy*s} L{x},{y+sy*s}" fill="none" stroke="{c}" stroke-width="1.3"/>'
def axes(cx,cy,w,h,c='#5b6068',lab=True):
    o=ar(cx-w,cy,cx+w,cy,c,1.3)+ar(cx,cy+h,cx,cy-h,c,1.3)
    if lab: o+=tx(cx+w-4,cy+16,'x',MUT,it=True)+tx(cx+10,cy-h+6,'y',MUT,'start',it=True)
    return o
def svg(w,h,body): return f'<svg viewBox="0 0 {w} {h}" class="dg" role="img">{body}</svg>'
# Arabic captions: keep each run of math/English (like "(−3/5, −4/5)") in its own left-to-right island,
# or the browser lays the numbers out right-to-left and the coordinates come out reversed
import re as _re
_RUN=_re.compile(r'[A-Za-z0-9\u0370-\u03FF\[|√−+(⟨][^\u0600-\u06FF،]*')
def _iso1(m):
    s=m.group(0);head='';tail=''
    while s and (s[-1] in ' .,;:(،' or (s[-1]==')' and s.count(')')>s.count('('))): tail=s[-1]+tail;s=s[:-1]
    while s and s[0]=='(' and s.count('(')>s.count(')'): head+=s[0];s=s[1:]
    if not _re.search(r'[A-Za-z0-9\u0370-\u03FF]',s): return m.group(0)
    return head+'\u2066'+s+'\u2069'+tail
def iso(c): return _RUN.sub(_iso1,c)
def fig(cap,s): return f'<figure class="pl"><figcaption>{html.escape(iso(cap))}</figcaption>{s}</figure>'

D={}
# ---------- 5.1
def f51a():
    o='';cx,cy=70,170
    o+=ln(cx,cy,cx+200,cy,INK,2.2)+tx(cx+150,cy+20,'Initial side',MUT)
    x2,y2=P(cx,cy,190,50); o+=ln(cx,cy,x2,y2,ACC,2.2)+tx(x2-30,y2+4,'Terminal side',ACC,'end')
    o+=arc(cx,cy,42,0,50)+tx(*P(cx,cy,58,25),'θ',ACC,it=True,sz=15)+dot(cx,cy,INK)+tx(cx-6,cy+20,'Vertex',MUT)
    # negative
    bx,by=330,110; o+=ln(bx,by,bx+130,by,INK,2)+ln(bx,by,*P(bx,by,120,60),INK,1.6)+arc(bx,by,30,0,60,GRN)+tx(*P(bx,by,46,30),'+',GRN,sz=18,b=True)
    o+=ln(bx,by,*P(bx,by,120,-50),INK,1.6)+arc(bx,by,36,0,-50,'#d08a8a')+tx(*P(bx,by,52,-28),'−',"#d08a8a",sz=18,b=True)
    o+=tx(bx+135,by-50,'anticlockwise',GRN,'end',12)+tx(bx+135,by-35,'= positive',GRN,'end',12)+tx(bx+135,by+45,'clockwise',"#d08a8a",'end',12)+tx(bx+135,by+60,'= negative','#d08a8a','end',12)
    return fig('الزاوية في الوضع القياسي (Standard position) والزاوية الموجبة والسالبة',svg(500,220,o))
def f51b():
    cx,cy,r=130,120,85;o=circ(cx,cy,r)
    a1,a2=15,80;o+=ln(cx,cy,*P(cx,cy,r,a1),INK,2)+ln(cx,cy,*P(cx,cy,r,a2),INK,2)
    o+=arc(cx,cy,r,a1,a2,ACC,3.5,False)+arc(cx,cy,24,a1,a2,BLU,1.8,False)
    o+=tx(*P(cx,cy,r+16,(a1+a2)/2),'s',ACC,it=True,sz=16)+tx(*P(cx,cy,44,(a1+a2)/2),'θ',BLU,it=True,sz=15)
    o+=tx(*P(cx,cy,r/2,a1-9),'r',INK,it=True,sz=15)+tx(*P(cx,cy,r/2,a2+12),'r',INK,it=True,sz=15)+dot(cx,cy,INK,3)
    o+=tx(250,95,'s = rθ',ACC,'start',17,True)+tx(250,125,'if s = r → θ = 1 rad',INK,'start',13)+tx(250,150,'2π rad = 360°',MUT,'start',13)
    return fig('الراديان وطول القوس: s = rθ',svg(420,240,o))
def f51c():
    cx,cy=150,130;o=axes(cx,cy,130,110)
    x,y=P(cx,cy,115,60);o+=ln(cx,cy,x,y,ACC,2.4)+arc(cx,cy,30,0,60,BLU)+tx(*P(cx,cy,46,28),'60°',BLU,sz=12)
    pts=[P(cx,cy,16+30*t/420,t) for t in range(0,421,4)];o+='<path d="M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f'" fill="none" stroke="{GRN}" stroke-width="1.6"/>'+head(*pts[-2],*pts[-1],GRN,7)
    o+=tx(cx-40,cy+40,'420°',GRN,sz=12)+tx(300,70,'60° + 360° = 420°',INK,'start',13)+tx(300,95,'same terminal side',MUT,'start',12)
    return fig('زاويتين Coterminal من الملف: 60° و 420° لهم نفس الضلع النهائي',svg(470,250,o))
D['5.1']=[f51a(),f51b(),f51c()]
# ---------- 5.2
def f52a():
    A=(40,190);B=(280,190);C=(280,50);o=f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="none" stroke="{INK}" stroke-width="2"/>'
    o+=rt(B[0],B[1],-1,-1)+arc(A[0],A[1],38,0,30,ACC,1.8,False)+tx(A[0]+52,A[1]-9,'θ',ACC,it=True,sz=16)
    o+=tx(130,92,'hypotenuse',BLU,sz=13)+tx(130,108,'(الوتر)',MUT,sz=11)+tx(290,125,'opposite',GRN,'start')+tx(290,141,'(المقابل)',MUT,'start',11)+tx(160,212,'adjacent (المجاور)',INK)
    return fig('أضلاع المثلث القائم بالنسبة للزاوية θ',svg(400,230,o))
def f52b():
    o='';A=(30,180);B=(160,180);C=(160,50)
    o+=f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="none" stroke="{INK}" stroke-width="2"/>'+rt(*B,-1,-1)
    o+=tx(95,200,'1',INK,it=True,sz=15)+tx(175,120,'1',INK,'start',15,True)+tx(80,105,'√2',BLU,sz=15)+tx(62,172,'45°',ACC,sz=12)+tx(150,78,'45°',ACC,'end',12)
    A=(240,180);B=(465,180);C=(465,50)
    o+=f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="none" stroke="{INK}" stroke-width="2"/>'+rt(*B,-1,-1)
    o+=tx(352,200,'√3',INK,sz=15)+tx(478,120,'1',INK,'start',15,True)+tx(340,104,'2',BLU,sz=15,it=True)+tx(285,172,'30°',ACC,sz=12)+tx(456,82,'60°',ACC,'end',12)
    return fig('المثلثات الخاصة من الملف: 45-45-90 بأضلاع 1 و 1 و √2، و 30-60-90 بأضلاع 1 و √3 و 2',svg(520,215,o))
def f52c():
    o='';T=(60,50);G=(60,200);X=(380,200)
    o+=ln(T[0],T[1],T[0],G[1],INK,2)+ln(G[0],G[1],X[0],X[1],INK,2)+ln(T[0],T[1],X[0],X[1],ACC,2)+rt(*G,1,-1)
    o+=ln(T[0],T[1],X[0],T[1],MUT,1.3,True)+'<g>'+tx(150,44,'horizontal',MUT,sz=11)+'</g>'
    o+=arc(*T,46,0,-25,BLU,1.8,False)+tx(118,74,'θ',BLU,it=True,sz=15)+tx(40,130,'6000 ft',INK,'end',12)+tx(220,218,'x',INK,it=True,sz=15)+dot(*X,GRN)+tx(*X,'',GRN)+tx(385,190,'tree',GRN,'start',12)
    o+=arc(*X,46,180,155,BLU,1.8,False)+tx(320,190,'θ',BLU,it=True,sz=15)+tx(70,40,'✈',INK,'start',16)
    o+=tx(250,120,'sin θ = 5/13 → tan θ = 5/12',INK,'start',12)
    return fig('مثال الطيارة من الملف: زاوية الانخفاض = زاوية الارتفاع (زوايا متبادلة)، و tanθ = 6000/x',svg(470,235,o))
def f52d():
    o='';S=(60,200);Sh=(60,140);T=(330,200);Th=(330,40)
    o+=ln(S[0],S[1],T[0],T[1],INK,1.6)+f'<rect x="35" y="140" width="25" height="60" fill="none" stroke="{INK}" stroke-width="1.8"/>'+f'<rect x="330" y="40" width="30" height="160" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    o+=ln(60,140,330,140,MUT,1.3,True)+ln(60,140,330,40,ACC,1.8)+ln(60,140,330,200,BLU,1.8)
    o+=arc(60,140,50,0,20.3,ACC,1.6,False)+tx(122,126,'45°',ACC,sz=12)+arc(60,140,56,0,-12.5,BLU,1.6,False)+tx(124,160,'30°',BLU,sz=12)
    o+=tx(30,175,'28 m',INK,'end',12)+tx(195,133,'x',INK,it=True,sz=15)+tx(372,95,'h',ACC,'start',15,True)+tx(372,175,'28',BLU,'start',13)
    return fig('مثال المبنيين من الملف: tan30° = 28/x و tan45° = h/x',svg(420,220,o))
D['5.2']=[f52a(),f52b(),f52c(),f52d()]
# ---------- 5.3
def f53a():
    cx,cy=150,140;o=axes(cx,cy,130,115);x,y=P(cx,cy,140,128)
    o+=ln(cx,cy,x,y,ACC,2.2)+ln(x,y,x,cy,MUT,1.4,True)+rt(x,cy,1,-1,MUT,10)+dot(x,y)
    o+=tx(x-6,y-10,'P(x, y)',ACC,'middle',13,True)+tx((x+cx)/2,cy+18,'x',INK,it=True,sz=15)+tx(x-14,(y+cy)/2,'y',INK,'end',15,True)+tx((x+cx)/2+12,(y+cy)/2-6,'r',BLU,it=True,sz=15)
    o+=arc(cx,cy,26,0,128,BLU)+tx(cx+22,cy-30,'θ',BLU,it=True,sz=15)
    o+=tx(300,80,'r = √(x² + y²)',BLU,'start',13)+tx(300,105,'sin θ = y/r, cos θ = x/r',INK,'start',13)+tx(300,130,'tan θ = y/x',INK,'start',13)
    return fig('أي زاوية: ناخذ نقطة P(x,y) على الضلع النهائي وبعدها r عن الأصل',svg(480,270,o))
def f53b():
    cx,cy=200,120;o=axes(cx,cy,180,105)
    for (dx,dy,a,b,c) in [(1,-1,'I · All','كلها موجبة',GRN),(-1,-1,'II · Sin','sin, csc',BLU),(-1,1,'III · Tan','tan, cot',ACC),(1,1,'IV · Cos','cos, sec','#f2b84b')]:
        o+=tx(cx+dx*95,cy+dy*55-4,a,c,sz=15,b=True)+tx(cx+dx*95,cy+dy*55+16,b,MUT,sz=12)
    return fig('إشارات الدوال في الأرباع: All Students Take Calculus',svg(400,240,o))
def f53c():
    o='';W=150
    data=[(50,"θ' = θ"),(140,"θ' = 180° − θ"),(220,"θ' = θ − 180°"),(310,"θ' = 360° − θ")]
    for i,(t,lab) in enumerate(data):
        cx=W*i+75;cy=95;o+=ln(cx-62,cy,cx+62,cy,'#5b6068',1.2)+ln(cx,cy-70,cx,cy+70,'#5b6068',1.2)
        o+=ln(cx,cy,*P(cx,cy,62,t),ACC,2)+arc(cx,cy,16,0,t,MUT,1.3)
        ref=[(0,t),(t,180),(180,t),(t,360)][i];o+=arc(cx,cy,30,ref[0],ref[1],BLU,2.4,False)
        o+=tx(cx,190,lab,INK,sz=12)+tx(cx,22,['QI','QII','QIII','QIV'][i],MUT,sz=12,b=True)
    return fig("الزاوية المرجعية θ' (بالأزرق): الزاوية الحادة بين الضلع النهائي ومحور x",svg(600,205,o))
D['5.3']=[f53a(),f53b(),f53c()]
# ---------- 6.2
def f62():
    cx,cy,r=230,170,130;o=axes(cx,cy,160,155,lab=False)+circ(cx,cy,r,INK,1.6)
    pts=[(0,'(1, 0)','0'),(30,'(√3/2, 1/2)','π/6'),(45,'(√2/2, √2/2)','π/4'),(60,'(1/2, √3/2)','π/3'),(90,'(0, 1)','π/2'),(180,'(−1, 0)','π'),(270,'(0, −1)','3π/2')]
    for a,c,t in pts:
        x,y=P(cx,cy,r,a);o+=dot(x,y,ACC,3.5)
        if 0<a<90: o+=ln(cx,cy,x,y,'#5b6068',1)+tx(x+8,y-4,c,INK,'start',11)+tx(*P(cx,cy,r-26,a),t,ACC,sz=11)
        else:
            lx,ly=P(cx,cy,r+(14 if a in (90,270) else 10),a); o+=tx(lx+(2 if a==0 else -2 if a==180 else 6),ly+(18 if a in (0,180) else (-2 if a==90 else 14)),c,INK,'start' if a in (0,90,270) else 'end',11)
    x,y=cx-0.6*r,cy+0.8*r;o+=dot(x,y,BLU,4)+ln(cx,cy,x,y,BLU,1.4,True)+tx(x-8,y+14,'(−3/5, −4/5)',BLU,'end',11)
    o+=tx(*P(cx,cy,r*0.45,8),'1',MUT,'middle',11)
    return fig('دائرة الوحدة: النقطة على الدائرة هي (cos t, sin t). بالأزرق نقطة مثال الملف (−3/5, −4/5)',svg(470,340,o))
D['6.2']=[f62()]
# ---------- 7.1
def f71():
    cx,cy,r=150,150,120;o=axes(cx,cy,140,135,lab=False)+circ(cx,cy,r,LN,1.4);x,y=P(cx,cy,r,40)
    o+=ln(cx,cy,x,y,ACC,2.2)+ln(x,y,x,cy,GRN,2.2)+ln(cx,cy,x,cy,BLU,2.2)+rt(x,cy,-1,-1)+dot(x,y)
    o+=tx(x+6,y-8,'(cos θ, sin θ)',ACC,'start',12)+tx((cx+x)/2,cy+18,'cos θ',BLU,sz=13)+tx(x+8,(y+cy)/2,'sin θ',GRN,'start',13)+tx((cx+x)/2-10,(cy+y)/2-6,'1',ACC,sz=14)+arc(cx,cy,24,0,40,MUT,1.3)+tx(cx+34,cy-8,'θ',MUT,it=True)
    o+=tx(300,250,'sin²θ + cos²θ = 1',INK,'start',15)
    return fig('ليش sin²θ + cos²θ = 1؟ النقطة على دائرة الوحدة، و r = 1 (فيثاغورس)',svg(480,290,o))
D['7.1']=[f71()]
# ---------- 7.2
def f72():
    o='';r=95
    for k,(cx,cy) in enumerate([(120,130),(370,130)]):
        o+=axes(cx,cy,110,110,lab=False)+circ(cx,cy,r,LN,1.4)
        if k==0:
            A,B=30,105;pa=P(cx,cy,r,A);pb=P(cx,cy,r,B)
            o+=ln(cx,cy,*pa,BLU,1.8)+ln(cx,cy,*pb,GRN,1.8)+ln(*pa,*pb,ACC,2.2)+dot(*pa,BLU)+dot(*pb,GRN)
            o+=tx(pa[0]+6,pa[1]-6,'(cos A, sin A)',BLU,'start',11)+tx(pb[0]-6,pb[1]-10,'(cos B, sin B)',GRN,'end',11)+arc(cx,cy,26,A,B,MUT,1.4)+tx(*P(cx,cy,40,(A+B)/2),'B−A',MUT,sz=11)
        else:
            pa=P(cx,cy,r,0);pb=P(cx,cy,r,75)
            o+=ln(cx,cy,*pa,BLU,1.8)+ln(cx,cy,*pb,GRN,1.8)+ln(*pa,*pb,ACC,2.2)+dot(*pa,BLU)+dot(*pb,GRN)
            o+=tx(pa[0]+4,pa[1]+18,'(1, 0)',BLU,'start',11)+tx(pb[0]-8,pb[1]-8,'(cos(B−A), sin(B−A))',GRN,'end',11)+arc(cx,cy,26,0,75,MUT,1.4)+tx(*P(cx,cy,42,37),'B−A',MUT,sz=11)
    o+=tx(250,258,'نفس الزاوية ← نفس طول الوتر (البرتقالي)',INK,sz=12)+tx(250,280,'cos(B−A) = cos B cos A + sin B sin A',INK,sz=12)
    return fig('إثبات قانون cos(B−A) من الملف: مثلثين متطابقين على دائرة الوحدة',svg(500,292,o))
D['7.2']=[f72()]
# ---------- 9
def f9a():
    o='';ox,oy,s=60,220,40
    for i in range(0,7):o+=ln(ox+i*s,oy,ox+i*s,oy-5*s,'#24272c',1)
    for j in range(0,6):o+=ln(ox,oy-j*s,ox+6*s,oy-j*s,'#24272c',1)
    o+=ar(ox,oy,ox+6.3*s,oy,'#5b6068',1.3)+ar(ox,oy,ox,oy-5.3*s,'#5b6068',1.3)
    ex,ey=ox+2*s,oy-4*s;o+=ln(ox,oy,ex,oy,BLU,2.4)+ln(ex,oy,ex,ey,GRN,2.4)+ar(ox,oy,ex,ey,ACC,2.6)
    o+=tx(ox+s,oy+18,'a = 2',BLU,sz=12)+tx(ex+8,oy-2*s,'b = 4',GRN,'start',12)+tx(ex+6,ey-6,'(2, 4)',ACC,'start',12)+tx(ox+s-22,oy-2.4*s,'u = ⟨2, 4⟩',ACC,'end',13)
    o+=arc(ox,oy,26,0,63.4,MUT,1.4)+tx(ox+32,oy-12,'θ',MUT,'start',it=True)+tx(ox-6,oy+16,'O',MUT,'end',12)
    o+=tx(330,90,'|u| = √(a² + b²)',INK,'start',13)+tx(330,115,'tan θ = b/a = 2',INK,'start',13)+tx(330,140,'a = |u| cos θ, b = |u| sin θ',INK,'start',12)
    return fig('Position vector من مثال الملف: من (0,0) إلى (2,4) يعني ⟨2, 4⟩ بمركبة أفقية a ورأسية b',svg(520,245,o))
def f9b():
    o='';O=(40,190);u=(120,-40);v=(60,-110)
    A=(O[0]+u[0],O[1]+u[1]);E=(A[0]+v[0],A[1]+v[1])
    o+=ar(*O,*A,BLU,2.4)+ar(*A,*E,GRN,2.4)+ar(*O,*E,ACC,2.6)+tx(95,200,'u',BLU,it=True,sz=15)+tx(A[0]+38,A[1]-46,'v',GRN,'start',15,True)+tx(70,110,'u + v',ACC,'middle',14,True)+tx(120,225,'Triangle (head to tail)',MUT,sz=12)
    O=(290,190);A=(O[0]+u[0],O[1]+u[1]);V=(O[0]+v[0],O[1]+v[1]);E=(A[0]+v[0],A[1]+v[1])
    o+=ln(*A,*E,GRN,1.3,True)+ln(*V,*E,BLU,1.3,True)+ar(*O,*A,BLU,2.4)+ar(*O,*V,GRN,2.4)+ar(*O,*E,ACC,2.6)
    o+=tx(350,200,'u',BLU,it=True,sz=15)+tx(305,120,'v',GRN,'end',15,True)+tx(372,150,'u + v',ACC,'start',13,True)+tx(380,225,'Parallelogram',MUT,sz=12)
    return fig('جمع المتجهات هندسيًا: طريقة المثلث وطريقة متوازي الأضلاع (ونفس النتيجة)',svg(520,240,o))
def f9c():
    cx,cy=230,170;o=ln(cx-180,cy,cx+180,cy,'#5b6068',1.2)
    pu=P(cx,cy,100,160);pv=P(cx,cy,150,40);o+=ar(cx,cy,*pu,BLU,2.4)+ar(cx,cy,*pv,GRN,2.4)
    o+=tx(pu[0]-4,pu[1]+20,'|u| = 2, 160°',BLU,sz=12)+tx(pv[0]+4,pv[1]-8,'|v| = 3, 40°',GRN,'start',12)
    o+=arc(cx,cy,40,40,160,ACC,2)+tx(cx-10,cy-62,'θ = 160° − 40° = 120°',ACC,sz=12)
    o+=tx(cx,cy+40,'u · v = |u||v| cos θ = (2)(3) cos 120° = −3',INK,sz=13)
    return fig('الزاوية بين متجهين من مثال الملف',svg(470,225,o))
D['9.1–9.2']=[f9a(),f9b(),f9c()]
def texfig(cap,*ts): return f'<figure class="pl"><figcaption>{html.escape(cap)}</figcaption>'+''.join(f'<div class="tf">\\[{html.escape(t)}\\]</div>' for t in ts)+'</figure>'
D['11.1']=[texfig('شكل الدرج (Row-echelon form): أول عنصر غير صفري في كل صف = 1 (leading 1)، وتحته أصفار، وكل leading 1 يمين اللي فوقه',
 r"\left[\begin{array}{ccc|c}\color{#ff6a3d}{1}&*&*&*\\0&\color{#ff6a3d}{1}&*&*\\0&0&\color{#ff6a3d}{1}&*\end{array}\right]",
 r"\text{Gauss-Jordan: }\left[\begin{array}{ccc|c}\color{#ff6a3d}{1}&0&0&*\\0&\color{#ff6a3d}{1}&0&*\\0&0&\color{#ff6a3d}{1}&*\end{array}\right]")]
D['11.2']=[texfig('مثال الملف: c₄₃ في C = BA = الصف 4 من B ضرب العمود 3 من A',
 r"\underset{4\times3}{B}=\begin{bmatrix}-1&0&-2\\-3&4&-5\\-6&7&-8\\\color{#ff6a3d}{-9}&\color{#ff6a3d}{10}&\color{#ff6a3d}{-11}\end{bmatrix}",
 r"\underset{3\times4}{A}=\begin{bmatrix}0&1&\color{#6fb3ff}{2}&3\\4&5&\color{#6fb3ff}{6}&7\\8&7&\color{#6fb3ff}{10}&11\end{bmatrix}",
 r"\begin{aligned}c_{43}&=(\color{#ff6a3d}{-9})(\color{#6fb3ff}{2})+(\color{#ff6a3d}{10})(\color{#6fb3ff}{6})\\&\quad+(\color{#ff6a3d}{-11})(\color{#6fb3ff}{10})\\&=-18+60-110=-68\end{aligned}")]
