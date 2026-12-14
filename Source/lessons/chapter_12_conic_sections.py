L12 = []

L12.append(dict(s=r"12.1", ch=12, t=r"Parabolas", ar=r"القطع المكافئ",
ov=[
  r"القطوع المخروطية (Conic sections) هي الأشكال اللي تطلع لما مستوى يقطع مخروط مزدوج: قطع مكافئ (Parabola)، دائرة (Circle)، قطع ناقص (Ellipse)، وقطع زائد (Hyperbola).",
  r"التعريف: القطع المكافئ هو كل النقاط في المستوى اللي بعدها عن نقطة ثابتة $F$ (البؤرة Focus) = بعدها عن خط ثابت $l$ (الدليل Directrix). يعني $FM=MD$.",
  r"لو البؤرة $(0,p)$ والدليل $y=-p$، ونقطة $(x,y)$ على القطع: نساوي المسافتين ونربع: $x^2+(y-p)^2=(y+p)^2$، وبعد الاختصار يطلع $x^2=4py$. والرأس (Vertex) في $(0,0)$.",
  r"وخاصية الانعكاس: الأشعة اللي تطلع من البؤرة تنعكس موازية للمحور، وعشان كذا القطع المكافئ يستخدم في الدش، وأنوار السيارة، والجسور، والنوافير، وحركة المقذوفات، والطباخ الشمسي.",
  r"لما ينتقل الرأس لـ $(h,k)$: نفس الشي بس نكتب $(x-h)$ و $(y-k)$. وإذا جاتك المعادلة مو بالشكل القياسي، كمّل المربع (Complete the square) أول.",
],
key=[
  [
    r"Derivation",
    r"\begin{gathered}\sqrt{(x-0)^2+(y-p)^2}\\=\sqrt{(x-x)^2+(y+p)^2}\\\Rightarrow x^2=4py\end{gathered}",
    r"",
  ],
  [r"Focus inside", r"\text{the focus is located inside the parabola}", r""],
  [r"Vertical, vertex (0, 0)", r"x^2=4py,\ F(0,p),\ y=-p", r"axis x = 0"],
  [r"Up / down", r"p>0\text{ opens up},\ p<0\text{ opens down}", r""],
  [r"Horizontal, vertex (0, 0)", r"y^2=4px,\ F(p,0),\ x=-p", r"axis y = 0"],
  [r"Right / left", r"p>0\text{ opens right},\ p<0\text{ opens left}", r""],
  [r"Vertical, vertex (h, k)", r"(x-h)^2=4p(y-k),\ F(h,k+p),\ y=k-p", r""],
  [r"Horizontal, vertex (h, k)", r"(y-k)^2=4p(x-h),\ F(h+p,k),\ x=h-p", r""],
],
steps=[
  r"Standard form: إذا المعادلة مو قياسية، كمّل المربع للمتغير المربع، ثم اقسم عشان تطلع $(x-h)^2=4p(y-k)$ أو $(y-k)^2=4p(x-h)$.",
  r"Direction: $x$ مربعة ← فوق أو تحت. $y$ مربعة ← يمين أو يسار. والإشارة تحدد الجهة.",
  r"Vertex و $p$: الرأس $(h,k)$، وساوِ المعامل بـ $4p$ وطلّع $p$.",
  r"Focus: امشِ من الرأس مسافة $p$ داخل القطع. Directrix: امشِ $p$ للجهة الثانية. Axis: الخط اللي يمر بالرأس والبؤرة.",
  r"Domain و Range: القطع الطالع لفوق مداه $[k,\infty)$، واللي يفتح لليسار مجاله $(-\infty,h]$، وهكذا.",
],
ex=[
  dict(q=r"Find the vertex, focus, axis, directrix, direction, domain and range of $y-4=(x+2)^2$", s=[
    [r"(x+2)^2=1(y-4)\Rightarrow\text{up},\ V(-2,4)", r"x مربعة والمعامل موجب ← يفتح لفوق"],
    [r"4p=1\Rightarrow p=\tfrac14", r"المعامل = 4p"],
    [
      r"F\left(-2,4+\tfrac14\right)=\left(-2,\tfrac{17}4\right),\ \text{directrix }y=4-\tfrac14=\tfrac{15}4",
      r"البؤرة فوق الرأس بـ p، والدليل تحته بـ p",
    ],
    [r"\text{axis }x=-2,\ D=(-\infty,\infty),\ R=[4,\infty)", r"المحور يمر بالرأس"],
  ]),
  dict(q=r"Same for $x+3y^2+18y+22=0$", s=[
    [r"3y^2+18y=-x-22\Rightarrow y^2+6y+9=-\tfrac13x-\tfrac{22}3+9", r"نكمّل المربع: نضيف (6/2)² = 9"],
    [r"(y+3)^2=-\tfrac13x+\tfrac53=-\tfrac13(x-5)", r"نطلّع −1/3 عامل مشترك"],
    [r"\text{left},\ V(5,-3),\ 4p=\tfrac13\Rightarrow p=\tfrac1{12}", r"y مربعة والمعامل سالب ← يسار، و 4p = 1/3"],
    [
      r"F\left(5-\tfrac1{12},-3\right)=\left(\tfrac{59}{12},-3\right),\ \text{directrix }x=5+\tfrac1{12}=\tfrac{61}{12}",
      r"البؤرة يسار الرأس، والدليل يمينه",
    ],
    [r"\text{axis }y=-3,\ D=(-\infty,5],\ R=(-\infty,\infty)", r"يفتح لليسار فـ x ≤ 5"],
  ]),
  dict(q=r"Write an equation: focus $(-3,3)$, directrix $x=1$", s=[
    [r"\text{focus left of directrix}\Rightarrow\text{opens left}", r"البؤرة يسار الدليل، والقطع يفتح جهة البؤرة"],
    [r"2p=4\Rightarrow p=2,\ V(-1,3)", r"الرأس في النص بين البؤرة والدليل"],
    [r"(y-k)^2=-4p(x-h)", r"y مربعة لأنه يفتح يسار"],
  ], a=r"(y-3)^2=-8(x+1)"),
  dict(q=r"An arch in the shape of a parabola is 12 ft high and 12 ft wide at the base. How wide is the arch 9 feet up?", s=[
    [r"\text{down},\ V(0,12):\ (x-0)^2=-4p(y-12)", r"القوس يفتح لتحت والرأس فوق"],
    [
      r"(6,0):\ 36=-4p(0-12)=48p\Rightarrow p=\tfrac{36}{48}=\tfrac34",
      r"النقطة (6, 0) على القوس، نعوّضها",
    ],
    [r"x^2=-3(y-12)", r"4p = 3"],
    [r"(x,9):\ x^2=-3(9-12)=9\Rightarrow x=\pm3", r"نعوّض y = 9"],
  ], a=r"\text{width}=3-(-3)=6\text{ feet}"),
],
mist=[
  [r"4p=1\Rightarrow p=1", r"4p=1\Rightarrow p=\tfrac14", r"لا تنسى تقسم على 4."],
  [r"\text{focus outside the curve}", r"\text{focus inside the curve}", r"البؤرة دايم داخل القطع، والدليل برا."],
],
diff=[
  [
    r"Vertical vs horizontal",
    r"لو $x$ هي المربعة: المحور رأسي ويفتح فوق أو تحت. لو $y$ هي المربعة: المحور أفقي ويفتح يمين أو يسار.",
  ],
]))

L12.append(dict(s=r"12.2", ch=12, t=r"Ellipses", ar=r"القطع الناقص",
ov=[
  r"التعريف: القطع الناقص هو كل النقاط في المستوى اللي مجموع بعدها عن نقطتين ثابتتين (البؤرتين Foci) ثابت ويساوي $2a$.",
  r"له محورين تماثل: المحور الأكبر (Major axis) الأطول، والمحور الأصغر (Minor axis) الأقصر. والبؤرتين دايم على المحور الأكبر. نص المحور الأكبر هو المركز (Center)، وطرفينه هم الرؤوس (Vertices). وانتبه: رسمه مو دالة.",
  r"في القطع الناقص: $a$ أكبر رقم (نص المحور الأكبر)، و $b$ نص المحور الأصغر، و $c$ بعد البؤرة عن المركز، والعلاقة $c^2=a^2-b^2$.",
  r"ونعرف نوعه من المقام الأكبر: لو الرقم الأكبر تحت $x^2$ فهو أفقي، ولو تحت $y^2$ فهو رأسي. والاختلاف المركزي (Eccentricity) $e=\frac ca$ ودايم أقل من $1$.",
  r"ولو جت معادلة فيها جذر مثل $\frac y2=\sqrt{1-\frac{x^2}{25}}$: نربع الطرفين عشان نلقى القطع، بس الرسم يكون نصه بس حسب إشارة الجذر.",
],
key=[
  [r"Definition", r"d(P,F)+d(P,F')=2a", r""],
  [
    r"Not a function",
    r"\text{the graph of an ellipse is not the graph of a function}",
    r"",
  ],
  [r"Horizontal, center (0, 0)", r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\ a>b", r"V(±a, 0), minor (0, ±b), F(±c, 0)"],
  [r"Vertical, center (0, 0)", r"\frac{x^2}{b^2}+\frac{y^2}{a^2}=1,\ a>b", r"V(0, ±a), minor (±b, 0), F(0, ±c)"],
  [r"Horizontal, center (h, k)", r"\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1", r"V(h ± a, k), F(h ± c, k), minor (h, k ± b)"],
  [r"Vertical, center (h, k)", r"\frac{(y-k)^2}{a^2}+\frac{(x-h)^2}{b^2}=1", r"V(h, k ± a), F(h, k ± c), minor (h ± b, k)"],
  [r"c", r"c^2=a^2-b^2", r""],
  [r"Eccentricity", r"e=\frac ca<1", r""],
  [
    r"Type",
    r"\text{larger number under }x^2\Rightarrow\text{horizontal; under }y^2\Rightarrow\text{vertical}",
    r"",
  ],
],
steps=[
  r"Standard form: لو فيه حدود $x$ و $y$ عادية، جمّع وكمّل المربع لكل متغير (وأضف نفس المقدار للطرف الثاني مضروب في المعامل)، ثم اقسم عشان الطرف اليمين يصير $1$.",
  r"Type: المقام الأكبر تحت $x^2$ ← أفقي، تحت $y^2$ ← رأسي. والمركز $(h,k)$.",
  r"$a^2$ = المقام الأكبر، $b^2$ = الأصغر، و $c^2=a^2-b^2$.",
  r"الرؤوس على بعد $a$ من المركز، والبؤرتين على بعد $c$، وأطراف المحور الأصغر على بعد $b$. و $e=\frac ca$.",
  r"Domain و Range: من أطراف القطع، مثل $[h-a,h+a]$ للأفقي.",
],
ex=[
  dict(q=r"Graph $\frac{(x-2)^2}{25}+\frac{(y-1)^2}{4}=1$: center, vertices, foci, minor axis, domain, range, $e$", s=[
    [r"\text{horizontal},\ C(2,1),\ a=5,\ b=2", r"25 تحت x² وهو الأكبر ← أفقي"],
    [r"c^2=25-4=21\Rightarrow c=\sqrt{21}", r"c² = a² − b²"],
    [
      r"V(-3,1),(7,1);\ F(2\pm\sqrt{21},1);\ \text{minor }(2,-1),(2,3)",
      r"الرؤوس على بعد a، والبؤرتين على بعد c من المركز",
    ],
    [r"D=[-3,7],\ R=[-1,3],\ e=\frac{\sqrt{21}}5<1", r"e = c/a"],
  ]),
  dict(q=r"Same for $4x^2-16x+9y^2+54y=-61$", s=[
    [r"4(x^2-4x+4)+9(y^2+6y+9)=-61+16+81", r"نضيف 4×4 و 9×9 للطرف الثاني"],
    [
      r"4(x-2)^2+9(y+3)^2=36\Rightarrow\frac{(x-2)^2}9+\frac{(y+3)^2}4=1",
      r"نقسم على 36",
    ],
    [r"\text{horizontal},\ C(2,-3),\ a=3,\ b=2,\ c=\sqrt5", r"9 تحت x² وهو الأكبر ← أفقي"],
    [
      r"V(-1,-3),(5,-3);\ F(2\pm\sqrt5,-3);\ \text{minor }(2,-5),(2,-1)",
      r"من المركز ± a و ± c و ± b",
    ],
    [r"D=[-1,5],\ R=[-5,-1],\ e=\frac{\sqrt5}3<1", r"المجال بين الرأسين، والمدى بين طرفي المحور الأصغر"],
  ]),
  dict(q=r"Write an equation: eccentricity $\frac34$, foci $(0,-9),(0,9)$", s=[
    [r"\text{vertical},\ C(0,0),\ c=9", r"البؤرتين على محور y ← رأسي، والمركز نص المسافة بينهم"],
    [r"e=\frac ca=\frac34\Rightarrow\frac9a=\frac34\Rightarrow a=12", r"e = c/a"],
    [r"b^2=a^2-c^2=144-81=63", r"c² = a² − b²"],
  ], a=r"\frac{y^2}{144}+\frac{x^2}{63}=1"),
  dict(q=r"Graph $\frac y2=\sqrt{1-\frac{x^2}{25}}$, give the domain and range", s=[
    [
      r"\text{square both sides: }\frac{y^2}4=1-\frac{x^2}{25}\Rightarrow\frac{x^2}{25}+\frac{y^2}4=1",
      r"نربع الطرفين ونرتب",
    ],
    [r"\frac y2\ge0\Rightarrow y\ge0", r"النص الفوقي بس"],
  ], a=r"D=[-5,5],\ R=[0,2]"),
],
mist=[
  [r"c^2=a^2+b^2", r"c^2=a^2-b^2", r"في القطع الناقص نطرح (الجمع للقطع الزائد)."],
  [r"a\text{ always under }x^2", r"a^2=\text{the larger denominator}", r"a هو الأكبر دايم، ومكانه يحدد النوع."],
],
diff=[
  [
    r"Horizontal vs vertical",
    r"نشوف وين الرقم الأكبر: تحت $x^2$ ← المحور الأكبر أفقي والرؤوس $(h\pm a,k)$. تحت $y^2$ ← رأسي والرؤوس $(h,k\pm a)$.",
  ],
]))

L12.append(dict(s=r"12.3", ch=12, t=r"Hyperbolas", ar=r"القطع الزائد",
ov=[
  r"التعريف: القطع الزائد هو كل النقاط في المستوى اللي القيمة المطلقة للفرق بين بعدها عن نقطتين ثابتتين (البؤرتين) ثابتة وتساوي $2a$.",
  r"الفرق عن القطع الناقص: هنا المعادلة فيها طرح بين $x^2$ و $y^2$، والعلاقة $c^2=a^2+b^2$ (جمع). والمحور اللي يربط الرأسين اسمه المحور القاطع (Transverse axis).",
  r"نعرف النوع من الحد الموجب: لو $x^2$ موجب فهو أفقي، ولو $y^2$ موجب فهو رأسي. ومقام الحد الموجب هو $a^2$، ومقام السالب هو $b^2$ (حتى لو أصغر).",
  r"وللقطع الزائد خطوط تقارب (Asymptotes) تمر دايم بالمركز $(h,k)$: معادلتها $y-k=m(x-h)$، والميل $m=\pm\frac ba$ للأفقي و $m=\pm\frac ab$ للرأسي.",
  r"والاختلاف المركزي $e=\frac ca$ هنا دايم أكبر من $1$.",
],
key=[
  [r"Definition", r"|d(P,F')-d(P,F)|=2a", r""],
  [r"Horizontal, center (0, 0)", r"\frac{x^2}{a^2}-\frac{y^2}{b^2}=1", r"V(±a, 0), F(±c, 0), y = ±(b/a)x"],
  [r"Vertical, center (0, 0)", r"\frac{y^2}{a^2}-\frac{x^2}{b^2}=1", r"V(0, ±a), F(0, ±c), y = ±(a/b)x"],
  [r"c", r"c^2=a^2+b^2", r""],
  [r"Asymptotes", r"\text{always pass through the center }(h,k)", r""],
  [r"Horizontal, center (h, k)", r"\frac{(x-h)^2}{a^2}-\frac{(y-k)^2}{b^2}=1", r"V(h ± a, k), F(h ± c, k)"],
  [r"Asymptotes (horizontal)", r"y-k=\pm\frac ba(x-h)", r""],
  [r"Vertical, center (h, k)", r"\frac{(y-k)^2}{a^2}-\frac{(x-h)^2}{b^2}=1", r"V(h, k ± a), F(h, k ± c)"],
  [r"Asymptotes (vertical)", r"y-k=\pm\frac ab(x-h)", r""],
  [
    r"Type",
    r"x^2\text{ positive}\Rightarrow\text{horizontal; }y^2\text{ positive}\Rightarrow\text{vertical}",
    r"",
  ],
  [
    r"a² and b²",
    r"a^2=\text{denominator of the positive term},\ b^2=\text{of the negative term}",
    r"",
  ],
  [r"Eccentricity", r"e=\frac ca>1", r""],
],
steps=[
  r"Standard form: كمّل المربع، ثم اقسم عشان الطرف اليمين يصير $1$ (لو طلع سالب، اقسم على السالب فيتبدل الحدين).",
  r"Type: الحد الموجب يحدد النوع، ومقامه $a^2$، ومقام السالب $b^2$، و $c^2=a^2+b^2$.",
  r"الرؤوس على بعد $a$ من المركز، والبؤرتين على بعد $c$ (على المحور القاطع).",
  r"Asymptotes: $y-k=\pm\frac ba(x-h)$ للأفقي، أو $\pm\frac ab$ للرأسي.",
  r"Domain و Range: للأفقي $D=(-\infty,h-a]\cup[h+a,\infty)$ و $R=(-\infty,\infty)$، وللرأسي بالعكس.",
],
ex=[
  dict(q=r"Graph $4y^2-25x^2=100$: center, vertices, foci, asymptotes, domain, range", s=[
    [
      r"\div100:\ \frac{y^2}{25}-\frac{x^2}4=1\Rightarrow\text{vertical},\ C(0,0)",
      r"نقسم على 100، و y² موجب ← رأسي",
    ],
    [r"a=5,\ b=2,\ c^2=25+4=29\Rightarrow c=\sqrt{29}", r"c² = a² + b²"],
    [r"V(0,\pm5),\ F(0,\pm\sqrt{29}),\ y=\pm\frac ab x=\pm\frac52x", r"رأسي: خطوط التقارب y = ±(a/b)x"],
    [
      r"D=(-\infty,\infty),\ R=(-\infty,-5]\cup[5,\infty),\ e=\frac{\sqrt{29}}5>1",
      r"e = c/a",
    ],
  ]),
  dict(q=r"Same for $4y^2-16y-9x^2+18x=-43$", s=[
    [r"4(y^2-4y+4)-9(x^2-2x+1)=-43+16-9", r"نكمّل المربع لكل متغير"],
    [
      r"4(y-2)^2-9(x-1)^2=-36\ \div(-36):\ \frac{(x-1)^2}4-\frac{(y-2)^2}9=1",
      r"القسمة على سالب قلبت الحدين",
    ],
    [r"\text{horizontal},\ C(1,2),\ a=2,\ b=3,\ c=\sqrt{13}", r"x² موجب ← أفقي"],
    [r"V(-1,2),(3,2);\ F(1\pm\sqrt{13},2)", r"من المركز ± a و ± c"],
    [r"y-2=\pm\tfrac32(x-1)\Rightarrow3x-2y+1=0,\ 3x+2y-7=0", r"y − k = ±(b/a)(x − h)"],
    [r"D=(-\infty,-1]\cup[3,\infty),\ R=(-\infty,\infty)", r"أفقي: x ما يجي بين الرأسين"],
  ]),
  dict(q=r"Write an equation: foci $(\pm3\sqrt5,0)$, asymptotes $y=\pm2x$", s=[
    [r"\text{horizontal},\ C(0,0),\ c=3\sqrt5", r"البؤرتين على محور x ← أفقي"],
    [r"\text{slope }2=\frac ba\Rightarrow b=2a", r"أفقي: الميل = b/a"],
    [r"c^2=a^2+b^2:\ 45=a^2+4a^2=5a^2\Rightarrow a=3,\ b=6", r"نعوّض b = 2a"],
  ], a=r"\frac{x^2}9-\frac{y^2}{36}=1"),
  dict(q=r"Graph $\frac y3=\sqrt{1+\frac{x^2}{16}}$, give the domain and range", s=[
    [r"\text{square: }\frac{y^2}9-\frac{x^2}{16}=1", r"نربع الطرفين"],
    [r"\frac y3\ge0\Rightarrow y\ge0", r"الفرع الفوقي بس"],
  ], a=r"D=(-\infty,\infty),\ R=[3,\infty)"),
],
mist=[
  [r"a^2=\text{the larger denominator}", r"a^2=\text{denominator of the positive term}", r"في الزائد الإشارة تحدد، مو الحجم."],
  [r"\text{asymptotes }y=\pm\tfrac ba x\text{ always}", r"\text{vertical: }\pm\tfrac ab", r"الميل يتغير حسب النوع."],
],
diff=[
  [
    r"Ellipse vs hyperbola",
    r"الناقص: جمع في المعادلة، $c^2=a^2-b^2$، و $e<1$. الزائد: طرح، $c^2=a^2+b^2$، و $e>1$، وله خطوط تقارب.",
  ],
]))
