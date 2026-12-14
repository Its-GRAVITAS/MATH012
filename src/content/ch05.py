L5 = []
L5.append(dict(s="5.1", ch=5, t="Angle Measure", ar="قياس الزوايا",
ov=[
r"الزاوية تتكون من شعاعين (أو قطعتين) في مستوى واحد يشتركون في نقطة البداية. النقطة المشتركة اسمها الرأس (Vertex)، والضلع اللي نبدأ منه اسمه الضلع الابتدائي (Initial side)، والضلع اللي نوقف عنده اسمه الضلع النهائي (Terminal side).",
r"إذا دارت الزاوية عكس عقارب الساعة (anticlockwise) تكون موجبة، وإذا دارت مع عقارب الساعة (clockwise) تكون سالبة.",
r"عندنا وحدتين لقياس الزاوية: الدرجات والراديان. الدورة الكاملة $= 360^\circ$، فالدرجة الوحدة $= \frac{1}{360}$ من الدورة. أما الراديان: لو رسمت زاوية رأسها في مركز الدائرة وقطعت قوس طوله يساوي نصف القطر، فهذي الزاوية قياسها $1$ راديان. يعني $1$ راديان يقطع قوس $= 1r$، و $2$ راديان يقطع $2r$، و $2\pi$ راديان يقطع الدائرة كاملة $2\pi r$ (اللي هي المحيط).",
r"في هذا الدرس بعد: الوضع القياسي للزاوية، الزوايا الربعية، الزوايا المشتركة في الضلع النهائي (Coterminal)، طول القوس، والسرعة الخطية والزاوية."
],
key=[
["Types of angles", r"0^\circ<\theta<90^\circ,\ \theta=90^\circ,\ 90^\circ<\theta<180^\circ,\ \theta=180^\circ", "Acute · Right · Obtuse · Straight"],
["Full rotation", r"360^\circ = 2\pi \text{ rad}", "180° = π rad"],
["Degrees → radians", r"\theta \times \frac{\pi}{180^\circ}", "اضرب في π/180"],
["Radians → degrees", r"\theta \times \frac{180^\circ}{\pi}", "اضرب في 180/π"],
["Circumference", r"C = 2\pi r", ""],
["Coterminal angles", r"\theta + n\cdot 360^\circ \quad\text{or}\quad \theta + 2\pi n", "n أي عدد صحيح"],
["Arc length", r"s = r\theta", "θ لازم تكون بالراديان"],
["Linear speed", r"v = \frac{s}{t} = \frac{r\theta}{t}", ""],
["Angular speed", r"\omega = \frac{\theta}{t}", ""],
["Linear vs angular", r"v = r\omega", ""],
],
extra=[
["Common angles", r"30^\circ=\tfrac{\pi}{6},\ 45^\circ=\tfrac{\pi}{4},\ 60^\circ=\tfrac{\pi}{3},\ 90^\circ=\tfrac{\pi}{2},\ 270^\circ=\tfrac{3\pi}{2}"],
["Standard position", r"\text{vertex at the origin, initial side on the positive } x\text{-axis}"],
["Quadrantal angles", r"0^\circ, 90^\circ, 180^\circ, 270^\circ, 360^\circ, -90^\circ, \dots"],
],
steps=[
r"عشان تلقى زاوية Coterminal بين $0$ و $360^\circ$: إذا الزاوية أكبر من $360^\circ$ اطرح $360^\circ$ أو مضاعفاتها، وإذا سالبة أضف $360^\circ$ أو مضاعفاتها لين توصل للمدى.",
r"لو المدى بين $0$ و $2\pi$: اقسم البسط على المقام عشان تعرف كم $\pi$ عندك (مثلًا $\frac{19\pi}{6}$ تقريبًا $3.\dots\pi$)، بعدين اطرح أو أضف $2\pi$.",
r"عشان تتأكد إن زاويتين Coterminal: اطرحهم من بعض، إذا الفرق من مضاعفات $360^\circ$ فهم Coterminal.",
r"في مسائل التروس والبكرات والسير: القوسين لهم نفس الطول، يعني $r_1\theta_1 = r_2\theta_2$، ونفس السرعة الخطية $r_1\omega_1 = r_2\omega_2$.",
r"في مسائل السرعة: حوّل الدورات للراديان ($1 \text{ rev} = 2\pi \text{ rad}$) وحوّل الوقت للوحدة المطلوبة، بعدين $v = r\omega$."
],
ex=[
dict(q=r"Convert to radians: $135^\circ$, $210^\circ$, $-120^\circ$", s=[[r"135^\circ\times\frac{\pi}{180^\circ}=\frac{3\pi}{4}\text{ rad}",""],[r"210^\circ\times\frac{\pi}{180^\circ}=\frac{7\pi}{6}\text{ rad}",""],[r"-120^\circ\times\frac{\pi}{180^\circ}=-\frac{2\pi}{3}\text{ rad}",""]]),
dict(q=r"Convert to degrees: $\frac{11\pi}{12}$, $-\frac{5\pi}{6}$", s=[[r"\frac{11\pi}{12}\times\frac{180^\circ}{\pi}=165^\circ","الـ π تنشطب مع π"],[r"-\frac{5\pi}{6}\times\frac{180^\circ}{\pi}=-150^\circ",""]]),
dict(q=r"Find an angle between $0$ and $360^\circ$ coterminal with $1060^\circ$, $-150^\circ$, $-603^\circ$", s=[[r"1060^\circ-720^\circ=340^\circ","اطرح مرتين 360"],[r"-150^\circ+360^\circ=210^\circ",""],[r"-603^\circ+720^\circ=117^\circ",""]]),
dict(q=r"Find an angle between $0$ and $2\pi$ coterminal with $\frac{19\pi}{6}$, $-\frac{5\pi}{3}$, $23\pi$", s=[[r"\frac{19\pi}{6}-2\pi=\frac{7\pi}{6}","19÷6 تقريبًا 3، يعني أكبر من 2π"],[r"-\frac{5\pi}{3}+2\pi=\frac{\pi}{3}",""],[r"23\pi-22\pi=\pi","نطرح مضاعف زوجي لـ π"]]),
dict(q=r"Give two positive and two negative angles coterminal with $53^\circ$ and $\frac{\pi}{4}$", s=[[r"53^\circ+360^\circ=413^\circ,\quad 53^\circ+720^\circ=773^\circ","موجبة"],[r"53^\circ-360^\circ=-307^\circ,\quad 53^\circ-720^\circ=-667^\circ","سالبة"],[r"\frac{\pi}{4}+2\pi=\frac{9\pi}{4},\ \frac{\pi}{4}+4\pi=\frac{17\pi}{4}",""],[r"\frac{\pi}{4}-2\pi=-\frac{7\pi}{4},\ \frac{\pi}{4}-4\pi=-\frac{15\pi}{4}",""]]),
dict(q=r"Represent all coterminal angles of $60^\circ$ and of $\frac{3\pi}{5}$ in terms of $n$", s=[[r"60^\circ+n\cdot360^\circ",""],[r"\frac{3\pi}{5}+2\pi n",""]]),
dict(q=r"The angle $152^\circ$ is coterminal to which: $517^\circ$, $-208^\circ$, $852^\circ$, $1242^\circ$?", s=[[r"517^\circ-152^\circ=365^\circ","مو من مضاعفات 360 ✗"],[r"-208^\circ-152^\circ=-360^\circ","من مضاعفات 360 ✓"]], a=r"-208^\circ"),
dict(q=r"Are $-125^\circ$ and $595^\circ$ coterminal?", s=[[r"-125^\circ-595^\circ=-720^\circ","من مضاعفات 360"]], a=r"\text{Yes, they are coterminal}"),
dict(q=r"A circle has radius $16$ cm. Find the arc length for $\theta=\frac{7\pi}{8}$ and $\theta=135^\circ$", s=[[r"s=r\theta=(16)\left(\frac{7\pi}{8}\right)=14\pi\text{ cm}",""],[r"135^\circ=\frac{3\pi}{4}\Rightarrow s=(16)\left(\frac{3\pi}{4}\right)=12\pi\text{ cm}","حوّل للراديان أول"]]),
dict(q=r"A rope is wound around a drum of radius $4$ ft. How much rope is wound if the drum rotates $135^\circ$?", s=[[r"s=r\theta=(4)\left(\frac{3\pi}{4}\right)=3\pi\text{ ft}",""]]),
dict(q=r"Two gears: the smaller (radius $3.6$ in) drives the larger (radius $5.4$ in). If the smaller rotates $150^\circ$, how many degrees does the larger rotate?", s=[[r"s_L=s_s\Rightarrow r_L\theta_L=r_s\theta_s","لهم نفس طول القوس"],[r"150^\circ\times\frac{\pi}{180^\circ}=\frac{5\pi}{6}",""],[r"(5.4)\theta_L=(3.6)\left(\frac{5\pi}{6}\right)\Rightarrow\theta_L=\frac{5\pi}{9}\text{ rad}",""],[r"\frac{5\pi}{9}\times\frac{180^\circ}{\pi}=100^\circ",""]], a=r"100^\circ"),
dict(q=r"Find the radius of the larger wheel if the smaller wheel (radius $3$ in) rotates $120^\circ$ when the larger rotates $45^\circ$", s=[[r"r_s\theta_s=r_L\theta_L","نفس طول القوس"],[r"(3)\left(\frac{2\pi}{3}\right)=r\left(\frac{\pi}{4}\right)",""],[r"r=8\text{ in}",""]]),
dict(q=r"P is on a circle of radius $15$ in, rotating with angular speed $\frac{\pi}{12}$ rad/s. Find (a) the angle in $10$ s, (b) the distance traveled, (c) the linear speed", s=[[r"\theta=\omega t=\left(\frac{\pi}{12}\right)(10)=\frac{5\pi}{6}\text{ rad}","(a)"],[r"s=r\theta=(15)\left(\frac{5\pi}{6}\right)=12.5\pi\text{ in}","(b)"],[r"v=\frac{s}{t}=\frac{12.5\pi}{10}=1.25\pi\text{ in/s}","(c)"]]),
dict(q=r"A belt runs a pulley of radius $5$ in at $120$ rev/min. Find the angular speed in rad/s and the linear speed in in/s", s=[[r"\omega=120\frac{\text{rev}}{\text{min}}\cdot\frac{2\pi\text{ rad}}{1\text{ rev}}\cdot\frac{1\text{ min}}{60\text{ s}}=4\pi\text{ rad/s}",""],[r"v=r\omega=(5)(4\pi)=20\pi\text{ in/s}",""]]),
dict(q=r"Each tire of a car has radius $40$ cm and rotates at $500$ rev/min. Find the speed of the car in km/h", s=[[r"\omega=500\frac{\text{rev}}{\text{min}}\cdot\frac{2\pi\text{ rad}}{1\text{ rev}}\cdot\frac{60\text{ min}}{1\text{ hr}}=60000\pi\text{ rad/hr}",""],[r"v=r\omega=(40\text{ cm})(60000\pi)=2400000\pi\ \text{cm/hr}",""],[r"\div 100000 \Rightarrow v=24\pi\text{ km/hr}","1 km = 100000 cm"]]),
dict(q=r"Wheels of radius $30$ cm rotate at $250$ rev/min. Find the distance (km) in $30$ minutes", s=[[r"\omega=250\cdot2\pi=500\pi\text{ rad/min}",""],[r"v=r\omega=(30)(500\pi)=15000\pi\text{ cm/min}",""],[r"s=vt=(15000\pi)(30)\text{ cm}=4.5\pi\text{ km}",""]]),
dict(q=r"Two pulleys of radii $15$ cm and $8$ cm. The larger rotates $25$ times in $36$ seconds. Find the angular speed of each", s=[[r"\omega_L=\frac{25\text{ rev}}{36\text{ s}}\cdot2\pi=\frac{25\pi}{18}\text{ rad/s}",""],[r"v_L=v_s\Rightarrow r_L\omega_L=r_s\omega_s","نفس السرعة الخطية"],[r"(15)\left(\frac{25\pi}{18}\right)=(8)\omega_s\Rightarrow\omega_s=\frac{125\pi}{48}\text{ rad/s}",""]]),
],
mist=[
[r"s=r\theta \text{ with } \theta=135^\circ", r"s=r\theta \text{ with } \theta=\tfrac{3\pi}{4}", "قانون طول القوس يشتغل بالراديان بس، لازم تحوّل الدرجات أول."],
[r"517^\circ \text{ is coterminal with } 152^\circ", r"517^\circ-152^\circ=365^\circ \Rightarrow \text{not coterminal}", "الفرق لازم يكون من مضاعفات 360 بالضبط."],
],
diff=[["Linear speed vs angular speed", r"السرعة الخطية $v$ = المسافة على القوس ÷ الزمن (in/s, km/h). السرعة الزاوية $\omega$ = الزاوية ÷ الزمن (rad/s). والرابط بينهم $v=r\omega$."]],
qs=[]
))

L5.append(dict(s="5.2", ch=5, t="Trigonometry of Right Triangles", ar="حساب المثلثات في المثلث القائم",
ov=[
r"في المثلث القائم، لأي زاوية حادة $\theta$ عندنا ثلاث أضلاع: الوتر (Hypotenuse) وهو أطول ضلع مقابل للزاوية القائمة، والمقابل (Opposite) للزاوية $\theta$، والمجاور (Adjacent) لها. انتبه: الضلع المقابل لـ $\theta$ هو نفسه المجاور للزاوية الثانية $\alpha$.",
r"النسب المثلثية الست كلها قسمة ضلع على ضلع. والحلو إن المثلثات المتشابهة (Similar by AA) تعطي نفس النسب: مثلث $3$-$4$-$5$ ومثلث $30$-$40$-$50$ كلهم $\sin\theta=\frac{3}{5}$.",
r"عندنا زوايا خاصة لازم تحفظ قيمها: $30^\circ$ و $45^\circ$ و $60^\circ$. نطلعها من مثلثين: مثلث متساوي الأضلاع طول ضلعه $2$ نقسمه نصين (يطلع مثلث $30$-$60$-$90$ أضلاعه $1$ و $\sqrt3$ و $2$)، ومثلث قائم متساوي الساقين ساقه $1$ (زواياه $45$ ووتره $\sqrt2$).",
r"وآخر شي التطبيقات: زوايا الارتفاع والانخفاض (Elevation & Depression)."
],
key=[
["sin θ", r"\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}}", ""],
["cos θ", r"\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}}", ""],
["tan θ", r"\tan\theta=\frac{\text{opposite}}{\text{adjacent}}", ""],
["csc θ", r"\csc\theta=\frac{\text{hypotenuse}}{\text{opposite}}", "مقلوب sin"],
["sec θ", r"\sec\theta=\frac{\text{hypotenuse}}{\text{adjacent}}", "مقلوب cos"],
["cot θ", r"\cot\theta=\frac{\text{adjacent}}{\text{opposite}}", "مقلوب tan"],
["30°", r"\sin30^\circ=\tfrac12,\ \cos30^\circ=\tfrac{\sqrt3}{2},\ \tan30^\circ=\tfrac{1}{\sqrt3}", ""],
["45°", r"\sin45^\circ=\tfrac{1}{\sqrt2},\ \cos45^\circ=\tfrac{1}{\sqrt2},\ \tan45^\circ=1", ""],
["60°", r"\sin60^\circ=\tfrac{\sqrt3}{2},\ \cos60^\circ=\tfrac12,\ \tan60^\circ=\sqrt3", ""],
["Elevation = Depression", r"\text{angle of elevation} = \text{angle of depression}", "زوايا متبادلة (شكل Z)"],
],
table=True,
steps=[
r"ارسم المثلث وحدد الزاوية، بعدين سمِّ الأضلاع بالنسبة لها: مقابل، مجاور، وتر.",
r"إذا ناقصك ضلع طلّعه بفيثاغورس: $r=\sqrt{x^2+y^2}$.",
r"اختر النسبة اللي فيها الضلع المعلوم والمجهول، وحل المعادلة.",
r"في مسائل الارتفاع والانخفاض: ارسم الخط الأفقي، وتذكر إن زاوية الانخفاض من فوق = زاوية الارتفاع من تحت."
],
ex=[
dict(q=r"Find the six trigonometric ratios of $\theta$: adjacent $=3$, opposite $=2$", s=[[r"r=\sqrt{3^2+2^2}=\sqrt{13}","فيثاغورس"],[r"\sin\theta=\frac{2}{\sqrt{13}},\ \cos\theta=\frac{3}{\sqrt{13}},\ \tan\theta=\frac23",""],[r"\csc\theta=\frac{\sqrt{13}}{2},\ \sec\theta=\frac{\sqrt{13}}{3},\ \cot\theta=\frac32","مقلوباتها"]]),
dict(q=r"Find $x$: (1) hypotenuse $25$, angle $30^\circ$, $x$ opposite. (2) angle $30^\circ$, opposite $4$, adjacent $x$", s=[[r"\sin30^\circ=\frac{x}{25}\Rightarrow x=25\sin30^\circ","(1)"],[r"\tan30^\circ=\frac{4}{x}\Rightarrow x=\frac{4}{\tan30^\circ}=4\cot30^\circ","(2)"]]),
dict(q=r"Sketch a triangle with $\tan\theta=\frac56$ and find the other five ratios", s=[[r"\text{opp}=5,\ \text{adj}=6,\ r=\sqrt{61}",""],[r"\cot\theta=\frac65,\ \sin\theta=\frac{5}{\sqrt{61}},\ \csc\theta=\frac{\sqrt{61}}{5}",""],[r"\cos\theta=\frac{6}{\sqrt{61}},\ \sec\theta=\frac{\sqrt{61}}{6}",""]]),
dict(q=r"Sketch a triangle with $\csc\theta=3$ and find the other five ratios", s=[[r"\csc\theta=\frac31=\frac{\text{hyp}}{\text{opp}}",""],[r"x=\sqrt{9-1}=\sqrt8=2\sqrt2","المجاور"],[r"\sin\theta=\frac13,\ \cos\theta=\frac{2\sqrt2}{3},\ \sec\theta=\frac{3}{2\sqrt2}",""],[r"\tan\theta=\frac{1}{2\sqrt2},\ \cot\theta=2\sqrt2",""]]),
dict(q=r"Find: $\cot30^\circ$, $\csc45^\circ$, $\sec60^\circ$, $\cot45^\circ$", s=[[r"\cot30^\circ=\sqrt3,\quad \csc45^\circ=\sqrt2",""],[r"\sec60^\circ=2,\quad \cot45^\circ=1",""]]),
dict(q=r"Find the exact values: right triangle with $60^\circ$, opposite side $7$, adjacent $m$, hypotenuse $a$; then a $45^\circ$ triangle with legs $a$, $n$ and hypotenuse $q$", s=[[r"\tan60^\circ=\frac7m=\sqrt3\Rightarrow m=\frac{7}{\sqrt3}=\frac{7\sqrt3}{3}",""],[r"\sin60^\circ=\frac7a\Rightarrow\frac{\sqrt3}{2}=\frac7a\Rightarrow a=\frac{14\sqrt3}{3}",""],[r"n=a=\frac{14\sqrt3}{3}","مثلث 45 متساوي الساقين"],[r"\sin45^\circ=\frac aq\Rightarrow q=\frac{14\sqrt6}{3}",""]]),
dict(q=r"Height $85$, angles $60^\circ$ and $30^\circ$ from the base. Find $z$, $y$ and $x=z-y$", s=[[r"\tan30^\circ=\frac{85}{z}=\frac{1}{\sqrt3}\Rightarrow z=85\sqrt3",""],[r"\tan60^\circ=\frac{85}{y}=\sqrt3\Rightarrow y=\frac{85\sqrt3}{3}",""],[r"x=85\sqrt3-\frac{85\sqrt3}{3}=85\sqrt3\left(1-\frac13\right)=\frac{170\sqrt3}{3}",""]]),
dict(q=r"An airplane flies $6000$ ft above ground. The angle of depression to the base of a tree is $\theta$ with $\sin\theta=\frac{5}{13}$. How far horizontally must it move to be directly over the tree?", s=[[r"\sin\theta=\frac{5}{13}\Rightarrow \text{triangle } 5,12,13\Rightarrow\tan\theta=\frac{5}{12}",""],[r"\tan\theta=\frac{6000}{x}\Rightarrow\frac{5}{12}=\frac{6000}{x}",""],[r"x=\frac{(12)(6000)}{5}=14400\text{ ft}",""]]),
dict(q=r"From the top of a $28$ m building, the angle of elevation to the top of a taller building is $45^\circ$ and the angle of depression to its bottom is $30^\circ$. Find the height of the taller building", s=[[r"\tan30^\circ=\frac{28}{x}=\frac{1}{\sqrt3}\Rightarrow x=28\sqrt3","المسافة بين المبنيين"],[r"h=x=28\sqrt3","زاوية 45 تعني الضلعين متساويين"],[r"\text{height}=28+28\sqrt3=28(1+\sqrt3)",""]]),
dict(q=r"A $6$ m ladder makes $45^\circ$ with the ground. Its foot is moved closer and the angle becomes $60^\circ$. Find the exact distance moved by the top of the ladder", s=[[r"\sin45^\circ=\frac y6\Rightarrow y=\frac{6}{\sqrt2}=3\sqrt2",""],[r"\sin60^\circ=\frac z6=\frac{\sqrt3}{2}\Rightarrow z=3\sqrt3",""],[r"x=z-y=3\sqrt3-3\sqrt2",""]]),
],
mist=[
[r"\text{opposite to }\theta = \text{opposite to }\alpha", r"\text{opposite to }\theta = \text{adjacent to }\alpha", "المقابل والمجاور يتغيرون حسب الزاوية اللي تشتغل عليها."],
],
diff=[["Elevation vs depression", r"زاوية الارتفاع تقيسها من الخط الأفقي لفوق، وزاوية الانخفاض من الخط الأفقي لتحت. وفي الرسمة يطلعون متساويين لأنهم متبادلين."]],
qs=[dict(q=r"Maria finds the angle of elevation to the top of a building is $60^\circ$. She walks back $20$ ft and the angle becomes $45^\circ$. Find the height of the building.", o=[], a=None)]
))

L5.append(dict(s="5.3", ch=5, t="Trigonometric Functions of Angles", ar="الدوال المثلثية لأي زاوية",
ov=[
r"قبل كنا نشتغل على زوايا حادة داخل مثلث قائم. الحين نعمم لأي زاوية: نحط الزاوية $\theta$ في الوضع القياسي، وناخذ أي نقطة $P(x,y)$ على الضلع النهائي، ونحسب بعدها عن الأصل $r=\sqrt{x^2+y^2}$. بعدين نعرّف الدوال بـ $x$ و $y$ و $r$.",
r"القيم ما تعتمد على النقطة اللي تختارها، لأن أي نقطتين على نفس الضلع يكونون مثلثات متشابهة.",
r"الإشارة تعتمد على الربع: في الربع الأول كلهم موجبين، الثاني sin و csc بس، الثالث tan و cot بس، الرابع cos و sec بس. احفظها بـ All Students Take Calculus (A S T C).",
r"عشان تحسب دالة لزاوية كبيرة: تطلع الزاوية المرجعية $\theta'$ (الزاوية الحادة بين الضلع النهائي ومحور $x$)، تحسب الدالة لها، وتحط الإشارة حسب الربع: $\sin\theta=(\text{sign})\sin\theta'$."
],
key=[
["Definition", r"\sin\theta=\frac yr,\ \cos\theta=\frac xr,\ \tan\theta=\frac yx", r"r=\sqrt{x^2+y^2}"],
["Reciprocals", r"\csc\theta=\frac ry,\ \sec\theta=\frac rx,\ \cot\theta=\frac xy", ""],
["Signs (ASTC)", r"\text{I: All},\ \text{II: }\sin,\csc,\ \text{III: }\tan,\cot,\ \text{IV: }\cos,\sec", "All Students Take Calculus"],
["Reference angle QI", r"\theta'=\theta", ""],
["Reference angle QII", r"\theta'=180^\circ-\theta=\pi-\theta", ""],
["Reference angle QIII", r"\theta'=\theta-180^\circ=\theta-\pi", ""],
["Reference angle QIV", r"\theta'=360^\circ-\theta=2\pi-\theta", ""],
["Value at any angle", r"\sin\theta=(\text{sign})\sin\theta'", "الإشارة من الربع"],
["Reciprocal identities", r"\csc\theta=\frac{1}{\sin\theta},\ \sec\theta=\frac{1}{\cos\theta},\ \cot\theta=\frac{1}{\tan\theta}", ""],
["Quotient identities", r"\tan\theta=\frac{\sin\theta}{\cos\theta},\ \cot\theta=\frac{\cos\theta}{\sin\theta}", ""],
["Pythagorean identities", r"\sin^2\theta+\cos^2\theta=1,\ \tan^2\theta+1=\sec^2\theta,\ 1+\cot^2\theta=\csc^2\theta", ""],
["Cofunctions", r"\sin A=\cos(90^\circ-A),\ \tan A=\cot(90^\circ-A),\ \sec A=\csc(90^\circ-A)", "وبالعكس"],
],
steps=[
r"إذا الزاوية أكبر من $360^\circ$ (أو $2\pi$) أو سالبة: طلّع زاوية Coterminal بين $0$ و $360^\circ$.",
r"حدد الربع. حيلة من الملف للراديان: الزوايا اللي شكلها $\frac{(n-1)\pi}{n}$ في الربع الثاني (مثل $\frac{2\pi}{3},\frac{3\pi}{4},\frac{5\pi}{6}$)، و $\frac{(n+1)\pi}{n}$ في الثالث (مثل $\frac{7\pi}{6},\frac{5\pi}{4},\frac{4\pi}{3}$)، و $\frac{(2n-1)\pi}{n}$ في الرابع (مثل $\frac{5\pi}{3},\frac{7\pi}{4},\frac{11\pi}{6}$).",
r"طلّع الزاوية المرجعية $\theta'$ حسب الربع (لازم تكون بين $0$ و $90^\circ$).",
r"احسب قيمة الدالة للزاوية المرجعية وحط الإشارة حسب ASTC."
],
ex=[
dict(q=r"Identify the quadrant: (1) $\tan\theta>0,\ \csc\theta>0$ (2) $\sin\theta>0,\ \sec\theta<0$", s=[[r"\tan>0:\ \text{I, III};\quad\csc>0:\ \text{I, II}\Rightarrow\text{QI}",""],[r"\sin>0:\ \text{I, II};\quad\sec<0:\ \text{II, III}\Rightarrow\text{QII}",""]]),
dict(q=r"Determine the sign of $\cos120^\circ$, $\tan260^\circ$, $\sec\frac{3\pi}{4}$, $\cot\frac{10\pi}{3}$", s=[[r"\cos120^\circ:\ \text{QII}\Rightarrow -",""],[r"\tan260^\circ:\ \text{QIII}\Rightarrow +",""],[r"\frac\pi2<\frac{3\pi}{4}<\pi:\ \text{QII}\Rightarrow\sec\ -",""],[r"\frac{10\pi}{3}-2\pi=\frac{4\pi}{3},\ \pi<\frac{4\pi}{3}<\frac{3\pi}{2}:\ \text{QIII}\Rightarrow\cot\ +",""]]),
dict(q=r"Find the reference angle for $294^\circ$, $883^\circ$, $\frac{8\pi}{5}$, $\frac{23\pi}{7}$", s=[[r"294^\circ\ (\text{QIV}):\ 360^\circ-294^\circ=66^\circ",""],[r"883^\circ-720^\circ=163^\circ\ (\text{QII}):\ 180^\circ-163^\circ=17^\circ",""],[r"\frac{8\pi}{5}=1.6\pi\ (\text{QIV}):\ 2\pi-\frac{8\pi}{5}=\frac{2\pi}{5}",""],[r"\frac{23\pi}{7}-2\pi=\frac{9\pi}{7}\ (\text{QIII}):\ \frac{9\pi}{7}-\pi=\frac{2\pi}{7}",""]]),
dict(q=r"Find the exact value of $\sin120^\circ$, $\tan675^\circ$, $\cos\frac{5\pi}{4}$", s=[[r"\sin120^\circ=(+)\sin(180^\circ-120^\circ)=\sin60^\circ=\frac{\sqrt3}{2}","QII: sin موجب"],[r"\tan675^\circ=\tan(675^\circ-360^\circ)=\tan315^\circ",""],[r"=(-)\tan(360^\circ-315^\circ)=-\tan45^\circ=-1","QIV: tan سالب"],[r"\cos\frac{5\pi}{4}=(-)\cos\frac\pi4=-\frac{\sqrt2}{2}","QIII: cos سالب"]]),
dict(q=r"If $u=\sin780^\circ$ and $v=\cot(-950^\circ)+\tan220^\circ$, then $4(u^2+v)=$ ?", s=[[r"u=\sin(780^\circ-720^\circ)=\sin60^\circ=\frac{\sqrt3}{2}",""],[r"v=\cot(-950^\circ+1080^\circ)+(+)\tan(220^\circ-180^\circ)=\cot130^\circ+\tan40^\circ",""],[r"=-\cot50^\circ+\tan40^\circ=-\tan(90^\circ-50^\circ)+\tan40^\circ=0","cofunction"],[r"4(u^2+v)=4\left(\frac34+0\right)=3",""]], a=r"3"),
dict(q=r"If $\cos\theta=v$ and $\theta$ is in the 3rd quadrant, find $\tan\theta$", s=[[r"\cos\theta=\frac v1\Rightarrow \text{hyp}=1,\ \text{adj}=v",""],[r"\text{opp}=-\sqrt{1-v^2}","في الربع الثالث y سالبة"],[r"\tan\theta=\frac{-\sqrt{1-v^2}}{v}",""]]),
],
mist=[
[r"883^\circ\Rightarrow 180^\circ-883^\circ", r"883^\circ-720^\circ=163^\circ\Rightarrow 180^\circ-163^\circ=17^\circ", "إذا الزاوية أكبر من 360 طلّع لها Coterminal أول، بعدين حدد الربع والزاوية المرجعية."],
[r"\theta'=70^\circ \text{ measured from the } y\text{-axis}", r"\theta' \text{ is measured from the } x\text{-axis},\ 0<\theta'<90^\circ", "الزاوية المرجعية دايم حادة وتنقاس من محور x."],
],
diff=[["Reference angle vs coterminal angle", r"Coterminal = زاوية لها نفس الضلع النهائي (تختلف بمضاعفات $360^\circ$). Reference = الزاوية الحادة بين الضلع النهائي ومحور $x$."]],
qs=[
dict(q=r"In the figure, $\sin\alpha=-\frac45$ and the point $(-6,t)$ is on the terminal side. Then $t=$", o=[r"-8",r"-6",r"-4",r"-3",r"-2"], a=None),
dict(q=r"If the terminal side of $\theta$ in standard position is defined by $x+2y=0,\ x\ge0$, then $5\sin\theta\cos\theta=$", o=[r"-2",r"-5",r"2",r"5",r"1"], a=None),
dict(q=r"If the terminal side of $\theta$ lies in Quadrant III and is parallel to the line $4y-2x-1=0$, then $\sqrt5\cos\theta=$", o=[r"-2",r"-1",r"3",r"-3",r"5"], a=None),
dict(q=r"Find the five remaining trigonometric functions of $\theta$ if $\cot\theta=\frac{\sqrt3}{8}$ and $\theta$ is in the 3rd quadrant", o=[], a=None),
dict(q=r"Find the five remaining trigonometric functions of $\theta$ if $\csc\theta=-4$ and $\cos\theta>0$", o=[], a=None),
dict(q=r"Let $\theta$ be an acute angle satisfying $3\sin\theta=4\cos\theta$. Find $\csc\theta-\sec\theta$", o=[], a=None),
dict(q=r"Write in terms of its cofunction: $\sin9^\circ$, $\cot70^\circ$, $\csc\frac\pi4$, $\cos(\alpha+20^\circ)$. Simplify $\cot36^\circ-\tan54^\circ$", o=[], a=None),
]
))
