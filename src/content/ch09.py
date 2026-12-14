L9=[]
L9.append(dict(s="9.1–9.2", ch=9, t="Vectors in Two Dimensions", ar="المتجهات في بعدين والضرب النقطي",
ov=[
r"فيه كميات لها مقدار بس (مثل $45$ lb أو $60$ mph) نسميها كميات قياسية (Scalars)، وفيه كميات لها مقدار واتجاه نسميها متجهات (Vectors).",
r"المتجه نرسمه سهم: له نقطة بداية (Initial point) ونقطة نهاية (End point). طول السهم = المقدار (Magnitude) ونكتبه $|\vec{OP}|$، والزاوية عكس عقارب الساعة من الخط الأفقي للمتجه = الاتجاه (Direction angle). ولما نسمي المتجه بحرفين، الأول البداية والثاني النهاية.",
r"المتجهين متساويين إذا لهم نفس الاتجاه ونفس المقدار (حتى لو مكانهم مختلف). وجمع المتجهات هندسيًا بطريقتين: المثلث (Triangle) ومتوازي الأضلاع (Parallelogram)، والجمع تبديلي. و $-\vec v$ له نفس المقدار بس عكس الاتجاه.",
r"جبريًا: المتجه اللي يبدأ من الأصل اسمه Position vector ونكتبه $\langle a,b\rangle$، حيث $a$ المركبة الأفقية و $b$ المركبة الرأسية. والضرب النقطي (Dot product) بين متجهين يعطيك عدد (scalar) مو متجه، ومنه نطلع الزاوية بينهم ونعرف إذا متعامدين."
],
key=[
["Magnitude", r"|\vec u|=\sqrt{a^2+b^2}", r"\vec u=\langle a,b\rangle"],
["Direction angle", r"\tan\theta=\frac ba", "انتبه للربع"],
["Components", r"a=|\vec u|\cos\theta,\ b=|\vec u|\sin\theta", ""],
["Vector form", r"\vec u=\langle|\vec u|\cos\theta,\ |\vec u|\sin\theta\rangle", ""],
["Operations", r"\langle a,b\rangle\pm\langle c,d\rangle=\langle a\pm c,b\pm d\rangle,\ k\langle a,b\rangle=\langle ka,kb\rangle", ""],
["Unit vectors", r"\vec i=\langle1,0\rangle,\ \vec j=\langle0,1\rangle,\ \langle a,b\rangle=a\vec i+b\vec j", "unit = magnitude 1"],
["Dot product", r"\vec u\cdot\vec v=ac+bd", "scalar"],
["u · u", r"\vec u\cdot\vec u=|\vec u|^2", ""],
["Angle between", r"\cos\theta=\frac{\vec u\cdot\vec v}{|\vec u||\vec v|},\ 0^\circ\le\theta\le180^\circ", r"\vec u\cdot\vec v=|\vec u||\vec v|\cos\theta"],
["Orthogonal", r"\vec a\cdot\vec b=0\iff\theta=90^\circ", "perpendicular"],
["Dot product properties", r"\vec u\cdot\vec v=\vec v\cdot\vec u,\ \vec u\cdot(\vec v+\vec w)=\vec u\cdot\vec v+\vec u\cdot\vec w,\ (k\vec u)\cdot\vec v=k(\vec u\cdot\vec v),\ \vec0\cdot\vec u=0", ""],
],
steps=[
r"إذا عندك مقدار واتجاه: المركبات $a=|\vec u|\cos\theta$ و $b=|\vec u|\sin\theta$.",
r"إذا عندك المركبات: المقدار $\sqrt{a^2+b^2}$ والاتجاه من $\tan\theta=\frac ba$ مع تحديد الربع من إشارات $a$ و $b$.",
r"الزاوية بين متجهين: احسب الضرب النقطي واقسمه على حاصل ضرب المقادير.",
r"متجه وحدة بعكس اتجاه $\vec u$: اقسم $-\vec u$ على $|\vec u|$.",
r"لما يجيك $|\vec u\pm\vec v|$: استخدم $(\vec u\pm\vec v)\cdot(\vec u\pm\vec v)=|\vec u\pm\vec v|^2$ وفكها."
],
ex=[
dict(q=r"Find the magnitude and direction angle for $\vec u=\langle-4,5\rangle$", s=[[r"|\vec u|=\sqrt{(-4)^2+5^2}=\sqrt{41}",""],[r"\tan\theta=\frac{5}{-4}=-\frac54,\ \theta\text{ in QII}",""]]),
dict(q=r"Vector $\vec v$ has magnitude $12$ and direction angle $210^\circ$. Find its components", s=[[r"\vec v=\langle12\cos210^\circ,\ 12\sin210^\circ\rangle=\left\langle12\left(-\tfrac{\sqrt3}2\right),\ 12\left(-\tfrac12\right)\right\rangle",""],[r"=\langle-6\sqrt3,\ -6\rangle",""]]),
dict(q=r"Write in the form $\langle a,b\rangle$: magnitude $8$ at $135^\circ$; $4$ at $270^\circ$; $10$ at $330^\circ$", s=[[r"\langle8\cos135^\circ,8\sin135^\circ\rangle=\langle-4\sqrt2,\ 4\sqrt2\rangle",""],[r"\langle4\cos270^\circ,4\sin270^\circ\rangle=\langle0,-4\rangle",""],[r"\left\langle10\left(\tfrac{\sqrt3}2\right),10\left(-\tfrac12\right)\right\rangle=\langle5\sqrt3,-5\rangle",""]]),
dict(q=r"Let $\vec u=\langle6,-3\rangle$, $\vec v=\langle-14,8\rangle$. Find $\vec u+\vec v$, $-\frac12\vec v$, $5\vec u+2\vec v$", s=[[r"\vec u+\vec v=\langle-8,5\rangle",""],[r"-\tfrac12\vec v=\langle7,-4\rangle",""],[r"5\vec u+2\vec v=\langle30,-15\rangle+\langle-28,16\rangle=\langle2,1\rangle",""]]),
dict(q=r"Find each dot product: $\langle-5,2\rangle\cdot\langle-2,-4\rangle$ and $\langle10,-1\rangle\cdot\langle1,10\rangle$", s=[[r"(-5)(-2)+(2)(-4)=10-8=2","scalar"],[r"10-10=0",""]]),
dict(q=r"Find the angle between: (a) $\langle5,-12\rangle,\langle4,3\rangle$ (b) $\langle4,-3\rangle,\langle6,8\rangle$ (c) $\vec i+2\vec j,\ -6\vec i+3\vec j$", s=[[r"\cos\theta=\frac{20-36}{(13)(5)}=-\frac{16}{65}\Rightarrow\theta=\cos^{-1}\left(-\tfrac{16}{65}\right)","(a)"],[r"\cos\theta=\frac{24-24}{|\vec u||\vec v|}=0\Rightarrow\theta=90^\circ","(b)"],[r"\vec a\cdot\vec b=-6+6=0\Rightarrow\theta=90^\circ","(c)"]]),
dict(q=r"Orthogonal? (1) $\langle1,2\rangle,\langle-6,3\rangle$ (2) $\sqrt5\vec i-2\vec j,\ -5\vec i+2\sqrt5\vec j$", s=[[r"-6+6=0\Rightarrow\text{orthogonal}",""],[r"-5\sqrt5-4\sqrt5\ne0\Rightarrow\text{not orthogonal}",""]]),
dict(q=r"Find a unit vector in the opposite direction of $\vec u=\langle2,-5\rangle$", s=[[r"|\vec u|=\sqrt{4+25}=\sqrt{29}",""],[r"\left\langle-\frac2{\sqrt{29}},\ \frac5{\sqrt{29}}\right\rangle",""]]),
dict(q=r"$\vec u$ has magnitude $2$ and direction $160^\circ$; $\vec v$ has magnitude $3$ and direction $40^\circ$. Find $\vec u\cdot\vec v$", s=[[r"\theta=160^\circ-40^\circ=120^\circ",""],[r"\vec u\cdot\vec v=(2)(3)\cos120^\circ=6\left(-\tfrac12\right)=-3",""]]),
dict(q=r"If $\vec v=\langle6,-4\rangle$, find the direction angle of $\frac12\vec v-6\vec i-\vec j$", s=[[r"\langle3,-2\rangle+\langle-6,-1\rangle=\langle-3,-3\rangle\ (\text{QIII})",""],[r"\tan\theta=\frac{-3}{-3}=1\Rightarrow\theta=\frac{5\pi}4",""]]),
dict(q=r"If $\vec u=\langle0,5\rangle$, $\vec v=\langle-2,2\rangle$, find the smallest angle between $\vec u+\vec i$ and $\vec v+\vec j$", s=[[r"\vec a=\langle1,5\rangle,\quad\vec b=\langle-2,3\rangle",""],[r"\cos\theta=\frac{-2+15}{\sqrt{26}\sqrt{13}}=\frac{13}{13\sqrt2}=\frac1{\sqrt2}\Rightarrow\theta=\frac\pi4",""]]),
dict(q=r"If $\vec u=\frac{5r}7\vec i+\frac13\vec j$ and $\vec v=\frac r5\vec i-\frac27\vec j$ are orthogonal, find a possible value of $r$", s=[[r"\vec u\cdot\vec v=\frac{r^2}7-\frac2{21}=0",""],[r"r^2=\frac23\Rightarrow r=\pm\frac{\sqrt2}{\sqrt3}=\pm\frac{\sqrt6}3",""]]),
dict(q=r"Given $\vec u=\langle9,24\rangle$, $\vec v=10\vec i+12\vec j$, $\vec w=\frac12\vec u-\frac34\vec v$. Find the direction angle of $\vec w$", s=[[r"\vec w=\left\langle\tfrac92,12\right\rangle-\left\langle\tfrac{15}2,9\right\rangle=\langle-3,3\rangle\ (\text{QII})",""],[r"\tan\theta=-1\Rightarrow\theta=\frac{3\pi}4",""]]),
dict(q=r"If $\vec u$ and $\vec v$ are unit vectors and the angle between them is $120^\circ$, find $|\vec u-\vec v|$", s=[[r"(\vec u-\vec v)\cdot(\vec u-\vec v)=|\vec u|^2-2\vec u\cdot\vec v+|\vec v|^2=|\vec u-\vec v|^2",""],[r"1-2(1)(1)\cos120^\circ+1=1+1+1=3",""],[r"|\vec u-\vec v|=\sqrt3",""]]),
],
mist=[
[r"\vec u\cdot\vec v=\langle ac,bd\rangle", r"\vec u\cdot\vec v=ac+bd", "الضرب النقطي يعطيك عدد مو متجه."],
[r"\tan\theta=1\Rightarrow\theta=\tfrac\pi4\ \text{for }\langle-3,-3\rangle", r"\theta=\tfrac{5\pi}4", "المتجه في الربع الثالث، فالزاوية لازم تكون فيه."],
],
diff=[["Equal vectors", r"المتجهين متساويين بالاتجاه والمقدار، مو بالمكان. وأي متجهين متوازيين بنفس الطول ونفس الاتجاه متساويين."],["Properties of parallelograms", r"الأضلاع المتقابلة متوازية ومتساوية، والزوايا المتقابلة متساوية والمتجاورة مجموعها $180^\circ$، والأقطار تنصف بعض (بس مو بالضرورة تنصف الزوايا)."]],
qs=[
dict(q=r"Let $|\vec u|=4$, $|\vec v|=4$ and $|\vec u+\vec v|=5\sqrt2$. Then $\vec u\cdot\vec v=$", o=[r"7",r"8",r"16",r"9",r"6"], a=3, w=r"$|\vec u|^2+2\vec u\cdot\vec v+|\vec v|^2=|\vec u+\vec v|^2\Rightarrow16+2\vec u\cdot\vec v+16=50\Rightarrow\vec u\cdot\vec v=9$."),
dict(q=r"Find the smallest possible positive angle between $\vec v=\cos\frac\pi3\vec i+\sin\frac\pi3\vec j$ and $\vec w=\cos\frac{3\pi}4\vec i+\sin\frac{3\pi}4\vec j$", o=[], a=None),
dict(q=r"Given $\vec u=\langle-4,10\rangle$, $\vec v=\langle-5,1\rangle$. If $\vec w=\langle a,b\rangle$ is a unit vector in the opposite direction of $\frac12\vec u-\vec v$, then $a+b=$", o=[r"-\tfrac35",r"-\tfrac75",r"-\tfrac45",r"-\tfrac25",r"-\tfrac95"], a=None),
dict(q=r"If $\vec u=\langle3,4\rangle$ has the same direction as $\vec v=a\vec i+b\vec j$, then the value of $b=$", o=[r"16",r"-\tfrac{27}4",r"\tfrac34",r"-16",r"12"], a=None),
dict(q=r"If $\vec v=\langle a,b\rangle$ where $|\vec v|=50$ and direction angle $\theta=\frac{5\pi}6$, then $a$ and $b$ are", o=[r"a=-25\sqrt3,\ b=25",r"a=25\sqrt3,\ b=25",r"a=-25,\ b=25\sqrt3",r"a=-25\sqrt3,\ b=-25",r"a=-\tfrac{50\sqrt3}3,\ b=50\sqrt3"], a=None),
]
))
