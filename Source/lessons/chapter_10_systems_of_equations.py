L10 = []

L10.append(dict(s=r"10.1", ch=10, t=r"Systems of Linear Equations in Two Variables", ar=r"أنظمة المعادلات الخطية بمتغيرين",
ov=[
  r"مجموعة معادلات اسمها نظام (System)، والحل لازم يحقق كل المعادلات مع بعض. وإذا كل معادلة خطية فهو نظام خطي.",
  r"لو رسمت المعادلتين خطين، عندك ثلاث حالات: يتقاطعون في نقطة (حل واحد)، متوازيين (ما فيه حل)، أو نفس الخط (عدد لا نهائي من الحلول).",
  r"وعندنا طريقتين للحل: التعويض (Substitution) والحذف (Elimination). وفي الحذف، النتيجة الأخيرة تفضح الحالة: لو طلع $0=$ عدد غير صفر فما فيه حل، ولو طلع $0=0$ فالحلول لا نهائية.",
],
key=[
  [r"One solution", r"(\text{nonzero})\,y=\text{any real number}", r"consistent · independent"],
  [r"No solution", r"0=\text{nonzero}", r"inconsistent"],
  [r"Infinitely many", r"0=0", r"consistent · dependent"],
  [r"Writing infinite solutions", r"S.S.=\{(x,\ 3x-8),\ x\in\mathbb R\}", r"حل لـ x أو y في وحدة من المعادلات"],
  [r"Reciprocal substitution", r"\text{let }\tfrac1x=u,\ \tfrac1y=v", r""],
],
steps=[
  r"Substitution 1: اختر معادلة وحل لـ $x$ أو $y$.",
  r"Substitution 2: عوّض الناتج في المعادلة اللي ما استخدمتها.",
  r"Substitution 3: عوّض القيمة اللي طلعت في المعادلة من الخطوة الأولى.",
  r"Elimination 1: رتّب المعادلتين: $x$ تحت $x$، و $y$ تحت $y$، والثابت تحت الثابت.",
  r"Elimination 2: اختر متغير تحذفه، ولازم معاملاته في المعادلتين نفس القيمة بإشارة معاكسة (اضرب إذا يحتاج).",
  r"Elimination 3: اجمع المعادلتين.",
  r"Elimination 4: عوّض القيمة في وحدة من المعادلات الأصلية عشان تطلع المتغير الثاني.",
],
ex=[
  dict(q=r"Solve $4x-3y=14,\ x-2y=1$ by substitution and by elimination", s=[
    [
      r"x=1+2y\Rightarrow4(1+2y)-3y=14\Rightarrow5y=10\Rightarrow y=2",
      r"تعويض",
    ],
    [r"x=1+2(2)=5", r"نعوّض y = 2"],
    [
      r"-4x+8y=-4\ (\times(-4))\ +\ 4x-3y=14\Rightarrow5y=10\Rightarrow y=2",
      r"حذف",
    ],
    [r"x-2(2)=1\Rightarrow x=5", r"نعوّض y = 2 في وحدة من المعادلات"],
  ], a=r"S.S.=\{(5,2)\}"),
  dict(q=r"Solve $7x+3y=-5,\ -14x-6y=-10$", s=[
    [r"14x+6y=-10\ (\times2)", r"نضرب الأولى في 2 عشان نحذف"],
    [r"\text{add: }0=-20\ \text{False}", r"نجمع: x و y راحوا، والجملة خطأ"],
  ], a=r"\text{No solution}"),
  dict(q=r"Solve $-9x+3y=-24,\ 3x-y=8$", s=[
    [r"9x-3y=24\ (\times3)\Rightarrow\text{add: }0=0\ \text{True}", r"لا نهائي"],
    [r"y=3x-8\Rightarrow S.S.=\{(x,3x-8),\ x\in\mathbb R\}", r"نحل الثانية لـ y"],
    [r"x=0\to(0,-8),\ x=1\to(1,-5),\ x=2\to(2,-2)", r"أمثلة على حلول"],
    [
      r"\text{or }S.S.=\left\{\left(\tfrac{y+8}3,\ y\right);\ y\in\mathbb R\right\}",
      r"أو نحلها لـ x",
    ],
  ]),
  dict(q=r"Solve $\frac1x+\frac1y=\frac{16}5,\ \frac5x+\frac4y=5$", s=[
    [r"u=\tfrac1x,\ v=\tfrac1y:\ u+v=\tfrac{16}5,\ 5u+4v=5", r""],
    [r"-5u-5v=-16\ +\ 5u+4v=5\Rightarrow-v=-11\Rightarrow v=11", r""],
    [r"5u+44=5\Rightarrow u=-\tfrac{39}5", r""],
    [r"x=\tfrac1u=-\tfrac5{39},\quad y=\tfrac1v=\tfrac1{11}", r""],
  ]),
  dict(q=r"If $(2,-1)$ is a solution of $ax-by=12,\ bx+ay=-1$, find $a+b$", s=[
    [r"2a+b=12,\quad-a+2b=-1", r""],
    [r"2a+b=12\ +\ -2a+4b=-2\Rightarrow5b=10\Rightarrow b=2", r""],
    [r"-a+4=-1\Rightarrow a=5", r""],
  ], a=r"a+b=7"),
  dict(q=r"If $\frac34x+\frac k3y=2,\ \frac12x+\frac29y=\frac43$ is dependent, find $k$", s=[
    [
      r"\left(-\tfrac32\right)\times\text{eq 2: }-\tfrac34x-\tfrac13y=-2",
      r"",
    ],
    [
      r"\text{add: }\tfrac k3y-\tfrac13y=0\Rightarrow\tfrac y3(k-1)=0",
      r"لازم 0 = 0",
    ],
    [r"k=1", r""],
  ]),
  dict(q=r"Find all values of $k$ for which $3x+ky=11,\ 2x+4y=9$ has a unique solution", s=[
    [r"6x+2ky=22\ +\ -6x-12y=-27\Rightarrow2ky-12y=-5", r"نضرب الأولى في 2 والثانية في −3 ونجمع"],
    [r"2y(k-6)=-5\Rightarrow k\ne6", r"حل وحيد إذا معامل y مو صفر"],
  ], a=r"k\in(-\infty,6)\cup(6,\infty)"),
  dict(q=r"If $(a,b)$ is the solution of $\frac{2x-1}3+\frac{y+2}4=4,\ \frac{x+3}2-\frac{x-y}3=3$, find $a-b$", s=[
    [r"\times12:\ 8x+3y=46;\quad\times6:\ x+2y=9", r""],
    [r"8x+3y=46\ +\ -8x-16y=-72\Rightarrow-13y=-26\Rightarrow y=2", r""],
    [r"x+4=9\Rightarrow x=5", r""],
  ], a=r"a-b=3"),
],
mist=[
  [r"0=-20\Rightarrow\text{infinitely many}", r"0=-20\Rightarrow\text{no solution}", r"0 = عدد غير صفر يعني ما فيه حل. 0 = 0 هي اللي تعني لا نهائي."],
],
diff=[
  [
    r"Consistent vs dependent",
    r"Consistent = له حل (واحد أو لا نهائي). Inconsistent = ما له حل. Dependent = حلول لا نهائية (نفس الخط). Independent = حل واحد.",
  ],
]))

L10.append(dict(s=r"10.4", ch=10, t=r"Systems of Nonlinear Equations", ar=r"أنظمة المعادلات غير الخطية",
ov=[
  r"هنا وحدة من المعادلات على الأقل مو خطية (فيها تربيع مثلًا). الفكرة نفسها: تعويض أو حذف، بس تختار الطريقة حسب شكل المعادلات.",
  r"إذا وحدة خطية: حلها لـ $x$ أو $y$ وعوّض في الثانية. إذا المتغيرين مربعين في المعادلتين: الحذف أسهل. وإذا فيه حد $xy$: يا تحذف حدين، يا تحذف الثابت.",
  r"وممكن تطلع حلول غير حقيقية (أعداد مركبة)، والرسم يوضح عدد نقاط التقاطع الحقيقية.",
],
key=[
  [
    r"One linear equation",
    r"\text{solve the linear one for }x\text{ or }y\text{, substitute}",
    r"",
  ],
  [r"Squares in both", r"x^2,\ y^2\text{ in both}\Rightarrow\text{elimination}", r""],
  [r"xy term", r"\text{eliminate two terms, or eliminate the constant}", r""],
  [r"After factoring", r"(x-2y)(x-3y)=0\Rightarrow x=2y\text{ or }x=3y", r"عوّض كل حالة"],
],
steps=[
  r"شوف شكل المعادلتين وحدد الطريقة (تعويض، حذف، أو الاثنين).",
  r"إذا فيه $xy$: جرّب تحذف حدين (تجمع أو تطرح)، وإذا ما ينفع احذف الثابت (أو استغل إن الثابت صفر أصلًا) وحلّل.",
  r"بعد ما تطلع قيم متغير: عوّضها في المعادلة اللي تعطي أقل عدد قيم للمتغير الثاني.",
  r"اكتب مجموعة الحل كأزواج مرتبة، وشيل غير الحقيقية إذا السؤال يطلب الحقيقية بس.",
],
g=[
  dict(t=r"x² + y = 6 and x − y = −4", f=[
    [r"6-x*x", r"y = 6 − x²"],
    [r"x+4", r"y = x + 4"],
  ], x=[-4, 3], y=[-2, 8], raw=True),
],
ex=[
  dict(q=r"Solve $x^2+y=6,\ x-y=-4$", s=[
    [r"y=x+4", r"من الخطية"],
    [r"x^2+(x+4)=6\Rightarrow x^2+x-2=0\Rightarrow(x+2)(x-1)=0", r"نعوّض y في الأولى ونحلل"],
    [r"x=-2\Rightarrow y=2;\quad x=1\Rightarrow y=5", r"نعوّض كل x في y = x + 4"],
  ], a=r"\{(-2,2),(1,5)\}"),
  dict(q=r"Solve $x^2+y^2=9,\ 9x^2+4y^2=36$", s=[
    [
      r"-4x^2-4y^2=-36\ +\ 9x^2+4y^2=36\Rightarrow5x^2=0\Rightarrow x=0",
      r"حذف",
    ],
    [r"0^2+y^2=9\Rightarrow y=\pm3", r"نعوّض x = 0 في الأولى"],
  ], a=r"\{(0,-3),(0,3)\}"),
  dict(q=r"Solve $x^2+xy+y^2=21,\ x^2-xy+y^2=9$", s=[
    [r"\text{eq1}-\text{eq2}:\ 2xy=12\Rightarrow y=\frac6x", r"نطرح عشان تروح x² و y²"],
    [
      r"x^2-x\cdot\tfrac6x+\left(\tfrac6x\right)^2=9\ (\times x^2)\Rightarrow x^4-15x^2+36=0",
      r"نعوّض y = 6/x في الثانية ونضرب في x²",
    ],
    [r"(x^2-3)(x^2-12)=0\Rightarrow x=\pm\sqrt3,\ \pm2\sqrt3", r"تربيعية في x² نحللها"],
    [
      r"y=\tfrac6x:\ \begin{gathered}(\sqrt3,2\sqrt3),(-\sqrt3,-2\sqrt3),\\(2\sqrt3,\sqrt3),(-2\sqrt3,-\sqrt3)\end{gathered}",
      r"نطلّع y لكل x",
    ],
  ]),
  dict(q=r"Find the number of solutions of $3x^2+2xy+y^2=4,\ 4x^2+xy+y^2=4$", s=[
    [r"\text{eq2}-\text{eq1}:\ x^2-xy=0\Rightarrow x(x-y)=0", r"حذفنا حدين"],
    [r"x=0\Rightarrow y^2=4\Rightarrow(0,\pm2)", r""],
    [
      r"x=y\Rightarrow6y^2=4\Rightarrow y=\pm\tfrac{\sqrt6}3\Rightarrow\left(\tfrac{\sqrt6}3,\tfrac{\sqrt6}3\right),\left(-\tfrac{\sqrt6}3,-\tfrac{\sqrt6}3\right)",
      r"",
    ],
  ], a=r"4\text{ solutions}"),
  dict(q=r"If $(a,b),(c,d)$ are the real solutions of $x^2-3xy+y^2=4,\ x^2-5xy+6y^2=0$, find $ac+bd$", s=[
    [r"(x-2y)(x-3y)=0", r"الثابت أصلًا صفر"],
    [r"x=2y:\ -y^2=4\Rightarrow y=\pm2i\ (\text{nonreal})", r""],
    [r"x=3y:\ y^2=4\Rightarrow(6,2),(-6,-2)", r""],
    [r"ac+bd=(6)(-6)+(2)(-2)=-40", r""],
  ]),
  dict(q=r"Solve $\frac4{x^2}+\frac6{y^4}=\frac72,\ \frac1{x^2}-\frac2{y^4}=0$", s=[
    [
      r"\tfrac3{x^2}-\tfrac6{y^4}=0\ (\times3)\Rightarrow\text{add: }\tfrac7{x^2}=\tfrac72\Rightarrow x=\pm\sqrt2",
      r"",
    ],
    [
      r"\tfrac12=\tfrac2{y^4}\Rightarrow y^4=4\Rightarrow(y^2+2)(y^2-2)=0",
      r"",
    ],
    [r"y=\pm\sqrt2\,i\ \text{or}\ y=\pm\sqrt2", r"8 أزواج مع x = ±√2"],
  ]),
  dict(q=r"Solve $x+\sqrt y=0,\ y^2-4x^2=12$", s=[
    [r"x=-\sqrt y\Rightarrow y^2-4y-12=0\Rightarrow(y-6)(y+2)=0", r""],
    [
      r"y=6\Rightarrow x=-\sqrt6;\quad y=-2\Rightarrow x=-\sqrt{-2}=-\sqrt2\,i",
      r"",
    ],
  ], a=r"\{(-\sqrt6,6),(-\sqrt2\,i,-2)\}"),
  dict(q=r"Find the points of intersection of the circle $x^2+y^2-2x=1$ and the line $2x+y=5$", s=[
    [r"y=5-2x\Rightarrow x^2+(5-2x)^2-2x=1", r"نحل الخطية لـ y ونعوّض في الدائرة"],
    [r"5x^2-22x+24=0\Rightarrow(x-2)(5x-12)=0", r"نفك ونجمع ونحلل"],
    [r"x=2\Rightarrow y=1;\quad x=\tfrac{12}5\Rightarrow y=\tfrac15", r"نعوّض كل x في y = 5 − 2x"],
  ], a=r"\left\{(2,1),\left(\tfrac{12}5,\tfrac15\right)\right\}"),
],
mist=[
  [r"\text{keep }y=\pm2i\text{ when asked for real solutions}", r"\text{reject nonreal values}", r"لو السؤال يطلب الحلول الحقيقية بس، شيل أي قيمة فيها i."],
],
diff=[
  [
    r"Which method?",
    r"خطية + غير خطية ← تعويض. مربعات في الثنتين ← حذف. فيه $xy$ ← احذف حدين أو احذف الثابت وحلّل.",
  ],
]))
