L7 = []

L7.append(dict(s=r"7.1", ch=7, t=r"Trigonometric Identities", ar=r"المتطابقات المثلثية",
ov=[
  r"المتطابقة (Identity) معادلة صحيحة لكل قيم المتغير. في هذا الدرس نستخدم المتطابقات الأساسية عشان نبسّط تعابير ونثبت متطابقات جديدة.",
  r"أهم شي تحفظ أربع مجموعات: المقلوبات (Reciprocal)، القسمة (Quotient)، فيثاغورس (Pythagorean)، والزاوية السالبة (Negative angle). ومن فيثاغورس نشتق أشكال ثانية مثل $\sin^2x=1-\cos^2x$ و $\tan^2x=\sec^2x-1$.",
  r"لما تثبت متطابقة: اشتغل على طرف واحد (غالبًا الأصعب) لين يصير مثل الطرف الثاني. ولا تنقل حدود بين الطرفين.",
  r"وفيه نوع ثاني: التعويض المثلثي (Trig substitution)، تعوّض $x$ بدالة مثلثية عشان تتخلص من الجذر.",
],
key=[
  [
    r"Reciprocal",
    r"\cot\theta=\frac1{\tan\theta},\ \sec\theta=\frac1{\cos\theta},\ \csc\theta=\frac1{\sin\theta}",
    r"",
  ],
  [
    r"Quotient",
    r"\tan\theta=\frac{\sin\theta}{\cos\theta},\ \cot\theta=\frac{\cos\theta}{\sin\theta}",
    r"",
  ],
  [r"Pythagorean", r"\sin^2x+\cos^2x=1", r"\sin x=\pm\sqrt{1-\cos^2x}"],
  [r"Pythagorean", r"1+\tan^2x=\sec^2x", r"\tan^2x=\sec^2x-1"],
  [r"Pythagorean", r"1+\cot^2x=\csc^2x", r"\cot^2x-\csc^2x=-1"],
  [r"Negative angle", r"\sin(-x)=-\sin x,\ \cos(-x)=\cos x,\ \tan(-x)=-\tan x", r""],
  [r"Negative angle", r"\csc(-x)=-\csc x,\ \sec(-x)=\sec x,\ \cot(-x)=-\cot x", r""],
  [r"Difference of cubes", r"A^3-B^3=(A-B)(A^2+AB+B^2)", r"تفيد في التحليل (Factor)"],
],
steps=[
  r"Adding fractions: وحّد المقامات.",
  r"Splitting fractions: قسّم الكسر لكسرين.",
  r"Factor: حلّل (فرق مربعين، عامل مشترك، ثلاثي).",
  r"Expand: فك الأقواس.",
  r"Using identities: استخدم المتطابقات الأساسية.",
  r"Change to sine and cosine: حوّل كل شي لـ sin و cos.",
  r"Multiply by the conjugate: اضرب في المرافق.",
  r"Keep looking at the other side: خلّ عينك على الطرف الثاني عشان تعرف وين رايح.",
],
ex=[
  dict(q=r"Write in terms of $\sin x$ and $\cos x$ and simplify: $\tan x+\cot x$", s=[
    [
      r"\frac{\sin x}{\cos x}+\frac{\cos x}{\sin x}=\frac{\sin^2x+\cos^2x}{\sin x\cos x}",
      r"",
    ],
    [r"=\frac{1}{\sin x\cos x}", r""],
  ]),
  dict(q=r"Simplify with no quotients: $\cot^2x(1+\tan^2x)$", s=[
    [
      r"\frac{\cos^2x}{\sin^2x}\left(1+\frac{\sin^2x}{\cos^2x}\right)=\frac{\cos^2x}{\sin^2x}+1",
      r"فك الأقواس",
    ],
    [r"=\frac{\cos^2x+\sin^2x}{\sin^2x}=\frac{1}{\sin^2x}=\csc^2x", r""],
    [r"\text{OR: }\cot^2x+1=\csc^2x", r""],
  ]),
  dict(q=r"Simplify: $(\sec x-1)(\sec x+1)$", s=[
    [r"=\sec^2x-1=\tan^2x", r"أسرع طريقة"],
    [
      r"\text{or: }\left(\frac{1-\cos x}{\cos x}\right)\left(\frac{1+\cos x}{\cos x}\right)=\frac{1-\cos^2x}{\cos^2x}=\frac{\sin^2x}{\cos^2x}",
      r"",
    ],
  ]),
  dict(q=r"Simplify: $\dfrac{\cot x+\csc x}{\sin x+\tan x}$", s=[
    [
      r"\times\frac{\sin x\cos x}{\sin x\cos x}:\ \frac{\cos^2x+\cos x}{\sin^2x\cos x+\sin^2x}",
      r"نضرب البسط والمقام في sin x cos x عشان نشيل الكسور الصغيرة",
    ],
    [
      r"=\frac{\cos x(\cos x+1)}{\sin^2x(\cos x+1)}=\frac{\cos x}{\sin^2x}",
      r"عامل مشترك (cos x + 1) ويختصر",
    ],
    [r"=\cot x\csc x=\cos x\csc^2x", r"cos/sin = cot و 1/sin = csc"],
  ]),
  dict(q=r"If $A=3\sin^2\alpha+3\cos^2\alpha$ and $B=4\cot^2\alpha-4\csc^2\alpha$, find $A+B$", s=[
    [r"A=3(1)=3", r""],
    [r"B=4(\cot^2\alpha-\csc^2\alpha)=4(-1)=-4", r"من 1 + cot² = csc²"],
    [r"A+B=-1", r""],
  ]),
  dict(q=r"Perform and simplify: $\dfrac{1}{1+\cos x}-\dfrac{1}{1-\cos x}$", s=[
    [
      r"\frac{(1-\cos x)-(1+\cos x)}{(1+\cos x)(1-\cos x)}=\frac{-2\cos x}{1-\cos^2x}",
      r"نوحّد المقامات",
    ],
    [r"=\frac{-2\cos x}{\sin^2x}=-2\cot x\csc x=-2\cos x\csc^2x", r"1 − cos²x = sin²x"],
  ]),
  dict(q=r"Factor: $\sin^2x-1$, $(\tan\alpha+\cot\alpha)^2-(\tan\alpha-\cot\alpha)^2$, $4\tan^2\beta+\tan\beta-3$, $\sin^3x-\cos^3x$", s=[
    [r"(\sin x-1)(\sin x+1)", r""],
    [r"[2\cot\alpha][2\tan\alpha]=4(1)=4", r"فرق مربعين"],
    [r"(4\tan\beta-3)(\tan\beta+1)", r"مثل 4y² + y − 3"],
    [
      r"(\sin x-\cos x)(\sin^2x+\sin x\cos x+\cos^2x)=(\sin x-\cos x)(1+\sin x\cos x)",
      r"",
    ],
  ]),
  dict(q=r"Substitute and simplify ($0\le\theta\le\frac\pi2$): $\dfrac{x}{\sqrt{1-x^2}},\ x=\sin\theta$", s=[
    [
      r"\frac{\sin\theta}{\sqrt{1-\sin^2\theta}}=\frac{\sin\theta}{\sqrt{\cos^2\theta}}=\frac{\sin\theta}{|\cos\theta|}",
      r"نعوّض x = sin θ، و 1 − sin²θ = cos²θ",
    ],
    [r"=\frac{\sin\theta}{\cos\theta}=\tan\theta", r"cos موجب في الربع الأول"],
  ]),
  dict(q=r"Substitute and simplify: $\dfrac{\sqrt{x^2-25}}{x},\ x=5\sec\theta$", s=[
    [
      r"\frac{\sqrt{25\sec^2\theta-25}}{5\sec\theta}=\frac{5\sqrt{\tan^2\theta}}{5\sec\theta}=\frac{|\tan\theta|}{\sec\theta}",
      r"",
    ],
    [r"=\frac{\sin\theta/\cos\theta}{1/\cos\theta}=\sin\theta", r""],
  ]),
  dict(q=r"Verify: $\dfrac{\tan^2x}{\sec^2x}=(1+\cos x)(1-\cos x)$", s=[
    [
      r"\text{LHS}=\frac{\sin^2x/\cos^2x}{1/\cos^2x}=\sin^2x=1-\cos^2x",
      r"",
    ],
    [r"=(1-\cos x)(1+\cos x)=\text{RHS}", r""],
  ]),
  dict(q=r"Verify: $\dfrac{\sec x+\tan x}{\sin x}=\dfrac{\csc x}{\sec x-\tan x}$", s=[
    [
      r"\text{RHS}=\frac{\csc x}{\sec x-\tan x}\cdot\frac{\sec x+\tan x}{\sec x+\tan x}",
      r"اضرب في المرافق",
    ],
    [
      r"=\frac{\csc x(\sec x+\tan x)}{\sec^2x-\tan^2x}=\frac{\sec x+\tan x}{(1)\sin x}=\text{LHS}",
      r"sec²x − tan²x = 1",
    ],
  ]),
  dict(q=r"Verify: $\dfrac{\cot x-\csc x}{\cot x+\csc x}=\dfrac{1-2\cos x+\cos^2x}{-\sin^2x}$", s=[
    [
      r"\text{LHS}\cdot\frac{\cot x-\csc x}{\cot x-\csc x}=\frac{(\cot x-\csc x)^2}{\cot^2x-\csc^2x}",
      r"",
    ],
    [
      r"=\frac{\left(\frac{\cos x}{\sin x}-\frac{1}{\sin x}\right)^2}{-1}=-\left(\frac{\cos x-1}{\sin x}\right)^2",
      r"",
    ],
    [r"=\frac{\cos^2x-2\cos x+1}{-\sin^2x}=\text{RHS}", r""],
  ]),
  dict(q=r"Verify: $\dfrac{\sin^2x}{\cos x}=\sec x-\cos x$", s=[
    [
      r"\text{LHS}=\frac{1-\cos^2x}{\cos x}=\frac{1}{\cos x}-\frac{\cos^2x}{\cos x}=\sec x-\cos x",
      r"",
    ],
  ]),
  dict(q=r"Verify: $\sin^4\theta-\cos^4\theta=2\sin^2\theta-1$", s=[
    [
      r"\text{LHS}=(\sin^2\theta-\cos^2\theta)(\sin^2\theta+\cos^2\theta)",
      r"",
    ],
    [r"=(\sin^2\theta-(1-\sin^2\theta))(1)=2\sin^2\theta-1", r""],
  ]),
  dict(q=r"Verify: $\dfrac{1-\cos x}{1+\cos x}=(\cot x-\csc x)^2$", s=[
    [
      r"\frac{1-\cos x}{1+\cos x}\cdot\frac{1-\cos x}{1-\cos x}=\frac{(1-\cos x)^2}{\sin^2x}",
      r"",
    ],
    [
      r"=\left(\frac1{\sin x}-\frac{\cos x}{\sin x}\right)^2=(\csc x-\cot x)^2=(\cot x-\csc x)^2",
      r"",
    ],
  ]),
],
mist=[
  [
    r"\frac{\sin\theta}{\sqrt{\cos^2\theta}}=\frac{\sin\theta}{\cos\theta}\ \text{always}",
    r"\sqrt{\cos^2\theta}=|\cos\theta|",
    r"الجذر يعطي قيمة مطلقة، وتشيلها بس لما تعرف الربع (هنا 0 ≤ θ ≤ π/2).",
  ],
],
diff=[
  [
    r"cot² − csc² = −1",
    r"من $1+\cot^2x=\csc^2x$ يطلع $\cot^2x-\csc^2x=-1$. هذي تجي كثير في التبسيط.",
  ],
]))

L7.append(dict(s=r"7.2", ch=7, t=r"Addition and Subtraction Formulas", ar=r"قوانين الجمع والطرح",
ov=[
  r"هالقوانين تخليك تحسب دالة لمجموع أو فرق زاويتين، مثل $\cos75^\circ=\cos(30^\circ+45^\circ)$. يعني أي زاوية تقدر تكتبها كمجموع أو فرق زوايا خاصة تقدر تحسبها بالضبط.",
  r"الإثبات في الملف: ناخذ نقطتين على دائرة الوحدة، والمثلثين متطابقين لأنهم يحصرون نفس الزاوية، فالمسافتين متساوية. بقانون المسافة نوصل لـ $\cos(B-A)=\cos B\cos A+\sin B\sin A$، وبتبديل $A$ بـ $-A$ يطلع قانون الجمع. وقانون $\sin$ نطلعه من الـ cofunction: $\sin(A+B)=\cos(90^\circ-(A+B))$.",
  r"وآخر الدرس فيه قانون التحويل (Reduction formula): أي $a\sin x+b\cos x$ تقدر تكتبه كدالة sin وحدة $k\sin(x+\alpha)$. هذا يفيد في الرسم وإيجاد المدى والإزاحة وحل المعادلات.",
],
key=[
  [r"cos(A − B)", r"\cos(A-B)=\cos A\cos B+\sin A\sin B", r"الإشارة تنعكس"],
  [r"cos(A + B)", r"\cos(A+B)=\cos A\cos B-\sin A\sin B", r""],
  [r"sin(A + B)", r"\sin(A+B)=\sin A\cos B+\cos A\sin B", r"الإشارة نفسها"],
  [r"sin(A − B)", r"\sin(A-B)=\sin A\cos B-\cos A\sin B", r""],
  [r"tan(A + B)", r"\tan(A+B)=\frac{\tan A+\tan B}{1-\tan A\tan B}", r""],
  [r"tan(A − B)", r"\tan(A-B)=\frac{\tan A-\tan B}{1+\tan A\tan B}", r""],
  [
    r"Cofunctions",
    r"\cos(90^\circ-x)=\sin x,\ \sin(90^\circ-x)=\cos x,\ \tan(90^\circ-x)=\cot x",
    r"و sec ↔ csc",
  ],
  [
    r"Reduction formula",
    r"a\sin x+b\cos x=k\sin(x+\alpha)",
    r"k=\sqrt{a^2+b^2},\ \cos\alpha=\tfrac ak,\ \sin\alpha=\tfrac bk",
  ],
],
steps=[
  r"لإيجاد قيمة مثل $\cos75^\circ$: اكتبها مجموع أو فرق زوايا خاصة ($30, 45, 60$ أو بالراديان مثل $\frac{17\pi}{12}=\frac\pi6+\frac{5\pi}4$).",
  r"لما تشوف شكل القانون مفكوك (مثل $\cos173^\circ\cos83^\circ+\sin173^\circ\sin83^\circ$) ارجعه للشكل المضغوط.",
  r"في تركيب مع دوال عكسية: سمِّ كل زاوية ($A$ و $B$)، ارسم مثلث لكل وحدة حسب الربع، وطلّع sin و cos لكل وحدة، بعدين عوّض في القانون.",
  r"في Reduction: طلّع $k$، بعدين $\cos\alpha$ و $\sin\alpha$، إشارتهم تحدد ربع $\alpha$ وقيمتهم تحدد الزاوية المرجعية.",
],
ex=[
  dict(q=r"Find $\cos(-75^\circ)$", s=[
    [r"\cos(-75^\circ)=\cos75^\circ=\cos(30^\circ+45^\circ)", r"cos زوجية"],
    [
      r"=\cos30^\circ\cos45^\circ-\sin30^\circ\sin45^\circ=\left(\tfrac{\sqrt3}2\right)\left(\tfrac{\sqrt2}2\right)-\left(\tfrac12\right)\left(\tfrac{\sqrt2}2\right)",
      r"قانون cos(A + B)",
    ],
    [r"=\frac{\sqrt6-\sqrt2}{4}", r"نوحّد المقام"],
  ]),
  dict(q=r"Find $\cos\frac{17\pi}{12}$", s=[
    [
      r"\cos\left(\frac{2\pi}{12}+\frac{15\pi}{12}\right)=\cos\left(\frac\pi6+\frac{5\pi}4\right)",
      r"",
    ],
    [
      r"=\cos\tfrac\pi6\cos\tfrac{5\pi}4-\sin\tfrac\pi6\sin\tfrac{5\pi}4=\left(\tfrac{\sqrt3}2\right)\left(-\tfrac{\sqrt2}2\right)-\left(\tfrac12\right)\left(-\tfrac{\sqrt2}2\right)",
      r"",
    ],
    [r"=\frac{\sqrt2-\sqrt6}{4}", r""],
  ]),
  dict(q=r"Find $\cos173^\circ\cos83^\circ+\sin173^\circ\sin83^\circ$", s=[
    [r"=\cos(173^\circ-83^\circ)=\cos90^\circ=0", r""],
  ]),
  dict(q=r"Write $\cos(90^\circ+x)$ as a function of $x$", s=[
    [r"\cos90^\circ\cos x-\sin90^\circ\sin x=-\sin x", r""],
    [
      r"\text{similarly: }\cos(270^\circ-x)=-\sin x,\ \cos(180^\circ+x)=-\cos x,\ \cos(180^\circ-x)=-\cos x",
      r"",
    ],
  ]),
  dict(q=r"Find $\tan\frac{13\pi}{12}$", s=[
    [
      r"\tan\left(\frac{4\pi}{12}+\frac{9\pi}{12}\right)=\tan\left(\frac\pi3+\frac{3\pi}4\right)=\frac{\sqrt3+(-1)}{1-(\sqrt3)(-1)}",
      r"",
    ],
    [
      r"=\frac{\sqrt3-1}{\sqrt3+1}\cdot\frac{\sqrt3-1}{\sqrt3-1}=\frac{3-2\sqrt3+1}{3-1}=2-\sqrt3",
      r"",
    ],
  ]),
  dict(q=r"Find $\dfrac{\tan100^\circ-\tan70^\circ}{1+\tan100^\circ\tan70^\circ}$ and $\dfrac{1+\tan85^\circ\cot50^\circ}{\tan85^\circ-\cot50^\circ}$", s=[
    [r"\tan(100^\circ-70^\circ)=\tan30^\circ=\frac{\sqrt3}3", r""],
    [
      r"\cot50^\circ=\tan40^\circ\Rightarrow\frac{1+\tan85^\circ\tan40^\circ}{\tan85^\circ-\tan40^\circ}=\frac1{\tan(85^\circ-40^\circ)}=\frac{1}{\tan45^\circ}=1",
      r"",
    ],
  ]),
  dict(q=r"If $\sin\alpha=\frac5{13},\ \frac\pi2<\alpha<\pi$, find $14\tan\left(\frac\pi4-\alpha\right)$", s=[
    [
      r"\alpha\text{ in QII: triangle }5,12,13\Rightarrow\tan\alpha=-\frac5{12}",
      r"نرسم المثلث في الربع الثاني: tan سالب",
    ],
    [
      r"14\cdot\frac{\tan\frac\pi4-\tan\alpha}{1+\tan\frac\pi4\tan\alpha}=14\cdot\frac{1+\frac5{12}}{1-\frac5{12}}",
      r"قانون tan(A − B) و tan(π/4) = 1",
    ],
    [r"=14\cdot\frac{17}{7}=34", r"نبسط الكسر"],
  ]),
  dict(q=r"If $\tan\alpha=2$ and $\tan\beta=3$, find $\tan\left(\frac\pi2-\alpha+\beta\right)$", s=[
    [
      r"=\frac{\tan(\frac\pi2-\alpha)+\tan\beta}{1-\tan(\frac\pi2-\alpha)\tan\beta}=\frac{\cot\alpha+\tan\beta}{1-\cot\alpha\tan\beta}",
      r"",
    ],
    [r"=\frac{\frac12+3}{1-\frac12(3)}=\frac{1+6}{2-3}=-7", r""],
    [
      r"\text{or: }\tan\left(\tfrac\pi2-(\alpha-\beta)\right)=\cot(\alpha-\beta)=\frac{1+\tan\alpha\tan\beta}{\tan\alpha-\tan\beta}=-7",
      r"",
    ],
  ]),
  dict(q=r"Verify: $\dfrac{1+\tan x}{1-\tan x}=\tan\left(\frac\pi4+x\right)$", s=[
    [
      r"\text{LHS}=\frac{\tan\frac\pi4+\tan x}{1-\tan\frac\pi4\tan x}=\tan\left(\tfrac\pi4+x\right)=\text{RHS}",
      r"tan(π/4) = 1",
    ],
  ]),
  dict(q=r"Verify: $\sin\left(\frac\pi2-x\right)=\sin\left(\frac\pi2+x\right)$", s=[
    [r"\text{LHS}=\sin\tfrac\pi2\cos x-\cos\tfrac\pi2\sin x=\cos x", r""],
    [r"\text{RHS}=\sin\tfrac\pi2\cos x+\cos\tfrac\pi2\sin x=\cos x", r""],
  ]),
  dict(q=r"Evaluate: $\sin\left(\tan^{-1}\frac43-\cos^{-1}\frac{12}{13}\right)$", s=[
    [
      r"A=\tan^{-1}\tfrac43\ (\text{QI}):\ \sin A=\tfrac45,\ \cos A=\tfrac35",
      r"نرسم مثلث 3-4-5",
    ],
    [r"B=\cos^{-1}\tfrac{12}{13}\ (\text{QI}):\ \sin B=\tfrac5{13}", r"نرسم مثلث 5-12-13"],
    [
      r"\sin(A-B)=\left(\tfrac45\right)\left(\tfrac{12}{13}\right)-\left(\tfrac35\right)\left(\tfrac5{13}\right)=\frac{33}{65}",
      r"قانون sin(A − B)",
    ],
  ]),
  dict(q=r"Evaluate $\sin(\theta-\phi)$: $\tan\theta=\frac43$, $\theta$ in QIII; $\sin\phi=-\frac{\sqrt{10}}{10}$, $\phi$ in QIV", s=[
    [
      r"\sin\theta=-\tfrac45,\ \cos\theta=-\tfrac35;\quad\sin\phi=-\tfrac1{\sqrt{10}},\ \cos\phi=\tfrac3{\sqrt{10}}",
      r"",
    ],
    [
      r"\sin(\theta-\phi)=\left(-\tfrac45\right)\left(\tfrac3{\sqrt{10}}\right)-\left(-\tfrac35\right)\left(-\tfrac1{\sqrt{10}}\right)",
      r"",
    ],
    [r"=\frac{-15}{5\sqrt{10}}=-\frac{3\sqrt{10}}{10}", r""],
  ]),
  dict(q=r"Rewrite $\sin x+\cos x$ in the form $k\sin(x+\alpha)$", s=[
    [r"a=1,\ b=1,\ k=\sqrt2", r""],
    [
      r"\cos\alpha=\tfrac1{\sqrt2},\ \sin\alpha=\tfrac1{\sqrt2}\Rightarrow\alpha=\tfrac\pi4\ (\text{QI})",
      r"",
    ],
    [r"\sin x+\cos x=\sqrt2\sin\left(x+\tfrac\pi4\right)", r""],
  ]),
  dict(q=r"Write $y=-\sin x+\sqrt3\cos x$ as $k\sin(x+\alpha)$", s=[
    [r"a=-1,\ b=\sqrt3,\ k=2", r"k = √(1 + 3) = 2"],
    [
      r"\cos\alpha=-\tfrac12,\ \sin\alpha=\tfrac{\sqrt3}2\Rightarrow\alpha\text{ in QII},\ \alpha=\tfrac{2\pi}3",
      r"cos سالب و sin موجب ← الربع الثاني",
    ],
    [r"y=2\sin\left(x+\tfrac{2\pi}3\right)", r"نعوّض k و α"],
  ]),
  dict(q=r"Find the phase shift of $f(x)=-\sin2x+\sqrt3\cos2x$", s=[
    [
      r"k=2,\ \alpha=\tfrac{2\pi}3\Rightarrow f(x)=2\sin\left(2x+\tfrac{2\pi}3\right)",
      r"",
    ],
    [r"\text{phase shift}=-\frac cb=-\frac{2\pi/3}{2}=-\frac\pi3", r""],
  ]),
  dict(q=r"Find the range of $f(x)=-3\sin x+4\cos x+3$", s=[
    [r"a=-3,\ b=4,\ k=5\Rightarrow f(x)=5\sin(x+\alpha)+3", r""],
    [r"R=[-k+d,\ k+d]=[-5+3,\ 5+3]=[-2,8]", r""],
  ]),
],
mist=[
  [r"\cos(A+B)=\cos A\cos B+\sin A\sin B", r"\cos(A+B)=\cos A\cos B-\sin A\sin B", r"في cos الإشارة تنعكس، وفي sin تبقى نفسها."],
],
diff=[
  [
    r"sin vs cos formulas",
    r"$\sin$: نفس الإشارة وترتيب (sin cos + cos sin). $\cos$: إشارة معكوسة وترتيب (cos cos ∓ sin sin).",
  ],
]))

L7.append(dict(s=r"7.3", ch=7, t=r"Double-Angle, Half-Angle", ar=r"ضعف الزاوية ونصف الزاوية",
ov=[
  r"قوانين ضعف الزاوية تطلع مباشرة من قوانين الجمع لما تحط $B=A$: مثلًا $\sin2A=\sin(A+A)=2\sin A\cos A$. و $\cos2A$ لها ثلاث صيغ، تختار اللي تناسب سؤالك.",
  r"قوانين نصف الزاوية تطلع من صيغ $\cos2x$: لما تحل $\cos2x=2\cos^2x-1$ لـ $\cos x$ وتبدل $x$ بـ $\frac A2$. الإشارة $\pm$ تحددها من ربع الزاوية $\frac A2$ (مو ربع $A$).",
  r"وتفيد بعد في تنزيل الأس (Lowering powers): تحول $\sin^4x$ مثلًا لتعبير فيه $\cos$ بأس واحد بس.",
],
key=[
  [r"sin 2A", r"\sin2A=2\sin A\cos A", r""],
  [r"cos 2A", r"\cos2A=\cos^2A-\sin^2A=1-2\sin^2A=2\cos^2A-1", r""],
  [r"tan 2A", r"\tan2A=\frac{2\tan A}{1-\tan^2A}", r""],
  [r"sin A/2", r"\sin\frac A2=\pm\sqrt{\frac{1-\cos A}{2}}", r"الإشارة من ربع A/2"],
  [r"cos A/2", r"\cos\frac A2=\pm\sqrt{\frac{1+\cos A}{2}}", r""],
  [
    r"tan A/2",
    r"\begin{aligned}\tan\frac A2&=\frac{\sin A}{1+\cos A}=\frac{1-\cos A}{\sin A}\\&=\pm\sqrt{\frac{1-\cos A}{1+\cos A}}\end{aligned}",
    r"",
  ],
  [
    r"Lowering powers",
    r"\sin^2\frac A2=\frac{1-\cos A}{2},\quad 2\cos^2\frac A2=1+\cos A",
    r"",
  ],
],
steps=[
  r"حدد ربع الزاوية المعطاة وارسم المثلث عشان تطلع $\sin$ و $\cos$ بالإشارة الصحيحة.",
  r"اختر القانون المناسب: لو عندك $\sin x$ بس استخدم $\cos2x=1-2\sin^2x$، ولو عندك $\cos x$ استخدم $2\cos^2x-1$.",
  r"في نصف الزاوية: حوّل حدود $x$ لحدود $\frac x2$ (مثلًا $\pi<x<\frac{3\pi}2\Rightarrow\frac\pi2<\frac x2<\frac{3\pi}4$) وحدد الإشارة منها.",
  r"لما تشوف شكل مفكوك مثل $2\sin A\cos A$ أو $2\cos^2A-1$ ارجعه لـ $\sin2A$ أو $\cos2A$.",
],
ex=[
  dict(q=r"Given $\sin x=\frac8{17}$ and $\cos x<0$, find $\sin2x$, $\cos2x$, $\tan2x$", s=[
    [r"x\text{ in QII: triangle }8,-15,17", r"cos سالب و sin موجب ← الربع الثاني، والمجاور −15"],
    [
      r"\sin2x=2\left(\tfrac8{17}\right)\left(-\tfrac{15}{17}\right)=-\frac{240}{289}",
      r"sin 2x = 2 sin x cos x",
    ],
    [
      r"\cos2x=\left(-\tfrac{15}{17}\right)^2-\left(\tfrac8{17}\right)^2=\frac{225-64}{289}=\frac{161}{289}",
      r"cos 2x = cos²x − sin²x",
    ],
    [r"\tan2x=\frac{\sin2x}{\cos2x}=-\frac{240}{161}", r"tan = sin ÷ cos"],
  ]),
  dict(q=r"Find the six trigonometric functions of $x$ if $\cos2x=-\frac{12}{13}$ and $180^\circ<x<270^\circ$", s=[
    [r"\cos2x=1-2\sin^2x\Rightarrow-\tfrac{12}{13}=1-2\sin^2x", r""],
    [r"\sin^2x=\tfrac{25}{26}\Rightarrow\sin x=-\tfrac5{\sqrt{26}}", r"QIII"],
    [r"\cos x=-\tfrac1{\sqrt{26}},\quad\tan x=5", r""],
    [
      r"\csc x=-\tfrac{\sqrt{26}}5,\quad\sec x=-\sqrt{26},\quad\cot x=\tfrac15",
      r"مقلوباتها",
    ],
  ]),
  dict(q=r"Find: $2\sin22.5^\circ\cos22.5^\circ$, $\cos^2\frac\pi{12}-\sin^2\frac\pi{12}$, $\cos^2\frac\pi8-\frac12$", s=[
    [r"\sin45^\circ=\frac{\sqrt2}2", r""],
    [r"\cos\frac\pi6=\frac{\sqrt3}2", r""],
    [
      r"\frac12\left(2\cos^2\tfrac\pi8-1\right)=\frac12\cos\frac\pi4=\frac{\sqrt2}4",
      r"",
    ],
  ]),
  dict(q=r"Find: $\dfrac{\tan15^\circ}{1-\tan^215^\circ}$ and $\frac14-\frac12\cos^2\frac\pi{12}$", s=[
    [
      r"\frac12\cdot\frac{2\tan15^\circ}{1-\tan^215^\circ}=\frac12\tan30^\circ=\frac{\sqrt3}6",
      r"",
    ],
    [
      r"-\frac14\left(2\cos^2\tfrac\pi{12}-1\right)=-\frac14\cos\frac\pi6=-\frac{\sqrt3}8",
      r"",
    ],
  ]),
  dict(q=r"Simplify $2\cos^25x-1$", s=[
    [r"=\cos10x", r""],
  ]),
  dict(q=r"If $\cos3x=A\cos^3x+B\cos x$, find $A+B$", s=[
    [r"\cos(2x+x)=\cos2x\cos x-\sin2x\sin x", r""],
    [
      r"=(2\cos^2x-1)\cos x-2\sin^2x\cos x=2\cos^3x-\cos x-2(1-\cos^2x)\cos x",
      r"",
    ],
    [r"=4\cos^3x-3\cos x\Rightarrow A=4,\ B=-3", r""],
  ], a=r"A+B=1"),
  dict(q=r"Simplify: $\dfrac{4\tan x\cos^2x-2\tan x}{1-\tan^2x}$", s=[
    [
      r"=\frac{2\tan x(2\cos^2x-1)}{1-\tan^2x}=\tan2x\cdot\cos2x=\sin2x",
      r"",
    ],
  ]),
  dict(q=r"Simplify: $\dfrac{\cot^2x-1}{2\cot x}$ and $\tan8x-\tan8x\tan^24x$", s=[
    [r"\frac{1-\tan^2x}{2\tan x}=\frac1{\tan2x}=\cot2x", r"اضرب في tan² x"],
    [
      r"\tan8x(1-\tan^24x)=\frac{2\tan4x}{1-\tan^24x}(1-\tan^24x)=2\tan4x",
      r"",
    ],
  ]),
  dict(q=r"Find the exact value of $\sin22.5^\circ$ and $\tan75^\circ$", s=[
    [
      r"\sin\frac{45^\circ}2=+\sqrt{\frac{1-\cos45^\circ}2}=\frac{\sqrt{2-\sqrt2}}2",
      r"QI",
    ],
    [
      r"\tan\frac{150^\circ}2=\frac{1-\cos150^\circ}{\sin150^\circ}=\frac{1+\frac{\sqrt3}2}{\frac12}=2+\sqrt3",
      r"150/2 = 75، و tan(A/2) = (1 − cos A)/sin A",
    ],
  ]),
  dict(q=r"If $\cos x=-\frac37,\ \pi<x<\frac{3\pi}2$, find $\sin\frac x2$ and $\cos\frac x2$", s=[
    [r"\frac\pi2<\frac x2<\frac{3\pi}4\ (\text{QII})", r"نقسم حدود x على 2"],
    [
      r"\sin\frac x2=+\sqrt{\frac{1+\frac37}{2}}=\sqrt{\frac{10}{14}}=\frac{\sqrt{35}}7",
      r"sin موجب في الربع الثاني",
    ],
    [
      r"\cos\frac x2=-\sqrt{\frac{1-\frac37}{2}}=-\sqrt{\frac4{14}}=-\frac{\sqrt{14}}7",
      r"cos سالب في الربع الثاني",
    ],
  ]),
  dict(q=r"Simplify: $\pm\sqrt{\frac{1-\cos8x}2}$, $\dfrac{1-\cos\frac{2\pi}3}{\sin\frac{2\pi}3}$, $\dfrac{\tan\frac x2+\cot\frac x2}{\cot\frac x2-\tan\frac x2}$", s=[
    [r"\sin4x", r""],
    [r"\tan\frac\pi3=\sqrt3", r""],
    [
      r"\frac{\frac{1-\cos x}{\sin x}+\frac{1+\cos x}{\sin x}}{\frac{1+\cos x}{\sin x}-\frac{1-\cos x}{\sin x}}=\frac{2}{2\cos x}=\sec x",
      r"",
    ],
  ]),
  dict(q=r"Verify: $\dfrac{2}{1+\cos x}-\tan^2\frac x2=1$ and $\dfrac{\sin2x}{2\sin x}=\cos^2\frac x2-\sin^2\frac x2$", s=[
    [
      r"\frac2{1+\cos x}-\frac{1-\cos x}{1+\cos x}=\frac{1+\cos x}{1+\cos x}=1",
      r"",
    ],
    [
      r"\frac{2\sin x\cos x}{2\sin x}=\cos x=\cos2\left(\tfrac x2\right)=\cos^2\tfrac x2-\sin^2\tfrac x2",
      r"",
    ],
  ]),
  dict(q=r"Rewrite $\sin^4x$ in terms of the first power of cosine", s=[
    [
      r"(\sin^2x)^2=\left(\frac{1-\cos2x}2\right)^2=\frac{1-2\cos2x+\cos^22x}4",
      r"sin²x = (1 − cos 2x)/2",
    ],
    [r"=\frac14-\frac12\cos2x+\frac14\cdot\frac{1+\cos4x}2", r"نطبق نفس القانون على cos²2x"],
    [r"=\frac38-\frac12\cos2x+\frac18\cos4x", r"نجمع الثوابت: 1/4 + 1/8 = 3/8"],
  ]),
  dict(q=r"Write $\cos4x$ in terms of $x$", s=[
    [r"\cos2(2x)=2\cos^22x-1=2(2\cos^2x-1)^2-1", r""],
    [r"=8\cos^4x-8\cos^2x+1", r""],
  ]),
  dict(q=r"Find the value of $2\sin427.5^\circ$", s=[
    [
      r"2\sin(427.5^\circ-360^\circ)=2\sin67.5^\circ=2\sin\frac{135^\circ}2",
      r"",
    ],
    [
      r"=2\sqrt{\frac{1-\cos135^\circ}2}=2\sqrt{\frac{2+\sqrt2}4}=\sqrt{2+\sqrt2}",
      r"",
    ],
  ]),
  dict(q=r"Evaluate $\sin\left(\frac12\sin^{-1}\frac14\right)$", s=[
    [
      r"A=\sin^{-1}\tfrac14,\ A\text{ in QI},\ \cos A=\tfrac{\sqrt{15}}4",
      r"",
    ],
    [
      r"\sin\frac A2=+\sqrt{\frac{1-\frac{\sqrt{15}}4}2}=\sqrt{\frac{4-\sqrt{15}}8}",
      r"0 < A/2 < π/4",
    ],
  ]),
],
mist=[
  [r"\cos\frac x2\ \text{sign from the quadrant of } x", r"\text{sign from the quadrant of }\frac x2", r"مثال الملف: x في الثالث بس x/2 في الثاني، فـ cos(x/2) سالب."],
],
diff=[
  [
    r"Which cos 2A form?",
    r"$\cos^2A-\sin^2A$ لما يكون عندك الثنتين، $1-2\sin^2A$ لما عندك sin بس، و $2\cos^2A-1$ لما عندك cos بس.",
  ],
]))

L7.append(dict(s=r"7.4–7.5", ch=7, t=r"Trigonometric Equations", ar=r"حل المعادلات المثلثية",
ov=[
  r"المعادلة المثلثية تختلف عن المتطابقة: صحيحة بس لقيم معينة، وشغلك تلقاها. أول شي: الإشارة تحدد الربع، والقيمة تحدد الزاوية المرجعية.",
  r"عندنا أكثر من طريقة: خطية (تجمع وتطلع عامل مشترك)، تربيعية (تحلل مثل معادلة الدرجة الثانية)، بالمتطابقات (لما يكون فيه دالتين أو زاويتين مختلفة)، وبزوايا مضاعفة مثل $\sin3x$.",
  r"القاعدة الذهبية: لازم توصل لدالة وحدة وزاوية وحدة. ولو ربعت الطرفين لازم ترجع تتأكد من الحلول. وإذا فيه tan أو cot أو sec أو csc تأكد إن الحلول معرّفة.",
  r"لما تكون الزاوية $kx$: وسّع الفترة. مثلًا $x\in[0,2\pi)$ يعني $3x\in[0,6\pi)$، فتاخذ كل الحلول في الفترة الكبيرة وبعدين تقسم.",
],
key=[
  [
    r"Sign → quadrant",
    r"\sin\theta=-\tfrac{\sqrt3}2\Rightarrow\text{QIII, QIV},\ \theta'=60^\circ",
    r"القيمة تعطي الزاوية المرجعية",
  ],
  [r"All solutions (period 2π)", r"x=\theta+2n\pi", r""],
  [r"All solutions (difference π)", r"x=\tfrac\pi2+n\pi,\quad x=\tfrac\pi4+n\pi", r"لما الحلين بينهم π بالضبط"],
  [r"Multiple angle", r"x\in[0,2\pi)\Rightarrow kx\in[0,2k\pi)", r""],
  [r"Range check", r"\sin x=2\notin[-1,1]\Rightarrow\text{no solution}", r"sin ما يطلع برا [−1, 1]"],
],
steps=[
  r"خلّ المعادلة دالة وحدة وزاوية وحدة (استخدم المتطابقات أو قانون الضعف أو Reduction formula).",
  r"إذا فيه عامل مشترك أو شكل تربيعي: حلّل واكتب كل عامل = صفر.",
  r"لكل معادلة بسيطة: الإشارة تعطي الأرباع والقيمة تعطي الزاوية المرجعية.",
  r"إذا الزاوية مضاعفة وسّع الفترة، وبعدين اقسم على المعامل.",
  r"شيل الحلول اللي برا المدى أو اللي تخلي دالة غير معرّفة، وإذا ربعت تأكد من كل حل بالتعويض.",
],
ex=[
  dict(q=r"Find all $\theta$ in $[0,360^\circ)$: $\sin\theta=-\frac{\sqrt3}2$ and $\tan\theta=-1$", s=[
    [
      r"\sin<0:\ \text{QIII, QIV},\ \theta'=60^\circ\Rightarrow\theta=240^\circ,\ 300^\circ",
      r"180 + 60 في الثالث و 360 − 60 في الرابع",
    ],
    [
      r"\tan<0:\ \text{QII, QIV},\ \theta'=45^\circ\Rightarrow\theta=135^\circ,\ 315^\circ",
      r"180 − 45 في الثاني و 360 − 45 في الرابع",
    ],
  ]),
  dict(q=r"Solve $\cos x\cot x=-\cos x$ over $[0,360^\circ)$", s=[
    [r"\cos x\cot x+\cos x=0\Rightarrow\cos x(\cot x+1)=0", r""],
    [r"\cos x=0\Rightarrow x=90^\circ,\ 270^\circ", r""],
    [r"\cot x=-1\Rightarrow x=135^\circ,\ 315^\circ", r""],
  ]),
  dict(q=r"Solve $\sin^2x-\sin x-2=0$ over $[0,2\pi)$", s=[
    [r"(\sin x-2)(\sin x+1)=0", r"تربيعية في sin x، نحللها"],
    [r"\sin x=2\notin[-1,1]\Rightarrow\text{no solution}", r"sin ما يطلع برا [−1, 1]"],
    [r"\sin x=-1\Rightarrow x=\frac{3\pi}2", r"sin x = −1 عند أسفل الدائرة"],
  ]),
  dict(q=r"Solve $\cot x-\sqrt3=\csc x$ over $[0,2\pi)$", s=[
    [
      r"\text{square both sides: }\cot^2x-2\sqrt3\cot x+3=\csc^2x=1+\cot^2x",
      r"عشان نستخدم فيثاغورس",
    ],
    [
      r"-2\sqrt3\cot x=-2\Rightarrow\cot x=\frac1{\sqrt3}\Rightarrow\tan x=\sqrt3\Rightarrow x=\frac\pi3,\ \frac{4\pi}3",
      r"",
    ],
    [
      r"x=\tfrac\pi3:\ \tfrac1{\sqrt3}-\sqrt3=-\tfrac2{\sqrt3}\ne\tfrac2{\sqrt3}\ \text{(rejected)}",
      r"",
    ],
    [
      r"x=\tfrac{4\pi}3:\ \tfrac1{\sqrt3}-\sqrt3=-\tfrac2{\sqrt3}=\csc\tfrac{4\pi}3\ \text{(accepted)}",
      r"",
    ],
  ], a=r"x=\frac{4\pi}{3}"),
  dict(q=r"Solve $2\cos\frac x2-\sqrt2=0$: (A) over $[0,2\pi)$ (B) all solutions", s=[
    [
      r"\cos\frac x2=\frac{\sqrt2}2\Rightarrow\frac x2=\frac\pi4\text{ or }\frac{7\pi}4",
      r"",
    ],
    [r"\text{(A) } x=\frac\pi2\ \ (\tfrac{7\pi}2\notin[0,2\pi))", r""],
    [r"\text{(B) } x=\frac\pi2+4n\pi,\quad x=\frac{7\pi}2+4n\pi", r""],
  ]),
  dict(q=r"Solve $\cos2x=\sin x$ over $[0,2\pi)$", s=[
    [r"1-2\sin^2x=\sin x\Rightarrow2\sin^2x+\sin x-1=0", r"زاوية وحدة ودالة وحدة"],
    [r"(2\sin x-1)(\sin x+1)=0", r"نحلل التربيعية"],
    [
      r"\sin x=\tfrac12\Rightarrow x=\tfrac\pi6,\ \tfrac{5\pi}6;\quad\sin x=-1\Rightarrow x=\tfrac{3\pi}2",
      r"sin موجب في الأول والثاني",
    ],
  ]),
  dict(q=r"Solve $\cos^2x-\sin^2x=0,\ x\in[0,2\pi)$", s=[
    [
      r"2\cos^2x-1=0\Rightarrow\cos x=\pm\tfrac1{\sqrt2}\Rightarrow x=\tfrac\pi4,\tfrac{3\pi}4,\tfrac{5\pi}4,\tfrac{7\pi}4",
      r"",
    ],
    [
      r"\text{2nd method: }\cos2x=0,\ 2x\in[0,4\pi)\Rightarrow2x=\tfrac\pi2,\tfrac{3\pi}2,\tfrac{5\pi}2,\tfrac{7\pi}2",
      r"",
    ],
  ]),
  dict(q=r"Solve $\sin3x=-1,\ x\in[0,2\pi)$", s=[
    [
      r"3x\in[0,6\pi):\ 3x=\tfrac{3\pi}2,\ \tfrac{7\pi}2,\ \tfrac{11\pi}2",
      r"نوسّع الفترة: 3x من 0 إلى 6π",
    ],
    [r"x=\frac\pi2,\ \frac{7\pi}6,\ \frac{11\pi}6", r"نقسم على 3"],
  ]),
  dict(q=r"Solve $\sin^2\frac x2-2=0$ and $\sin x\cos x=\frac14$ on $[0,2\pi)$", s=[
    [
      r"\sin\frac x2=\pm\sqrt2\notin[-1,1]\Rightarrow\text{no solution}",
      r"",
    ],
    [
      r"2\sin x\cos x=\tfrac12\Rightarrow\sin2x=\tfrac12,\ 2x\in[0,4\pi)",
      r"",
    ],
    [
      r"2x=\tfrac\pi6,\tfrac{5\pi}6,\tfrac{13\pi}6,\tfrac{17\pi}6\Rightarrow x=\tfrac\pi{12},\tfrac{5\pi}{12},\tfrac{13\pi}{12},\tfrac{17\pi}{12}",
      r"",
    ],
  ]),
  dict(q=r"Solve $\sin2x=2\cos^2x$ (all solutions)", s=[
    [r"2\sin x\cos x=2\cos^2x\Rightarrow\cos x(\sin x-\cos x)=0", r""],
    [r"\cos x=0\Rightarrow x=\tfrac\pi2+n\pi", r""],
    [
      r"\sin x=\cos x\Rightarrow\tan x=1\Rightarrow x=\tfrac\pi4+n\pi",
      r"",
    ],
  ]),
  dict(q=r"Solve $\sqrt3\sin x+\cos x=2,\ 0\le x<2\pi$", s=[
    [
      r"k=2,\ \cos\alpha=\tfrac{\sqrt3}2,\ \sin\alpha=\tfrac12\Rightarrow\alpha=\tfrac\pi6",
      r"Reduction formula",
    ],
    [
      r"2\sin\left(x+\tfrac\pi6\right)=2\Rightarrow x+\tfrac\pi6=\tfrac\pi2",
      r"",
    ],
    [r"x=\frac\pi3", r""],
  ]),
  dict(q=r"Find the sum of all solutions of $\sin3x\cos x-\cos3x\sin x-\frac12=0,\ x\in[0,2\pi)$", s=[
    [r"\sin(3x-x)=\tfrac12\Rightarrow\sin2x=\tfrac12", r""],
    [
      r"x=\tfrac\pi{12},\ \tfrac{5\pi}{12},\ \tfrac{13\pi}{12},\ \tfrac{17\pi}{12}",
      r"",
    ],
  ], a=r"\text{sum}=\frac{36\pi}{12}=3\pi"),
  dict(q=r"Solve $\cos^{-1}x+\tan^{-1}1=\frac{11\pi}{12}$", s=[
    [
      r"\cos^{-1}x=\tfrac{11\pi}{12}-\tfrac\pi4=\tfrac{2\pi}3\in[0,\pi]",
      r"",
    ],
    [r"x=\cos\tfrac{2\pi}3=-\tfrac12", r""],
  ]),
  dict(q=r"If $\arcsin2x+\arccos\frac13=\pi$, find $x$", s=[
    [
      r"A=\cos^{-1}\tfrac13,\ \cos A=\tfrac13,\ \sin A=\tfrac{2\sqrt2}3",
      r"",
    ],
    [
      r"\sin^{-1}2x=\pi-A\Rightarrow2x=\sin(\pi-A)=\sin A=\tfrac{2\sqrt2}3",
      r"",
    ],
    [r"x=\frac{\sqrt2}3", r""],
  ]),
],
mist=[
  [
    r"\text{keep all answers after squaring}",
    r"\text{substitute each answer back to check}",
    r"التربيع ممكن يدخل حلول غلط، فلازم تعوّض كل حل في المعادلة الأصلية.",
  ],
  [r"\sin3x=-1\Rightarrow3x=\tfrac{3\pi}2\ \text{only}", r"3x\in[0,6\pi)\Rightarrow3\text{ solutions}", r"وسّع الفترة قبل ما تقسم."],
],
diff=[
  [
    r"Identity vs equation",
    r"المتطابقة صحيحة لكل القيم وتثبتها، والمعادلة صحيحة لقيم معينة وتحلها.",
  ],
]))
