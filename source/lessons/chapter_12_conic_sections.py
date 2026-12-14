L12=[]
L12.append(dict(s="12.1", ch=12, t="Parabolas", ar="القطع المكافئ",
ov=[
r"القطوع المخروطية (Conic sections) هي الأشكال اللي تطلع لما مستوى يقطع مخروط مزدوج: قطع مكافئ (Parabola)، دائرة (Circle)، قطع ناقص (Ellipse)، وقطع زائد (Hyperbola).",
r"التعريف: القطع المكافئ هو كل النقاط في المستوى اللي بعدها عن نقطة ثابتة $F$ (البؤرة Focus) = بعدها عن خط ثابت $l$ (الدليل Directrix). يعني $FM=MD$.",
r"لو البؤرة $(0,p)$ والدليل $y=-p$، ونقطة $(x,y)$ على القطع: نساوي المسافتين ونربع: $x^2+(y-p)^2=(y+p)^2$، وبعد الاختصار يطلع $x^2=4py$. والرأس (Vertex) في $(0,0)$.",
r"وخاصية الانعكاس: الأشعة اللي تطلع من البؤرة تنعكس موازية للمحور، وعشان كذا القطع المكافئ يستخدم في الدش، وأنوار السيارة، والجسور، والنوافير، وحركة المقذوفات، والطباخ الشمسي.",
r"لما ينتقل الرأس لـ $(h,k)$: نفس الشي بس نكتب $(x-h)$ و $(y-k)$. وإذا جاتك المعادلة مو بالشكل القياسي، كمّل المربع (Complete the square) أول."
],
key=[
["Derivation", r"\sqrt{(x-0)^2+(y-p)^2}=\sqrt{(x-x)^2+(y+p)^2}\Rightarrow x^2=4py", ""],
["Focus inside", r"\text{the focus is located inside the parabola}", ""],
["Vertical, vertex (0, 0)", r"x^2=4py,\ F(0,p),\ y=-p", "axis x = 0"],
["Up / down", r"p>0\text{ opens up},\ p<0\text{ opens down}", ""],
["Horizontal, vertex (0, 0)", r"y^2=4px,\ F(p,0),\ x=-p", "axis y = 0"],
["Right / left", r"p>0\text{ opens right},\ p<0\text{ opens left}", ""],
["Vertical, vertex (h, k)", r"(x-h)^2=4p(y-k),\ F(h,k+p),\ y=k-p", ""],
["Horizontal, vertex (h, k)", r"(y-k)^2=4p(x-h),\ F(h+p,k),\ x=h-p", ""],
],
steps=[
r"Standard form: إذا المعادلة مو قياسية، كمّل المربع للمتغير المربع، ثم اقسم عشان تطلع $(x-h)^2=4p(y-k)$ أو $(y-k)^2=4p(x-h)$.",
r"Direction: $x$ مربعة ← فوق أو تحت. $y$ مربعة ← يمين أو يسار. والإشارة تحدد الجهة.",
r"Vertex و $p$: الرأس $(h,k)$، وساوِ المعامل بـ $4p$ وطلّع $p$.",
r"Focus: امشِ من الرأس مسافة $p$ داخل القطع. Directrix: امشِ $p$ للجهة الثانية. Axis: الخط اللي يمر بالرأس والبؤرة.",
r"Domain و Range: القطع الطالع لفوق مداه $[k,\infty)$، واللي يفتح لليسار مجاله $(-\infty,h]$، وهكذا."
],
ex=[
dict(q=r"Find the vertex, focus, axis, directrix, direction, domain and range of $y-4=(x+2)^2$", s=[
 [r"(x+2)^2=1(y-4)\Rightarrow\text{up},\ V(-2,4)",""],
 [r"4p=1\Rightarrow p=\tfrac14",""],
 [r"F\left(-2,4+\tfrac14\right)=\left(-2,\tfrac{17}4\right),\ \text{directrix }y=4-\tfrac14=\tfrac{15}4",""],
 [r"\text{axis }x=-2,\ D=(-\infty,\infty),\ R=[4,\infty)",""]]),
dict(q=r"Same for $x+3y^2+18y+22=0$", s=[
 [r"3y^2+18y=-x-22\Rightarrow y^2+6y+9=-\tfrac13x-\tfrac{22}3+9","نكمّل المربع: نضيف (6/2)² = 9"],
 [r"(y+3)^2=-\tfrac13x+\tfrac53=-\tfrac13(x-5)",""],
 [r"\text{left},\ V(5,-3),\ 4p=\tfrac13\Rightarrow p=\tfrac1{12}",""],
 [r"F\left(5-\tfrac1{12},-3\right)=\left(\tfrac{59}{12},-3\right),\ \text{directrix }x=5+\tfrac1{12}=\tfrac{61}{12}",""],
 [r"\text{axis }y=-3,\ D=(-\infty,5],\ R=(-\infty,\infty)",""]]),
dict(q=r"Write an equation: focus $(-3,3)$, directrix $x=1$", s=[
 [r"\text{focus left of directrix}\Rightarrow\text{opens left}",""],
 [r"2p=4\Rightarrow p=2,\ V(-1,3)","الرأس في النص بين البؤرة والدليل"],
 [r"(y-k)^2=-4p(x-h)",""]], a=r"(y-3)^2=-8(x+1)"),
dict(q=r"An arch in the shape of a parabola is 12 ft high and 12 ft wide at the base. How wide is the arch 9 feet up?", s=[
 [r"\text{down},\ V(0,12):\ (x-0)^2=-4p(y-12)",""],
 [r"(6,0):\ 36=-4p(0-12)=48p\Rightarrow p=\tfrac{36}{48}=\tfrac34",""],
 [r"x^2=-3(y-12)",""],
 [r"(x,9):\ x^2=-3(9-12)=9\Rightarrow x=\pm3",""]], a=r"\text{width}=3-(-3)=6\text{ feet}"),
],
mist=[
[r"4p=1\Rightarrow p=1", r"4p=1\Rightarrow p=\tfrac14", "لا تنسى تقسم على 4."],
[r"\text{focus outside the curve}", r"\text{focus inside the curve}", "البؤرة دايم داخل القطع، والدليل برا."],
],
diff=[["Vertical vs horizontal", r"لو $x$ هي المربعة: المحور رأسي ويفتح فوق أو تحت. لو $y$ هي المربعة: المحور أفقي ويفتح يمين أو يسار."]],
qs=[
dict(q=r"The focus of the parabola $2(2y-4)^2=64(x-1)$ is", o=[r"(3,1)",r"(4,1)",r"(3,2)",r"(2,3)",r"(1,4)"], a=None),
dict(q=r"The equation in standard form of the parabola that has vertex $(1,-1)$, axis of symmetry parallel to the x-axis and passes through the origin is", o=[r"(y+1)^2=-(x-1)",r"(y+1)^2=(x-1)",r"(y+1)^2=-4(x-1)",r"(x-1)^2=-(y-1)",r"(x-1)^2=-4(y-1)"], a=None),
dict(q=r"The vertex and directrix of the parabola $y-4=\frac1{16}(x+4)^2$ are", o=[r"(-4,4),\ y=0",r"(4,-4),\ y=-8",r"(-4,4),\ y=-12",r"(4,-4),\ x=0",r"(-4,4),\ y=8"], a=None),
]
))

L12.append(dict(s="12.2", ch=12, t="Ellipses", ar="القطع الناقص",
ov=[
r"التعريف: القطع الناقص هو كل النقاط في المستوى اللي مجموع بعدها عن نقطتين ثابتتين (البؤرتين Foci) ثابت ويساوي $2a$.",
r"له محورين تماثل: المحور الأكبر (Major axis) الأطول، والمحور الأصغر (Minor axis) الأقصر. والبؤرتين دايم على المحور الأكبر. نص المحور الأكبر هو المركز (Center)، وطرفينه هم الرؤوس (Vertices). وانتبه: رسمه مو دالة.",
r"في القطع الناقص: $a$ أكبر رقم (نص المحور الأكبر)، و $b$ نص المحور الأصغر، و $c$ بعد البؤرة عن المركز، والعلاقة $c^2=a^2-b^2$.",
r"ونعرف نوعه من المقام الأكبر: لو الرقم الأكبر تحت $x^2$ فهو أفقي، ولو تحت $y^2$ فهو رأسي. والاختلاف المركزي (Eccentricity) $e=\frac ca$ ودايم أقل من $1$.",
r"ولو جت معادلة فيها جذر مثل $\frac y2=\sqrt{1-\frac{x^2}{25}}$: نربع الطرفين عشان نلقى القطع، بس الرسم يكون نصه بس حسب إشارة الجذر."
],
key=[
["Definition", r"d(P,F)+d(P,F')=2a", ""],
["Not a function", r"\text{the graph of an ellipse is not the graph of a function}", ""],
["Horizontal, center (0, 0)", r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\ a>b", "V(±a, 0), minor (0, ±b), F(±c, 0)"],
["Vertical, center (0, 0)", r"\frac{x^2}{b^2}+\frac{y^2}{a^2}=1,\ a>b", "V(0, ±a), minor (±b, 0), F(0, ±c)"],
["Horizontal, center (h, k)", r"\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1", "V(h ± a, k), F(h ± c, k), minor (h, k ± b)"],
["Vertical, center (h, k)", r"\frac{(y-k)^2}{a^2}+\frac{(x-h)^2}{b^2}=1", "V(h, k ± a), F(h, k ± c), minor (h ± b, k)"],
["c", r"c^2=a^2-b^2", ""],
["Eccentricity", r"e=\frac ca<1", ""],
["Type", r"\text{larger number under }x^2\Rightarrow\text{horizontal; under }y^2\Rightarrow\text{vertical}", ""],
],
steps=[
r"Standard form: لو فيه حدود $x$ و $y$ عادية، جمّع وكمّل المربع لكل متغير (وأضف نفس المقدار للطرف الثاني مضروب في المعامل)، ثم اقسم عشان الطرف اليمين يصير $1$.",
r"Type: المقام الأكبر تحت $x^2$ ← أفقي، تحت $y^2$ ← رأسي. والمركز $(h,k)$.",
r"$a^2$ = المقام الأكبر، $b^2$ = الأصغر، و $c^2=a^2-b^2$.",
r"الرؤوس على بعد $a$ من المركز، والبؤرتين على بعد $c$، وأطراف المحور الأصغر على بعد $b$. و $e=\frac ca$.",
r"Domain و Range: من أطراف القطع، مثل $[h-a,h+a]$ للأفقي."
],
ex=[
dict(q=r"Graph $\frac{(x-2)^2}{25}+\frac{(y-1)^2}{4}=1$: center, vertices, foci, minor axis, domain, range, $e$", s=[
 [r"\text{horizontal},\ C(2,1),\ a=5,\ b=2",""],
 [r"c^2=25-4=21\Rightarrow c=\sqrt{21}",""],
 [r"V(-3,1),(7,1);\ F(2\pm\sqrt{21},1);\ \text{minor }(2,-1),(2,3)",""],
 [r"D=[-3,7],\ R=[-1,3],\ e=\frac{\sqrt{21}}5<1",""]]),
dict(q=r"Same for $4x^2-16x+9y^2+54y=-61$", s=[
 [r"4(x^2-4x+4)+9(y^2+6y+9)=-61+16+81","نضيف 4×4 و 9×9 للطرف الثاني"],
 [r"4(x-2)^2+9(y+3)^2=36\Rightarrow\frac{(x-2)^2}9+\frac{(y+3)^2}4=1",""],
 [r"\text{horizontal},\ C(2,-3),\ a=3,\ b=2,\ c=\sqrt5",""],
 [r"V(-1,-3),(5,-3);\ F(2\pm\sqrt5,-3);\ \text{minor }(2,-5),(2,-1)",""],
 [r"D=[-1,5],\ R=[-5,-1],\ e=\frac{\sqrt5}3<1",""]]),
dict(q=r"Write an equation: eccentricity $\frac34$, foci $(0,-9),(0,9)$", s=[
 [r"\text{vertical},\ C(0,0),\ c=9",""],
 [r"e=\frac ca=\frac34\Rightarrow\frac9a=\frac34\Rightarrow a=12",""],
 [r"b^2=a^2-c^2=144-81=63",""]], a=r"\frac{y^2}{144}+\frac{x^2}{63}=1"),
dict(q=r"Graph $\frac y2=\sqrt{1-\frac{x^2}{25}}$, give the domain and range", s=[
 [r"\text{square both sides: }\frac{y^2}4=1-\frac{x^2}{25}\Rightarrow\frac{x^2}{25}+\frac{y^2}4=1",""],
 [r"\frac y2\ge0\Rightarrow y\ge0","النص الفوقي بس"]], a=r"D=[-5,5],\ R=[0,2]"),
],
mist=[
[r"c^2=a^2+b^2", r"c^2=a^2-b^2", "في القطع الناقص نطرح (الجمع للقطع الزائد)."],
[r"a\text{ always under }x^2", r"a^2=\text{the larger denominator}", "a هو الأكبر دايم، ومكانه يحدد النوع."],
],
diff=[["Horizontal vs vertical", r"نشوف وين الرقم الأكبر: تحت $x^2$ ← المحور الأكبر أفقي والرؤوس $(h\pm a,k)$. تحت $y^2$ ← رأسي والرؤوس $(h,k\pm a)$."]],
qs=[
dict(q=r"The vertices of the ellipse $2x^2+3y^2-28x+30y+167=0$ are", o=[r"(7+\sqrt3,-5),(7-\sqrt3,-5)",r"(-7+\sqrt3,-5),(-7-\sqrt3,-5)",r"(7,-5+\sqrt2),(7,-5-\sqrt2)",r"(-7,-5+\sqrt2),(-7,-5-\sqrt2)",r"(7+\sqrt3,5),(7-\sqrt3,5)"], a=None),
dict(q=r"An ellipse has its center at $(3,-2)$. If its major axis is horizontal of length $10$ and one of the end points of the minor axis is $(3,1)$, then one of its foci is", o=[r"(-1,2)",r"(-2,3)",r"(3,2)",r"(7,-2)",r"(3,-6)"], a=None),
dict(q=r"The length of the major axis of an ellipse with foci at $(3,2)$ and $(3,5)$ that passes through the point $(-1,2)$ is", o=[r"12",r"9",r"4",r"10",r"6"], a=1, w=r"طول المحور الأكبر $2a$ = مجموع بعدي النقطة عن البؤرتين: بعدها عن $(3,2)$ هو $4$، وعن $(3,5)$ هو $5$. إذن $2a=5+4=9$. (في الملف الخيار مكتوب 8 ومصحح بخط اليد إلى 9.)"),
dict(q=r"If $e$ is the eccentricity and $L$ the length of the minor axis of the ellipse $4x^2+8y^2=12$, then $\frac Le=$", o=[r"2\sqrt3",r"\frac{\sqrt2}2",r"\frac{\sqrt6}2",r"2\sqrt2",r"\frac{\sqrt3}3"], a=None),
]
))

L12.append(dict(s="12.3", ch=12, t="Hyperbolas", ar="القطع الزائد",
ov=[
r"التعريف: القطع الزائد هو كل النقاط في المستوى اللي القيمة المطلقة للفرق بين بعدها عن نقطتين ثابتتين (البؤرتين) ثابتة وتساوي $2a$.",
r"الفرق عن القطع الناقص: هنا المعادلة فيها طرح بين $x^2$ و $y^2$، والعلاقة $c^2=a^2+b^2$ (جمع). والمحور اللي يربط الرأسين اسمه المحور القاطع (Transverse axis).",
r"نعرف النوع من الحد الموجب: لو $x^2$ موجب فهو أفقي، ولو $y^2$ موجب فهو رأسي. ومقام الحد الموجب هو $a^2$، ومقام السالب هو $b^2$ (حتى لو أصغر).",
r"وللقطع الزائد خطوط تقارب (Asymptotes) تمر دايم بالمركز $(h,k)$: معادلتها $y-k=m(x-h)$، والميل $m=\pm\frac ba$ للأفقي و $m=\pm\frac ab$ للرأسي.",
r"والاختلاف المركزي $e=\frac ca$ هنا دايم أكبر من $1$."
],
key=[
["Definition", r"|d(P,F')-d(P,F)|=2a", ""],
["Horizontal, center (0, 0)", r"\frac{x^2}{a^2}-\frac{y^2}{b^2}=1", "V(±a, 0), F(±c, 0), y = ±(b/a)x"],
["Vertical, center (0, 0)", r"\frac{y^2}{a^2}-\frac{x^2}{b^2}=1", "V(0, ±a), F(0, ±c), y = ±(a/b)x"],
["c", r"c^2=a^2+b^2", ""],
["Asymptotes", r"\text{always pass through the center }(h,k)", ""],
["Horizontal, center (h, k)", r"\frac{(x-h)^2}{a^2}-\frac{(y-k)^2}{b^2}=1", "V(h ± a, k), F(h ± c, k)"],
["Asymptotes (horizontal)", r"y-k=\pm\frac ba(x-h)", ""],
["Vertical, center (h, k)", r"\frac{(y-k)^2}{a^2}-\frac{(x-h)^2}{b^2}=1", "V(h, k ± a), F(h, k ± c)"],
["Asymptotes (vertical)", r"y-k=\pm\frac ab(x-h)", ""],
["Type", r"x^2\text{ positive}\Rightarrow\text{horizontal; }y^2\text{ positive}\Rightarrow\text{vertical}", ""],
["a² and b²", r"a^2=\text{denominator of the positive term},\ b^2=\text{of the negative term}", ""],
["Eccentricity", r"e=\frac ca>1", ""],
],
steps=[
r"Standard form: كمّل المربع، ثم اقسم عشان الطرف اليمين يصير $1$ (لو طلع سالب، اقسم على السالب فيتبدل الحدين).",
r"Type: الحد الموجب يحدد النوع، ومقامه $a^2$، ومقام السالب $b^2$، و $c^2=a^2+b^2$.",
r"الرؤوس على بعد $a$ من المركز، والبؤرتين على بعد $c$ (على المحور القاطع).",
r"Asymptotes: $y-k=\pm\frac ba(x-h)$ للأفقي، أو $\pm\frac ab$ للرأسي.",
r"Domain و Range: للأفقي $D=(-\infty,h-a]\cup[h+a,\infty)$ و $R=(-\infty,\infty)$، وللرأسي بالعكس."
],
ex=[
dict(q=r"Graph $4y^2-25x^2=100$: center, vertices, foci, asymptotes, domain, range", s=[
 [r"\div100:\ \frac{y^2}{25}-\frac{x^2}4=1\Rightarrow\text{vertical},\ C(0,0)",""],
 [r"a=5,\ b=2,\ c^2=25+4=29\Rightarrow c=\sqrt{29}",""],
 [r"V(0,\pm5),\ F(0,\pm\sqrt{29}),\ y=\pm\frac ab x=\pm\frac52x",""],
 [r"D=(-\infty,\infty),\ R=(-\infty,-5]\cup[5,\infty),\ e=\frac{\sqrt{29}}5>1",""]]),
dict(q=r"Same for $4y^2-16y-9x^2+18x=-43$", s=[
 [r"4(y^2-4y+4)-9(x^2-2x+1)=-43+16-9",""],
 [r"4(y-2)^2-9(x-1)^2=-36\ \div(-36):\ \frac{(x-1)^2}4-\frac{(y-2)^2}9=1","القسمة على سالب قلبت الحدين"],
 [r"\text{horizontal},\ C(1,2),\ a=2,\ b=3,\ c=\sqrt{13}",""],
 [r"V(-1,2),(3,2);\ F(1\pm\sqrt{13},2)",""],
 [r"y-2=\pm\tfrac32(x-1)\Rightarrow3x-2y+1=0,\ 3x+2y-7=0",""],
 [r"D=(-\infty,-1]\cup[3,\infty),\ R=(-\infty,\infty)",""]]),
dict(q=r"Write an equation: foci $(\pm3\sqrt5,0)$, asymptotes $y=\pm2x$", s=[
 [r"\text{horizontal},\ C(0,0),\ c=3\sqrt5",""],
 [r"\text{slope }2=\frac ba\Rightarrow b=2a",""],
 [r"c^2=a^2+b^2:\ 45=a^2+4a^2=5a^2\Rightarrow a=3,\ b=6",""]], a=r"\frac{x^2}9-\frac{y^2}{36}=1"),
dict(q=r"Graph $\frac y3=\sqrt{1+\frac{x^2}{16}}$, give the domain and range", s=[
 [r"\text{square: }\frac{y^2}9-\frac{x^2}{16}=1",""],
 [r"\frac y3\ge0\Rightarrow y\ge0","الفرع الفوقي بس"]], a=r"D=(-\infty,\infty),\ R=[3,\infty)"),
],
mist=[
[r"a^2=\text{the larger denominator}", r"a^2=\text{denominator of the positive term}", "في الزائد الإشارة تحدد، مو الحجم."],
[r"\text{asymptotes }y=\pm\tfrac ba x\text{ always}", r"\text{vertical: }\pm\tfrac ab", "الميل يتغير حسب النوع."],
],
diff=[["Ellipse vs hyperbola", r"الناقص: جمع في المعادلة، $c^2=a^2-b^2$، و $e<1$. الزائد: طرح، $c^2=a^2+b^2$، و $e>1$، وله خطوط تقارب."]],
qs=[
dict(q=r"The asymptote with positive slope of the hyperbola $x^2-25y^2-2x-100y-124=0$ is", o=[r"5y-x+11=0",r"5x-y-7=0",r"5y-x-7=0",r"5x-y+7=0",r"5x-y+6=0"], a=None),
dict(q=r"The eccentricity of the hyperbola $4(x-2)^2-25(y+1)^2=-100$ is", o=[r"\frac{\sqrt{29}}2",r"\frac2{29}",r"\sqrt{29}",r"\frac5{29}",r"\frac{\sqrt{29}}5"], a=None),
dict(q=r"Let $P$ be any point on the hyperbola $81x^2+162x-4y^2+16y+29=0$ with foci $F_1$ and $F_2$. If $PF_1$ and $PF_2$ are the distances from $P$ to $F_1$ and $F_2$, then $|PF_1-PF_2|=$", o=[r"8",r"3",r"\frac23",r"\frac43",r"6"], a=None),
dict(q=r"One of the equations of the asymptotes for the hyperbola $4x^2-3y^2+8x+16=0$ is", o=[r"y=-\frac{\sqrt3}2(x+1)",r"y=-\frac{2\sqrt3}3(x+1)",r"y=\frac{2\sqrt3}3(x-1)",r"y=\frac{3\sqrt3}2(x+1)",r"y=\frac{\sqrt3}2(x-1)"], a=None),
dict(q=r"The vertices and foci of the hyperbola $9x^2-4y^2+36x-8y+68=0$ are", o=[r"(-5,-1),(1,-1),(-2\pm\sqrt{13},-1)",r"(-1,1),(5,1),(2\pm\sqrt{13},1)",r"(-1,-5),(-1,1),(-1,-2\pm\sqrt{13})",r"(-2,-4),(-2,2),(-2,-1\pm\sqrt{13})"], a=None),
]
))
