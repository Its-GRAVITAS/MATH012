L11=[]
L11.append(dict(s="11.1", ch=11, t="Matrices and Systems of Linear Equations", ar="المصفوفات وحل الأنظمة الخطية",
ov=[
r"المصفوفة (Matrix) ترتيب مستطيل من أعداد في صفوف وأعمدة، وكل عنصر فيها اسمه entry. المصفوفة $m\times n$ فيها $m$ صفوف و $n$ أعمدة، والعنصر $a_{ij}$ في الصف $i$ والعمود $j$.",
r"نكتب النظام الخطي كمصفوفة موسعة (Augmented matrix): نكتب المعاملات والثوابت بس. والمتغير الناقص في معادلة نحط مكانه $0$.",
r"بعدين نستخدم عمليات الصفوف (Row operations) عشان نوصل لشكل الدرج (Row-echelon form) ونحل بالتعويض العكسي، وهذي اسمها Gaussian elimination. ولو كملنا لشكل الدرج المختزل (Reduced) اسمها Gauss-Jordan.",
r"وشكل الدرج يكشف لك: صف $0=c$ يعني ما فيه حل، كل متغير قائد يعني حل واحد، ومتغير مو قائد يعني حلول لا نهائية."
],
key=[
["Dimension", r"m\times n", "rows × columns"],
["Row operation 1", r"R_i+kR_j\to R_i", "Add a multiple of one row to another"],
["Row operation 2", r"kR_i\to R_i,\ k\ne0", "Multiply a row by a nonzero constant"],
["Row operation 3", r"R_i\leftrightarrow R_j", "Interchange two rows"],
["Row-echelon form", r"\begin{bmatrix}1&\blacksquare&\blacksquare&\blacksquare\\0&1&\blacksquare&\blacksquare\\0&0&1&\blacksquare\end{bmatrix}", "leading 1s shift right"],
["Reduced row-echelon", r"\begin{bmatrix}1&0&0&\blacksquare\\0&1&0&\blacksquare\\0&0&1&\blacksquare\end{bmatrix}", "zeros above and below"],
["No solution", r"\text{row }[0\ 0\ 0\mid c],\ c\ne0", "inconsistent"],
["Infinitely many", r"\text{a variable is not leading}", "dependent"],
],
steps=[
r"Augmented matrix: اكتب المصفوفة الموسعة للنظام.",
r"Row-echelon form: استخدم عمليات الصفوف: أول عنصر غير صفري في كل صف يصير $1$ (leading entry)، وكل leading entry على يمين اللي فوقه، والصفوف الصفرية تحت.",
r"Back-substitution: رجّع الصفوف معادلات وحل من تحت لفوق.",
r"Gauss-Jordan: كمّل لين يصير فوق وتحت كل leading 1 أصفار، وتقرا الحل مباشرة.",
r"إذا وقف Gauss-Jordan: رجّع الصفوف معادلات. $0=c$ ← ما فيه حل. $0=0$ ← اكتب المتغيرات القائدة بدلالة غير القائدة."
],
ex=[
dict(q=r"Write the augmented matrix of $3x-2y+z=5,\ x+3y-z=0,\ -x+4z=11$", s=[[r"\left[\begin{array}{ccc|c}3&-2&1&5\\1&3&-1&0\\-1&0&4&11\end{array}\right]","y ناقصة في الثالثة ← 0"]]),
dict(q=r"Solve by back-substitution: $\left[\begin{array}{ccc|c}1&2&3&4\\0&2&-1&6\\0&0&1&2\end{array}\right]$", s=[[r"z=2",""],[r"2y-2=6\Rightarrow y=4",""],[r"x+2(4)+3(2)=4\Rightarrow x=-10",""]]),
dict(q=r"Solve $x-y+3z=4,\ x+2y-2z=10,\ 3x-y+5z=14$", s=[[r"R_1-R_2\to R_2:\ [0\ -3\ 5\mid-6];\quad-3R_1+R_3\to R_3:\ [0\ 2\ -4\mid2]",""],[r"\tfrac12R_3\to R_3:\ [0\ 1\ -2\mid1];\quad R_2+3R_3\to R_3:\ [0\ 0\ -1\mid-3]",""],[r"-z=-3\Rightarrow z=3;\quad-3y+15=-6\Rightarrow y=7;\quad x-7+9=4\Rightarrow x=2",""]], a=r"(2,7,3)"),
dict(q=r"Solve by Gaussian elimination: $4x+8y-4z=4,\ 3x+8y+5z=-11,\ -2x+y+12z=-17$", s=[[r"\tfrac14R_1\to R_1:\ [1\ 2\ -1\mid1]",""],[r"-3R_1+R_2\to R_2:\ [0\ 2\ 8\mid-14];\quad2R_1+R_3\to R_3:\ [0\ 5\ 10\mid-15]",""],[r"\tfrac12R_2:\ [0\ 1\ 4\mid-7];\quad\tfrac15R_3:\ [0\ 1\ 2\mid-3];\quad R_2-R_3\to R_3:\ [0\ 0\ 2\mid-4]",""],[r"z=-2;\quad y+4(-2)=-7\Rightarrow y=1;\quad x+2(1)-(-2)=1\Rightarrow x=-3",""]], a=r"(-3,1,-2)"),
dict(q=r"Same system by Gauss-Jordan elimination", s=[[r"R_1-2R_2\to R_1:\ [1\ 0\ -9\mid15];\quad R_2-R_3\to R_3:\ [0\ 0\ 2\mid-4]",""],[r"\tfrac12R_3:\ [0\ 0\ 1\mid-2]",""],[r"R_1+9R_3\to R_1:\ [1\ 0\ 0\mid-3];\quad R_2-4R_3\to R_2:\ [0\ 1\ 0\mid1]",""]], a=r"x=-3,\ y=1,\ z=-2"),
dict(q=r"Solve $x-3y+2z=12,\ 2x-5y+5z=14,\ x-2y+3z=20$", s=[[r"-2R_1+R_2\to R_2:\ [0\ 1\ 1\mid-10];\quad R_1-R_3\to R_3:\ [0\ -1\ -1\mid-8]",""],[r"R_1+3R_2\to R_1:\ [1\ 0\ 5\mid-18];\quad R_2+R_3\to R_3:\ [0\ 0\ 0\mid-18]",""],[r"R_3:\ 0=-18\ \text{False}",""]], a=r"\text{No solution (inconsistent)}"),
dict(q=r"Find the complete solution of $-3x-5y+36z=10,\ -x+7z=5,\ x+y-10z=-4$", s=[[r"R_1-3R_2\to R_2:\ [0\ -5\ 15\mid-5];\quad R_2+R_3\to R_3:\ [0\ 1\ -3\mid1]",""],[r"-\tfrac15R_2:\ [0\ 1\ -3\mid1];\quad R_1+5R_2\to R_1:\ [-3\ 0\ 21\mid15];\quad R_2-R_3\to R_3:\ [0\ 0\ 0\mid0]",""],[r"0=0\ \text{(dependent)};\quad y-3z=1\Rightarrow y=3z+1;\quad-3x+21z=15\Rightarrow x=7z-5",""],[r"z=0\to(-5,1,0),\ z=1\to(2,4,1),\ z=-1\to(-12,-2,-1)",""]], a=r"\{(7z-5,\ 3z+1,\ z),\ z\in\mathbb R\}"),
],
mist=[
[r"\text{missing variable}\to\text{skip it}", r"\text{missing variable}\to0", "لازم تحط صفر مكان المتغير الناقص عشان الأعمدة تبقى مرتبة."],
],
diff=[["Gaussian vs Gauss-Jordan", r"Gaussian: توقف عند شكل الدرج وتحل بالتعويض العكسي. Gauss-Jordan: تكمل لين أصفار فوق وتحت كل 1 وتقرا الحل مباشرة."]],
qs=[
dict(q=r"If $x-2y+z=1,\ y+3z=m^2,\ y+kz=4$ has a unique solution, then", o=[r"k\ne3",r"k\ne3,\ m\ne\pm2",r"k=3,\ m=\pm2",r"k=1",r"k\ne3,\ m=\pm2"], a=0, w=r"$R_3-R_2$: $[0\ 0\ k-3\mid4-m^2]$. عشان حل وحيد لازم $k-3\ne0\Rightarrow k\ne3$."),
dict(q=r"If the echelon form of the augmented matrix for $x-3y+z=8,\ 2x-5y-3z=6,\ x-6y+7z=-7$ is $\left[\begin{array}{ccc|c}1&-3&1&8\\0&1&m&n\\0&0&1&p\end{array}\right]$, then", o=[r"m=-5,\ n=-10,\ p=5",r"m=3,\ n=-6,\ p=-3",r"m=-5,\ n=10,\ p=-3",r"m=-2,\ n=7,\ p=-1",r"m=-3,\ n=6,\ p=-2"], a=None),
dict(q=r"If the system $\left[\begin{array}{ccc|c}-1&0&1&-4\\2&1&1&5\\-1&1&1&-1\end{array}\right]$ is written as $\left[\begin{array}{ccc|c}1&a&b&4\\0&1&c&-3\\0&0&1&-2\end{array}\right]$, then $a+b+c=$", o=[r"2",r"0",r"1",r"-1",r"-2"], a=None),
]
))

L11.append(dict(s="11.2", ch=11, t="The Algebra of Matrices", ar="العمليات على المصفوفات",
ov=[
r"حجم المصفوفة = صفوف × أعمدة، والمصفوفة $n\times n$ مربعة. والمصفوفتين متساويتين إذا نفس الحجم وكل عنصر يساوي اللي بمكانه.",
r"الجمع والطرح: بس للمصفوفات اللي نفس الحجم، وتجمع كل عنصر مع اللي بمكانه. والضرب في عدد: تضرب كل عنصر.",
r"ضرب مصفوفة في مصفوفة: لازم عدد أعمدة الأولى = عدد صفوف الثانية. $A_{n\times m}\cdot B_{m\times r}=(AB)_{n\times r}$. والعنصر $c_{ij}$ = الصف $i$ من $A$ في العمود $j$ من $B$.",
r"وانتبه: ضرب المصفوفات مو تبديلي، يعني $AB\ne BA$ غالبًا. وعشان كذا $(A+B)^2\ne A^2+2AB+B^2$."
],
key=[
["Equality", r"\text{same size and equal corresponding entries}", ""],
["Addition", r"\text{same size only: add corresponding entries}", ""],
["Product size", r"A_{n\times m}\cdot B_{m\times r}=(AB)_{n\times r}", ""],
["Entry c_ij", r"c_{ij}=(\text{row } i\text{ of }A)\cdot(\text{column } j\text{ of }B)", ""],
["Not commutative", r"AB\ne BA", ""],
["Properties", r"(AB)C=A(BC),\ A(B+C)=AB+AC,\ (B+C)A=BA+CA", ""],
["Square of a sum", r"(A+B)^2=A^2+AB+BA+B^2\ne A^2+2AB+B^2", ""],
["Identity", r"I_2=\begin{bmatrix}1&0\\0&1\end{bmatrix},\ AI_n=I_nA=A", ""],
["Note", r"(A+I_n)(A-I_n)=A^2-I_n", ""],
["Scalar properties", r"A+B=B+A,\ (A+B)+C=A+(B+C),\ c(dA)=cdA,\ (c+d)A=cA+dA,\ c(A+B)=cA+cB", ""],
],
steps=[
r"قبل أي جمع: تأكد إن الحجمين متساويين. قبل أي ضرب: تأكد إن أعمدة الأولى = صفوف الثانية.",
r"لإيجاد عنصر واحد $c_{ij}$ ما تحتاج تضرب المصفوفة كلها: خذ الصف $i$ من الأولى والعمود $j$ من الثانية بس.",
r"في معادلات المصفوفات (مثل $2X+3A=B$): انقل وحل مثل المعادلات العادية: $X=\frac12(B-3A)$."
],
ex=[
dict(q=r"Find the variables: $\begin{bmatrix}a&b\\-5&0\end{bmatrix}=\begin{bmatrix}3&9\\c&d\end{bmatrix}$ and $[x\ \ y]=\begin{bmatrix}3\\-5\end{bmatrix}$", s=[[r"a=3,\ b=9,\ c=-5,\ d=0",""],[r"1\times2\ne2\times1\Rightarrow\text{cannot be equal}","حجم مختلف"]]),
dict(q=r"Find: $\begin{bmatrix}3&-8\\-4&0\end{bmatrix}+\begin{bmatrix}7&-5\\10&-6\end{bmatrix}$, $\begin{bmatrix}9\\-3\\6\end{bmatrix}-\begin{bmatrix}8\\12\\-6\end{bmatrix}$, $\frac34\begin{bmatrix}20&-4\\16&8\end{bmatrix}$", s=[[r"\begin{bmatrix}10&-13\\6&-6\end{bmatrix}",""],[r"\begin{bmatrix}1\\-15\\12\end{bmatrix}",""],[r"\begin{bmatrix}15&-3\\12&6\end{bmatrix}",""]]),
dict(q=r"Let $A=\begin{bmatrix}3&-4&5\\1&0&-6\end{bmatrix}$, $B=\begin{bmatrix}4&1\\-3&8\end{bmatrix}$. Find $AB$ and $BA$ if possible", s=[[r"A_{2\times3}\cdot B_{2\times2}:\ 3\ne2\Rightarrow\text{can't be multiplied}",""],[r"BA=\begin{bmatrix}4(3)+1(1)&4(-4)+1(0)&4(5)+1(-6)\\-3(3)+8(1)&-3(-4)+8(0)&-3(5)+8(-6)\end{bmatrix}",""],[r"=\begin{bmatrix}13&-16&14\\-1&12&-63\end{bmatrix}_{2\times3}",""]]),
dict(q=r"Let $C=\begin{bmatrix}2&-5\\-6&1\end{bmatrix}$, $D=\begin{bmatrix}3&-4\\2&3\end{bmatrix}$. Find $CD$ and $DC$", s=[[r"CD=\begin{bmatrix}6-10&-8-15\\-18+2&24+3\end{bmatrix}=\begin{bmatrix}-4&-23\\-16&27\end{bmatrix}",""],[r"DC=\begin{bmatrix}6+24&-15-4\\4-18&-10+3\end{bmatrix}=\begin{bmatrix}30&-19\\-14&-7\end{bmatrix}","DC ≠ CD"]]),
dict(q=r"If $A=\begin{bmatrix}-2&4\\0&3\end{bmatrix}$, $B=\begin{bmatrix}-6&2\\4&0\end{bmatrix}$, find $-A+\frac12B$, $-2A+4B$, $A^2$, $A^3$", s=[[r"\begin{bmatrix}2&-4\\0&-3\end{bmatrix}+\begin{bmatrix}-3&1\\2&0\end{bmatrix}=\begin{bmatrix}-1&-3\\2&-3\end{bmatrix}",""],[r"\begin{bmatrix}4&-8\\0&-6\end{bmatrix}+\begin{bmatrix}-24&8\\16&0\end{bmatrix}=\begin{bmatrix}-20&0\\16&-6\end{bmatrix}",""],[r"A^2=\begin{bmatrix}4&4\\0&9\end{bmatrix},\quad A^3=A^2A=\begin{bmatrix}-8&28\\0&27\end{bmatrix}",""]]),
dict(q=r"If $2X+3A=B$, $A=\begin{bmatrix}5&3&1\\5&-3&2\end{bmatrix}$, $B=\begin{bmatrix}3&-1&0\\1&3&-2\end{bmatrix}$, find $X$", s=[[r"X=\tfrac12(B-3A)=\tfrac12\begin{bmatrix}-12&-10&-3\\-14&12&-8\end{bmatrix}",""],[r"=\begin{bmatrix}-6&-5&-\frac32\\-7&6&-4\end{bmatrix}",""]]),
dict(q=r"If $C=\begin{bmatrix}-1&3\\2&1\\-3&-2\end{bmatrix}$, $D=\begin{bmatrix}0&-1&2\\1&2&-4\end{bmatrix}$, find the sum of all elements of $CD-I_3$", s=[[r"CD=\begin{bmatrix}3&7&-14\\1&0&0\\-2&-1&2\end{bmatrix}",""],[r"CD-I_3=\begin{bmatrix}2&7&-14\\1&-1&0\\-2&-1&1\end{bmatrix}",""]], a=r"\text{sum}=-7"),
dict(q=r"If $C=BA$, $A=\begin{bmatrix}0&1&2&3\\4&5&6&7\\8&7&10&11\end{bmatrix}$, $B=\begin{bmatrix}-1&0&-2\\-3&4&-5\\-6&7&-8\\-9&10&-11\end{bmatrix}$, find $c_{43}$", s=[[r"c_{43}=[-9\ \ 10\ \ -11]\cdot\begin{bmatrix}2\\6\\10\end{bmatrix}=-18+60-110","الصف 4 من B والعمود 3 من A"]], a=r"-68"),
dict(q=r"If $A=\begin{bmatrix}2&-1&-2&5\\3&0&1&4\end{bmatrix}$, $B=\begin{bmatrix}-6&3&1&0\\3&2&7&4\end{bmatrix}$ and $3A+5X=3X+B$, find $X$", s=[[r"2X=B-3A=\begin{bmatrix}-12&6&7&-15\\-6&2&4&-8\end{bmatrix}",""],[r"X=\begin{bmatrix}-6&3&\frac72&-\frac{15}2\\-3&1&2&-4\end{bmatrix}",""]]),
],
mist=[
[r"(A+B)^2=A^2+2AB+B^2", r"(A+B)^2=A^2+AB+BA+B^2", "لأن AB ≠ BA في المصفوفات."],
[r"(A-B)(A+B)=A^2-B^2", r"=A^2+AB-BA-B^2", "نفس السبب: AB و BA ما يختصرون."],
],
diff=[["AB vs BA", r"ممكن $AB$ تكون معرّفة و $BA$ لا (أو العكس)، وحتى لو الثنتين معرّفة غالبًا مو متساوية."]],
qs=[
dict(q=r"If $A=\begin{bmatrix}2&0&-2\\3&-1&0\end{bmatrix}$, $B=\begin{bmatrix}5&2&-1\\0&-3&1\\-2&6&0\end{bmatrix}$, the element in the second row and third column of $AB$ is", o=[r"0",r"2",r"-4",r"-2",r"10"], a=2, w=r"$[3\ -1\ 0]\cdot[-1\ 1\ 0]^T=-3-1+0=-4$."),
dict(q=r"If $A=\begin{bmatrix}1&0\\2&1\end{bmatrix}$, $B=\begin{bmatrix}2&0\\x&1\end{bmatrix}$, $C=\begin{bmatrix}0&0\\6&1\end{bmatrix}$ and $AB=2A^2-C$, then $x=$", o=[r"-4",r"4",r"0",r"2",r"-2"], a=4, w=r"العنصر (2,1): في $AB$ يطلع $4+x$، وفي $2A^2-C$ يطلع $8-6$، فـ $4+x=2\Rightarrow x=-2$."),
dict(q=r"If $A$, $B$ and $C$ are matrices each of order $n\times n$, which one is true?", o=[r"(AB)C=A(BC)",r"(A+B)^2=A^2+2AB+B^2",r"(A+B)C=A+BC",r"C(AB)+C(BA)=2C(AB)",r"(A-B)(A+B)=A^2-B^2"], a=0, w=r"خاصية التجميع صحيحة، والباقي غلط لأن $AB\ne BA$."),
dict(q=r"If $\begin{bmatrix}x+2&8&-3\\1&2y&2x+1\\7&-2&y+2\end{bmatrix}=\begin{bmatrix}2x+6&8&-3\\1&18&-7\\7&-2&n\end{bmatrix}$, then $x+y=$", o=[r"-13",r"-5",r"5",r"4",r"13"], a=None),
dict(q=r"If $A=\begin{bmatrix}2&3&-1\\0&-5&2\\7&1&-2\end{bmatrix}$, the element in the third row and second column of $(2A)^2+A$ is", o=[r"57",r"-14",r"29",r"-6",r"17"], a=None),
dict(q=r"If $\begin{bmatrix}1&2\\0&4\end{bmatrix}\begin{bmatrix}a\\b\end{bmatrix}+5\begin{bmatrix}6\\7\end{bmatrix}=\begin{bmatrix}8\\9\end{bmatrix}$, then $a-2b=$", o=[r"4",r"3",r"-3",r"1",r"-1"], a=None),
]
))
