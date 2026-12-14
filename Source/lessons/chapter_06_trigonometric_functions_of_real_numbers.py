L6 = []

L6.append(dict(s=r"6.2", ch=6, t=r"Trigonometric Functions of Real Numbers", ar=r"الدوال المثلثية للأعداد الحقيقية",
ov=[
  r"هنا نستخدم دائرة الوحدة (Unit circle): دائرة مركزها $(0,0)$ ونصف قطرها $1$. بما إن $r=1$ يصير $\sin\theta=y$ و $\cos\theta=x$ مباشرة، يعني إحداثيات النقطة على الدائرة هي $(\cos\theta,\sin\theta)$.",
  r"الزوايا الربعية تطلع قيمها من النقاط على المحاور: عند $0$ النقطة $(1,0)$، عند $\frac\pi2$ النقطة $(0,1)$، عند $\pi$ النقطة $(-1,0)$، وعند $\frac{3\pi}{2}$ النقطة $(0,-1)$.",
  r"مهم: إذا ما انذكرت وحدة الزاوية، فهي بالراديان.",
],
key=[
  [r"Unit circle point", r"(x,y)=(\cos t,\sin t)", r"r = 1"],
  [r"Quadrantal values", r"\cos0=1,\ \sin0=0,\ \cos90^\circ=0,\ \sin90^\circ=1", r""],
  [r"Domain of sin, cos", r"\text{All real numbers}", r""],
  [r"Domain of tan, sec", r"x\ne\frac\pi2+n\pi=(2n+1)\frac\pi2", r"لأن cos = 0 هناك"],
  [r"Domain of cot, csc", r"x\ne n\pi", r"لأن sin = 0 هناك"],
  [r"Even / odd test", r"f(-x)=f(x)\ \text{even},\quad f(-x)=-f(x)\ \text{odd}", r""],
  [r"Even functions", r"\cos(-t)=\cos t,\ \sec(-t)=\sec t", r""],
  [
    r"Odd functions",
    r"\sin(-t)=-\sin t,\ \tan(-t)=-\tan t,\ \csc(-t)=-\csc t,\ \cot(-t)=-\cot t",
    r"",
  ],
],
steps=[
  r"Find the reference number: طلّع العدد المرجعي $\bar t$ (نفس فكرة الزاوية المرجعية في درس 5.3).",
  r"Find the sign: حدد إشارة الدالة من الربع اللي فيه النقطة النهائية.",
  r"Find the value: القيمة نفس قيمة الدالة عند $\bar t$، بس مع الإشارة.",
],
ex=[
  dict(q=r"Find the exact value of $\sin\frac{3\pi}{2}$ and $\sin(-3\pi)$", s=[
    [r"\sin\frac{3\pi}{2}=-1", r"النقطة (0,-1)"],
    [r"\sin(-3\pi)=\sin(-3\pi+4\pi)=\sin\pi=0", r""],
  ]),
  dict(q=r"The terminal point $P\left(-\frac35,-\frac45\right)$ is given. Find $\sin t,\ \cos t,\ \tan t$", s=[
    [r"r=\sqrt{x^2+y^2}=1", r"النقطة على دائرة الوحدة، فـ r = 1"],
    [
      r"\sin t=-\frac45,\quad\cos t=-\frac35,\quad\tan t=\frac yx=\frac43",
      r"sin = y و cos = x",
    ],
  ]),
  dict(q=r"If $(-3,4)$ lies on the terminal side of $\theta$, find $\sin(-\theta)+\sec(-\theta)$", s=[
    [r"r=5,\ \sin\theta=\frac45,\ \cos\theta=-\frac35", r"r = √(9 + 16) = 5، والنقطة في الربع الثاني"],
    [r"\sin(-\theta)=-\sin\theta=-\frac45", r"sin فردية"],
    [r"\sec(-\theta)=\sec\theta=-\frac53", r"sec زوجية"],
    [
      r"-\frac45+\left(-\frac53\right)=\frac{-12-25}{15}=-\frac{37}{15}",
      r"نوحّد المقامات ونجمع",
    ],
  ]),
  dict(q=r"Even, odd, or neither: $x^2\sin x$, $\sin x\cos x$, $|x|\cos x$, $x^3+\cos x$", s=[
    [r"x^2\sin x:\ \text{odd}", r"زوجي × فردي = فردي"],
    [r"\sin x\cos x:\ \text{odd}", r"فردية × زوجية = فردية"],
    [r"|x|\cos x:\ \text{even}", r"زوجية × زوجية = زوجية"],
    [
      r"f(-x)=-x^3+\cos x\ne f(x),\ \ne -f(x)\Rightarrow\text{neither}",
      r"ما تساوي f(x) ولا −f(x)",
    ],
  ]),
  dict(q=r"Write $\tan^2t$ in terms of $\sin t$, and $\sec^2t\sin^2t$ in terms of $\cos t$", s=[
    [r"\tan^2t=\frac{\sin^2t}{\cos^2t}=\frac{\sin^2t}{1-\sin^2t}", r"tan = sin ÷ cos، و cos²t = 1 − sin²t"],
    [
      r"\sec^2t\sin^2t=\frac{1}{\cos^2t}\sin^2t=\tan^2t=\frac{1-\cos^2t}{\cos^2t}",
      r"sec = 1 ÷ cos، و sin²t = 1 − cos²t",
    ],
  ]),
],
mist=[
  [r"f(x)=\sin(\cos x)\ \text{is odd}", r"f(-x)=\sin(\cos(-x))=\sin(\cos x)=f(x)\Rightarrow\text{even}", r"الدالة الداخلية cos زوجية، فالتركيب كله يطلع زوجي."],
],
diff=[
  [
    r"θ and −θ",
    r"$\theta$ و $-\theta$ انعكاس لبعض حول محور $x$. عشان كذا $\cos$ ما تتغير (x نفسه) و $\sin$ تتغير إشارتها (y ينقلب).",
  ],
]))

L6.append(dict(s=r"6.3", ch=6, t=r"Trigonometric Graphs", ar=r"رسم sin و cos وتحويلاتها",
ov=[
  r"الدالة الدورية (Periodic) تكرر نفسها: $f(x)=f(x+np)$. أصغر $p$ موجب هو الدورة (Period).",
  r"$\sin x$ و $\cos x$ مجالهم كل الأعداد ومداهم $[-1,1]$ ودورتهم $2\pi$. $\sin$ فردية ومتماثلة حول الأصل وأصفارها $n\pi$، و $\cos$ زوجية ومتماثلة حول محور $y$ وأصفارها $(2n+1)\frac\pi2$.",
  r"لما يصير عندك $y=a\sin(bx+c)+d$: الـ $a$ تتحكم بالسعة (Amplitude) وهي نص المسافة بين القمة والقاع $=|a|$، والـ $b$ تتحكم بالدورة $\frac{2\pi}{|b|}$، والـ $c$ تسوي إزاحة أفقية (Phase shift) $=-\frac cb$، والـ $d$ إزاحة رأسية.",
  r"وإذا $a$ سالبة، الرسمة تنعكس حول محور $x$.",
],
key=[
  [r"Periodic function", r"f(x)=f(x+np)", r"أصغر p = الدورة"],
  [r"sin x", r"D=(-\infty,\infty),\ R=[-1,1],\ \text{period }2\pi", r"x\text{-int: } n\pi"],
  [r"cos x", r"D=(-\infty,\infty),\ R=[-1,1],\ \text{period }2\pi", r"x\text{-int: } (2n+1)\frac\pi2"],
  [r"Amplitude", r"|a|", r"نص المسافة بين max و min"],
  [r"Period", r"\frac{2\pi}{|b|}", r""],
  [r"Phase shift", r"-\frac cb", r"من bx + c = 0"],
  [r"Vertical shift", r"d=\frac{\max+\min}{2}", r""],
  [r"Range", r"[-|a|+d,\ |a|+d]", r""],
],
steps=[
  r"Step 1: طلّع الدورة $\frac{2\pi}{b}$. إذا فيه $c$ حل $0\le bx+c\le2\pi$ عشان تلقى بداية ونهاية الدورة.",
  r"Step 2: قسّم الفترة لأربع أجزاء متساوية (خمس نقاط).",
  r"Step 3: احسب قيمة الدالة عند الخمس نقاط: تطلع لك القمم والقيعان والأصفار.",
  r"Step 4: وصّل النقاط بمنحنى بسعة $|a|$.",
  r"Step 5: كمّل الرسمة لدورات ثانية إذا يحتاج.",
],
g=[
  dict(t=r"y = sin x and y = ½ sin x", f=[
    [r"Math.sin(x)", r"sin x"],
    [r"0.5*Math.sin(x)", r"½ sin x"],
  ], x=[-2, 2], y=[-1.5, 1.5]),
  dict(t=r"y = −3 sin 2x", f=[
    [r"-3*Math.sin(2*x)", r"−3 sin 2x"],
  ], x=[0, 1], y=[-3.5, 3.5]),
  dict(t=r"y = |sin x| and y = sin|x|", f=[
    [r"Math.abs(Math.sin(x))", r"|sin x|"],
    [r"Math.sin(Math.abs(x))", r"sin|x|"],
  ], x=[-2, 2], y=[-1.5, 1.5]),
],
ex=[
  dict(q=r"Graph $y=\frac12\sin x$ and compare to $y=\sin x$", s=[
    [
      r"\text{shrink on the }y\text{-axis: multiply each }y\text{ by }\tfrac12",
      r"",
    ],
    [r"\text{amplitude}=\tfrac12", r""],
  ]),
  dict(q=r"Graph $y=\sin2x$ and compare to $y=\sin x$ over one period", s=[
    [r"\text{period}=\frac{2\pi}{2}=\pi", r"الـ 2 تسوي انكماش أفقي: اقسم كل x على 2"],
  ]),
  dict(q=r"Graph $y=\cos\left(\frac12x\right)$ over one period", s=[
    [r"\text{period}=\frac{2\pi}{1/2}=4\pi", r""],
  ]),
  dict(q=r"Graph $y=-3\sin2x$ over one period", s=[
    [r"0\le2x<2\pi\Rightarrow0\le x<\pi", r"الدورة = 2π ÷ 2 = π"],
    [r"x:\ 0,\ \tfrac\pi4,\ \tfrac\pi2,\ \tfrac{3\pi}{4},\ \pi", r"نقسم الدورة لأربع أجزاء"],
    [r"\sin2x:\ 0,\ 1,\ 0,\ -1,\ 0", r"قيم sin عند النقاط الخمس"],
    [r"y:\ 0,\ -3,\ 0,\ 3,\ 0", r"اضرب في −3"],
  ]),
  dict(q=r"Graph $y=\sin(-x)$ over $[-2\pi,2\pi]$", s=[
    [r"\sin(-x)=-\sin x", r"انعكاس لـ sin x حول محور x"],
  ]),
  dict(q=r"Graph $y=|\sin x|$ and find its range", s=[
    [r"\text{negative parts flip up}", r""],
    [r"\text{period}=\pi,\quad R=[0,1]", r""],
  ]),
  dict(q=r"Graph $y=\sin|x|$", s=[
    [
      r"\sin|x|=\begin{cases}\sin(-x), & x\le0\\ \sin x, & x>0\end{cases}",
      r"يسار محور y ويمينه",
    ],
    [r"\text{symmetric about the }y\text{-axis — no period}", r""],
  ]),
  dict(q=r"Graph $y=-\left|3\sin\frac{2x}{3}\right|$ and find its range, max and min", s=[
    [r"0\le\frac{2x}{3}\le2\pi\Rightarrow0\le x\le3\pi", r""],
    [
      r"x:\ 0,\ \tfrac{3\pi}{4},\ \tfrac{3\pi}{2},\ \tfrac{9\pi}{4},\ 3\pi",
      r"",
    ],
    [r"3\sin\tfrac{2x}{3}:\ 0,\ 3,\ 0,\ -3,\ 0", r""],
    [r"y:\ 0,\ -3,\ 0,\ -3,\ 0\Rightarrow R=[-3,0]", r"max = 0 , min = −3"],
  ]),
  dict(q=r"Find the number of points of intersection of $y=1$ and $y=-2\sin\frac{\pi x}{3}$ in $[-3,9]$", s=[
    [r"0\le\frac{\pi x}{3}\le2\pi\Rightarrow0\le x\le6", r"الزاوية من 0 إلى 2π تعطينا دورة كاملة"],
    [r"x:\ 0,\ 1.5,\ 3,\ 4.5,\ 6\quad y:\ 0,\ -2,\ 0,\ 2,\ 0", r"نقسم الدورة لأربعة أجزاء، و −2 تقلب القيم"],
    [r"\text{draw on }[-3,9]\text{ with the line }y=1", r"نعد نقاط التقاطع على الرسم"],
  ], a=r"4\text{ points}"),
  dict(q=r"If $b>0$, the period of $f(x)=a\cos bx$ is $6$ and $f(3)=4$, find $f\left(\frac72\right)$", s=[
    [r"\frac{2\pi}{|b|}=6\Rightarrow b=\frac\pi3", r""],
    [
      r"4=a\cos\left(\frac\pi3\cdot3\right)=a\cos\pi=-a\Rightarrow a=-4",
      r"",
    ],
    [
      r"f\left(\tfrac72\right)=-4\cos\frac{7\pi}{6}=-4\left(-\frac{\sqrt3}{2}\right)=2\sqrt3",
      r"",
    ],
  ]),
  dict(q=r"Graph $y=\sin\left(x+\frac{3\pi}{4}\right)$ over one period", s=[
    [
      r"0\le x+\frac{3\pi}{4}\le2\pi\Rightarrow-\frac{3\pi}{4}\le x\le\frac{5\pi}{4}",
      r"",
    ],
    [
      r"\text{key points: }-\tfrac{3\pi}{4},\ -\tfrac\pi4,\ \tfrac\pi4,\ \tfrac{3\pi}{4},\ \tfrac{5\pi}{4}",
      r"midpoint = (x₁+x₂)/2",
    ],
  ]),
  dict(q=r"Graph $y=4-2\sin(3x-\pi)$ over two periods", s=[
    [r"0\le3x-\pi\le2\pi\Rightarrow\frac\pi3\le x\le\pi", r"بداية ونهاية الدورة"],
    [r"-2\sin:\ 0,\ -2,\ 0,\ 2,\ 0", r"نضرب قيم sin في −2"],
    [r"y:\ 4,\ 2,\ 4,\ 6,\ 4", r"أضف 4"],
  ]),
  dict(q=r"Write the equation of the graph (max $5$, min $1$, starts at a minimum at $x=0$, period $\pi$) in the form $a\cos(bx+c)+d$ and $a\sin(bx+c)+d$", s=[
    [
      r"d=\frac{\min+\max}{2}=3,\quad|a|=2,\quad\frac{2\pi}{|b|}=\pi\Rightarrow b=2",
      r"d = منتصف max و min، و |a| = نص الفرق",
    ],
    [
      r"\cos:\ a=-2\ (\text{reflection}),\ -\tfrac cb=0\Rightarrow c=0",
      r"الرسمة تبدأ من قاع، و cos تبدأ من قمة، فنعكسها",
    ],
    [r"y=-2\cos(2x)+3", r"يبدأ من قيمة صغرى، فنستخدم −cos"],
    [
      r"\sin:\ a=2,\ -\tfrac cb=\tfrac\pi4\Rightarrow c=-\tfrac\pi2\Rightarrow y=2\sin\left(2x-\tfrac\pi2\right)+3",
      r"sin تبدأ من المنتصف طالعة، وأول منتصف طالع بعد القاع عند ربع الدورة π/4",
    ],
    [r"\text{or } y=-2\sin\left(2x+\tfrac\pi2\right)+3", r"نفس الرسم بـ sin مع إزاحة"],
  ]),
  dict(q=r"Find the amplitude, period, phase shift, vertical shift and range of $y=\frac12+3\cos\left(2x+\frac\pi4\right)$", s=[
    [r"\text{amplitude}=|3|=3,\quad\text{period}=\frac{2\pi}{2}=\pi", r""],
    [
      r"\text{phase shift}=-\frac cb=-\frac{\pi/4}{2}=-\frac\pi8,\quad d=\frac12",
      r"",
    ],
    [
      r"R=\left[-3+\tfrac12,\ 3+\tfrac12\right]=\left[-\tfrac52,\ \tfrac72\right]",
      r"",
    ],
  ]),
],
mist=[
  [r"\text{period of }\sin2x=4\pi", r"\text{period}=\frac{2\pi}{2}=\pi", r"الـ b تقسم الدورة مو تضربها."],
  [r"y=\sin|x|\ \text{has period } 2\pi", r"y=\sin|x|\ \text{has no period}", r"الرسمة متماثلة حول محور y وما تتكرر."],
],
diff=[
  [
    r"Phase shift",
    r"الإزاحة الأفقية = إحداثي $x$ لنقطة بداية الدورة اللي تختارها، وتحسبها $-\frac cb$.",
  ],
]))

L6.append(dict(s=r"6.4", ch=6, t=r"More Trigonometric Graphs", ar=r"رسم tan و cot و sec و csc",
ov=[
  r"$\tan x$ و $\cot x$ دورتهم $\pi$ مو $2\pi$، وما لهم سعة لأن ما فيه قيمة عظمى ولا صغرى، ومداهم كل الأعداد. وفيهم خطوط تقارب رأسية (Vertical asymptotes) عند النقاط اللي الدالة فيها غير معرّفة.",
  r"$\tan$: التقارب عند $(2n+1)\frac\pi2$ والأصفار عند $n\pi$. أما $\cot$ بالعكس: التقارب عند $n\pi$ والأصفار عند $(2n+1)\frac\pi2$. الثنتين فرديات.",
  r"$\sec x=\frac1{\cos x}$ و $\csc x=\frac1{\sin x}$: دورتهم $2\pi$، ما لهم أصفار، ومداهم $(-\infty,-1]\cup[1,\infty)$. $\sec$ زوجية و $\csc$ فردية.",
  r"الحيلة لرسم $\sec$ و $\csc$: ارسم مقلوبها ($\cos$ أو $\sin$) خط متقطع كدليل، والتقارب يكون عند أصفار الدليل، وارسم أشكال U فوق الدليل لما يكون موجب وتحته لما يكون سالب.",
],
key=[
  [
    r"tan x",
    r"D:\ x\ne(2n+1)\tfrac\pi2,\ R=(-\infty,\infty),\ \text{period }\pi",
    r"\text{key: }-\tfrac\pi2,-\tfrac\pi4,0,\tfrac\pi4,\tfrac\pi2",
  ],
  [r"cot x", r"D:\ x\ne n\pi,\ R=(-\infty,\infty),\ \text{period }\pi", r"\text{key: }0,\tfrac\pi4,\tfrac\pi2,\tfrac{3\pi}4,\pi"],
  [r"sec x", r"D:\ x\ne(2n+1)\tfrac\pi2,\ R=(-\infty,-1]\cup[1,\infty)", r"period 2π, even"],
  [r"csc x", r"D:\ x\ne n\pi,\ R=(-\infty,-1]\cup[1,\infty)", r"period 2π, odd"],
  [r"Period of a tan(bx), a cot(bx)", r"\frac{\pi}{|b|}", r""],
  [r"Period of a sec, a csc", r"\frac{2\pi}{|b|}", r""],
  [r"Range of a sec(bx+c)+d", r"(-\infty,-|a|+d]\cup[|a|+d,\infty)", r"ونفسه لـ csc"],
  [r"Guide function", r"a\csc bx\to a\sin bx,\quad a\sec bx\to a\cos bx", r""],
],
steps=[
  r"لـ $\tan$: حل $-\frac\pi2<bx+c<\frac\pi2$. لـ $\cot$: حل $0<bx+c<\pi$. هذي حدود الدورة (خطوط التقارب).",
  r"قسّم الدورة لأربع أجزاء واحسب: $\tan$ يعطي (undefined, −1, 0, 1, undefined) و $\cot$ يعطي (undefined, 1, 0, −1, undefined)، بعدين اضرب في $a$ وأضف $d$.",
  r"لـ $\sec$ و $\csc$: Step 1 ارسم الدليل متقطع. Step 2 خطوط التقارب عند أصفار الدليل. Step 3 ارسم فروع U بين كل خطين تقارب.",
  r"عشان تعد الأصفار أو خطوط التقارب في فترة: حل المعادلة العامة (مثلًا $bx+c=n\pi$) وجرّب قيم $n$، أو حل المتباينة على $n$.",
],
g=[
  dict(t=r"y = tan x", f=[
    [r"Math.tan(x)", r"tan x"],
  ], x=[-1.5, 1.5], y=[-4, 4]),
  dict(t=r"y = sec x with y = cos x as a guide", f=[
    [r"1/Math.cos(x)", r"sec x"],
    [r"Math.cos(x)", r"cos x"],
  ], x=[-1.5, 1.5], y=[-4, 4]),
  dict(t=r"y = 3 sec 2x with y = 3 cos 2x", f=[
    [r"3/Math.cos(2*x)", r"3 sec 2x"],
    [r"3*Math.cos(2*x)", r"3 cos 2x"],
  ], x=[0, 1], y=[-6, 6]),
],
ex=[
  dict(q=r"Graph $y=-\frac12\tan(2x)$", s=[
    [r"-\frac\pi2<2x<\frac\pi2\Rightarrow-\frac\pi4<x<\frac\pi4", r"حدود الدورة = خطوط التقارب"],
    [r"x:\ -\tfrac\pi4,\ -\tfrac\pi8,\ 0,\ \tfrac\pi8,\ \tfrac\pi4", r"نقسم الدورة لأربع أجزاء"],
    [r"\tan2x:\ \text{undef},\ -1,\ 0,\ 1,\ \text{undef}", r"قيم tan الأساسية"],
    [r"y:\ \text{undef},\ \tfrac12,\ 0,\ -\tfrac12,\ \text{undef}", r"نضرب في −½"],
  ]),
  dict(q=r"Graph $y=3+\cot\left(x+\frac\pi2\right)$", s=[
    [r"0<x+\frac\pi2<\pi\Rightarrow-\frac\pi2<x<\frac\pi2", r""],
    [r"\cot:\ \text{undef},\ 1,\ 0,\ -1,\ \text{undef}", r""],
    [r"y:\ \text{undef},\ 4,\ 3,\ 2,\ \text{undef}", r""],
  ]),
  dict(q=r"Graph $y=-2+3\tan(4x+\pi)$ over two periods", s=[
    [
      r"-\frac\pi2<4x+\pi<\frac\pi2\Rightarrow-\frac{3\pi}{8}<x<-\frac\pi8",
      r"",
    ],
    [r"3\tan:\ \text{undef},\ -3,\ 0,\ 3,\ \text{undef}", r""],
    [r"y:\ \text{undef},\ -5,\ -2,\ 1,\ \text{undef}", r""],
  ]),
  dict(q=r"Graph $y=3\sec(2x)$", s=[
    [
      r"\text{graph the guide }y=3\cos2x:\ 0\le2x\le2\pi\Rightarrow0\le x\le\pi",
      r"الدليل: مقلوب sec هو cos",
    ],
    [
      r"\text{asymptotes at the zeros of the guide: }x=\tfrac\pi4,\ \tfrac{3\pi}4",
      r"cos = 0 هنا، فـ sec غير معرّفة",
    ],
  ]),
  dict(q=r"Graph $y=2+3\sec(2x-\pi)$ over two periods", s=[
    [r"0\le2x-\pi\le2\pi\Rightarrow\frac\pi2\le x\le\frac{3\pi}{2}", r""],
    [r"3\cos:\ 3,\ 0,\ -3,\ 0,\ 3", r""],
    [r"y:\ 5,\ 2,\ -1,\ 2,\ 5", r"عند الأصفار يجي خط تقارب"],
  ]),
  dict(q=r"Determine the equation of the csc graph: min $0$, max $2$, period $4\pi$", s=[
    [r"y=a\csc(bx+c)+d,\quad d=\frac{0+2}{2}=1", r"d = منتصف max و min"],
    [
      r"|a|=1\Rightarrow a=-1,\quad\frac{2\pi}{|b|}=4\pi\Rightarrow b=\frac12,\quad c=0",
      r"الرسمة مقلوبة فـ a سالبة، والدورة 2π ÷ |b|",
    ],
    [r"y=-\csc\left(\tfrac12x\right)+1", r"نعوّض"],
  ]),
  dict(q=r"Find the equation of the graph as a tan and as a cot (period $\pi$, $|a|=2$, passes through the midpoint at $x=\frac\pi2$)", s=[
    [r"\tan:\ d=0\ (\text{y of the midpoint}),\ a=2,\ b=1", r""],
    [
      r"-\frac cb=\frac\pi2\ (\text{x of the midpoint})\Rightarrow c=-\frac\pi2\Rightarrow y=2\tan\left(x-\tfrac\pi2\right)",
      r"",
    ],
    [
      r"\cot:\ d=0,\ a=-2,\ b=1,\ -\tfrac cb=0\ (\text{left asymptote})\Rightarrow y=-2\cot x",
      r"",
    ],
  ]),
  dict(q=r"Find the number of $x$-intercepts of $f(x)=-3\tan\left(2x-\frac\pi4\right)$ over $[-\pi,\pi]$", s=[
    [r"2x-\frac\pi4=n\pi\Rightarrow x=\frac{n\pi}{2}+\frac\pi8", r"أصفار tan عند nπ"],
    [
      r"-\pi\le\frac{n\pi}{2}+\frac\pi8\le\pi\ \ (\times8)\Rightarrow-9\pi\le4n\pi\le7\pi",
      r"x لازم يكون داخل [−π, π]",
    ],
    [r"-2.25\le n\le1.75\Rightarrow n=-2,-1,0,1", r"n عدد صحيح"],
  ], a=r"4\ x\text{-intercepts}"),
  dict(q=r"Find the number of vertical asymptotes of $y=3+2\cot\left(\frac{\pi x}{3}\right)$ over $[-4,4]$", s=[
    [r"\frac{\pi x}{3}=n\pi\Rightarrow x=3n", r""],
    [r"n=0,1,-1\Rightarrow x=0,\ 3,\ -3", r""],
  ], a=r"3"),
  dict(q=r"Find the number of vertical asymptotes of $y=4\tan\left(3x-\frac\pi2\right)$ in $[-\pi,\pi]$", s=[
    [r"3x-\frac\pi2=(2n+1)\frac\pi2\Rightarrow x=\frac{n\pi+\pi}{3}", r""],
    [r"-3\pi\le n\pi+\pi\le3\pi\Rightarrow-4\le n\le2", r""],
    [r"n=-4,-3,-2,-1,0,1,2", r""],
  ], a=r"7"),
],
mist=[
  [r"\text{period of }\tan x=2\pi", r"\text{period of }\tan x=\pi", r"tan و cot دورتهم π، أما sec و csc فدورتهم 2π."],
  [r"\tan x\ \text{has amplitude}", r"\tan x\ \text{has no amplitude}", r"ما فيه قيمة عظمى ولا صغرى."],
],
diff=[
  [
    r"Phase shift for tan vs cot",
    r"في $\tan$: الإزاحة الأفقية = $x$ لمنتصف الدورة (النقطة اللي فيها $\tan=0$). في $\cot$: الإزاحة الأفقية = $x$ لخط التقارب اليسار للدورة.",
  ],
]))

L6.append(dict(s=r"6.5", ch=6, t=r"Inverse Trigonometric Functions and Their Graphs", ar=r"الدوال المثلثية العكسية",
ov=[
  r"الدالة يكون لها معكوس إذا كانت واحد لواحد (1-1): كل $x$ له $y$ وحدة وكل $y$ له $x$ واحد. ومجال الدالة = مدى معكوسها، ومداها = مجال معكوسها، ورسمتهم انعكاس حول $y=x$.",
  r"المشكلة إن $\sin$ و $\cos$ و $\tan$ مو 1-1 على كل الأعداد (اختبار الخط الأفقي)، فناخذ فترة محددة تكون فيها 1-1، ونعكسها.",
  r"$y=\sin^{-1}x$ (أو $\arcsin x$) معناها $\sin y=x$ بشرط $-\frac\pi2\le y\le\frac\pi2$. يعني الجواب لازم يكون في الربع الأول أو الرابع، والزاوية في الربع الرابع ناخذها سالبة (مع عقارب الساعة).",
  r"$y=\cos^{-1}x$ معناها $\cos y=x$ و $0\le y\le\pi$، يعني الجواب في الربع الأول أو الثاني. و $\tan^{-1}x$ مداها $\left(-\frac\pi2,\frac\pi2\right)$.",
],
key=[
  [r"sin⁻¹ x", r"D=[-1,1],\ R=\left[-\tfrac\pi2,\tfrac\pi2\right]", r"\sin^{-1}(-x)=-\sin^{-1}x"],
  [r"cos⁻¹ x", r"D=[-1,1],\ R=[0,\pi]", r"decreasing, no symmetry"],
  [r"tan⁻¹ x", r"D=(-\infty,\infty),\ R=\left(-\tfrac\pi2,\tfrac\pi2\right)", r""],
  [r"cot⁻¹ x", r"D=(-\infty,\infty),\ R=(0,\pi)", r""],
  [
    r"sec⁻¹ x",
    r"D=(-\infty,-1]\cup[1,\infty),\ R=\left[0,\tfrac\pi2\right)\cup\left[\pi,\tfrac{3\pi}2\right)",
    r"",
  ],
  [r"csc⁻¹ x", r"D=(-\infty,-1]\cup[1,\infty),\ R=\left(0,\tfrac\pi2\right]\cup\left(\pi,\tfrac{3\pi}2\right]", r""],
  [r"Definition", r"y=\sin^{-1}x\iff\sin y=x,\ -\tfrac\pi2\le y\le\tfrac\pi2", r""],
  [r"Definition", r"y=\cos^{-1}x\iff\cos y=x,\ 0\le y\le\pi", r""],
  [r"f(f⁻¹(x))", r"\sin(\sin^{-1}x)=x", r"صحيحة إذا x داخل [−1, 1]، غيرها undefined"],
  [r"f⁻¹(f(x))", r"\sin^{-1}(\sin x)=x", r"صحيحة إذا x داخل المدى، غيرها نستبدلها بزاوية داخل المدى"],
],
steps=[
  r"لإيجاد معكوس أي دالة: بدّل $f$ بـ $y$، بدّل $x$ و $y$، حل لـ $y$، وبعدين بدّل $y$ بـ $f^{-1}$.",
  r"عشان تحسب $\sin^{-1}a$: الإشارة تحدد الربع (موجب = الأول، سالب = الرابع)، والقيمة تحدد الزاوية المرجعية. نفس الشي لـ $\cos^{-1}$ (موجب = الأول، سالب = الثاني).",
  r"لما يجيك تركيب مثل $\cos\left(\sin^{-1}\frac23\right)$: سمِّ الداخل $A$، اكتب $\sin A=\frac23$، حدد ربع $A$ من مدى الدالة العكسية، ارسم المثلث وطلّع الضلع الناقص.",
  r"في $f^{-1}(f(x))$ إذا $x$ برا المدى: غيّر $f(x)$ لنفس القيمة بزاوية داخل المدى.",
],
g=[
  dict(t=r"y = sin⁻¹ x and y = cos⁻¹ x", f=[
    [r"Math.asin(x)", r"sin⁻¹ x"],
    [r"Math.acos(x)", r"cos⁻¹ x"],
  ], x=[-1.2, 1.2], y=[-2, 3.5], raw=True),
  dict(t=r"y = tan⁻¹ x", f=[
    [r"Math.atan(x)", r"tan⁻¹ x"],
  ], x=[-6, 6], y=[-2, 2], raw=True),
],
ex=[
  dict(q=r"Find $y$: $\sin^{-1}\frac{\sqrt3}{2}$, $\sin^{-1}\left(-\frac12\right)$, $\sin^{-1}\sqrt2$", s=[
    [r"\sin^{-1}\frac{\sqrt3}{2}=\frac\pi3", r"الربع الأول، داخل المدى"],
    [r"\sin^{-1}\left(-\frac12\right)=-\frac\pi6", r"الربع الرابع، ناخذها سالبة مو 11π/6"],
    [r"\sin^{-1}\sqrt2=\text{undefined}", r"√2 برا المجال [−1, 1]"],
  ]),
  dict(q=r"Find $y$: $\cos^{-1}0$, $\cos^{-1}\frac12$, $\cos^{-1}\left(-\frac{\sqrt2}{2}\right)$", s=[
    [r"\cos^{-1}0=\frac\pi2", r"مو 3π/2 لأنها برا [0, π]"],
    [r"\cos^{-1}\frac12=\frac\pi3", r""],
    [r"\cos^{-1}\left(-\frac{\sqrt2}{2}\right)=\frac{3\pi}{4}", r"الربع الثاني"],
  ]),
  dict(q=r"Find $x$: $\tan^{-1}\sqrt3$, $\cos^{-1}\left(-\frac1{\sqrt2}\right)$, and $y=\cot^{-1}\left(-\frac{\sqrt3}{3}\right)$", s=[
    [r"\tan^{-1}\sqrt3=\frac\pi3", r""],
    [r"\cos^{-1}\left(-\frac{1}{\sqrt2}\right)=\frac{3\pi}{4}", r""],
    [r"\cot^{-1}\left(-\frac{\sqrt3}{3}\right)=\frac{2\pi}{3}", r"الربع الثاني، داخل (0, π)"],
  ]),
  dict(q=r"Evaluate $\cos\left(\sin^{-1}\frac23\right)$", s=[
    [r"A=\sin^{-1}\frac23,\ \sin A=\frac23,\ A\text{ in QI}", r"نسمي الداخل زاوية A، و sin⁻¹ موجبة تعطي الربع الأول"],
    [r"\text{hyp}=3,\ \text{opp}=2,\ \text{adj}=\sqrt5", r"فيثاغورس: √(9 − 4) = √5"],
    [r"\cos A=\frac{\sqrt5}{3}", r"cos = المجاور ÷ الوتر"],
  ]),
  dict(q=r"Evaluate $\sec\left(\cot^{-1}\left(-\frac{15}{8}\right)\right)$", s=[
    [
      r"A=\cot^{-1}\left(-\frac{15}{8}\right),\ A\text{ in QII (range }(0,\pi))",
      r"",
    ],
    [r"x=-15,\ y=8,\ r=\sqrt{(-15)^2+8^2}=17", r""],
    [r"\sec A=-\frac{17}{15}", r""],
  ]),
  dict(q=r"Find: $\cos\left(\cos^{-1}\frac35\right)$, $\tan\left(\tan^{-1}\frac{3\pi}{2}\right)$, $\sin(\sin^{-1}\pi)$, $\cos^{-1}\left(\cos\frac{3\pi}{4}\right)$", s=[
    [r"\frac35", r""],
    [r"\frac{3\pi}{2}", r"مدى tan كل الأعداد"],
    [r"\text{undefined}", r"π ≈ 3.14 برا [−1, 1]"],
    [r"\frac{3\pi}{4}", r"داخل [0, π]"],
  ]),
  dict(q=r"Find: $\tan^{-1}\left(\tan\frac{5\pi}{6}\right)$, $\sin^{-1}\left(\sin\frac{4\pi}{3}\right)$, $\cot^{-1}\left(\cot\frac{5\pi}{3}\right)$, $\cos^{-1}\left(\sin\frac{2\pi}{5}\right)$", s=[
    [
      r"\tan\frac{5\pi}{6}=-\frac{\sqrt3}{3}=\tan\left(-\frac\pi6\right)\Rightarrow-\frac\pi6",
      r"5π/6 برا (−π/2, π/2)، نلقى زاوية داخل المدى لها نفس tan",
    ],
    [
      r"\sin\frac{4\pi}{3}=\sin\left(-\frac\pi3\right)\Rightarrow-\frac\pi3",
      r"4π/3 برا [−π/2, π/2]",
    ],
    [
      r"\cot\frac{5\pi}{3}=\cot\frac{2\pi}{3}\Rightarrow\frac{2\pi}{3}",
      r"5π/3 برا (0, π)",
    ],
    [
      r"\sin A=\cos\left(\tfrac\pi2-A\right)\Rightarrow\cos^{-1}\left(\cos\tfrac{\pi}{10}\right)=\frac{\pi}{10}",
      r"نحوّل sin إلى cos: π/2 − 2π/5 = π/10",
    ],
  ]),
  dict(q=r"Write as an algebraic expression in $u$: $\cot(\sin^{-1}u),\ u>0$", s=[
    [r"A=\sin^{-1}u,\ \sin A=\frac u1,\ A\text{ in QI}", r"نسمي الداخل A ونرسم المثلث"],
    [
      r"\text{adj}=\sqrt{1-u^2}\Rightarrow\cot A=\frac{\sqrt{1-u^2}}{u}",
      r"فيثاغورس، و cot = المجاور ÷ المقابل",
    ],
  ]),
  dict(q=r"Write as an algebraic expression in $u$: $\csc\left(\arctan\frac{\sqrt{9-u^2}}{u}\right),\ u>0$", s=[
    [r"\tan A=\frac{\sqrt{9-u^2}}{u}\Rightarrow\text{hyp}=3", r""],
    [r"\csc A=\frac{3}{\sqrt{9-u^2}}=\frac{3\sqrt{9-u^2}}{9-u^2}", r""],
  ]),
],
mist=[
  [r"\sin^{-1}\left(-\tfrac12\right)=\tfrac{11\pi}{6}", r"\sin^{-1}\left(-\tfrac12\right)=-\tfrac{\pi}{6}", r"مدى sin⁻¹ من −π/2 إلى π/2، فالربع الرابع ناخذه بالسالب."],
  [
    r"\tan^{-1}\left(\tan\tfrac{5\pi}{6}\right)=\tfrac{5\pi}{6}",
    r"=-\tfrac{\pi}{6}",
    r"5π/6 برا مدى tan⁻¹ فنستبدلها بزاوية داخل المدى لها نفس قيمة tan.",
  ],
],
diff=[
  [
    r"sin(sin⁻¹x) vs sin⁻¹(sin x)",
    r"$\sin(\sin^{-1}x)=x$ بس إذا $x$ داخل $[-1,1]$، وإلا undefined. أما $\sin^{-1}(\sin x)=x$ بس إذا $x$ داخل $\left[-\frac\pi2,\frac\pi2\right]$، وإلا تستبدلها بزاوية من المدى.",
  ],
]))
