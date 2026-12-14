L11.append(dict(s="11.3", ch=11, t="Inverses of Matrices and Matrix Equations", ar="معكوس المصفوفة ومعادلات المصفوفات",
ov=[
r"مصفوفة الوحدة (Identity) $I_n$ مصفوفة مربعة كلها أصفار إلا القطر الرئيسي كله $1$. وهي مثل الرقم $1$ في الضرب: $I_nA=AI_n=A$.",
r"المعكوس (Inverse): لو $A$ مصفوفة $n\times n$ و $|A|\ne0$ فلها معكوس $A^{-1}$ بحيث $A^{-1}A=AA^{-1}=I_n$. ونلقاه بإننا نكتب $[A\mid I_n]$ ونسوي عمليات صفوف لين اليسار يصير $I_n$، واللي يطلع يمين هو $A^{-1}$.",
r"معادلات المصفوفات: النظام الخطي نكتبه $AX=B$، حيث $A$ مصفوفة المعاملات و $X$ المتغيرات و $B$ الثوابت. ونضرب الطرفين من اليسار في $A^{-1}$ فيطلع $X=A^{-1}B$.",
r"وفيه قواعد للمحددات مع الضرب والمعكوس لازم تحفظها، لأنها تجي كثير في الأسئلة."
],
key=[
["Identity", r"I_2=\begin{bmatrix}1&0\\0&1\end{bmatrix},\ I_3=\begin{bmatrix}1&0&0\\0&1&0\\0&0&1\end{bmatrix}", ""],
["Inverse", r"A^{-1}A=AA^{-1}=I_n", "A is n×n and |A| ≠ 0"],
["Inverse of 2×2", r"A=\begin{bmatrix}a&b\\c&d\end{bmatrix}\Rightarrow A^{-1}=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}", ""],
["No inverse", r"|A|=0\Rightarrow A^{-1}\text{ does not exist (}A\text{ is singular)}", ""],
["AX = B", r"X=A^{-1}B", ""],
["XA = B", r"X=BA^{-1}", ""],
["|kA|", r"|kA|=k^n|A|", "A is n×n"],
["|−A|", r"|-A|=(-1)^n|A|", ""],
["|AB|", r"|AB|=|A|\,|B|", ""],
["|A⁻¹|", r"|A^{-1}|=\frac{1}{|A|}", "from |A⁻¹A| = |Iₙ| = 1"],
["(AB)⁻¹", r"(AB)^{-1}=B^{-1}A^{-1}", ""],
["Cancellation", r"A,B,C\text{ nonsingular and }AC=BC\Rightarrow A=B", ""],
],
steps=[
r"Form: اكتب المصفوفة الموسعة $[A\mid I_n]$.",
r"Row operations: سوّ عمليات صفوف لين الجهة اليسار تصير $[I_n\mid B]$.",
r"Read: المصفوفة $B$ اللي طلعت يمين هي $A^{-1}$. وتقدر تتأكد: $AA^{-1}=I_n$.",
],
ex=[
dict(q=r"Find the inverse of $B=\begin{bmatrix}-4&2&0\\1&-1&2\\0&1&4\end{bmatrix}$", s=[
 [r"\left[\begin{array}{ccc|ccc}-4&2&0&1&0&0\\1&-1&2&0&1&0\\0&1&4&0&0&1\end{array}\right]","نكتب [B | I₃]"],
 [r"\to\left[\begin{array}{ccc|ccc}8&0&0&-3&-4&2\\0&4&0&-1&-4&2\\0&0&16&1&4&2\end{array}\right]","بعمليات صفوف (مثل R₁ + 4R₂ → R₂)"],
 [r"\tfrac18R_1,\ \tfrac14R_2,\ \tfrac1{16}R_3",""],
 [r"B^{-1}=\frac1{16}\begin{bmatrix}-6&-8&4\\-4&-16&8\\1&4&2\end{bmatrix}","وتحققنا: B·B⁻¹ = I₃"]]),
dict(q=r"Find $A^{-1}$ for $A=\begin{bmatrix}-2&2\\3&-4\end{bmatrix}$", s=[
 [r"ad-bc=(-2)(-4)-(2)(3)=8-6=2",""],
 [r"A^{-1}=\frac12\begin{bmatrix}-4&-2\\-3&-2\end{bmatrix}=\begin{bmatrix}-2&-1\\-\frac32&-1\end{bmatrix}","بدّل a و d، وغيّر إشارة b و c"]]),
dict(q=r"Solve $5x+2y=-1,\ 2x+3y=15$ using the inverse", s=[
 [r"A=\begin{bmatrix}5&2\\2&3\end{bmatrix},\ B=\begin{bmatrix}-1\\15\end{bmatrix},\ |A|=15-4=11",""],
 [r"X=A^{-1}B=\frac1{11}\begin{bmatrix}3&-2\\-2&5\end{bmatrix}\begin{bmatrix}-1\\15\end{bmatrix}",""],
 [r"=\frac1{11}\begin{bmatrix}-33\\77\end{bmatrix}=\begin{bmatrix}-3\\7\end{bmatrix}",""]], a=r"x=-3,\ y=7"),
dict(q=r"$A,B$ are $4\times4$ with $|A|=3,\ |B|=5$. Find $|AB|,\ |A^{-1}|,\ |2A^{-1}|,\ |3B|$", s=[
 [r"|AB|=|A||B|=3(5)=15",""],
 [r"|A^{-1}|=\frac1{|A|}=\frac13",""],
 [r"|2A^{-1}|=2^4\cdot\frac13=\frac{16}3","n = 4"],
 [r"|3B|=3^4\cdot5=405",""],
 [r"|AB|-|2A^{-1}|=15-\frac{16}3=\frac{29}3",""]]),
],
mist=[
[r"(AB)^{-1}=A^{-1}B^{-1}", r"(AB)^{-1}=B^{-1}A^{-1}", "الترتيب ينعكس."],
[r"|kA|=k|A|", r"|kA|=k^n|A|", "k تنضرب في كل صف، فتطلع أس n (حجم المصفوفة)."],
],
diff=[["AX = B vs XA = B", r"في $AX=B$ نضرب من اليسار: $X=A^{-1}B$. وفي $XA=B$ نضرب من اليمين: $X=BA^{-1}$. لأن ضرب المصفوفات مو تبديلي."]],
qs=[
dict(q=r"If $A=\begin{bmatrix}1&2&-1\\2&3&-1\\3&6&-n\end{bmatrix}$ and $A^{-1}=\begin{bmatrix}0&2&m\\-1&-1&1\\-3&0&1\end{bmatrix}$, then $m+n=$", o=[r"-4",r"-3",r"1",r"2",r"-1"], a=2, w=r"$AA^{-1}=I_3$: الصف 1 في العمود 3: $m+2-1=0\Rightarrow m=-1$. الصف 3 في العمود 1: $0-6+3n=0\Rightarrow n=2$. إذن $m+n=1$."),
dict(q=r"If $A$ is $3\times3$ with $|A|=4$ and $B$ is $4\times4$ with $|B|=3$, then $|2B^{-1}|-\frac16|2A|=$", o=[r"0",r"24",r"-24",r"2",r"-2"], a=0, w=r"$|2B^{-1}|=2^4\cdot\frac13=\frac{16}3$ و $\frac16|2A|=\frac16(2^3)(4)=\frac{16}3$، والفرق $0$."),
dict(q=r"If $A=\begin{bmatrix}1&1&0\\-1&3&4\\0&4&3\end{bmatrix}$, the sum of the elements of the first row of $A^{-1}$ is", o=[r"\frac32",r"-1",r"-\frac23",r"-\frac32",r"\frac23"], a=None),
]
))

L11.append(dict(s="11.4", ch=11, t="Determinants", ar="المحددات",
ov=[
r"كل مصفوفة مربعة $n\times n$ لها عدد حقيقي اسمه المحدد (Determinant) ونكتبه $|A|$. للمصفوفة $2\times2$: ضرب القطر الرئيسي ناقص ضرب القطر الثاني.",
r"للـ $3\times3$ فيه طريقة الأقطار: ننسخ أول عمودين جنب المصفوفة، ونجمع ضرب الأقطار النازلة ونطرح ضرب الأقطار الطالعة. بس انتبه: هذي الطريقة للـ $3\times3$ بس.",
r"الطريقة العامة: المحيدد (Minor) $M_{ij}$ هو محدد اللي يبقى لما نشطب الصف $i$ والعمود $j$. والعامل المرافق (Cofactor) $A_{ij}=(-1)^{i+j}M_{ij}$، يعني نفس المحيدد بس بإشارة حسب مكانه.",
r"ونحسب المحدد بالفك (Expansion): نختار أي صف أو عمود (الأفضل اللي فيه أصفار أكثر)، ونضرب كل عنصر في العامل المرافق حقه ونجمع. أي صف أو عمود تختاره يعطيك نفس الجواب.",
r"وبعدها قواعد المحددات: متى يكون المحدد صفر، ووش يصير له لما نبدل صفوف أو نضرب صف في عدد أو نضيف مضاعف صف لصف ثاني."
],
key=[
["2×2", r"\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc", ""],
["3×3 diagonals", r"|A|=anw+mvc+ubr-unc-avr-mbw", "A = [a m u; b n v; c r w]"],
["Only 3×3", r"\text{the diagonal method only works for }3\times3", ""],
["Minor", r"M_{ij}=\text{determinant after deleting row }i\text{ and column }j", ""],
["Cofactor", r"A_{ij}=(-1)^{i+j}M_{ij}", ""],
["Expansion", r"|A|=\text{sum of (each element of a row or column)}\times\text{(its cofactor)}", ""],
["Determinant = 0", r"\text{a row (column) of zeros, or a row (column) is a multiple of another}", ""],
["Swap two rows", r"\text{interchanging two rows (columns) changes the sign}", ""],
["Rows ↔ columns", r"\text{rows of }A=\text{columns of }B\Rightarrow|A|=|B|", ""],
["Multiply a row by k", r"\text{the determinant is multiplied by }k", ""],
["Add a multiple of a row", r"kR_i+R_j\to R_j\text{ does not change the determinant}", "the row being changed is not multiplied"],
],
steps=[
r"اختر صف أو عمود فيه أصفار أكثر (عشان تختصر الحساب).",
r"لكل عنصر: احسب المحيدد $M_{ij}$ (اشطب صفه وعموده) وحط الإشارة من نمط $+\,-\,+$.",
r"اضرب كل عنصر في العامل المرافق حقه واجمع. العنصر الصفر ما يحتاج تحسب له شي.",
],
ex=[
dict(q=r"Find the minor and cofactor of $5$, $0$ and $3$ in $\begin{bmatrix}5&-1&6\\0&2&-9\\4&1&3\end{bmatrix}$", s=[
 [r"5:\ M_{11}=\begin{vmatrix}2&-9\\1&3\end{vmatrix}=6+9=15,\ A_{11}=+15",""],
 [r"0:\ M_{21}=\begin{vmatrix}-1&6\\1&3\end{vmatrix}=-3-6=-9,\ A_{21}=-(-9)=9",""],
 [r"3:\ M_{33}=\begin{vmatrix}5&-1\\0&2\end{vmatrix}=10,\ A_{33}=+10",""]]),
dict(q=r"Find $\begin{vmatrix}2&-3&5\\1&4&-5\\0&2&-6\end{vmatrix}$ by expansion", s=[
 [r"\text{column 1: }2\begin{vmatrix}4&-5\\2&-6\end{vmatrix}-1\begin{vmatrix}-3&5\\2&-6\end{vmatrix}+0",""],
 [r"=2(-24+10)-1(18-10)=-28-8=-36",""],
 [r"\text{row 3: }0-2(-10-5)+(-6)(8+3)=30-66=-36","نفس الجواب"]], a=r"-36"),
dict(q=r"Solve for $x$: $\begin{vmatrix}2x&1&-1\\0&4&x\\3&0&2\end{vmatrix}=x$", s=[
 [r"\text{row 3: }3(+)\begin{vmatrix}1&-1\\4&x\end{vmatrix}+2(+)\begin{vmatrix}2x&1\\0&4\end{vmatrix}=x",""],
 [r"3(x+4)+2(8x-0)=x",""],
 [r"3x+12+16x=x\Rightarrow18x=-12",""]], a=r"x=-\frac23"),
dict(q=r"If $\begin{vmatrix}2&x&4\\1&y&8\\3&z&2\end{vmatrix}=3$, find $\begin{vmatrix}x&y&z\\2&1&3\\2&4&1\end{vmatrix}$", s=[
 [r"\text{rows into columns: }\begin{vmatrix}2&1&3\\x&y&z\\4&8&2\end{vmatrix}=3","ما نقدر نلقى المتغيرات، فنغيّر شكل المحدد"],
 [r"R_1\leftrightarrow R_2:\ \begin{vmatrix}x&y&z\\2&1&3\\4&8&2\end{vmatrix}=-3",""],
 [r"\tfrac12R_3:\ \begin{vmatrix}x&y&z\\2&1&3\\2&4&1\end{vmatrix}=(-3)\left(\tfrac12\right)",""]], a=r"-\frac32"),
],
mist=[
[r"\text{diagonal method on }4\times4", r"\text{use expansion}", "طريقة الأقطار للـ 3×3 بس."],
[r"A_{ij}=M_{ij}", r"A_{ij}=(-1)^{i+j}M_{ij}", "لا تنسى إشارة المكان."],
],
diff=[["Minor vs Cofactor", r"المحيدد $M_{ij}$ مجرد محدد بعد الشطب. والعامل المرافق نفسه بس مضروب في $(-1)^{i+j}$، فيتغير إشارته لما يكون $i+j$ فردي."]],
qs=[
dict(q=r"If $\begin{vmatrix}0&1&k\\1&k-1&1\\1&2&3\end{vmatrix}=0$, then $k=$", o=[r"2",r"1\text{ or }2",r"-1\text{ or }2",r"-1\text{ or }-2",r"-1"], a=1, w=r"الفك على العمود 1: $-(3-2k)+(1-k^2+k)=0\Rightarrow k^2-3k+2=0\Rightarrow(k-1)(k-2)=0\Rightarrow k=1,2$."),
dict(q=r"The determinant of $\begin{bmatrix}1&2&-2&3\\3&7&-3&11\\2&3&-5&11\\2&6&1&8\end{bmatrix}$ is", o=[r"1",r"3",r"2",r"\frac32",r"\frac23"], a=1, w=r"بعمليات صفوف ($-3R_1+R_2,\ -2R_1+R_3,\ -2R_1+R_4$ ثم $R_2+R_3,\ -2R_2+R_4$ ثم $\frac12R_3+R_4$) تصير مثلثية بقطر $1,1,2,\frac32$، والمحدد = ضرب القطر $=3$."),
dict(q=r"The sum of the minor $M_{13}$ and the cofactor $A_{32}$ of $\begin{bmatrix}4&-3&3\\z&1&-4\\6&-2&-1\end{bmatrix}$ is", o=[r"-32",r"34",r"24",r"12",r"-10"], a=None),
dict(q=r"If $A=\begin{bmatrix}-3&0&-1&0\\2&4&6&0\\0&0&-2&5\\1&0&3&0\end{bmatrix}$, then the cofactor $A_{34}=$", o=[r"32",r"12",r"10",r"48",r"4"], a=None),
dict(q=r"If $\begin{vmatrix}1&1&1\\x&y&z\\2&3&4\end{vmatrix}=-3$, then $\begin{vmatrix}2&3&4\\x-4&y-6&z-8\\-\frac13&-\frac13&-\frac13\end{vmatrix}=$", o=[r"-1",r"\frac19",r"-3",r"3",r"1"], a=None),
dict(q=r"If $\begin{vmatrix}2&3&4\\-1&2&3\\a&2b&3c\end{vmatrix}=3$, then $\begin{vmatrix}2a&6c+10&4b+7\\a&3c&2b\\2&-6&-4\end{vmatrix}=$", o=[r"-6",r"-12",r"18",r"10",r"-8"], a=None),
]
))
