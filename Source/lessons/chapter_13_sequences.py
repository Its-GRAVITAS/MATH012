L13 = []

L13.append(dict(s=r"13.1", ch=13, t=r"Sequences and Summation Notation", ar=r"المتتابعات ورمز المجموع",
ov=[
  r"أي قائمة أرقام مرتبة نقدر نشوفها كدالة: المدخلات $1,2,3,\dots$ والمخرجات هي أرقام القائمة. فالمتتابعة (Sequence) هي دالة مجالها الأعداد الطبيعية.",
  r"نكتب الحدود $a_1,a_2,a_3,\dots,a_n$ بدل $a(1),a(2),\dots$. و $a_1$ الحد الأول، و $a_n$ الحد النوني (nth term). مثلًا $2,4,6,8,\dots$ حدها النوني $a_n=2n$، فالحد رقم 103 هو $a_{103}=2(103)=206$.",
  r"المتتابعة التعاودية (Recursive): بعض المتتابعات ما لها قانون مباشر، والحد فيها يعتمد على الحدود اللي قبله. مثل متتابعة فيبوناتشي.",
  r"المجاميع الجزئية (Partial sums): $S_n$ هو مجموع أول $n$ حدود. و $S_1,S_2,S_3,\dots$ تكوّن متتابعة المجاميع الجزئية.",
  r"رمز المجموع $\Sigma$ (Sigma): نكتب فيه المجموع باختصار. الحرف $k$ اسمه دليل الجمع (index of summation): نعوّض فيه من البداية للنهاية ونجمع.",
],
key=[
  [r"nth term", r"a_n=a(n),\ n=1,2,3,\dots", r""],
  [r"Fibonacci", r"F_1=1,\ F_2=1,\ F_n=F_{n-1}+F_{n-2}", r"1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, …"],
  [r"Partial sums", r"S_1=a_1,\ S_2=a_1+a_2,\ S_n=a_1+a_2+\cdots+a_n", r""],
  [r"Sigma notation", r"\sum_{k=1}^{n}a_k=a_1+a_2+a_3+\cdots+a_n", r""],
  [r"Sum property 1", r"\sum_{k=1}^n(a_k+b_k)=\sum_{k=1}^na_k+\sum_{k=1}^nb_k", r""],
  [r"Sum property 2", r"\sum_{k=1}^n(a_k-b_k)=\sum_{k=1}^na_k-\sum_{k=1}^nb_k", r""],
  [r"Sum property 3", r"\sum_{k=1}^nca_k=c\left(\sum_{k=1}^na_k\right)", r"c is any real number"],
],
steps=[
  r"لإيجاد الحد النوني من حدود معطاة: دوّر على النمط في البسط والمقام والإشارة كل واحد لحاله.",
  r"إشارة متناوبة ($-,+,-,+$) ← فيها $(-1)^n$. وإذا بدأت موجبة ← $(-1)^{n+1}$.",
  r"للمجموع الجزئي $S_n$: احسب $S_1,S_2,S_3,S_4$ ودوّر على النمط.",
],
ex=[
  dict(q=r"Find the first five terms and the 100th term: (a) $a_n=2n-1$ (d) $r_n=\frac{(-1)^n}{2^n}$", s=[
    [r"a_1=2(1)-1=1,\ a_2=3,\ a_3=5,\ a_4=7,\ a_5=9", r"نعوّض n = 1, 2, 3, 4, 5"],
    [r"a_{100}=2(100)-1=199", r"نعوّض n = 100"],
    [
      r"r_1=\frac{(-1)^1}{2^1}=-\frac12,\ r_2=\frac14,\ r_3=-\frac18,\ r_4=\frac1{16},\ r_5=-\frac1{32}",
      r"الإشارة تتناوب بسبب (−1)ⁿ",
    ],
    [r"r_{100}=\frac{(-1)^{100}}{2^{100}}=\frac1{2^{100}}=2^{-100}", r"100 زوجي فالإشارة موجبة"],
  ]),
  dict(q=r"$a_1=1$ and $a_n=3(a_{n-1}+2)$. Find the first five terms", s=[
    [r"a_2=3(a_1+2)=3(1+2)=9", r"نعوّض الحد اللي قبله"],
    [r"a_3=3(a_2+2)=3(9+2)=33", r"نعوّض a₂ = 9"],
    [r"a_4=3(33+2)=105,\ a_5=3(105+2)=321", r"كل حد من اللي قبله"],
  ], a=r"1,\ 9,\ 33,\ 105,\ 321"),
  dict(q=r"Find the first four partial sums and the nth partial sum of $a_n=\frac1n-\frac1{n+1}$", s=[
    [
      r"a_1=1-\tfrac12=\tfrac12,\ a_2=\tfrac12-\tfrac13=\tfrac16,\ a_3=\tfrac13-\tfrac14=\tfrac1{12},\ a_4=\tfrac14-\tfrac15=\tfrac1{20}",
      r"نعوّض n = 1, 2, 3, 4",
    ],
    [r"S_1=\tfrac12,\ S_2=\tfrac23,\ S_3=\tfrac34,\ S_4=\tfrac45", r"الحدود اللي في النص تروح مع بعض"],
  ], a=r"S_n=\frac n{n+1}"),
  dict(q=r"Write using sigma notation: (a) $1^3+2^3+3^3+\cdots+7^3$ (b) $\sqrt3+\sqrt4+\sqrt5+\cdots+\sqrt{77}$", s=[
    [r"(a)\ \sum_{k=1}^{7}k^3", r"نبدأ k من 1 ونوقف عند 7"],
    [
      r"(b)\ \sum_{k=3}^{77}\sqrt k=\sum_{k=1}^{75}\sqrt{k+2}=\sum_{k=2}^{76}\sqrt{k+1}",
      r"نقدر نغيّر بداية الدليل ونعدّل العبارة",
    ],
  ]),
],
mist=[
  [r"\sum_{i=1}^{6}2=2", r"\sum_{i=1}^{6}2=2(6)", r"الثابت ينجمع 6 مرات."],
],
diff=[
  [
    r"Formula vs recursive",
    r"القانون المباشر يعطيك أي حد على طول (مثل $a_{100}$). التعاودي لازم تحسب الحدود اللي قبله واحد واحد.",
  ],
]))

L13.append(dict(s=r"13.2", ch=13, t=r"Arithmetic Sequences", ar=r"المتتابعات الحسابية",
ov=[
  r"المتتابعة الحسابية (Arithmetic): نبدأ برقم $a$ ونضيف له نفس الثابت $d$ كل مرة: $a,\ a+d,\ a+2d,\ a+3d,\dots$",
  r"$a$ الحد الأول، و $d$ الفرق المشترك (Common difference) لأن الفرق بين أي حدين متتاليين $=d$. والحد النوني $a_n=a+(n-1)d$.",
  r"المجموع الجزئي: Gauss وهو صغير جمع $1+2+\cdots+100$ بسرعة: كتب المجموع مرة عادي ومرة بالعكس وجمعهم، فطلع كل زوج $101$. نفس الفكرة تعطينا قانون مجموع أي متتابعة حسابية.",
  r"$S_n$ = متوسط الحد الأول والأخير × عدد الحدود. ولو ما تعرف الحد الأخير، استخدم القانون اللي فيه $d$.",
],
key=[
  [r"Arithmetic sequence", r"a,\;a+d,\;a+2d,\;a+3d,\dots", r""],
  [r"nth term", r"a_n=a+(n-1)d", r""],
  [r"Common difference", r"d=a_2-a_1", r"2nd term − 1st term"],
  [r"Partial sum 1", r"S_n=\frac n2\left[2a+(n-1)d\right]", r""],
  [r"Partial sum 2", r"S_n=n\left(\frac{a+a_n}2\right)", r""],
  [
    r"Is it arithmetic?",
    r"\text{arithmetic if the difference between consecutive terms is the same}",
    r"",
  ],
],
steps=[
  r"طلّع $a$ و $d$ ($d$ = الحد الثاني − الأول).",
  r"لو معطى حدين: اكتب كل واحد بشكل $a+(n-1)d$، واطرح المعادلتين عشان تطلع $d$، ثم عوّض وطلع $a$.",
  r"للمجموع: لو تعرف الحد الأخير بس، طلّع ترتيبه $n$ من $a_n=a+(n-1)d$ أول.",
  r"لو المطلوب عدد الحدود اللي مجموعها معطى: عوّض في $S_n$ وحل معادلة تربيعية، وارفض $n$ السالبة.",
],
ex=[
  dict(q=r"Find the common difference, the nth term and the 300th term of $13,\ 7,\ 1,\ -5,\dots$", s=[
    [r"d=7-13=-6;\quad a_5=-11,\ a_6=-17", r"d = الحد الثاني − الأول"],
    [r"a_n=13+(n-1)(-6)=-6n+19", r"a_n = a + (n − 1)d"],
    [r"a_{300}=-6(300)+19=-1800+19", r"نعوّض n = 300"],
  ], a=r"a_{300}=-1781"),
  dict(q=r"The 11th term of an arithmetic sequence is $52$, and the 19th term is $92$. Find the 1000th term", s=[
    [r"a_{11}=a+10d=52,\ a_{19}=a+18d=92", r"نكتب الحدين بقانون a_n"],
    [r"\text{subtract: }-8d=-40\Rightarrow d=5", r"نطرح المعادلتين عشان تروح a"],
    [r"a+10(5)=52\Rightarrow a=2,\ a_n=2+(n-1)(5)=5n-3", r"نعوّض d"],
  ], a=r"a_{1000}=5000-3=4997"),
  dict(q=r"Find the partial sum $3+7+11+15+\cdots+159$", s=[
    [r"a=3,\ d=4,\ a_n=159", r"نحتاج ترتيب الحد الأخير"],
    [r"159=3+(n-1)(4)\Rightarrow\frac{156}4=n-1\Rightarrow n=40", r"نطلّع ترتيب الحد الأخير"],
    [r"S_{40}=40\left(\frac{3+159}2\right)=20(162)", r"S_n = n(a + a_n)/2"],
  ], a=r"3240"),
  dict(q=r"How many terms of $5,\ 7,\ 9,\dots$ must be added to get $572$?", s=[
    [r"572=\frac n2\left[2(5)+(n-1)(2)\right]", r"a = 5 و d = 2، و S_n = 572"],
    [r"572=5n+n^2-n\Rightarrow n^2+4n-572=0", r"نفك ونرتب"],
    [r"(n+26)(n-22)=0\Rightarrow n=-26\ \text{(rejected)},\ n=22", r"572 = 2 × 2 × 11 × 13"],
  ], a=r"22\text{ terms}"),
],
mist=[
  [r"a_n=a+nd", r"a_n=a+(n-1)d", r"الحد الأول ما فيه d، فنضرب في n − 1."],
  [r"\text{use }n=159", r"\text{find the order }n\text{ first}", r"159 قيمة الحد الأخير، مو عدد الحدود."],
],
diff=[
  [
    r"Two sum formulas",
    r"$S_n=\frac n2[2a+(n-1)d]$ لما تعرف $d$. و $S_n=n\left(\frac{a+a_n}2\right)$ لما تعرف الحد الأخير.",
  ],
]))

L13.append(dict(s=r"13.3", ch=13, t=r"Geometric Sequences", ar=r"المتتابعات الهندسية",
ov=[
  r"المتتابعة الهندسية (Geometric): تبدأ برقم $a$ وتضرب كل مرة في نفس الثابت $r\ne0$: $a,\ ar,\ ar^2,\ ar^3,\dots$. (الحسابية نجمع، والهندسية نضرب.) وتجي كثير في المال ونمو السكان.",
  r"$a$ الحد الأول، و $r$ النسبة المشتركة (Common ratio) لأن نسبة أي حد للي قبله $=r$. والحد النوني $a_n=ar^{n-1}$.",
  r"المجموع الجزئي: نضرب $S_n$ في $r$ ونطرح من $S_n$، فكل الحدود اللي في النص تروح ويبقى $S_n-rS_n=a-ar^n$، ومنها القانون.",
  r"المتسلسلة اللانهائية (Infinite series): نكمل الجمع بلا نهاية. مثل الكيكة: تاكل نصها، بعدين نص الباقي، وهكذا. المجموع يقرب من $1$ ولا يتعداه. لو $S_n$ تقرب من رقم $S$ نقول المتسلسلة متقاربة (Converges) و $S$ مجموعها، وإلا فهي متباعدة (Diverges).",
  r"المتسلسلة الهندسية اللانهائية: لو $|r|<1$ فإن $r^n$ تقرب من صفر، فالمجموع $S=\frac a{1-r}$. ولو $|r|\ge1$ تكون متباعدة.",
],
key=[
  [r"Geometric sequence", r"a,\;ar,\;ar^2,\;ar^3,\;ar^4,\dots", r""],
  [r"nth term", r"a_n=ar^{n-1}", r""],
  [r"Common ratio", r"r=\frac{a_2}{a_1}=\frac{a_3}{a_2}=\cdots", r""],
  [r"Partial sum", r"S_n=a\frac{1-r^n}{1-r},\ r\ne1", r"also S_n = (a − arⁿ)/(1 − r)"],
  [r"Infinite geometric series", r"|r|<1:\ \sum_{k=1}^{\infty}ar^{k-1}=\frac a{1-r}", r"converges"],
  [r"Diverges", r"|r|\ge1\Rightarrow\text{the series diverges}", r""],
],
steps=[
  r"طلّع $a$ و $r$ ($r$ = الحد الثاني ÷ الأول).",
  r"لو معطى حدين: اكتب كل واحد $ar^{n-1}$ واقسم المعادلتين عشان تروح $a$ ويطلع $r$، ثم عوّض.",
  r"للمجموع لين حد معيّن: $ar^n$ هو الحد اللي بعد الأخير، فتقدر تستخدم $S_n=\frac{a-ar^n}{1-r}$ مباشرة.",
  r"للمتسلسلة اللانهائية: تأكد أول إن $|r|<1$، بعدين $S=\frac a{1-r}$.",
],
ex=[
  dict(q=r"Find the common ratio, the nth term and the eighth term of $5,\ 15,\ 45,\ 135,\dots$", s=[
    [r"a=5,\ r=\frac{15}5=3", r"r = الحد الثاني ÷ الأول"],
    [r"a_n=5(3)^{n-1}", r"a_n = a rⁿ⁻¹"],
  ], a=r"a_8=5(3)^{7}"),
  dict(q=r"The third term of a geometric sequence is $\frac{63}4$, and the sixth term is $\frac{1701}{32}$. Find the fifth term", s=[
    [r"a_3=ar^2=\frac{63}4,\ a_6=ar^5=\frac{1701}{32}", r"نكتب الحدين بقانون a_n"],
    [r"\text{divide: }r^3=\frac{27}8\Rightarrow r=\frac32", r"1701 ÷ 63 = 27"],
    [
      r"a\left(\tfrac32\right)^2=\frac{63}4\Rightarrow a=\frac{63}4\div\frac94=7",
      r"نعوّض r",
    ],
    [
      r"a_n=7\left(\tfrac32\right)^{n-1},\ a_5=7\left(\tfrac32\right)^4=7\left(\tfrac{81}{16}\right)",
      r"نعوّض n = 5",
    ],
  ], a=r"a_5=\frac{567}{16}"),
  dict(q=r"Find the sum $\sum_{k=1}^{6}7\left(-\frac23\right)^{k-1}$", s=[
    [r"a=7,\ r=-\tfrac23,\ n=6", r"من شكل المجموع: a هو الحد الأول"],
    [
      r"S=\frac{7\left(1-\left(-\frac23\right)^6\right)}{1+\frac23}=\frac{7\left(1-\frac{64}{729}\right)}{\frac53}",
      r"S_n = a(1 − rⁿ)/(1 − r)",
    ],
    [
      r"=\frac{7\left(\frac{665}{729}\right)}{\frac53}=\frac{7(665)}{5(243)}",
      r"نبسط",
    ],
  ], a=r"\frac{7(133)}{243}=\frac{931}{243}"),
  dict(q=r"Find the fraction that represents $2.3\overline{51}$", s=[
    [
      r"2.3\overline{51}=2.3+0.0515151\ldots=2.3+\frac{51}{1000}+\frac{51}{100000}+\cdots",
      r"نفصل الجزء اللي يتكرر",
    ],
    [r"\text{infinite geometric: }a=\frac{51}{1000},\ r=\frac1{100}", r"كل حد = اللي قبله ÷ 100"],
    [r"S=\frac a{1-r}=\frac{51/1000}{99/100}=\frac{51}{990}", r"|r| < 1، فنستخدم S = a/(1 − r)"],
  ], a=r"\frac{23}{10}+\frac{51}{990}=\frac{2328}{990}=\frac{388}{165}"),
],
mist=[
  [r"a_n=ar^n", r"a_n=ar^{n-1}", r"الحد الأول $a$ ما فيه $r$."],
  [r"\text{use }S=\frac a{1-r}\text{ when }|r|\ge1", r"|r|\ge1\Rightarrow\text{diverges}", r"القانون يشتغل بس لما $|r|<1$."],
],
diff=[
  [
    r"Arithmetic vs geometric",
    r"الحسابية: نجمع $d$ ثابت، و $a_n=a+(n-1)d$. الهندسية: نضرب في $r$ ثابت، و $a_n=ar^{n-1}$.",
  ],
]))
