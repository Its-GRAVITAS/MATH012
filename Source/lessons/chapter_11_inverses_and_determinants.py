
L11.append(dict(s=r"11.3", ch=11, t=r"Inverses of Matrices and Matrix Equations", ar=r"معكوس المصفوفة ومعادلات المصفوفات",
ov=[
  r"مصفوفة الوحدة (Identity) $I_n$ مصفوفة مربعة كلها أصفار إلا القطر الرئيسي كله $1$. وهي مثل الرقم $1$ في الضرب: $I_nA=AI_n=A$.",
  r"المعكوس (Inverse): لو $A$ مصفوفة $n\times n$ و $|A|\ne0$ فلها معكوس $A^{-1}$ بحيث $A^{-1}A=AA^{-1}=I_n$. ونلقاه بإننا نكتب $[A\mid I_n]$ ونسوي عمليات صفوف لين اليسار يصير $I_n$، واللي يطلع يمين هو $A^{-1}$.",
  r"معادلات المصفوفات: النظام الخطي نكتبه $AX=B$، حيث $A$ مصفوفة المعاملات و $X$ المتغيرات و $B$ الثوابت. ونضرب الطرفين من اليسار في $A^{-1}$ فيطلع $X=A^{-1}B$.",
  r"وفيه قواعد للمحددات مع الضرب والمعكوس لازم تحفظها، لأنها تجي كثير في الأسئلة.",
],
key=[
  [
    r"Identity",
    r"I_2=\begin{bmatrix}1&0\\0&1\end{bmatrix},\ I_3=\begin{bmatrix}1&0&0\\0&1&0\\0&0&1\end{bmatrix}",
    r"",
  ],
  [r"Inverse", r"A^{-1}A=AA^{-1}=I_n", r"A is n×n and |A| ≠ 0"],
  [
    r"Inverse of 2×2",
    r"A=\begin{bmatrix}a&b\\c&d\end{bmatrix}\Rightarrow A^{-1}=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}",
    r"",
  ],
  [
    r"No inverse",
    r"|A|=0\Rightarrow A^{-1}\text{ does not exist (}A\text{ is singular)}",
    r"",
  ],
  [r"AX = B", r"X=A^{-1}B", r""],
  [r"XA = B", r"X=BA^{-1}", r""],
  [r"|kA|", r"|kA|=k^n|A|", r"A is n×n"],
  [r"|−A|", r"|-A|=(-1)^n|A|", r""],
  [r"|AB|", r"|AB|=|A|\,|B|", r""],
  [r"|A⁻¹|", r"|A^{-1}|=\frac{1}{|A|}", r"from |A⁻¹A| = |Iₙ| = 1"],
  [r"(AB)⁻¹", r"(AB)^{-1}=B^{-1}A^{-1}", r""],
  [r"Cancellation", r"A,B,C\text{ nonsingular and }AC=BC\Rightarrow A=B", r""],
],
steps=[
  r"Form: اكتب المصفوفة الموسعة $[A\mid I_n]$.",
  r"Row operations: سوّ عمليات صفوف لين الجهة اليسار تصير $[I_n\mid B]$.",
  r"Read: المصفوفة $B$ اللي طلعت يمين هي $A^{-1}$. وتقدر تتأكد: $AA^{-1}=I_n$.",
],
ex=[
  dict(q=r"Find the inverse of $B=\begin{bmatrix}-4&2&0\\1&-1&2\\0&1&4\end{bmatrix}$", s=[
    [
      r"\left[\begin{array}{ccc|ccc}-4&2&0&1&0&0\\1&-1&2&0&1&0\\0&1&4&0&0&1\end{array}\right]",
      r"نكتب [B | I₃]",
    ],
    [
      r"\to\left[\begin{array}{ccc|ccc}8&0&0&-3&-4&2\\0&4&0&-1&-4&2\\0&0&16&1&4&2\end{array}\right]",
      r"بعمليات صفوف (مثل R₁ + 4R₂ → R₂)",
    ],
    [r"\tfrac18R_1,\ \tfrac14R_2,\ \tfrac1{16}R_3", r"نقسم كل صف عشان يصير اليسار I₃"],
    [
      r"B^{-1}=\frac1{16}\begin{bmatrix}-6&-8&4\\-4&-16&8\\1&4&2\end{bmatrix}",
      r"وتحققنا: B·B⁻¹ = I₃",
    ],
  ]),
  dict(q=r"Find $A^{-1}$ for $A=\begin{bmatrix}-2&2\\3&-4\end{bmatrix}$", s=[
    [r"ad-bc=(-2)(-4)-(2)(3)=8-6=2", r"المحدد ad − bc"],
    [
      r"A^{-1}=\frac12\begin{bmatrix}-4&-2\\-3&-2\end{bmatrix}=\begin{bmatrix}-2&-1\\-\frac32&-1\end{bmatrix}",
      r"بدّل a و d، وغيّر إشارة b و c",
    ],
  ]),
  dict(q=r"Solve $5x+2y=-1,\ 2x+3y=15$ using the inverse", s=[
    [
      r"A=\begin{bmatrix}5&2\\2&3\end{bmatrix},\ B=\begin{bmatrix}-1\\15\end{bmatrix},\ |A|=15-4=11",
      r"مصفوفة المعاملات A ومصفوفة الثوابت B",
    ],
    [
      r"X=A^{-1}B=\frac1{11}\begin{bmatrix}3&-2\\-2&5\end{bmatrix}\begin{bmatrix}-1\\15\end{bmatrix}",
      r"X = A⁻¹B، والمعكوس من قانون 2×2",
    ],
    [
      r"=\frac1{11}\begin{bmatrix}-33\\77\end{bmatrix}=\begin{bmatrix}-3\\7\end{bmatrix}",
      r"نضرب: صف في عمود",
    ],
  ], a=r"x=-3,\ y=7"),
  dict(q=r"$A,B$ are $4\times4$ with $|A|=3,\ |B|=5$. Find $|AB|,\ |A^{-1}|,\ |2A^{-1}|,\ |3B|$ and $|AB|-|2A^{-1}|$", s=[
    [r"|AB|=|A||B|=3(5)=15", r"|AB| = |A| |B|"],
    [r"|A^{-1}|=\frac1{|A|}=\frac13", r"|A⁻¹| = 1/|A|"],
    [r"|2A^{-1}|=2^4\cdot\frac13=\frac{16}3", r"n = 4"],
    [r"|3B|=3^4\cdot5=405", r"|kB| = kⁿ |B|، و n = 4"],
    [r"|AB|-|2A^{-1}|=15-\frac{16}3=\frac{29}3", r"نطرح"],
  ]),
],
mist=[
  [r"(AB)^{-1}=A^{-1}B^{-1}", r"(AB)^{-1}=B^{-1}A^{-1}", r"الترتيب ينعكس."],
  [r"|kA|=k|A|", r"|kA|=k^n|A|", r"k تنضرب في كل صف، فتطلع أس n (حجم المصفوفة)."],
],
diff=[
  [
    r"AX = B vs XA = B",
    r"في $AX=B$ نضرب من اليسار: $X=A^{-1}B$. وفي $XA=B$ نضرب من اليمين: $X=BA^{-1}$. لأن ضرب المصفوفات مو تبديلي.",
  ],
]))

L11.append(dict(s=r"11.4", ch=11, t=r"Determinants", ar=r"المحددات",
ov=[
  r"كل مصفوفة مربعة $n\times n$ لها عدد حقيقي اسمه المحدد (Determinant) ونكتبه $|A|$. للمصفوفة $2\times2$: ضرب القطر الرئيسي ناقص ضرب القطر الثاني.",
  r"للـ $3\times3$ فيه طريقة الأقطار: ننسخ أول عمودين جنب المصفوفة، ونجمع ضرب الأقطار النازلة ونطرح ضرب الأقطار الطالعة. بس انتبه: هذي الطريقة للـ $3\times3$ بس.",
  r"الطريقة العامة: المحيدد (Minor) $M_{ij}$ هو محدد اللي يبقى لما نشطب الصف $i$ والعمود $j$. والعامل المرافق (Cofactor) $A_{ij}=(-1)^{i+j}M_{ij}$، يعني نفس المحيدد بس بإشارة حسب مكانه.",
  r"ونحسب المحدد بالفك (Expansion): نختار أي صف أو عمود (الأفضل اللي فيه أصفار أكثر)، ونضرب كل عنصر في العامل المرافق حقه ونجمع. أي صف أو عمود تختاره يعطيك نفس الجواب.",
  r"وبعدها قواعد المحددات: متى يكون المحدد صفر، ووش يصير له لما نبدل صفوف أو نضرب صف في عدد أو نضيف مضاعف صف لصف ثاني.",
],
key=[
  [r"2×2", r"\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc", r""],
  [r"3×3 diagonals", r"|A|=anw+mvc+ubr-unc-avr-mbw", r"A = [a m u; b n v; c r w]"],
  [r"Only 3×3", r"\text{the diagonal method only works for }3\times3", r""],
  [
    r"Minor",
    r"M_{ij}=\text{determinant after deleting row }i\text{ and column }j",
    r"",
  ],
  [r"Cofactor", r"A_{ij}=(-1)^{i+j}M_{ij}", r""],
  [
    r"Expansion",
    r"|A|=\text{sum of (each element of a row or column)}\times\text{(its cofactor)}",
    r"",
  ],
  [
    r"Determinant = 0",
    r"\text{a row (column) of zeros, or a row (column) is a multiple of another}",
    r"",
  ],
  [r"Swap two rows", r"\text{interchanging two rows (columns) changes the sign}", r""],
  [r"Rows ↔ columns", r"\text{rows of }A=\text{columns of }B\Rightarrow|A|=|B|", r""],
  [r"Multiply a row by k", r"\text{the determinant is multiplied by }k", r""],
  [r"Add a multiple of a row", r"kR_i+R_j\to R_j\text{ does not change the determinant}", r"the row being changed is not multiplied"],
],
steps=[
  r"اختر صف أو عمود فيه أصفار أكثر (عشان تختصر الحساب).",
  r"لكل عنصر: احسب المحيدد $M_{ij}$ (اشطب صفه وعموده) وحط الإشارة من نمط $+\,-\,+$.",
  r"اضرب كل عنصر في العامل المرافق حقه واجمع. العنصر الصفر ما يحتاج تحسب له شي.",
],
ex=[
  dict(q=r"Find the minor and cofactor of $5$, $0$ and $3$ in $\begin{bmatrix}5&-1&6\\0&2&-9\\4&1&3\end{bmatrix}$", s=[
    [
      r"5:\ M_{11}=\begin{vmatrix}2&-9\\1&3\end{vmatrix}=6+9=15,\ A_{11}=+15",
      r"نشطب الصف 1 والعمود 1، والإشارة + لأن 1 + 1 زوجي",
    ],
    [
      r"0:\ M_{21}=\begin{vmatrix}-1&6\\1&3\end{vmatrix}=-3-6=-9,\ A_{21}=-(-9)=9",
      r"نشطب الصف 2 والعمود 1، والإشارة − لأن 2 + 1 فردي",
    ],
    [
      r"3:\ M_{33}=\begin{vmatrix}5&-1\\0&2\end{vmatrix}=10,\ A_{33}=+10",
      r"نشطب الصف 3 والعمود 3، والإشارة +",
    ],
  ]),
  dict(q=r"Find $\begin{vmatrix}2&-3&5\\1&4&-5\\0&2&-6\end{vmatrix}$ by expansion", s=[
    [
      r"\text{column 1: }2\begin{vmatrix}4&-5\\2&-6\end{vmatrix}-1\begin{vmatrix}-3&5\\2&-6\end{vmatrix}+0",
      r"نفك على العمود 1 لأن فيه صفر، والإشارات + − +",
    ],
    [r"=2(-24+10)-1(18-10)=-28-8=-36", r"نحسب كل محدد 2×2"],
    [r"\text{row 3: }0-2(-10-5)+(-6)(8+3)=30-66=-36", r"نفس الجواب"],
  ], a=r"-36"),
  dict(q=r"Solve for $x$: $\begin{vmatrix}2x&1&-1\\0&4&x\\3&0&2\end{vmatrix}=x$", s=[
    [
      r"\text{row 3: }3(+)\begin{vmatrix}1&-1\\4&x\end{vmatrix}+2(+)\begin{vmatrix}2x&1\\0&4\end{vmatrix}=x",
      r"نفك على الصف 3 لأن فيه صفر",
    ],
    [r"3(x+4)+2(8x-0)=x", r"نحسب المحددين"],
    [r"3x+12+16x=x\Rightarrow18x=-12", r"نجمع ونحل"],
  ], a=r"x=-\frac23"),
  dict(q=r"If $\begin{vmatrix}2&x&4\\1&y&8\\3&z&2\end{vmatrix}=3$, find $\begin{vmatrix}x&y&z\\2&1&3\\2&4&1\end{vmatrix}$", s=[
    [
      r"\text{rows into columns: }\begin{vmatrix}2&1&3\\x&y&z\\4&8&2\end{vmatrix}=3",
      r"ما نقدر نلقى المتغيرات، فنغيّر شكل المحدد",
    ],
    [
      r"R_1\leftrightarrow R_2:\ \begin{vmatrix}x&y&z\\2&1&3\\4&8&2\end{vmatrix}=-3",
      r"تبديل صفين يغيّر الإشارة",
    ],
    [
      r"\tfrac12R_3:\ \begin{vmatrix}x&y&z\\2&1&3\\2&4&1\end{vmatrix}=(-3)\left(\tfrac12\right)",
      r"ضرب صف في ½ يضرب المحدد في ½",
    ],
  ], a=r"-\frac32"),
],
mist=[
  [r"\text{diagonal method on }4\times4", r"\text{use expansion}", r"طريقة الأقطار للـ 3×3 بس."],
  [r"A_{ij}=M_{ij}", r"A_{ij}=(-1)^{i+j}M_{ij}", r"لا تنسى إشارة المكان."],
],
diff=[
  [
    r"Minor vs Cofactor",
    r"المحيدد $M_{ij}$ مجرد محدد بعد الشطب. والعامل المرافق نفسه بس مضروب في $(-1)^{i+j}$، فيتغير إشارته لما يكون $i+j$ فردي.",
  ],
]))
