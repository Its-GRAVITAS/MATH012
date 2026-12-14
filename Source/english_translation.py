"""English translation of every Arabic explanation on the site.

Each entry maps the Arabic text, exactly as it appears in the lesson files, to its English version.
build_site.py uses it for the English button. If you change an Arabic sentence, change its key here too."""

ENGLISH={

# ---- Lesson 5.1 ----
'الزاوية هي الشكل اللي يطلع لما ندوّر شعاع حول نقطة بدايته: الوضع اللي بدأ منه اسمه الضلع الابتدائي، والوضع اللي وقف عنده اسمه الضلع النهائي، ومقدار الدوران هو قياس الزاوية. لو الدوران عكس عقارب الساعة تكون الزاوية موجبة، ولو مع عقارب الساعة تكون سالبة. في هذا الدرس بنتعلم نقيس الزاوية بطريقتين، بالدرجات وبالراديان، ونحوّل بينهم. بعدها نشوف الزوايا اللي تنتهي عند نفس الضلع النهائي (Coterminal)، وأخيرًا نستخدم الراديان نحسب طول القوس من الدائرة والسرعة الخطية والزاوية لشي يدور.':
    'An angle is the shape you get when you rotate a ray around its starting point: the position it starts from is called the initial side, the position it stops at is called the terminal side, and the amount of rotation is the measure of the angle. If the rotation is anticlockwise the angle is positive, and if it is clockwise the angle is negative. In this lesson we learn to measure an angle in two ways, in degrees and in radians, and to convert between them. Then we look at angles that end on the same terminal side (coterminal), and finally we use radians to find the arc length of a circle and the linear and angular speed of something that rotates.',
'الزاوية تتكون من شعاعين (أو قطعتين) في مستوى واحد يشتركون في نقطة البداية. النقطة المشتركة اسمها الرأس (Vertex)، والضلع اللي نبدأ منه اسمه الضلع الابتدائي (Initial side)، والضلع اللي نوقف عنده اسمه الضلع النهائي (Terminal side).':
    'An angle is made of two rays (or segments) in one plane that share a starting point. The shared point is called the vertex, the side we start from is the initial side, and the side we stop at is the terminal side.',
'إذا دارت الزاوية عكس عقارب الساعة (anticlockwise) تكون موجبة، وإذا دارت مع عقارب الساعة (clockwise) تكون سالبة.':
    'If the angle rotates anticlockwise it is positive, and if it rotates clockwise it is negative.',
'عندنا وحدتين لقياس الزاوية: الدرجات والراديان. الدورة الكاملة $= 360^\\circ$، فالدرجة الوحدة $= \\frac{1}{360}$ من الدورة. أما الراديان: لو رسمت زاوية رأسها في مركز الدائرة وقطعت قوس طوله يساوي نصف القطر، فهذي الزاوية قياسها $1$ راديان. يعني $1$ راديان يقطع قوس $= 1r$، و $2$ راديان يقطع $2r$، و $2\\pi$ راديان يقطع الدائرة كاملة $2\\pi r$ (اللي هي المحيط).':
    'There are two units for measuring an angle: degrees and radians. One full rotation $= 360^\\circ$, so one degree $= \\frac{1}{360}$ of a rotation. As for radians: if you draw an angle with its vertex at the center of a circle and it cuts an arc whose length equals the radius, that angle measures $1$ radian. So $1$ radian cuts an arc $= 1r$, $2$ radians cut $2r$, and $2\\pi$ radians cut the whole circle, $2\\pi r$ (the circumference).',
'اضرب في π/180':
    'Multiply by π/180',
'اضرب في 180/π':
    'Multiply by 180/π',
'n أي عدد صحيح':
    'n is any integer',
'θ لازم تكون بالراديان':
    'θ must be in radians',
'عشان تلقى زاوية Coterminal بين $0$ و $360^\\circ$: إذا الزاوية أكبر من $360^\\circ$ اطرح $360^\\circ$ أو مضاعفاتها، وإذا سالبة أضف $360^\\circ$ أو مضاعفاتها لين توصل للمدى.':
    'To find a coterminal angle between $0$ and $360^\\circ$: if the angle is bigger than $360^\\circ$, subtract $360^\\circ$ or a multiple of it; if it is negative, add $360^\\circ$ or a multiple of it until you reach the range.',
'لو المدى بين $0$ و $2\\pi$: اقسم البسط على المقام عشان تعرف كم $\\pi$ عندك (مثلًا $\\frac{19\\pi}{6}$ تقريبًا $3.\\dots\\pi$)، بعدين اطرح أو أضف $2\\pi$.':
    'If the range is $0$ to $2\\pi$: divide the numerator by the denominator to see how many $\\pi$ you have (for example $\\frac{19\\pi}{6}$ is about $3.\\dots\\pi$), then subtract or add $2\\pi$.',
'عشان تتأكد إن زاويتين Coterminal: اطرحهم من بعض، إذا الفرق من مضاعفات $360^\\circ$ فهم Coterminal.':
    'To check whether two angles are coterminal: subtract them. If the difference is a multiple of $360^\\circ$, they are coterminal.',
'في مسائل التروس والبكرات والسير: القوسين لهم نفس الطول، يعني $r_1\\theta_1 = r_2\\theta_2$، ونفس السرعة الخطية $r_1\\omega_1 = r_2\\omega_2$.':
    'In gear, pulley and belt problems: the two arcs have the same length, so $r_1\\theta_1 = r_2\\theta_2$, and the same linear speed, $r_1\\omega_1 = r_2\\omega_2$.',
'في مسائل السرعة: حوّل الدورات للراديان ($1 \\text{ rev} = 2\\pi \\text{ rad}$) وحوّل الوقت للوحدة المطلوبة، بعدين $v = r\\omega$.':
    'In speed problems: convert revolutions to radians ($1 \\text{ rev} = 2\\pi \\text{ rad}$) and convert time to the required unit, then use $v = r\\omega$.',
'اضرب في π/180 واختصر: 135/180 = 3/4':
    'Multiply by π/180 and simplify: 135/180 = 3/4',
'اطرح مرتين 360':
    'Subtract 360 twice',
'سالبة، فنضيف 360':
    'Negative, so we add 360',
'نضيف 360 مرتين عشان ندخل المدى':
    'Add 360 twice to get into the range',
'لهم نفس طول القوس':
    'They have the same arc length',
'نحوّل الدورات لراديان والدقائق لثواني':
    'Convert revolutions to radians and minutes to seconds',
'قانون طول القوس يشتغل بالراديان بس، لازم تحوّل الدرجات أول.':
    'The arc length formula only works in radians, so convert degrees first.',
'الفرق لازم يكون من مضاعفات 360 بالضبط.':
    'The difference must be an exact multiple of 360.',
'السرعة الخطية $v$ = المسافة على القوس ÷ الزمن (in/s, km/h). السرعة الزاوية $\\omega$ = الزاوية ÷ الزمن (rad/s). والرابط بينهم $v=r\\omega$.':
    'Linear speed $v$ = distance along the arc ÷ time (in/s, km/h). Angular speed $\\omega$ = angle ÷ time (rad/s). They are linked by $v=r\\omega$.',
'الزاوية في الوضع القياسي (Standard position) والزاوية الموجبة والسالبة':
    'An angle in standard position, and positive and negative angles',
'الراديان وطول القوس: s = rθ':
    'Radians and arc length: s = rθ',
'زاويتين Coterminal من الملف: 60° و 420° لهم نفس الضلع النهائي':
    'Two coterminal angles from the notes: 60° and 420° have the same terminal side',

# ---- Lesson 5.2 ----
'المثلث القائم مثلث فيه زاوية $90^\\circ$، وأطول ضلع فيه (المقابل للزاوية القائمة) اسمه الوتر. لو أخذنا زاوية حادة $\\theta$ فيه، يصير عندنا ضلع مقابل لها وضلع مجاور. النسب بين هالأضلاع الثلاثة ثابتة لنفس الزاوية مهما كبر أو صغر المثلث، وهذي النسب هي الدوال المثلثية الست ($\\sin,\\cos,\\tan$ ومقلوباتها). في الدرس بنعرّف النسب الست، ونحفظ قيمها للزوايا $30^\\circ$ و $45^\\circ$ و $60^\\circ$، وبعدها نستخدمها نلقى الأضلاع الناقصة في المثلث ونحل مسائل زوايا الارتفاع والانخفاض.':
    'A right triangle is a triangle with a $90^\\circ$ angle, and its longest side (opposite the right angle) is called the hypotenuse. If we take an acute angle $\\theta$ in it, there is a side opposite it and a side adjacent to it. The ratios between these three sides stay the same for the same angle no matter how big or small the triangle is, and these ratios are the six trigonometric functions ($\\sin,\\cos,\\tan$ and their reciprocals). In this lesson we define the six ratios, memorize their values for $30^\\circ$, $45^\\circ$ and $60^\\circ$, and then use them to find missing sides in a triangle and to solve angle of elevation and depression problems.',
'في المثلث القائم، لأي زاوية حادة $\\theta$ عندنا ثلاث أضلاع: الوتر (Hypotenuse) وهو أطول ضلع مقابل للزاوية القائمة، والمقابل (Opposite) للزاوية $\\theta$، والمجاور (Adjacent) لها. انتبه: الضلع المقابل لـ $\\theta$ هو نفسه المجاور للزاوية الثانية $\\alpha$.':
    'In a right triangle, every acute angle $\\theta$ has three sides: the hypotenuse, the longest side, opposite the right angle; the side opposite $\\theta$; and the side adjacent to it. Careful: the side opposite $\\theta$ is the same side that is adjacent to the other angle $\\alpha$.',
'النسب المثلثية الست كلها قسمة ضلع على ضلع. والحلو إن المثلثات المتشابهة (Similar by AA) تعطي نفس النسب: مثلث $3$-$4$-$5$ ومثلث $30$-$40$-$50$ كلهم $\\sin\\theta=\\frac{3}{5}$.':
    'All six trigonometric ratios are one side divided by another. The nice part is that similar triangles (similar by AA) give the same ratios: a $3$-$4$-$5$ triangle and a $30$-$40$-$50$ triangle both have $\\sin\\theta=\\frac{3}{5}$.',
'عندنا زوايا خاصة لازم تحفظ قيمها: $30^\\circ$ و $45^\\circ$ و $60^\\circ$. نطلعها من مثلثين: مثلث متساوي الأضلاع طول ضلعه $2$ نقسمه نصين (يطلع مثلث $30$-$60$-$90$ أضلاعه $1$ و $\\sqrt3$ و $2$)، ومثلث قائم متساوي الساقين ساقه $1$ (زواياه $45$ ووتره $\\sqrt2$).':
    'There are special angles whose values you must memorize: $30^\\circ$, $45^\\circ$ and $60^\\circ$. We get them from two triangles: an equilateral triangle with side $2$ cut in half (giving a $30$-$60$-$90$ triangle with sides $1$, $\\sqrt3$ and $2$), and an isosceles right triangle with legs $1$ (angles $45$ and hypotenuse $\\sqrt2$).',
'وآخر شي التطبيقات: زوايا الارتفاع والانخفاض (Elevation & Depression).':
    'Last come the applications: angles of elevation and depression.',
'مقلوب sin':
    'Reciprocal of sin',
'مقلوب cos':
    'Reciprocal of cos',
'مقلوب tan':
    'Reciprocal of tan',
'ارسم المثلث وحدد الزاوية، بعدين سمِّ الأضلاع بالنسبة لها: مقابل، مجاور، وتر.':
    'Draw the triangle and mark the angle, then name the sides relative to it: opposite, adjacent, hypotenuse.',
'إذا ناقصك ضلع طلّعه بفيثاغورس: $r=\\sqrt{x^2+y^2}$.':
    'If a side is missing, find it with Pythagoras: $r=\\sqrt{x^2+y^2}$.',
'اختر النسبة اللي فيها الضلع المعلوم والمجهول، وحل المعادلة.':
    'Choose the ratio that contains the known side and the unknown side, and solve the equation.',
'في مسائل الارتفاع والانخفاض: ارسم الخط الأفقي، وتذكر إن زاوية الانخفاض من فوق = زاوية الارتفاع من تحت.':
    'In elevation and depression problems: draw the horizontal line, and remember that the angle of depression from above = the angle of elevation from below.',
'فيثاغورس':
    'Pythagoras',
'مقلوباتها':
    'Their reciprocals',
'csc = الوتر ÷ المقابل':
    'csc = hypotenuse ÷ opposite',
'المجاور':
    'Adjacent',
'sin مقلوب csc، و cos = المجاور ÷ الوتر، و sec مقلوب cos':
    'sin is the reciprocal of csc, cos = adjacent ÷ hypotenuse, and sec is the reciprocal of cos',
'tan = المقابل ÷ المجاور':
    'tan = opposite ÷ adjacent',
'sin = المقابل ÷ الوتر':
    'sin = opposite ÷ hypotenuse',
'مثلث 45 متساوي الساقين':
    'Isosceles 45° triangle',
'sin 45 = المقابل ÷ الوتر':
    'sin 45 = opposite ÷ hypotenuse',
'المقابل = الارتفاع، والمجاور = المسافة الأفقية':
    'Opposite = height, adjacent = horizontal distance',
'المقابل والمجاور يتغيرون حسب الزاوية اللي تشتغل عليها.':
    'Opposite and adjacent change depending on which angle you are working with.',
'زاوية الارتفاع تقيسها من الخط الأفقي لفوق، وزاوية الانخفاض من الخط الأفقي لتحت. وفي الرسمة يطلعون متساويين لأنهم متبادلين.':
    'The angle of elevation is measured up from the horizontal line, and the angle of depression is measured down from the horizontal line. In the drawing they come out equal because they are alternate angles.',
'زوايا متبادلة (شكل Z)':
    'Alternate angles (Z shape)',
'أضلاع المثلث القائم بالنسبة للزاوية θ':
    'Sides of a right triangle relative to the angle θ',
'(الوتر)':
    '(hypotenuse)',
'(المقابل)':
    '(opposite)',
'adjacent (المجاور)':
    'adjacent',
'المثلثات الخاصة من الملف: 45-45-90 بأضلاع 1 و 1 و √2، و 30-60-90 بأضلاع 1 و √3 و 2':
    'The special triangles from the notes: 45-45-90 with sides 1, 1 and √2, and 30-60-90 with sides 1, √3 and 2',
'مثال الطيارة من الملف: زاوية الانخفاض = زاوية الارتفاع (زوايا متبادلة)، و tanθ = 6000/x':
    'The airplane example from the notes: angle of depression = angle of elevation (alternate angles), and tanθ = 6000/x',
'مثال المبنيين من الملف: tan30° = 28/x و tan45° = h/x':
    'The two-buildings example from the notes: tan30° = 28/x and tan45° = h/x',

# ---- Lesson 5.3 ----
'في الدرس اللي فات كانت الدوال المثلثية بس لزاوية حادة داخل مثلث قائم. هنا نحط الزاوية في المستوى الإحداثي: رأسها في نقطة الأصل وضلعها الابتدائي على محور $x$ الموجب، ونأخذ أي نقطة $(x,y)$ على ضلعها النهائي، ونعرّف الدوال بدلالة $x$ و $y$ وبعد النقطة $r$. كذا نقدر نحسب الدوال لأي زاوية حتى لو أكبر من $90^\\circ$ أو سالبة. بنتعلم إن إشارة الدالة تعتمد على الربع اللي فيه الزاوية، ونستخدم الزاوية المرجعية (Reference angle) نطلّع قيمة أي زاوية، ونختم بالمتطابقات الأساسية.':
    "In the last lesson the trigonometric functions were only for an acute angle inside a right triangle. Here we put the angle in the coordinate plane: its vertex at the origin and its initial side on the positive $x$-axis. We take any point $(x,y)$ on its terminal side and define the functions using $x$, $y$ and the point's distance $r$. This way we can find the functions of any angle, even one bigger than $90^\\circ$ or negative. We learn that the sign of a function depends on the quadrant the angle is in, we use the reference angle to find the value for any angle, and we finish with the fundamental identities.",
'قبل كنا نشتغل على زوايا حادة داخل مثلث قائم. الحين نعمم لأي زاوية: نحط الزاوية $\\theta$ في الوضع القياسي، وناخذ أي نقطة $P(x,y)$ على الضلع النهائي، ونحسب بعدها عن الأصل $r=\\sqrt{x^2+y^2}$. بعدين نعرّف الدوال بـ $x$ و $y$ و $r$.':
    'Before, we worked with acute angles inside a right triangle. Now we generalize to any angle: we put the angle $\\theta$ in standard position, take any point $P(x,y)$ on the terminal side, and find its distance from the origin, $r=\\sqrt{x^2+y^2}$. Then we define the functions using $x$, $y$ and $r$.',
'القيم ما تعتمد على النقطة اللي تختارها، لأن أي نقطتين على نفس الضلع يكونون مثلثات متشابهة.':
    'The values do not depend on the point you choose, because any two points on the same side form similar triangles.',
'الإشارة تعتمد على الربع: في الربع الأول كلهم موجبين، الثاني sin و csc بس، الثالث tan و cot بس، الرابع cos و sec بس. احفظها بـ All Students Take Calculus (A S T C).':
    'The sign depends on the quadrant: in quadrant I all are positive, in II only sin and csc, in III only tan and cot, in IV only cos and sec. Remember it with All Students Take Calculus (A S T C).',
"عشان تحسب دالة لزاوية كبيرة: تطلع الزاوية المرجعية $\\theta'$ (الزاوية الحادة بين الضلع النهائي ومحور $x$)، تحسب الدالة لها، وتحط الإشارة حسب الربع: $\\sin\\theta=(\\text{sign})\\sin\\theta'$.":
    "To find a function of a large angle: find the reference angle $\\theta'$ (the acute angle between the terminal side and the $x$-axis), find the function for it, and add the sign from the quadrant: $\\sin\\theta=(\\text{sign})\\sin\\theta'$.",
'الإشارة من الربع':
    'The sign comes from the quadrant',
'وبالعكس':
    'And the other way round',
'إذا الزاوية أكبر من $360^\\circ$ (أو $2\\pi$) أو سالبة: طلّع زاوية Coterminal بين $0$ و $360^\\circ$.':
    'If the angle is bigger than $360^\\circ$ (or $2\\pi$) or negative: find a coterminal angle between $0$ and $360^\\circ$.',
'حدد الربع. حيلة من الملف للراديان: الزوايا اللي شكلها $\\frac{(n-1)\\pi}{n}$ في الربع الثاني (مثل $\\frac{2\\pi}{3},\\frac{3\\pi}{4},\\frac{5\\pi}{6}$)، و $\\frac{(n+1)\\pi}{n}$ في الثالث (مثل $\\frac{7\\pi}{6},\\frac{5\\pi}{4},\\frac{4\\pi}{3}$)، و $\\frac{(2n-1)\\pi}{n}$ في الرابع (مثل $\\frac{5\\pi}{3},\\frac{7\\pi}{4},\\frac{11\\pi}{6}$).':
    'Find the quadrant. A trick from the notes for radians: angles of the form $\\frac{(n-1)\\pi}{n}$ are in quadrant II (like $\\frac{2\\pi}{3},\\frac{3\\pi}{4},\\frac{5\\pi}{6}$), $\\frac{(n+1)\\pi}{n}$ are in III (like $\\frac{7\\pi}{6},\\frac{5\\pi}{4},\\frac{4\\pi}{3}$), and $\\frac{(2n-1)\\pi}{n}$ are in IV (like $\\frac{5\\pi}{3},\\frac{7\\pi}{4},\\frac{11\\pi}{6}$).',
"طلّع الزاوية المرجعية $\\theta'$ حسب الربع (لازم تكون بين $0$ و $90^\\circ$).":
    "Find the reference angle $\\theta'$ based on the quadrant (it must be between $0$ and $90^\\circ$).",
'احسب قيمة الدالة للزاوية المرجعية وحط الإشارة حسب ASTC.':
    'Find the value of the function for the reference angle and add the sign using ASTC.',
'في الربع الثاني بس sin و csc موجبين':
    'In quadrant II only sin and csc are positive',
'في الربع الثالث tan و cot موجبين':
    'In quadrant III tan and cot are positive',
'أكبر من 2π، فنطرح 2π أول':
    'Bigger than 2π, so subtract 2π first',
'الربع الرابع: 360 − θ':
    'Quadrant IV: 360 − θ',
'أكبر من 360، نطرح 720 أول':
    'Bigger than 360, subtract 720 first',
'الربع الرابع: 2π − θ':
    'Quadrant IV: 2π − θ',
'نطرح 2π، ثم الربع الثالث: θ − π':
    'Subtract 2π, then quadrant III: θ − π',
'QII: sin موجب':
    'QII: sin is positive',
'QIV: tan سالب':
    'QIV: tan is negative',
'QIII: cos سالب':
    'QIII: cos is negative',
'في الربع الثالث y سالبة':
    'In quadrant III, y is negative',
'إذا الزاوية أكبر من 360 طلّع لها Coterminal أول، بعدين حدد الربع والزاوية المرجعية.':
    'If the angle is bigger than 360, find a coterminal angle first, then find the quadrant and the reference angle.',
'الزاوية المرجعية دايم حادة وتنقاس من محور x.':
    'The reference angle is always acute and is measured from the x-axis.',
'Coterminal = زاوية لها نفس الضلع النهائي (تختلف بمضاعفات $360^\\circ$). Reference = الزاوية الحادة بين الضلع النهائي ومحور $x$.':
    'Coterminal = an angle with the same terminal side (they differ by a multiple of $360^\\circ$). Reference = the acute angle between the terminal side and the $x$-axis.',
'أي زاوية: ناخذ نقطة P(x,y) على الضلع النهائي وبعدها r عن الأصل':
    'Any angle: take a point P(x,y) on the terminal side and its distance r from the origin',
'إشارات الدوال في الأرباع: All Students Take Calculus':
    'Signs of the functions in each quadrant: All Students Take Calculus',
'كلها موجبة':
    'All positive',
'الزاوية المرجعية θ&#x27; (بالأزرق): الزاوية الحادة بين الضلع النهائي ومحور x':
    "The reference angle θ' (in blue): the acute angle between the terminal side and the x-axis",

# ---- Lesson 6.2 ----
'دائرة الوحدة هي الدائرة اللي مركزها نقطة الأصل ونصف قطرها $1$. لما نمشي على محيطها مسافة $t$ من النقطة $(1,0)$ نوصل لنقطة اسمها النقطة النهائية $(x,y)$، ونعرّف $\\cos t=x$ و $\\sin t=y$. بهالطريقة تصير الدوال المثلثية دوال مدخلها عدد حقيقي $t$ مو زاوية. في الدرس بنطلّع قيم الدوال عند النقاط الربعية، ونعرف مجال كل دالة (وين تكون معرّفة)، ونفرّق بين الدوال الزوجية والفردية.':
    'The unit circle is the circle centered at the origin with radius $1$. When we walk a distance $t$ along it starting from the point $(1,0)$, we reach a point called the terminal point $(x,y)$, and we define $\\cos t=x$ and $\\sin t=y$. This way the trigonometric functions become functions whose input is a real number $t$, not an angle. In this lesson we find the values of the functions at the quadrantal points, learn the domain of each function (where it is defined), and tell even functions from odd ones.',
'هنا نستخدم دائرة الوحدة (Unit circle): دائرة مركزها $(0,0)$ ونصف قطرها $1$. بما إن $r=1$ يصير $\\sin\\theta=y$ و $\\cos\\theta=x$ مباشرة، يعني إحداثيات النقطة على الدائرة هي $(\\cos\\theta,\\sin\\theta)$.':
    'Here we use the unit circle: a circle centered at $(0,0)$ with radius $1$. Since $r=1$, we get $\\sin\\theta=y$ and $\\cos\\theta=x$ directly, so the coordinates of the point on the circle are $(\\cos\\theta,\\sin\\theta)$.',
'الزوايا الربعية تطلع قيمها من النقاط على المحاور: عند $0$ النقطة $(1,0)$، عند $\\frac\\pi2$ النقطة $(0,1)$، عند $\\pi$ النقطة $(-1,0)$، وعند $\\frac{3\\pi}{2}$ النقطة $(0,-1)$.':
    'The quadrantal angles get their values from the points on the axes: at $0$ the point is $(1,0)$, at $\\frac\\pi2$ it is $(0,1)$, at $\\pi$ it is $(-1,0)$, and at $\\frac{3\\pi}{2}$ it is $(0,-1)$.',
'مهم: إذا ما انذكرت وحدة الزاوية، فهي بالراديان.':
    'Important: if no unit is given for the angle, it is in radians.',
'Find the reference number: طلّع العدد المرجعي $\\bar t$ (نفس فكرة الزاوية المرجعية في درس 5.3).':
    'Find the reference number $\\bar t$ (the same idea as the reference angle in lesson 5.3).',
'Find the sign: حدد إشارة الدالة من الربع اللي فيه النقطة النهائية.':
    'Find the sign: get the sign of the function from the quadrant of the terminal point.',
'Find the value: القيمة نفس قيمة الدالة عند $\\bar t$، بس مع الإشارة.':
    'Find the value: the value is the same as the value of the function at $\\bar t$, with the sign added.',
'النقطة على دائرة الوحدة، فـ r = 1':
    'The point is on the unit circle, so r = 1',
'sin = y و cos = x':
    'sin = y and cos = x',
'r = √(9 + 16) = 5، والنقطة في الربع الثاني':
    'r = √(9 + 16) = 5, and the point is in quadrant II',
'sin فردية':
    'sin is odd',
'sec زوجية':
    'sec is even',
'زوجي × فردي = فردي':
    'Even × odd = odd',
'الدالة الداخلية cos زوجية، فالتركيب كله يطلع زوجي.':
    'The inner function cos is even, so the whole composition is even.',
'$\\theta$ و $-\\theta$ انعكاس لبعض حول محور $x$. عشان كذا $\\cos$ ما تتغير (x نفسه) و $\\sin$ تتغير إشارتها (y ينقلب).':
    '$\\theta$ and $-\\theta$ are reflections of each other across the $x$-axis. That is why $\\cos$ does not change (same x) and $\\sin$ changes sign (y flips).',
'لأن cos = 0 هناك':
    'Because cos = 0 there',
'لأن sin = 0 هناك':
    'Because sin = 0 there',
'دائرة الوحدة: النقطة على الدائرة هي (cos t, sin t). بالأزرق نقطة مثال الملف (−3/5, −4/5)':
    'The unit circle: the point on the circle is (cos t, sin t). In blue, the point from the example in the notes (−3/5, −4/5)',

# ---- Lesson 6.3 ----
'الدالة الدورية هي دالة تكرر نفس قيمها كل مسافة ثابتة، وهالمسافة اسمها الدورة. $\\sin x$ و $\\cos x$ دوال دورية، ورسمتهم موجة تطلع وتنزل بين $-1$ و $1$. في هذا الدرس بنرسم الموجتين الأساسيتين، وبعدين نشوف وش يصير للموجة لما نغيّر الأرقام في المعادلة: رقم يغيّر ارتفاعها (السعة)، ورقم يغيّر طولها (الدورة)، ورقم يزحلقها يمين ويسار (الإزاحة الأفقية)، ورقم يرفعها وينزلها. وأخيرًا نسوي العكس: نشوف رسمة ونكتب معادلتها.':
    'A periodic function is a function that repeats the same values every fixed distance, and that distance is called the period. $\\sin x$ and $\\cos x$ are periodic, and their graphs are waves that go up and down between $-1$ and $1$. In this lesson we draw the two basic waves, then see what happens to the wave when we change the numbers in the equation: one number changes its height (the amplitude), one changes its length (the period), one slides it left and right (the phase shift), and one moves it up and down. Finally we do the reverse: look at a graph and write its equation.',
'الدالة الدورية (Periodic) تكرر نفسها: $f(x)=f(x+np)$. أصغر $p$ موجب هو الدورة (Period).':
    'A periodic function repeats itself: $f(x)=f(x+np)$. The smallest positive $p$ is the period.',
'$\\sin x$ و $\\cos x$ مجالهم كل الأعداد ومداهم $[-1,1]$ ودورتهم $2\\pi$. $\\sin$ فردية ومتماثلة حول الأصل وأصفارها $n\\pi$، و $\\cos$ زوجية ومتماثلة حول محور $y$ وأصفارها $(2n+1)\\frac\\pi2$.':
    '$\\sin x$ and $\\cos x$ have domain all real numbers, range $[-1,1]$ and period $2\\pi$. $\\sin$ is odd, symmetric about the origin, with zeros at $n\\pi$; $\\cos$ is even, symmetric about the $y$-axis, with zeros at $(2n+1)\\frac\\pi2$.',
'لما يصير عندك $y=a\\sin(bx+c)+d$: الـ $a$ تتحكم بالسعة (Amplitude) وهي نص المسافة بين القمة والقاع $=|a|$، والـ $b$ تتحكم بالدورة $\\frac{2\\pi}{|b|}$، والـ $c$ تسوي إزاحة أفقية (Phase shift) $=-\\frac cb$، والـ $d$ إزاحة رأسية.':
    'When you have $y=a\\sin(bx+c)+d$: $a$ controls the amplitude, which is half the distance between the peak and the trough $=|a|$; $b$ controls the period $\\frac{2\\pi}{|b|}$; $c$ makes a horizontal shift (phase shift) $=-\\frac cb$; and $d$ is a vertical shift.',
'وإذا $a$ سالبة، الرسمة تنعكس حول محور $x$.':
    'If $a$ is negative, the graph is reflected across the $x$-axis.',
'أصغر p = الدورة':
    'The smallest p = the period',
'نص المسافة بين max و min':
    'Half the distance between max and min',
'من bx + c = 0':
    'From bx + c = 0',
'Step 1: طلّع الدورة $\\frac{2\\pi}{b}$. إذا فيه $c$ حل $0\\le bx+c\\le2\\pi$ عشان تلقى بداية ونهاية الدورة.':
    'Step 1: find the period $\\frac{2\\pi}{b}$. If there is a $c$, solve $0\\le bx+c\\le2\\pi$ to find where the period starts and ends.',
'Step 2: قسّم الفترة لأربع أجزاء متساوية (خمس نقاط).':
    'Step 2: split the interval into four equal parts (five points).',
'Step 3: احسب قيمة الدالة عند الخمس نقاط: تطلع لك القمم والقيعان والأصفار.':
    'Step 3: find the value of the function at the five points: this gives you the peaks, troughs and zeros.',
'Step 4: وصّل النقاط بمنحنى بسعة $|a|$.':
    'Step 4: join the points with a curve of amplitude $|a|$.',
'Step 5: كمّل الرسمة لدورات ثانية إذا يحتاج.':
    'Step 5: continue the graph for more periods if needed.',
'الدورة = 2π ÷ 2 = π':
    'Period = 2π ÷ 2 = π',
'نقسم الدورة لأربع أجزاء':
    'Split the period into four parts',
'اضرب في −3':
    'Multiply by −3',
'بداية ونهاية الدورة':
    'Start and end of the period',
'أضف 4':
    'Add 4',
'd = منتصف max و min، و |a| = نص الفرق':
    'd = midpoint of max and min, and |a| = half the difference',
'الرسمة تبدأ من قاع، و cos تبدأ من قمة، فنعكسها':
    'The graph starts at a trough and cos starts at a peak, so we reflect it',
'sin تبدأ من المنتصف طالعة، وأول منتصف طالع بعد القاع عند ربع الدورة π/4':
    'sin starts at the middle going up, and the first upward middle point after the trough is a quarter period later, at π/4',
'الـ b تقسم الدورة مو تضربها.':
    'b divides the period, it does not multiply it.',
'الرسمة متماثلة حول محور y وما تتكرر.':
    'The graph is symmetric about the y-axis and does not repeat.',
'الإزاحة الأفقية = إحداثي $x$ لنقطة بداية الدورة اللي تختارها، وتحسبها $-\\frac cb$.':
    'The phase shift = the $x$-coordinate of the start of the period you choose, found by $-\\frac cb$.',

# ---- Lesson 6.4 ----
'الدوال $\\tan,\\cot,\\sec,\\csc$ كلها قسمة على $\\sin$ أو $\\cos$، فعند النقاط اللي يكون فيها المقام صفر ما تكون الدالة معرّفة، والرسمة تقرب من خط رأسي بدون ما تلمسه، وهذا اسمه خط التقارب الرأسي. في الدرس بنرسم $\\tan$ و $\\cot$ ونعرف دورتها، وبعدها نرسم $\\sec$ و $\\csc$ باستخدام موجة $\\cos$ أو $\\sin$ كدالة مرشدة، ونطبق نفس التحويلات اللي تعلمناها في الدرس اللي قبل، ونحسب عدد خطوط التقارب والمقاطع.':
    'The functions $\\tan,\\cot,\\sec,\\csc$ all divide by $\\sin$ or $\\cos$, so at the points where the denominator is zero the function is undefined, and the graph gets close to a vertical line without touching it; this line is called a vertical asymptote. In this lesson we draw $\\tan$ and $\\cot$ and learn their period, then draw $\\sec$ and $\\csc$ using the $\\cos$ or $\\sin$ wave as a guide function. We apply the same transformations we learned in the previous lesson, and count asymptotes and intercepts.',
'$\\tan x$ و $\\cot x$ دورتهم $\\pi$ مو $2\\pi$، وما لهم سعة لأن ما فيه قيمة عظمى ولا صغرى، ومداهم كل الأعداد. وفيهم خطوط تقارب رأسية (Vertical asymptotes) عند النقاط اللي الدالة فيها غير معرّفة.':
    '$\\tan x$ and $\\cot x$ have period $\\pi$, not $2\\pi$. They have no amplitude because there is no maximum or minimum value, and their range is all real numbers. They have vertical asymptotes at the points where the function is undefined.',
'$\\tan$: التقارب عند $(2n+1)\\frac\\pi2$ والأصفار عند $n\\pi$. أما $\\cot$ بالعكس: التقارب عند $n\\pi$ والأصفار عند $(2n+1)\\frac\\pi2$. الثنتين فرديات.':
    '$\\tan$: asymptotes at $(2n+1)\\frac\\pi2$ and x-intercepts at $n\\pi$. $\\cot$ is the reverse: asymptotes at $n\\pi$ and x-intercepts at $(2n+1)\\frac\\pi2$. Both are odd.',
'$\\sec x=\\frac1{\\cos x}$ و $\\csc x=\\frac1{\\sin x}$: دورتهم $2\\pi$، ما لهم أصفار، ومداهم $(-\\infty,-1]\\cup[1,\\infty)$. $\\sec$ زوجية و $\\csc$ فردية.':
    '$\\sec x=\\frac1{\\cos x}$ and $\\csc x=\\frac1{\\sin x}$: their period is $2\\pi$, they have no x-intercepts, and their range is $(-\\infty,-1]\\cup[1,\\infty)$. $\\sec$ is even and $\\csc$ is odd.',
'الحيلة لرسم $\\sec$ و $\\csc$: ارسم مقلوبها ($\\cos$ أو $\\sin$) خط متقطع كدليل، والتقارب يكون عند أصفار الدليل، وارسم أشكال U فوق الدليل لما يكون موجب وتحته لما يكون سالب.':
    'The trick for drawing $\\sec$ and $\\csc$: draw their reciprocal ($\\cos$ or $\\sin$) as a dashed guide. The asymptotes are at the x-intercepts of the guide, and you draw U shapes above the guide where it is positive and below it where it is negative.',
'ونفسه لـ csc':
    'The same for csc',
'لـ $\\tan$: حل $-\\frac\\pi2<bx+c<\\frac\\pi2$. لـ $\\cot$: حل $0<bx+c<\\pi$. هذي حدود الدورة (خطوط التقارب).':
    'For $\\tan$: solve $-\\frac\\pi2<bx+c<\\frac\\pi2$. For $\\cot$: solve $0<bx+c<\\pi$. These are the ends of the period (the asymptotes).',
'قسّم الدورة لأربع أجزاء واحسب: $\\tan$ يعطي (undefined, −1, 0, 1, undefined) و $\\cot$ يعطي (undefined, 1, 0, −1, undefined)، بعدين اضرب في $a$ وأضف $d$.':
    'Split the period into four parts and evaluate: $\\tan$ gives (undefined, −1, 0, 1, undefined) and $\\cot$ gives (undefined, 1, 0, −1, undefined), then multiply by $a$ and add $d$.',
'لـ $\\sec$ و $\\csc$: Step 1 ارسم الدليل متقطع. Step 2 خطوط التقارب عند أصفار الدليل. Step 3 ارسم فروع U بين كل خطين تقارب.':
    'For $\\sec$ and $\\csc$: Step 1 draw the dashed guide. Step 2 the vertical asymptotes are at the x-intercepts of the guide. Step 3 draw U branches between each pair of asymptotes.',
'عشان تعد الأصفار أو خطوط التقارب في فترة: حل المعادلة العامة (مثلًا $bx+c=n\\pi$) وجرّب قيم $n$، أو حل المتباينة على $n$.':
    'To count the x-intercepts or asymptotes in an interval: solve the general equation (for example $bx+c=n\\pi$) and try values of $n$, or solve the inequality for $n$.',
'حدود الدورة = خطوط التقارب':
    'Ends of the period = the asymptotes',
'قيم tan الأساسية':
    'The basic tan values',
'نضرب في −½':
    'Multiply by −½',
'الدليل: مقلوب sec هو cos':
    'The guide: the reciprocal of sec is cos',
'cos = 0 هنا، فـ sec غير معرّفة':
    'cos = 0 here, so sec is undefined',
'd = منتصف max و min':
    'd = midpoint of max and min',
'الرسمة مقلوبة فـ a سالبة، والدورة 2π ÷ |b|':
    'The graph is flipped, so a is negative, and the period is 2π ÷ |b|',
'نعوّض':
    'Substitute',
'أصفار tan عند nπ':
    'The x-intercepts of tan are at nπ',
'x لازم يكون داخل [−π, π]':
    'x must be inside [−π, π]',
'n عدد صحيح':
    'n is an integer',
'tan و cot دورتهم π، أما sec و csc فدورتهم 2π.':
    'tan and cot have period π, while sec and csc have period 2π.',
'ما فيه قيمة عظمى ولا صغرى.':
    'There is no maximum or minimum value.',
'في $\\tan$: الإزاحة الأفقية = $x$ لمنتصف الدورة (النقطة اللي فيها $\\tan=0$). في $\\cot$: الإزاحة الأفقية = $x$ لخط التقارب اليسار للدورة.':
    'For $\\tan$: the phase shift = the $x$ of the middle of the period (the point where $\\tan=0$). For $\\cot$: the phase shift = the $x$ of the left asymptote of the period.',

# ---- Lesson 6.5 ----
'الدالة العكسية تسوي عكس الدالة الأصلية: $\\sin$ تاخذ زاوية وتعطيك قيمة، و $\\sin^{-1}$ تاخذ القيمة وترجّع لك الزاوية. المشكلة إن الدوال المثلثية تكرر قيمها، فعشان يكون لها معكوس نقيّد مجالها على فترة تكون فيها الدالة واحد لواحد. في الدرس بنعرّف المعكوسات الست ومجال ومدى كل وحدة، ونحسب قيمها الدقيقة، ونشوف وش يصير لما نركّب الدالة مع معكوسها، ونكتب عبارات مثل $\\cos(\\sin^{-1}u)$ كعبارة جبرية برسم مثلث.':
    'An inverse function does the reverse of the original function: $\\sin$ takes an angle and gives you a value, and $\\sin^{-1}$ takes the value and gives you back the angle. The problem is that trigonometric functions repeat their values, so to have an inverse we restrict the domain to an interval where the function is one-to-one. In this lesson we define the six inverses and the domain and range of each one, find their exact values, see what happens when we compose a function with its inverse, and write expressions like $\\cos(\\sin^{-1}u)$ as algebraic expressions by drawing a triangle.',
'الدالة يكون لها معكوس إذا كانت واحد لواحد (1-1): كل $x$ له $y$ وحدة وكل $y$ له $x$ واحد. ومجال الدالة = مدى معكوسها، ومداها = مجال معكوسها، ورسمتهم انعكاس حول $y=x$.':
    'A function has an inverse if it is one-to-one (1-1): every $x$ has one $y$ and every $y$ has one $x$. The domain of the function = the range of its inverse, its range = the domain of its inverse, and their graphs are reflections across $y=x$.',
'المشكلة إن $\\sin$ و $\\cos$ و $\\tan$ مو 1-1 على كل الأعداد (اختبار الخط الأفقي)، فناخذ فترة محددة تكون فيها 1-1، ونعكسها.':
    'The problem is that $\\sin$, $\\cos$ and $\\tan$ are not 1-1 on all real numbers (horizontal line test), so we take a specific interval where they are 1-1 and invert them there.',
'$y=\\sin^{-1}x$ (أو $\\arcsin x$) معناها $\\sin y=x$ بشرط $-\\frac\\pi2\\le y\\le\\frac\\pi2$. يعني الجواب لازم يكون في الربع الأول أو الرابع، والزاوية في الربع الرابع ناخذها سالبة (مع عقارب الساعة).':
    '$y=\\sin^{-1}x$ (or $\\arcsin x$) means $\\sin y=x$ with $-\\frac\\pi2\\le y\\le\\frac\\pi2$. So the answer must be in quadrant I or IV, and an angle in quadrant IV is taken as negative (clockwise).',
'$y=\\cos^{-1}x$ معناها $\\cos y=x$ و $0\\le y\\le\\pi$، يعني الجواب في الربع الأول أو الثاني. و $\\tan^{-1}x$ مداها $\\left(-\\frac\\pi2,\\frac\\pi2\\right)$.':
    '$y=\\cos^{-1}x$ means $\\cos y=x$ with $0\\le y\\le\\pi$, so the answer is in quadrant I or II. And $\\tan^{-1}x$ has range $\\left(-\\frac\\pi2,\\frac\\pi2\\right)$.',
'صحيحة إذا x داخل [−1, 1]، غيرها undefined':
    'True if x is inside [−1, 1], otherwise undefined',
'صحيحة إذا x داخل المدى، غيرها نستبدلها بزاوية داخل المدى':
    'True if x is inside the range, otherwise replace it with an angle inside the range',
'لإيجاد معكوس أي دالة: بدّل $f$ بـ $y$، بدّل $x$ و $y$، حل لـ $y$، وبعدين بدّل $y$ بـ $f^{-1}$.':
    'To find the inverse of any function: replace $f$ with $y$, swap $x$ and $y$, solve for $y$, then replace $y$ with $f^{-1}$.',
'عشان تحسب $\\sin^{-1}a$: الإشارة تحدد الربع (موجب = الأول، سالب = الرابع)، والقيمة تحدد الزاوية المرجعية. نفس الشي لـ $\\cos^{-1}$ (موجب = الأول، سالب = الثاني).':
    'To find $\\sin^{-1}a$: the sign decides the quadrant (positive = I, negative = IV), and the value decides the reference angle. The same for $\\cos^{-1}$ (positive = I, negative = II).',
'لما يجيك تركيب مثل $\\cos\\left(\\sin^{-1}\\frac23\\right)$: سمِّ الداخل $A$، اكتب $\\sin A=\\frac23$، حدد ربع $A$ من مدى الدالة العكسية، ارسم المثلث وطلّع الضلع الناقص.':
    'When you get a composition like $\\cos\\left(\\sin^{-1}\\frac23\\right)$: call the inside $A$, write $\\sin A=\\frac23$, find the quadrant of $A$ from the range of the inverse function, draw the triangle and find the missing side.',
'في $f^{-1}(f(x))$ إذا $x$ برا المدى: غيّر $f(x)$ لنفس القيمة بزاوية داخل المدى.':
    'In $f^{-1}(f(x))$, if $x$ is outside the range: change $f(x)$ to the same value using an angle inside the range.',
'الربع الأول، داخل المدى':
    'Quadrant I, inside the range',
'الربع الرابع، ناخذها سالبة مو 11π/6':
    'Quadrant IV, taken as negative, not 11π/6',
'√2 برا المجال [−1, 1]':
    '√2 is outside the domain [−1, 1]',
'نسمي الداخل زاوية A، و sin⁻¹ موجبة تعطي الربع الأول':
    'Call the inside angle A; sin⁻¹ of a positive number gives quadrant I',
'فيثاغورس: √(9 − 4) = √5':
    'Pythagoras: √(9 − 4) = √5',
'cos = المجاور ÷ الوتر':
    'cos = adjacent ÷ hypotenuse',
'5π/6 برا (−π/2, π/2)، نلقى زاوية داخل المدى لها نفس tan':
    '5π/6 is outside (−π/2, π/2), so find an angle inside the range with the same tan',
'4π/3 برا [−π/2, π/2]':
    '4π/3 is outside [−π/2, π/2]',
'5π/3 برا (0, π)':
    '5π/3 is outside (0, π)',
'نحوّل sin إلى cos: π/2 − 2π/5 = π/10':
    'Change sin to cos: π/2 − 2π/5 = π/10',
'نسمي الداخل A ونرسم المثلث':
    'Call the inside A and draw the triangle',
'فيثاغورس، و cot = المجاور ÷ المقابل':
    'Pythagoras, and cot = adjacent ÷ opposite',
'مدى sin⁻¹ من −π/2 إلى π/2، فالربع الرابع ناخذه بالسالب.':
    'The range of sin⁻¹ is −π/2 to π/2, so quadrant IV is taken as negative.',
'5π/6 برا مدى tan⁻¹ فنستبدلها بزاوية داخل المدى لها نفس قيمة tan.':
    '5π/6 is outside the range of tan⁻¹, so replace it with an angle inside the range with the same tan value.',
'$\\sin(\\sin^{-1}x)=x$ بس إذا $x$ داخل $[-1,1]$، وإلا undefined. أما $\\sin^{-1}(\\sin x)=x$ بس إذا $x$ داخل $\\left[-\\frac\\pi2,\\frac\\pi2\\right]$، وإلا تستبدلها بزاوية من المدى.':
    '$\\sin(\\sin^{-1}x)=x$ only if $x$ is inside $[-1,1]$, otherwise it is undefined. And $\\sin^{-1}(\\sin x)=x$ only if $x$ is inside $\\left[-\\frac\\pi2,\\frac\\pi2\\right]$, otherwise replace it with an angle from the range.',

# ---- Lesson 7.1 ----
'المتطابقة المثلثية معادلة فيها دوال مثلثية تكون صحيحة لكل قيم المتغير اللي تكون الدوال معرّفة عندها، مثل $\\sin^2x+\\cos^2x=1$. الفرق بينها وبين المعادلة العادية إن المعادلة صحيحة لقيم معينة بس. في هذا الدرس بنجمع المتطابقات الأساسية (المقلوب، والقسمة، وفيثاغورس، والزاوية السالبة)، ونستخدمها نبسّط العبارات ونحللها، ونسوي تعويض مثلثي، وبعدها نتعلم نثبت متطابقة: نبدأ من طرف ونوصل للثاني خطوة بخطوة.':
    'A trigonometric identity is an equation with trigonometric functions that is true for every value of the variable where the functions are defined, like $\\sin^2x+\\cos^2x=1$. The difference from an ordinary equation is that an equation is true only for certain values. In this lesson we collect the fundamental identities (reciprocal, quotient, Pythagorean and negative angle), use them to simplify and factor expressions, do a trigonometric substitution, and then learn to prove an identity: start from one side and reach the other step by step.',
'المتطابقة (Identity) معادلة صحيحة لكل قيم المتغير. في هذا الدرس نستخدم المتطابقات الأساسية عشان نبسّط تعابير ونثبت متطابقات جديدة.':
    'An identity is an equation that is true for every value of the variable. In this lesson we use the fundamental identities to simplify expressions and prove new identities.',
'أهم شي تحفظ أربع مجموعات: المقلوبات (Reciprocal)، القسمة (Quotient)، فيثاغورس (Pythagorean)، والزاوية السالبة (Negative angle). ومن فيثاغورس نشتق أشكال ثانية مثل $\\sin^2x=1-\\cos^2x$ و $\\tan^2x=\\sec^2x-1$.':
    'The most important thing is to memorize four groups: reciprocal, quotient, Pythagorean and negative angle. From the Pythagorean ones we get other forms like $\\sin^2x=1-\\cos^2x$ and $\\tan^2x=\\sec^2x-1$.',
'لما تثبت متطابقة: اشتغل على طرف واحد (غالبًا الأصعب) لين يصير مثل الطرف الثاني. ولا تنقل حدود بين الطرفين.':
    'When proving an identity: work on one side (usually the harder one) until it looks like the other side. Do not move terms between the two sides.',
'وفيه نوع ثاني: التعويض المثلثي (Trig substitution)، تعوّض $x$ بدالة مثلثية عشان تتخلص من الجذر.':
    'There is another type: trigonometric substitution, where you replace $x$ with a trigonometric function to get rid of a square root.',
'تفيد في التحليل (Factor)':
    'Useful for factoring',
'Adding fractions: وحّد المقامات.':
    'Adding fractions: use a common denominator.',
'Splitting fractions: قسّم الكسر لكسرين.':
    'Splitting fractions: split the fraction into two fractions.',
'Factor: حلّل (فرق مربعين، عامل مشترك، ثلاثي).':
    'Factor: factor (difference of squares, common factor, trinomial).',
'Expand: فك الأقواس.':
    'Expand: open the brackets.',
'Using identities: استخدم المتطابقات الأساسية.':
    'Using identities: use the fundamental identities.',
'Change to sine and cosine: حوّل كل شي لـ sin و cos.':
    'Change to sine and cosine: write everything in terms of sin and cos.',
'Multiply by the conjugate: اضرب في المرافق.':
    'Multiply by the conjugate.',
'Keep looking at the other side: خلّ عينك على الطرف الثاني عشان تعرف وين رايح.':
    'Keep looking at the other side, so you know where you are heading.',
'نضرب البسط والمقام في sin x cos x عشان نشيل الكسور الصغيرة':
    'Multiply the numerator and denominator by sin x cos x to remove the small fractions',
'عامل مشترك (cos x + 1) ويختصر':
    'Common factor (cos x + 1), which cancels',
'نوحّد المقامات':
    'Use a common denominator',
'cos موجب في الربع الأول':
    'cos is positive in quadrant I',
'اضرب في المرافق':
    'Multiply by the conjugate',
'الجذر يعطي قيمة مطلقة، وتشيلها بس لما تعرف الربع (هنا 0 ≤ θ ≤ π/2).':
    'A square root gives an absolute value, and you drop it only when you know the quadrant (here 0 ≤ θ ≤ π/2).',
'من $1+\\cot^2x=\\csc^2x$ يطلع $\\cot^2x-\\csc^2x=-1$. هذي تجي كثير في التبسيط.':
    'From $1+\\cot^2x=\\csc^2x$ we get $\\cot^2x-\\csc^2x=-1$. This comes up a lot when simplifying.',
'ليش sin²θ + cos²θ = 1؟ النقطة على دائرة الوحدة، و r = 1 (فيثاغورس)':
    'Why is sin²θ + cos²θ = 1? The point is on the unit circle, and r = 1 (Pythagoras)',

# ---- Lesson 7.2 ----
'لو عندك زاويتين $A$ و $B$، فـ $\\cos(A+B)$ مو نفس $\\cos A+\\cos B$. فيه قوانين خاصة تعطيك دالة مجموع زاويتين أو فرقهم بدلالة دوال كل زاوية لحالها. فايدتها إنك تقدر تطلّع قيمة دقيقة لزاوية مثل $75^\\circ$ لأنها $45^\\circ+30^\\circ$. في الدرس بنمشي على قوانين الجمع والطرح لـ $\\cos$ و $\\sin$ و $\\tan$، ونستخدمها نحسب قيم دقيقة ونبسّط ونثبت، ونطبقها مع الدوال العكسية، وأخيرًا نكتب $A\\sin x+B\\cos x$ كدالة جيب وحدة.':
    'If you have two angles $A$ and $B$, then $\\cos(A+B)$ is not the same as $\\cos A+\\cos B$. There are special formulas that give a function of the sum or difference of two angles in terms of the functions of each angle alone. They let you find the exact value of an angle like $75^\\circ$, because it is $45^\\circ+30^\\circ$. In this lesson we go through the addition and subtraction formulas for $\\cos$, $\\sin$ and $\\tan$, use them to find exact values, simplify and prove, apply them with inverse functions, and finally write $A\\sin x+B\\cos x$ as a single sine function.',
'هالقوانين تخليك تحسب دالة لمجموع أو فرق زاويتين، مثل $\\cos75^\\circ=\\cos(30^\\circ+45^\\circ)$. يعني أي زاوية تقدر تكتبها كمجموع أو فرق زوايا خاصة تقدر تحسبها بالضبط.':
    'These formulas let you find a function of the sum or difference of two angles, like $\\cos75^\\circ=\\cos(30^\\circ+45^\\circ)$. So any angle you can write as a sum or difference of special angles can be found exactly.',
'الإثبات في الملف: ناخذ نقطتين على دائرة الوحدة، والمثلثين متطابقين لأنهم يحصرون نفس الزاوية، فالمسافتين متساوية. بقانون المسافة نوصل لـ $\\cos(B-A)=\\cos B\\cos A+\\sin B\\sin A$، وبتبديل $A$ بـ $-A$ يطلع قانون الجمع. وقانون $\\sin$ نطلعه من الـ cofunction: $\\sin(A+B)=\\cos(90^\\circ-(A+B))$.':
    'The proof in the notes: take two points on the unit circle; the two triangles are identical because they enclose the same angle, so the two distances are equal. Using the distance formula we reach $\\cos(B-A)=\\cos B\\cos A+\\sin B\\sin A$, and replacing $A$ with $-A$ gives the addition formula. The $\\sin$ formula comes from the cofunction identity: $\\sin(A+B)=\\cos(90^\\circ-(A+B))$.',
'وآخر الدرس فيه قانون التحويل (Reduction formula): أي $a\\sin x+b\\cos x$ تقدر تكتبه كدالة sin وحدة $k\\sin(x+\\alpha)$. هذا يفيد في الرسم وإيجاد المدى والإزاحة وحل المعادلات.':
    'The end of the lesson has the reduction formula: any $a\\sin x+b\\cos x$ can be written as a single sine function $k\\sin(x+\\alpha)$. This helps with graphing, finding the range and the shift, and solving equations.',
'الإشارة تنعكس':
    'The sign flips',
'الإشارة نفسها':
    'The sign stays the same',
'و sec ↔ csc':
    'And sec ↔ csc',
'لإيجاد قيمة مثل $\\cos75^\\circ$: اكتبها مجموع أو فرق زوايا خاصة ($30, 45, 60$ أو بالراديان مثل $\\frac{17\\pi}{12}=\\frac\\pi6+\\frac{5\\pi}4$).':
    'To find a value like $\\cos75^\\circ$: write it as a sum or difference of special angles ($30, 45, 60$, or in radians, like $\\frac{17\\pi}{12}=\\frac\\pi6+\\frac{5\\pi}4$).',
'لما تشوف شكل القانون مفكوك (مثل $\\cos173^\\circ\\cos83^\\circ+\\sin173^\\circ\\sin83^\\circ$) ارجعه للشكل المضغوط.':
    'When you see the expanded form of a formula (like $\\cos173^\\circ\\cos83^\\circ+\\sin173^\\circ\\sin83^\\circ$), turn it back into the compact form.',
'في تركيب مع دوال عكسية: سمِّ كل زاوية ($A$ و $B$)، ارسم مثلث لكل وحدة حسب الربع، وطلّع sin و cos لكل وحدة، بعدين عوّض في القانون.':
    'In a composition with inverse functions: name each angle ($A$ and $B$), draw a triangle for each one based on its quadrant, find sin and cos of each, then substitute into the formula.',
'في Reduction: طلّع $k$، بعدين $\\cos\\alpha$ و $\\sin\\alpha$، إشارتهم تحدد ربع $\\alpha$ وقيمتهم تحدد الزاوية المرجعية.':
    'In the reduction formula: find $k$, then $\\cos\\alpha$ and $\\sin\\alpha$; their signs decide the quadrant of $\\alpha$ and their values decide the reference angle.',
'cos زوجية':
    'cos is even',
'قانون cos(A + B)':
    'The cos(A + B) formula',
'نوحّد المقام':
    'Use a common denominator',
'نرسم المثلث في الربع الثاني: tan سالب':
    'Draw the triangle in quadrant II: tan is negative',
'قانون tan(A − B) و tan(π/4) = 1':
    'The tan(A − B) formula, and tan(π/4) = 1',
'نبسط الكسر':
    'Simplify the fraction',
'نرسم مثلث 3-4-5':
    'Draw a 3-4-5 triangle',
'نرسم مثلث 5-12-13':
    'Draw a 5-12-13 triangle',
'قانون sin(A − B)':
    'The sin(A − B) formula',
'cos سالب و sin موجب ← الربع الثاني':
    'cos negative and sin positive → quadrant II',
'نعوّض k و α':
    'Substitute k and α',
'في cos الإشارة تنعكس، وفي sin تبقى نفسها.':
    'In cos the sign flips, and in sin it stays the same.',
'$\\sin$: نفس الإشارة وترتيب (sin cos + cos sin). $\\cos$: إشارة معكوسة وترتيب (cos cos ∓ sin sin).':
    '$\\sin$: same sign, order (sin cos + cos sin). $\\cos$: opposite sign, order (cos cos ∓ sin sin).',
'إثبات قانون cos(B−A) من الملف: مثلثين متطابقين على دائرة الوحدة':
    'Proof of the cos(B−A) formula from the notes: two identical triangles on the unit circle',
'نفس الزاوية ← نفس طول الوتر (البرتقالي) ← cos(B−A) = cos B cos A + sin B sin A':
    'Same angle → same chord length (orange) → cos(B−A) = cos B cos A + sin B sin A',

# ---- Lesson 7.3 ----
'ضعف الزاوية يعني $2A$، ونصف الزاوية يعني $\\frac A2$. لو تعرف دوال الزاوية $A$ تقدر تحسب دوال ضعفها أو نصفها بقوانين، وهي تطلع مباشرة من قوانين الجمع لما نخلي الزاويتين نفس الشي. في هذا الدرس بنتعلم قوانين ضعف الزاوية لـ $\\sin$ و $\\cos$ و $\\tan$، وقوانين نصف الزاوية (واللي إشارتها تعتمد على الربع)، وقوانين تخفيض القوى اللي تحوّل $\\sin^2$ و $\\cos^2$ لقوة أولى، ونستخدمها كلها في الحساب والتبسيط والإثبات.':
    'Double angle means $2A$, and half angle means $\\frac A2$. If you know the functions of $A$, you can find the functions of its double or half with formulas, and they come straight from the addition formulas when we make the two angles the same. In this lesson we learn the double-angle formulas for $\\sin$, $\\cos$ and $\\tan$, the half-angle formulas (whose sign depends on the quadrant), and the formulas for lowering powers that turn $\\sin^2$ and $\\cos^2$ into first powers, and we use them all to evaluate, simplify and prove.',
'قوانين ضعف الزاوية تطلع مباشرة من قوانين الجمع لما تحط $B=A$: مثلًا $\\sin2A=\\sin(A+A)=2\\sin A\\cos A$. و $\\cos2A$ لها ثلاث صيغ، تختار اللي تناسب سؤالك.':
    'The double-angle formulas come straight from the addition formulas when you set $B=A$: for example $\\sin2A=\\sin(A+A)=2\\sin A\\cos A$. And $\\cos2A$ has three forms; choose the one that fits your question.',
'قوانين نصف الزاوية تطلع من صيغ $\\cos2x$: لما تحل $\\cos2x=2\\cos^2x-1$ لـ $\\cos x$ وتبدل $x$ بـ $\\frac A2$. الإشارة $\\pm$ تحددها من ربع الزاوية $\\frac A2$ (مو ربع $A$).':
    'The half-angle formulas come from the forms of $\\cos2x$: solve $\\cos2x=2\\cos^2x-1$ for $\\cos x$ and replace $x$ with $\\frac A2$. The $\\pm$ sign is decided by the quadrant of $\\frac A2$ (not the quadrant of $A$).',
'وتفيد بعد في تنزيل الأس (Lowering powers): تحول $\\sin^4x$ مثلًا لتعبير فيه $\\cos$ بأس واحد بس.':
    'They are also useful for lowering powers: for example, turning $\\sin^4x$ into an expression with $\\cos$ to the first power only.',
'الإشارة من ربع A/2':
    'The sign comes from the quadrant of A/2',
'حدد ربع الزاوية المعطاة وارسم المثلث عشان تطلع $\\sin$ و $\\cos$ بالإشارة الصحيحة.':
    'Find the quadrant of the given angle and draw the triangle to get $\\sin$ and $\\cos$ with the right sign.',
'اختر القانون المناسب: لو عندك $\\sin x$ بس استخدم $\\cos2x=1-2\\sin^2x$، ولو عندك $\\cos x$ استخدم $2\\cos^2x-1$.':
    'Choose the right formula: if you only have $\\sin x$, use $\\cos2x=1-2\\sin^2x$, and if you have $\\cos x$, use $2\\cos^2x-1$.',
'في نصف الزاوية: حوّل حدود $x$ لحدود $\\frac x2$ (مثلًا $\\pi<x<\\frac{3\\pi}2\\Rightarrow\\frac\\pi2<\\frac x2<\\frac{3\\pi}4$) وحدد الإشارة منها.':
    'For half angles: turn the bounds on $x$ into bounds on $\\frac x2$ (for example $\\pi<x<\\frac{3\\pi}2\\Rightarrow\\frac\\pi2<\\frac x2<\\frac{3\\pi}4$) and get the sign from them.',
'لما تشوف شكل مفكوك مثل $2\\sin A\\cos A$ أو $2\\cos^2A-1$ ارجعه لـ $\\sin2A$ أو $\\cos2A$.':
    'When you see an expanded form like $2\\sin A\\cos A$ or $2\\cos^2A-1$, turn it back into $\\sin2A$ or $\\cos2A$.',
'cos سالب و sin موجب ← الربع الثاني، والمجاور −15':
    'cos negative and sin positive → quadrant II, and the adjacent side is −15',
'150/2 = 75، و tan(A/2) = (1 − cos A)/sin A':
    '150/2 = 75, and tan(A/2) = (1 − cos A)/sin A',
'نقسم حدود x على 2':
    'Divide the bounds on x by 2',
'sin موجب في الربع الثاني':
    'sin is positive in quadrant II',
'cos سالب في الربع الثاني':
    'cos is negative in quadrant II',
'نطبق نفس القانون على cos²2x':
    'Apply the same formula to cos²2x',
'نجمع الثوابت: 1/4 + 1/8 = 3/8':
    'Add the constants: 1/4 + 1/8 = 3/8',
'مثال الملف: x في الثالث بس x/2 في الثاني، فـ cos(x/2) سالب.':
    'Example from the notes: x is in quadrant III but x/2 is in quadrant II, so cos(x/2) is negative.',
'$\\cos^2A-\\sin^2A$ لما يكون عندك الثنتين، $1-2\\sin^2A$ لما عندك sin بس، و $2\\cos^2A-1$ لما عندك cos بس.':
    '$\\cos^2A-\\sin^2A$ when you have both, $1-2\\sin^2A$ when you only have sin, and $2\\cos^2A-1$ when you only have cos.',

# ---- Lesson 7.4–7.5 ----
'المعادلة المثلثية معادلة فيها دالة مثلثية، مثل $\\sin\\theta=\\frac12$، وحلها يعني نلقى الزوايا اللي تخليها صحيحة. ولأن الدوال تكرر قيمها، غالبًا يكون فيه أكثر من حل، فلازم نعرف المطلوب: الحلول داخل فترة معينة مثل $[0,2\\pi)$، ولا كل الحلول. في الدرس بنحل معادلات بسيطة، وبعدين معادلات نحتاج نحللها أو نحولها بالمتطابقات، ومعادلات فيها زاوية مضاعفة مثل $\\sin3x$، ومعادلات فيها دوال عكسية.':
    'A trigonometric equation is an equation with a trigonometric function, like $\\sin\\theta=\\frac12$, and solving it means finding the angles that make it true. Because the functions repeat their values, there is usually more than one solution, so you need to know what is asked: the solutions in a given interval like $[0,2\\pi)$, or all solutions. In this lesson we solve simple equations, then equations we need to factor or rewrite with identities, equations with a multiple angle like $\\sin3x$, and equations with inverse functions.',
'المعادلة المثلثية تختلف عن المتطابقة: صحيحة بس لقيم معينة، وشغلك تلقاها. أول شي: الإشارة تحدد الربع، والقيمة تحدد الزاوية المرجعية.':
    'A trigonometric equation is different from an identity: it is true only for certain values, and your job is to find them. First: the sign decides the quadrant, and the value decides the reference angle.',
'عندنا أكثر من طريقة: خطية (تجمع وتطلع عامل مشترك)، تربيعية (تحلل مثل معادلة الدرجة الثانية)، بالمتطابقات (لما يكون فيه دالتين أو زاويتين مختلفة)، وبزوايا مضاعفة مثل $\\sin3x$.':
    'There is more than one method: linear (collect terms and take a common factor), quadratic (factor like a second-degree equation), with identities (when there are two different functions or angles), and with multiple angles like $\\sin3x$.',
'القاعدة الذهبية: لازم توصل لدالة وحدة وزاوية وحدة. ولو ربعت الطرفين لازم ترجع تتأكد من الحلول. وإذا فيه tan أو cot أو sec أو csc تأكد إن الحلول معرّفة.':
    'The golden rule: you must reach one function and one angle. If you square both sides, you must go back and check the solutions. If there is tan, cot, sec or csc, make sure the solutions are defined.',
'لما تكون الزاوية $kx$: وسّع الفترة. مثلًا $x\\in[0,2\\pi)$ يعني $3x\\in[0,6\\pi)$، فتاخذ كل الحلول في الفترة الكبيرة وبعدين تقسم.':
    'When the angle is $kx$: widen the interval. For example $x\\in[0,2\\pi)$ means $3x\\in[0,6\\pi)$, so take all the solutions in the bigger interval, then divide.',
'لما الحلين بينهم π بالضبط':
    'When the two solutions are exactly π apart',
'خلّ المعادلة دالة وحدة وزاوية وحدة (استخدم المتطابقات أو قانون الضعف أو Reduction formula).':
    'Make the equation one function and one angle (use identities, the double-angle formula or the reduction formula).',
'إذا فيه عامل مشترك أو شكل تربيعي: حلّل واكتب كل عامل = صفر.':
    'If there is a common factor or a quadratic form: factor and set each factor = zero.',
'لكل معادلة بسيطة: الإشارة تعطي الأرباع والقيمة تعطي الزاوية المرجعية.':
    'For each simple equation: the sign gives the quadrants and the value gives the reference angle.',
'إذا الزاوية مضاعفة وسّع الفترة، وبعدين اقسم على المعامل.':
    'If the angle is a multiple, widen the interval, then divide by the coefficient.',
'شيل الحلول اللي برا المدى أو اللي تخلي دالة غير معرّفة، وإذا ربعت تأكد من كل حل بالتعويض.':
    'Drop solutions outside the range or that make a function undefined, and if you squared, check each solution by substituting.',
'تربيعية في sin x، نحللها':
    'Quadratic in sin x, so we factor it',
'sin x = −1 عند أسفل الدائرة':
    'sin x = −1 at the bottom of the circle',
'زاوية وحدة ودالة وحدة':
    'One angle and one function',
'sin موجب في الأول والثاني':
    'sin is positive in quadrants I and II',
'نوسّع الفترة: 3x من 0 إلى 6π':
    'Widen the interval: 3x goes from 0 to 6π',
'نقسم على 3':
    'Divide by 3',
'التربيع ممكن يدخل حلول غلط، فلازم تعوّض كل حل في المعادلة الأصلية.':
    'Squaring can bring in wrong solutions, so you must substitute each solution into the original equation.',
'وسّع الفترة قبل ما تقسم.':
    'Widen the interval before you divide.',
'المتطابقة صحيحة لكل القيم وتثبتها، والمعادلة صحيحة لقيم معينة وتحلها.':
    'An identity is true for all values and you prove it; an equation is true for certain values and you solve it.',
'القيمة تعطي الزاوية المرجعية':
    'The value gives the reference angle',

# ---- Lesson 9.1–9.2 ----
'المتجه كمية لها مقدار واتجاه، مثل السرعة أو القوة، ونرسمه سهم: طوله هو المقدار، واتجاهه هو الاتجاه. نكتبه بمركباته الأفقية والرأسية $\\langle a,b\\rangle$. في الدرس بنتعلم نحسب طول المتجه وزاوية اتجاهه، ونطلّع مركباته لو عرفنا طوله واتجاهه، ونجمع ونطرح ونضرب في عدد، ونسوي متجه وحدة. بعدها نتعرف على الضرب النقطي (Dot product)، اللي يعطيك عدد، ونستخدمه نحسب الزاوية بين متجهين ونعرف إذا كانوا متعامدين.':
    'A vector is a quantity with a magnitude and a direction, like velocity or force, and we draw it as an arrow: its length is the magnitude and its direction is the direction. We write it with its horizontal and vertical components $\\langle a,b\\rangle$. In this lesson we learn to find the length of a vector and its direction angle, find its components if we know its length and direction, add, subtract and multiply by a number, and make a unit vector. Then we meet the dot product, which gives you a number, and use it to find the angle between two vectors and check whether they are perpendicular (orthogonal).',
'فيه كميات لها مقدار بس (مثل $45$ lb أو $60$ mph) نسميها كميات قياسية (Scalars)، وفيه كميات لها مقدار واتجاه نسميها متجهات (Vectors).':
    'Some quantities have only a magnitude (like $45$ lb or $60$ mph); we call them scalars. Others have a magnitude and a direction; we call them vectors.',
'المتجه نرسمه سهم: له نقطة بداية (Initial point) ونقطة نهاية (End point). طول السهم = المقدار (Magnitude) ونكتبه $|\\vec{OP}|$، والزاوية عكس عقارب الساعة من الخط الأفقي للمتجه = الاتجاه (Direction angle). ولما نسمي المتجه بحرفين، الأول البداية والثاني النهاية.':
    'We draw a vector as an arrow: it has an initial point and an end point. The length of the arrow = the magnitude, written $|\\vec{OP}|$, and the angle measured anticlockwise from the horizontal to the vector = the direction angle. When we name a vector with two letters, the first is the start and the second is the end.',
'المتجهين متساويين إذا لهم نفس الاتجاه ونفس المقدار (حتى لو مكانهم مختلف). وجمع المتجهات هندسيًا بطريقتين: المثلث (Triangle) ومتوازي الأضلاع (Parallelogram)، والجمع تبديلي. و $-\\vec v$ له نفس المقدار بس عكس الاتجاه.':
    'Two vectors are equal if they have the same direction and the same magnitude (even if they are in different places). Vectors are added geometrically in two ways: the triangle method and the parallelogram method, and addition is commutative. $-\\vec v$ has the same magnitude but the opposite direction.',
'جبريًا: المتجه اللي يبدأ من الأصل اسمه Position vector ونكتبه $\\langle a,b\\rangle$، حيث $a$ المركبة الأفقية و $b$ المركبة الرأسية. والضرب النقطي (Dot product) بين متجهين يعطيك عدد (scalar) مو متجه، ومنه نطلع الزاوية بينهم ونعرف إذا متعامدين.':
    'Algebraically: a vector that starts at the origin is called a position vector and is written $\\langle a,b\\rangle$, where $a$ is the horizontal component and $b$ is the vertical component. The dot product of two vectors gives you a number (a scalar), not a vector, and from it we find the angle between them and check whether they are perpendicular (orthogonal).',
'انتبه للربع':
    'Watch the quadrant',
'إذا عندك مقدار واتجاه: المركبات $a=|\\vec u|\\cos\\theta$ و $b=|\\vec u|\\sin\\theta$.':
    'If you have the magnitude and direction: the components are $a=|\\vec u|\\cos\\theta$ and $b=|\\vec u|\\sin\\theta$.',
'إذا عندك المركبات: المقدار $\\sqrt{a^2+b^2}$ والاتجاه من $\\tan\\theta=\\frac ba$ مع تحديد الربع من إشارات $a$ و $b$.':
    'If you have the components: the magnitude is $\\sqrt{a^2+b^2}$ and the direction comes from $\\tan\\theta=\\frac ba$, with the quadrant found from the signs of $a$ and $b$.',
'الزاوية بين متجهين: احسب الضرب النقطي واقسمه على حاصل ضرب المقادير.':
    'The angle between two vectors: find the dot product and divide it by the product of the magnitudes.',
'متجه وحدة بعكس اتجاه $\\vec u$: اقسم $-\\vec u$ على $|\\vec u|$.':
    'A unit vector in the opposite direction of $\\vec u$: divide $-\\vec u$ by $|\\vec u|$.',
'لما يجيك $|\\vec u\\pm\\vec v|$: استخدم $(\\vec u\\pm\\vec v)\\cdot(\\vec u\\pm\\vec v)=|\\vec u\\pm\\vec v|^2$ وفكها.':
    'When you get $|\\vec u\\pm\\vec v|$: use $(\\vec u\\pm\\vec v)\\cdot(\\vec u\\pm\\vec v)=|\\vec u\\pm\\vec v|^2$ and expand it.',
'a سالبة و b موجبة، فالمتجه في الربع الثاني':
    'a is negative and b is positive, so the vector is in quadrant II',
'الزاوية المرجعية، وفي الربع الثاني نطرحها من 180':
    'The reference angle; in quadrant II we subtract it from 180',
'a = |u| cos θ و b = |u| sin θ':
    'a = |u| cos θ and b = |u| sin θ',
'|u| = |v| = 1 لأنهم متجهات وحدة':
    '|u| = |v| = 1 because they are unit vectors',
'الضرب النقطي يعطيك عدد مو متجه.':
    'The dot product gives you a number, not a vector.',
'المتجه في الربع الثالث، فالزاوية لازم تكون فيه.':
    'The vector is in quadrant III, so the angle must be there too.',
'المتجهين متساويين بالاتجاه والمقدار، مو بالمكان. وأي متجهين متوازيين بنفس الطول ونفس الاتجاه متساويين.':
    'Two vectors are equal in direction and magnitude, not in position. Any two parallel vectors with the same length and the same direction are equal.',
'الأضلاع المتقابلة متوازية ومتساوية، والزوايا المتقابلة متساوية والمتجاورة مجموعها $180^\\circ$، والأقطار تنصف بعض (بس مو بالضرورة تنصف الزوايا).':
    'Opposite sides are parallel and equal, opposite angles are equal and adjacent angles add up to $180^\\circ$, and the diagonals bisect each other (but they do not necessarily bisect the angles).',
'Position vector من مثال الملف: من (0,0) إلى (2,4) يعني ⟨2, 4⟩ بمركبة أفقية a ورأسية b':
    'Position vector from the example in the notes: from (0,0) to (2,4), so ⟨2, 4⟩ with horizontal component a and vertical component b',
'جمع المتجهات هندسيًا: طريقة المثلث وطريقة متوازي الأضلاع (ونفس النتيجة)':
    'Adding vectors geometrically: the triangle method and the parallelogram method (same result)',
'الزاوية بين متجهين من مثال الملف':
    'The angle between two vectors, from the example in the notes',

# ---- Lesson 10.1 ----
'النظام الخطي بمتغيرين يعني معادلتين خطيتين فيهم $x$ و $y$، والمطلوب نلقى قيم $x$ و $y$ اللي تحقق المعادلتين مع بعض. كل معادلة رسمتها خط مستقيم، فالحل هو نقطة تقاطع الخطين. في هذا الدرس بنحل الأنظمة بطريقتين: التعويض والحذف. وبنعرف إن النظام ممكن يكون له حل واحد (الخطين يتقاطعون)، أو ما له حل (الخطين متوازيين)، أو له حلول لا نهائية (نفس الخط)، وكيف نكتب الحلول اللانهائية.':
    'A linear system in two variables means two linear equations in $x$ and $y$, and the goal is to find the values of $x$ and $y$ that satisfy both equations together. Each equation is a straight line, so the solution is the point where the two lines meet. In this lesson we solve systems in two ways: substitution and elimination. We learn that a system can have one solution (the lines intersect), no solution (the lines are parallel), or infinitely many solutions (the same line), and how to write infinitely many solutions.',
'مجموعة معادلات اسمها نظام (System)، والحل لازم يحقق كل المعادلات مع بعض. وإذا كل معادلة خطية فهو نظام خطي.':
    'A set of equations is called a system, and a solution must satisfy all the equations together. If every equation is linear, it is a linear system.',
'لو رسمت المعادلتين خطين، عندك ثلاث حالات: يتقاطعون في نقطة (حل واحد)، متوازيين (ما فيه حل)، أو نفس الخط (عدد لا نهائي من الحلول).':
    'If you draw the two equations as lines, there are three cases: they meet at a point (one solution), they are parallel (no solution), or they are the same line (infinitely many solutions).',
'وعندنا طريقتين للحل: التعويض (Substitution) والحذف (Elimination). وفي الحذف، النتيجة الأخيرة تفضح الحالة: لو طلع $0=$ عدد غير صفر فما فيه حل، ولو طلع $0=0$ فالحلول لا نهائية.':
    'There are two methods: substitution and elimination. In elimination, the last result reveals the case: if you get $0=$ a nonzero number there is no solution, and if you get $0=0$ there are infinitely many solutions.',
'حل لـ x أو y في وحدة من المعادلات':
    'Solve for x or y in one of the equations',
'Substitution 1: اختر معادلة وحل لـ $x$ أو $y$.':
    'Substitution 1: choose an equation and solve it for $x$ or $y$.',
'Substitution 2: عوّض الناتج في المعادلة اللي ما استخدمتها.':
    'Substitution 2: substitute the result into the equation you did not use.',
'Substitution 3: عوّض القيمة اللي طلعت في المعادلة من الخطوة الأولى.':
    'Substitution 3: substitute the value you got into the equation from the first step.',
'Elimination 1: رتّب المعادلتين: $x$ تحت $x$، و $y$ تحت $y$، والثابت تحت الثابت.':
    'Elimination 1: line up the two equations: $x$ under $x$, $y$ under $y$, and the constant under the constant.',
'Elimination 2: اختر متغير تحذفه، ولازم معاملاته في المعادلتين نفس القيمة بإشارة معاكسة (اضرب إذا يحتاج).':
    'Elimination 2: choose a variable to eliminate; its coefficients in the two equations must have the same value with opposite signs (multiply if needed).',
'Elimination 3: اجمع المعادلتين.':
    'Elimination 3: add the two equations.',
'Elimination 4: عوّض القيمة في وحدة من المعادلات الأصلية عشان تطلع المتغير الثاني.':
    'Elimination 4: substitute the value into one of the original equations to find the other variable.',
'تعويض':
    'Substitution',
'حذف':
    'Elimination',
'نضرب الأولى في 2 عشان نحذف':
    'Multiply the first equation by 2 to eliminate',
'لا نهائي':
    'Infinitely many',
'أمثلة على حلول':
    'Examples of solutions',
'نضرب الأولى في 2 والثانية في −3 ونجمع':
    'Multiply the first by 2 and the second by −3, then add',
'حل وحيد إذا معامل y مو صفر':
    'One solution if the coefficient of y is not zero',
'0 = عدد غير صفر يعني ما فيه حل. 0 = 0 هي اللي تعني لا نهائي.':
    '0 = a nonzero number means no solution. It is 0 = 0 that means infinitely many.',
'Consistent = له حل (واحد أو لا نهائي). Inconsistent = ما له حل. Dependent = حلول لا نهائية (نفس الخط). Independent = حل واحد.':
    'Consistent = has a solution (one or infinitely many). Inconsistent = no solution. Dependent = infinitely many solutions (the same line). Independent = one solution.',

# ---- Lesson 10.4 ----
'النظام غير الخطي نفس فكرة النظام الخطي، بس وحدة من المعادلات على الأقل مو خط مستقيم، يعني فيها تربيع أو ضرب متغيرات مثل $x^2$ أو $xy$. رسمتها تكون منحنى، والحلول هي نقاط التقاطع، وممكن يكون عددها أكثر من واحد. في الدرس بنشوف كيف نختار الطريقة حسب شكل النظام: لو فيه معادلة خطية نعوّض منها، ولو التربيع في الثنتين نحذف، ولو فيه حد $xy$ نتعامل معه بطريقة خاصة.':
    'A nonlinear system is the same idea as a linear system, but at least one of the equations is not a straight line: it has a square or a product of variables, like $x^2$ or $xy$. Its graph is a curve, the solutions are the intersection points, and there can be more than one. In this lesson we see how to choose the method based on the form of the system: if there is a linear equation we substitute from it, if both equations have squares we eliminate, and if there is an $xy$ term we deal with it in a special way.',
'هنا وحدة من المعادلات على الأقل مو خطية (فيها تربيع مثلًا). الفكرة نفسها: تعويض أو حذف، بس تختار الطريقة حسب شكل المعادلات.':
    'Here at least one of the equations is not linear (it has a square, for example). The idea is the same: substitution or elimination, but you choose the method based on the form of the equations.',
'إذا وحدة خطية: حلها لـ $x$ أو $y$ وعوّض في الثانية. إذا المتغيرين مربعين في المعادلتين: الحذف أسهل. وإذا فيه حد $xy$: يا تحذف حدين، يا تحذف الثابت.':
    'If one is linear: solve it for $x$ or $y$ and substitute into the other. If both variables are squared in both equations: elimination is easier. And if there is an $xy$ term: either eliminate two terms or eliminate the constant.',
'وممكن تطلع حلول غير حقيقية (أعداد مركبة)، والرسم يوضح عدد نقاط التقاطع الحقيقية.':
    'You can also get non-real solutions (complex numbers), and the graph shows how many real intersection points there are.',
'شوف شكل المعادلتين وحدد الطريقة (تعويض، حذف، أو الاثنين).':
    'Look at the form of the two equations and choose the method (substitution, elimination, or both).',
'إذا فيه $xy$: جرّب تحذف حدين (تجمع أو تطرح)، وإذا ما ينفع احذف الثابت (أو استغل إن الثابت صفر أصلًا) وحلّل.':
    'If there is $xy$: try eliminating two terms (add or subtract), and if that does not work, eliminate the constant (or use the fact that the constant is already zero) and factor.',
'بعد ما تطلع قيم متغير: عوّضها في المعادلة اللي تعطي أقل عدد قيم للمتغير الثاني.':
    'After you find the values of one variable: substitute them into the equation that gives the fewest values for the other variable.',
'اكتب مجموعة الحل كأزواج مرتبة، وشيل غير الحقيقية إذا السؤال يطلب الحقيقية بس.':
    'Write the solution set as ordered pairs, and drop the non-real ones if the question asks for real solutions only.',
'من الخطية':
    'From the linear equation',
'نفك ونجمع ونحلل':
    'Expand, collect and factor',
'لو السؤال يطلب الحلول الحقيقية بس، شيل أي قيمة فيها i.':
    'If the question asks for real solutions only, drop any value with i.',
'خطية + غير خطية ← تعويض. مربعات في الثنتين ← حذف. فيه $xy$ ← احذف حدين أو احذف الثابت وحلّل.':
    'Linear + nonlinear → substitution. Squares in both → elimination. There is $xy$ → eliminate two terms, or eliminate the constant and factor.',
'عوّض كل حالة':
    'Substitute each case',

# ---- Lesson 11.1 ----
'المصفوفة ترتيب مستطيل من أرقام في صفوف وأعمدة. لما يكون عندنا نظام فيه ثلاث معادلات أو أكثر، الحل بالتعويض يصير طويل ومتعب، فنكتب أرقام النظام بس في مصفوفة اسمها المصفوفة الموسعة ونشتغل عليها. في هذا الدرس بنتعلم نكتب المصفوفة الموسعة، وعمليات الصفوف الثلاث، وكيف نوصل لشكل الدرج ونحل بالتعويض العكسي (Gaussian elimination)، أو نكمّل لشكل الدرج المختزل (Gauss-Jordan)، ونعرف من شكل المصفوفة إذا النظام ما له حل أو له حلول لا نهائية.':
    'A matrix is a rectangular arrangement of numbers in rows and columns. When a system has three or more equations, solving by substitution gets long and tiring, so we write only the numbers of the system in a matrix called the augmented matrix and work on it. In this lesson we learn to write the augmented matrix and the three row operations, how to reach row-echelon form and solve by back-substitution (Gaussian elimination), or continue to reduced row-echelon form (Gauss-Jordan), and how to tell from the matrix whether the system has no solution or infinitely many solutions.',
'المصفوفة (Matrix) ترتيب مستطيل من أعداد في صفوف وأعمدة، وكل عنصر فيها اسمه entry. المصفوفة $m\\times n$ فيها $m$ صفوف و $n$ أعمدة، والعنصر $a_{ij}$ في الصف $i$ والعمود $j$.':
    'A matrix is a rectangular arrangement of numbers in rows and columns, and each number in it is called an entry. An $m\\times n$ matrix has $m$ rows and $n$ columns, and the entry $a_{ij}$ is in row $i$ and column $j$.',
'نكتب النظام الخطي كمصفوفة موسعة (Augmented matrix): نكتب المعاملات والثوابت بس. والمتغير الناقص في معادلة نحط مكانه $0$.':
    'We write the linear system as an augmented matrix: we write only the coefficients and the constants. If a variable is missing from an equation, we put $0$ in its place.',
'بعدين نستخدم عمليات الصفوف (Row operations) عشان نوصل لشكل الدرج (Row-echelon form) ونحل بالتعويض العكسي، وهذي اسمها Gaussian elimination. ولو كملنا لشكل الدرج المختزل (Reduced) اسمها Gauss-Jordan.':
    'Then we use row operations to reach row-echelon form and solve by back-substitution; this is called Gaussian elimination. If we continue to reduced row-echelon form, it is called Gauss-Jordan.',
'وشكل الدرج يكشف لك: صف $0=c$ يعني ما فيه حل، كل متغير قائد يعني حل واحد، ومتغير مو قائد يعني حلول لا نهائية.':
    'Row-echelon form tells you: a row $0=c$ means no solution, every variable being a leading variable means one solution, and a variable that is not leading means infinitely many solutions.',
'Augmented matrix: اكتب المصفوفة الموسعة للنظام.':
    'Augmented matrix: write the system as an augmented matrix.',
'Row-echelon form: استخدم عمليات الصفوف: أول عنصر غير صفري في كل صف يصير $1$ (leading entry)، وكل leading entry على يمين اللي فوقه، والصفوف الصفرية تحت.':
    'Row-echelon form: use row operations so that the first nonzero entry in each row becomes $1$ (the leading entry), each leading entry is to the right of the one above it, and zero rows are at the bottom.',
'Back-substitution: رجّع الصفوف معادلات وحل من تحت لفوق.':
    'Back-substitution: turn the rows back into equations and solve from the bottom up.',
'Gauss-Jordan: كمّل لين يصير فوق وتحت كل leading 1 أصفار، وتقرا الحل مباشرة.':
    'Gauss-Jordan: continue until there are zeros above and below every leading 1, then read the solution directly.',
'إذا وقف Gauss-Jordan: رجّع الصفوف معادلات. $0=c$ ← ما فيه حل. $0=0$ ← اكتب المتغيرات القائدة بدلالة غير القائدة.':
    'If Gauss-Jordan stops: turn the rows back into equations. $0=c$ → no solution. $0=0$ → write the leading variables in terms of the non-leading ones.',
'y ناقصة في الثالثة ← 0':
    'y is missing in the third equation → 0',
'نخلي أول عنصر 1':
    'Make the first entry 1',
'نصفّر تحت الـ 1':
    'Make zeros under the 1',
'تعويض عكسي من تحت لفوق':
    'Back-substitution from the bottom up',
'0 = −18 مستحيل':
    '0 = −18 is impossible',
'z متغير مو قائد، فنكتب x و y بدلالته':
    'z is not a leading variable, so we write x and y in terms of it',
'لازم تحط صفر مكان المتغير الناقص عشان الأعمدة تبقى مرتبة.':
    'You must put a zero in place of a missing variable so the columns stay lined up.',
'Gaussian: توقف عند شكل الدرج وتحل بالتعويض العكسي. Gauss-Jordan: تكمل لين أصفار فوق وتحت كل 1 وتقرا الحل مباشرة.':
    'Gaussian: stop at row-echelon form and solve by back-substitution. Gauss-Jordan: continue until there are zeros above and below every 1, then read the solution directly.',
'شكل الدرج (Row-echelon form): أول عنصر غير صفري في كل صف = 1 (leading 1)، وتحته أصفار، وكل leading 1 يمين اللي فوقه':
    'Row-echelon form: the first nonzero entry in each row = 1 (leading 1), zeros below it, and each leading 1 is to the right of the one above it',

# ---- Lesson 11.2 ----
'في الدرس اللي فات استخدمنا المصفوفة كأداة نحل فيها الأنظمة. هنا نتعامل مع المصفوفة كشي نقدر نسوي عليه حساب مثل الأرقام. بس فيه شروط: الجمع يصير بس بين مصفوفتين بنفس الحجم، والضرب له طريقة خاصة (صف في عمود) وشرط إن أعمدة الأولى تساوي صفوف الثانية. في الدرس بنتعلم تساوي المصفوفات، والجمع والطرح والضرب في عدد، وضرب مصفوفتين، وإن $AB$ غالبًا مو نفس $BA$، ونحل معادلات فيها مصفوفات.':
    'In the last lesson we used the matrix as a tool for solving systems. Here we treat the matrix as something we can do arithmetic on, like numbers. But there are conditions: addition only works between two matrices of the same size, and multiplication has its own method (row times column) and needs the number of columns of the first to equal the number of rows of the second. In this lesson we learn equality of matrices, addition, subtraction and multiplication by a number, multiplying two matrices, the fact that $AB$ is usually not the same as $BA$, and solving equations with matrices.',
'حجم المصفوفة = صفوف × أعمدة، والمصفوفة $n\\times n$ مربعة. والمصفوفتين متساويتين إذا نفس الحجم وكل عنصر يساوي اللي بمكانه.':
    'The size of a matrix = rows × columns, and an $n\\times n$ matrix is square. Two matrices are equal if they have the same size and every entry equals the entry in the same position.',
'الجمع والطرح: بس للمصفوفات اللي نفس الحجم، وتجمع كل عنصر مع اللي بمكانه. والضرب في عدد: تضرب كل عنصر.':
    'Addition and subtraction: only for matrices of the same size; you add each entry to the entry in the same position. Multiplication by a number: multiply every entry.',
'ضرب مصفوفة في مصفوفة: لازم عدد أعمدة الأولى = عدد صفوف الثانية. $A_{n\\times m}\\cdot B_{m\\times r}=(AB)_{n\\times r}$. والعنصر $c_{ij}$ = الصف $i$ من $A$ في العمود $j$ من $B$.':
    'Multiplying a matrix by a matrix: the number of columns of the first must equal the number of rows of the second. $A_{n\\times m}\\cdot B_{m\\times r}=(AB)_{n\\times r}$. The entry $c_{ij}$ = row $i$ of $A$ times column $j$ of $B$.',
'وانتبه: ضرب المصفوفات مو تبديلي، يعني $AB\\ne BA$ غالبًا. وعشان كذا $(A+B)^2\\ne A^2+2AB+B^2$.':
    'Careful: matrix multiplication is not commutative, so usually $AB\\ne BA$. That is why $(A+B)^2\\ne A^2+2AB+B^2$.',
'قبل أي جمع: تأكد إن الحجمين متساويين. قبل أي ضرب: تأكد إن أعمدة الأولى = صفوف الثانية.':
    'Before any addition: make sure the two sizes are equal. Before any multiplication: make sure the columns of the first = the rows of the second.',
'لإيجاد عنصر واحد $c_{ij}$ ما تحتاج تضرب المصفوفة كلها: خذ الصف $i$ من الأولى والعمود $j$ من الثانية بس.':
    'To find a single entry $c_{ij}$ you do not need to multiply the whole matrix: take only row $i$ of the first and column $j$ of the second.',
'في معادلات المصفوفات (مثل $2X+3A=B$): انقل وحل مثل المعادلات العادية: $X=\\frac12(B-3A)$.':
    'In matrix equations (like $2X+3A=B$): move terms and solve like ordinary equations: $X=\\frac12(B-3A)$.',
'B₂ₓ₂ · A₂ₓ₃ ينفع: 2 = 2، والناتج 2×3':
    'B₂ₓ₂ · A₂ₓ₃ works: 2 = 2, and the result is 2×3',
'نطرح 3A من الطرفين ونقسم على 2':
    'Subtract 3A from both sides and divide by 2',
'الصف 4 من B والعمود 3 من A':
    'Row 4 of B and column 3 of A',
'لأن AB ≠ BA في المصفوفات.':
    'Because AB ≠ BA for matrices.',
'نفس السبب: AB و BA ما يختصرون.':
    'Same reason: AB and BA do not combine.',
'ممكن $AB$ تكون معرّفة و $BA$ لا (أو العكس)، وحتى لو الثنتين معرّفة غالبًا مو متساوية.':
    '$AB$ can be defined while $BA$ is not (or the other way round), and even if both are defined they are usually not equal.',
'مثال الملف: c₄₃ في C = BA = الصف 4 من B ضرب العمود 3 من A':
    'Example from the notes: c₄₃ in C = BA = row 4 of B times column 3 of A',

# ---- Lesson 11.3 ----
'في الأرقام العادية، معكوس العدد $5$ هو $\\frac15$ لأن حاصل ضربهم $1$. نفس الفكرة في المصفوفات: مصفوفة الوحدة $I_n$ تلعب دور الرقم $1$، والمعكوس $A^{-1}$ هو المصفوفة اللي لو ضربناها في $A$ يطلع $I_n$. في هذا الدرس بنتعلم نطلّع المعكوس بعمليات الصفوف، وبقانون سريع للمصفوفة $2\\times2$، ونعرف متى ما يكون للمصفوفة معكوس. بعدها نكتب النظام الخطي على شكل $AX=B$ ونحله بالمعكوس، ونختم بقواعد المحددات مع الضرب والمعكوس.':
    'With ordinary numbers, the inverse of $5$ is $\\frac15$ because their product is $1$. The same idea works for matrices: the identity matrix $I_n$ plays the role of the number $1$, and the inverse $A^{-1}$ is the matrix that gives $I_n$ when multiplied by $A$. In this lesson we learn to find the inverse with row operations and with a quick formula for a $2\\times2$ matrix, and when a matrix has no inverse. Then we write a linear system in the form $AX=B$ and solve it with the inverse, and we finish with the rules for determinants with products and inverses.',
'مصفوفة الوحدة (Identity) $I_n$ مصفوفة مربعة كلها أصفار إلا القطر الرئيسي كله $1$. وهي مثل الرقم $1$ في الضرب: $I_nA=AI_n=A$.':
    'The identity matrix $I_n$ is a square matrix that is all zeros except the main diagonal, which is all $1$. It is like the number $1$ in multiplication: $I_nA=AI_n=A$.',
'المعكوس (Inverse): لو $A$ مصفوفة $n\\times n$ و $|A|\\ne0$ فلها معكوس $A^{-1}$ بحيث $A^{-1}A=AA^{-1}=I_n$. ونلقاه بإننا نكتب $[A\\mid I_n]$ ونسوي عمليات صفوف لين اليسار يصير $I_n$، واللي يطلع يمين هو $A^{-1}$.':
    'The inverse: if $A$ is an $n\\times n$ matrix and $|A|\\ne0$, it has an inverse $A^{-1}$ such that $A^{-1}A=AA^{-1}=I_n$. We find it by writing $[A\\mid I_n]$ and doing row operations until the left side becomes $I_n$; what comes out on the right is $A^{-1}$.',
'معادلات المصفوفات: النظام الخطي نكتبه $AX=B$، حيث $A$ مصفوفة المعاملات و $X$ المتغيرات و $B$ الثوابت. ونضرب الطرفين من اليسار في $A^{-1}$ فيطلع $X=A^{-1}B$.':
    'Matrix equations: we write the linear system as $AX=B$, where $A$ is the coefficient matrix, $X$ the variables and $B$ the constants. We multiply both sides on the left by $A^{-1}$ and get $X=A^{-1}B$.',
'وفيه قواعد للمحددات مع الضرب والمعكوس لازم تحفظها، لأنها تجي كثير في الأسئلة.':
    'There are rules for determinants with products and inverses that you must memorize, because they come up a lot in questions.',
'Form: اكتب المصفوفة الموسعة $[A\\mid I_n]$.':
    'Form: write the augmented matrix $[A\\mid I_n]$.',
'Row operations: سوّ عمليات صفوف لين الجهة اليسار تصير $[I_n\\mid B]$.':
    'Row operations: do row operations until the matrix becomes $[I_n\\mid B]$.',
'Read: المصفوفة $B$ اللي طلعت يمين هي $A^{-1}$. وتقدر تتأكد: $AA^{-1}=I_n$.':
    'Read: the matrix $B$ on the right is $A^{-1}$. You can check: $AA^{-1}=I_n$.',
'نكتب [B | I₃]':
    'Write [B | I₃]',
'بعمليات صفوف (مثل R₁ + 4R₂ → R₂)':
    'Using row operations (like R₁ + 4R₂ → R₂)',
'نقسم كل صف عشان يصير اليسار I₃':
    'Divide each row so the left side becomes I₃',
'وتحققنا: B·B⁻¹ = I₃':
    'And we checked: B·B⁻¹ = I₃',
'المحدد ad − bc':
    'The determinant ad − bc',
'بدّل a و d، وغيّر إشارة b و c':
    'Swap a and d, and change the signs of b and c',
'مصفوفة المعاملات A ومصفوفة الثوابت B':
    'The coefficient matrix A and the constant matrix B',
'X = A⁻¹B، والمعكوس من قانون 2×2':
    'X = A⁻¹B, with the inverse from the 2×2 formula',
'نضرب: صف في عمود':
    'Multiply: row times column',
'|kB| = kⁿ |B|، و n = 4':
    '|kB| = kⁿ |B|, and n = 4',
'نطرح':
    'Subtract',
'الترتيب ينعكس.':
    'The order is reversed.',
'k تنضرب في كل صف، فتطلع أس n (حجم المصفوفة).':
    'k multiplies every row, so it comes out to the power n (the size of the matrix).',
'في $AX=B$ نضرب من اليسار: $X=A^{-1}B$. وفي $XA=B$ نضرب من اليمين: $X=BA^{-1}$. لأن ضرب المصفوفات مو تبديلي.':
    'In $AX=B$ we multiply on the left: $X=A^{-1}B$. In $XA=B$ we multiply on the right: $X=BA^{-1}$. This is because matrix multiplication is not commutative.',
'طريقة إيجاد المعكوس: نحوّل اليسار إلى \u2066I\u2069 بعمليات صفوف، واليمين يصير \u2066A⁻¹\u2069':
    'How to find the inverse: turn the left side into I with row operations, and the right side becomes A⁻¹',

# ---- Lesson 11.4 ----
'المحدد (Determinant) عدد واحد نحسبه من أي مصفوفة مربعة ونكتبه $|A|$. مثلًا للمصفوفة $2\\times2$ هو ضرب القطر الرئيسي ناقص ضرب القطر الثاني. وأهميته إنه لو طلع صفر فالمصفوفة ما لها معكوس. في الدرس بنتعلم نحسب محدد $2\\times2$، وطريقة الأقطار للـ $3\\times3$، وبعدها الطريقة العامة لأي حجم: المحيدد (Minor) والعامل المرافق (Cofactor) والفك على صف أو عمود. وأخيرًا قواعد تختصر الحساب: متى يكون المحدد صفر، ووش يصير له لما نغيّر في الصفوف.':
    'The determinant is a single number we compute from any square matrix and write as $|A|$. For a $2\\times2$ matrix, for example, it is the product of the main diagonal minus the product of the other diagonal. It matters because if it is zero, the matrix has no inverse. In this lesson we learn to find a $2\\times2$ determinant, the diagonal method for $3\\times3$, and then the general method for any size: the minor, the cofactor, and expanding along a row or column. Finally, rules that shorten the work: when the determinant is zero, and what happens to it when we change the rows.',
'كل مصفوفة مربعة $n\\times n$ لها عدد حقيقي اسمه المحدد (Determinant) ونكتبه $|A|$. للمصفوفة $2\\times2$: ضرب القطر الرئيسي ناقص ضرب القطر الثاني.':
    'Every square $n\\times n$ matrix has a real number called its determinant, written $|A|$. For a $2\\times2$ matrix: the product of the main diagonal minus the product of the other diagonal.',
'للـ $3\\times3$ فيه طريقة الأقطار: ننسخ أول عمودين جنب المصفوفة، ونجمع ضرب الأقطار النازلة ونطرح ضرب الأقطار الطالعة. بس انتبه: هذي الطريقة للـ $3\\times3$ بس.':
    'For $3\\times3$ there is the diagonal method: copy the first two columns next to the matrix, add the products of the downward diagonals and subtract the products of the upward diagonals. Careful: this method works for $3\\times3$ only.',
'الطريقة العامة: المحيدد (Minor) $M_{ij}$ هو محدد اللي يبقى لما نشطب الصف $i$ والعمود $j$. والعامل المرافق (Cofactor) $A_{ij}=(-1)^{i+j}M_{ij}$، يعني نفس المحيدد بس بإشارة حسب مكانه.':
    'The general method: the minor $M_{ij}$ is the determinant of what is left after deleting row $i$ and column $j$. The cofactor $A_{ij}=(-1)^{i+j}M_{ij}$, which is the same as the minor but with a sign based on its position.',
'ونحسب المحدد بالفك (Expansion): نختار أي صف أو عمود (الأفضل اللي فيه أصفار أكثر)، ونضرب كل عنصر في العامل المرافق حقه ونجمع. أي صف أو عمود تختاره يعطيك نفس الجواب.':
    'We find the determinant by expansion: choose any row or column (best the one with the most zeros), multiply each entry by its cofactor and add. Any row or column you choose gives the same answer.',
'وبعدها قواعد المحددات: متى يكون المحدد صفر، ووش يصير له لما نبدل صفوف أو نضرب صف في عدد أو نضيف مضاعف صف لصف ثاني.':
    'Then the rules for determinants: when the determinant is zero, and what happens to it when we swap rows, multiply a row by a number, or add a multiple of one row to another.',
'اختر صف أو عمود فيه أصفار أكثر (عشان تختصر الحساب).':
    'Choose a row or column with the most zeros (to shorten the work).',
'لكل عنصر: احسب المحيدد $M_{ij}$ (اشطب صفه وعموده) وحط الإشارة من نمط $+\\,-\\,+$.':
    'For each entry: find the minor $M_{ij}$ (delete its row and column) and add the sign from the $+\\,-\\,+$ pattern.',
'اضرب كل عنصر في العامل المرافق حقه واجمع. العنصر الصفر ما يحتاج تحسب له شي.':
    'Multiply each entry by its cofactor and add. A zero entry needs no work.',
'نشطب الصف 1 والعمود 1، والإشارة + لأن 1 + 1 زوجي':
    'Delete row 1 and column 1; the sign is + because 1 + 1 is even',
'نشطب الصف 2 والعمود 1، والإشارة − لأن 2 + 1 فردي':
    'Delete row 2 and column 1; the sign is − because 2 + 1 is odd',
'نشطب الصف 3 والعمود 3، والإشارة +':
    'Delete row 3 and column 3; the sign is +',
'نفك على العمود 1 لأن فيه صفر، والإشارات + − +':
    'Expand along column 1 because it has a zero; the signs are + − +',
'نحسب كل محدد 2×2':
    'Find each 2×2 determinant',
'نفس الجواب':
    'Same answer',
'نفك على الصف 3 لأن فيه صفر':
    'Expand along row 3 because it has a zero',
'نحسب المحددين':
    'Find the two determinants',
'نجمع ونحل':
    'Add and solve',
'ما نقدر نلقى المتغيرات، فنغيّر شكل المحدد':
    'We cannot find the variables, so we change the form of the determinant',
'تبديل صفين يغيّر الإشارة':
    'Swapping two rows changes the sign',
'ضرب صف في ½ يضرب المحدد في ½':
    'Multiplying a row by ½ multiplies the determinant by ½',
'طريقة الأقطار للـ 3×3 بس.':
    'The diagonal method is for 3×3 only.',
'لا تنسى إشارة المكان.':
    'Do not forget the position sign.',
'المحيدد $M_{ij}$ مجرد محدد بعد الشطب. والعامل المرافق نفسه بس مضروب في $(-1)^{i+j}$، فيتغير إشارته لما يكون $i+j$ فردي.':
    'The minor $M_{ij}$ is just the determinant after deleting a row and a column. The cofactor is the same but multiplied by $(-1)^{i+j}$, so its sign changes when $i+j$ is odd.',
'طريقة الأقطار للـ \u20663×3\u2069: انسخ أول عمودين، الأقطار النازلة \u2066(+)\u2069 والطالعة \u2066(−)\u2069':
    'The diagonal method for 3×3: copy the first two columns; downward diagonals (+) and upward diagonals (−)',
'إشارة العامل المرافق حسب المكان: \u2066(−1)^(i+j)\u2069':
    'The cofactor sign by position: (−1)^(i+j)',

# ---- Lesson 12.1 ----
'القطوع المخروطية أشكال تطلع لما مستوى يقطع مخروط مزدوج: قطع مكافئ، ودائرة، وقطع ناقص، وقطع زائد. أولها القطع المكافئ، وهو شكل حرف U، ونعرّفه بنقطة ثابتة اسمها البؤرة وخط ثابت اسمه الدليل: كل نقطة على القطع بعدها عن البؤرة يساوي بعدها عن الدليل. في هذا الدرس بنطلّع معادلة القطع من التعريف، ونعرف من المعادلة وين يفتح (فوق، تحت، يمين، يسار)، ونطلّع الرأس والبؤرة والدليل والمحور والمجال والمدى، ونكتب المعادلة لو أعطونا معلومات عنه، ونحل مسألة تطبيقية.':
    'Conic sections are the shapes you get when a plane cuts a double cone: the parabola, the circle, the ellipse and the hyperbola. The first is the parabola, a U shape, which we define with a fixed point called the focus and a fixed line called the directrix: every point on the parabola is the same distance from the focus as from the directrix. In this lesson we derive the equation of the parabola from the definition, learn from the equation which way it opens (up, down, right, left), find the vertex, focus, directrix, axis, domain and range, write the equation from given information, and solve an applied problem.',
'القطوع المخروطية (Conic sections) هي الأشكال اللي تطلع لما مستوى يقطع مخروط مزدوج: قطع مكافئ (Parabola)، دائرة (Circle)، قطع ناقص (Ellipse)، وقطع زائد (Hyperbola).':
    'Conic sections are the shapes you get when a plane cuts a double cone: the parabola, the circle, the ellipse and the hyperbola.',
'التعريف: القطع المكافئ هو كل النقاط في المستوى اللي بعدها عن نقطة ثابتة $F$ (البؤرة Focus) = بعدها عن خط ثابت $l$ (الدليل Directrix). يعني $FM=MD$.':
    'Definition: a parabola is all the points in the plane whose distance from a fixed point $F$ (the focus) = their distance from a fixed line $l$ (the directrix). So $FM=MD$.',
'لو البؤرة $(0,p)$ والدليل $y=-p$، ونقطة $(x,y)$ على القطع: نساوي المسافتين ونربع: $x^2+(y-p)^2=(y+p)^2$، وبعد الاختصار يطلع $x^2=4py$. والرأس (Vertex) في $(0,0)$.':
    'If the focus is $(0,p)$, the directrix is $y=-p$, and $(x,y)$ is a point on the parabola: set the two distances equal and square: $x^2+(y-p)^2=(y+p)^2$, which simplifies to $x^2=4py$. The vertex is at $(0,0)$.',
'وخاصية الانعكاس: الأشعة اللي تطلع من البؤرة تنعكس موازية للمحور، وعشان كذا القطع المكافئ يستخدم في الدش، وأنوار السيارة، والجسور، والنوافير، وحركة المقذوفات، والطباخ الشمسي.':
    'The reflection property: rays that come out of the focus reflect parallel to the axis. That is why parabolas are used in satellite dishes, car headlights, bridges, fountains, projectile motion and solar cookers.',
'لما ينتقل الرأس لـ $(h,k)$: نفس الشي بس نكتب $(x-h)$ و $(y-k)$. وإذا جاتك المعادلة مو بالشكل القياسي، كمّل المربع (Complete the square) أول.':
    'When the vertex moves to $(h,k)$: same thing, but we write $(x-h)$ and $(y-k)$. If the equation is not in standard form, complete the square first.',
'Standard form: إذا المعادلة مو قياسية، كمّل المربع للمتغير المربع، ثم اقسم عشان تطلع $(x-h)^2=4p(y-k)$ أو $(y-k)^2=4p(x-h)$.':
    'Standard form: if the equation is not standard, complete the square for the squared variable, then divide to get $(x-h)^2=4p(y-k)$ or $(y-k)^2=4p(x-h)$.',
'Direction: $x$ مربعة ← فوق أو تحت. $y$ مربعة ← يمين أو يسار. والإشارة تحدد الجهة.':
    'Direction: $x$ squared → up or down. $y$ squared → right or left. The sign decides which way.',
'Vertex و $p$: الرأس $(h,k)$، وساوِ المعامل بـ $4p$ وطلّع $p$.':
    'Vertex and $p$: the vertex is $(h,k)$; set the coefficient equal to $4p$ and find $p$.',
'Focus: امشِ من الرأس مسافة $p$ داخل القطع. Directrix: امشِ $p$ للجهة الثانية. Axis: الخط اللي يمر بالرأس والبؤرة.':
    'Focus: move a distance $p$ from the vertex into the parabola. Directrix: move $p$ the other way. Axis: the line through the vertex and the focus.',
'Domain و Range: القطع الطالع لفوق مداه $[k,\\infty)$، واللي يفتح لليسار مجاله $(-\\infty,h]$، وهكذا.':
    'Domain and range: a parabola opening up has range $[k,\\infty)$, one opening left has domain $(-\\infty,h]$, and so on.',
'x مربعة والمعامل موجب ← يفتح لفوق':
    'x is squared and the coefficient is positive → opens up',
'المعامل = 4p':
    'The coefficient = 4p',
'البؤرة فوق الرأس بـ p، والدليل تحته بـ p':
    'The focus is p above the vertex, and the directrix is p below it',
'المحور يمر بالرأس':
    'The axis passes through the vertex',
'نكمّل المربع: نضيف (6/2)² = 9':
    'Complete the square: add (6/2)² = 9',
'نطلّع −1/3 عامل مشترك':
    'Take out −1/3 as a common factor',
'y مربعة والمعامل سالب ← يسار، و 4p = 1/3':
    'y is squared and the coefficient is negative → left, and 4p = 1/3',
'البؤرة يسار الرأس، والدليل يمينه':
    'The focus is left of the vertex, and the directrix is right of it',
'يفتح لليسار فـ x ≤ 5':
    'It opens left, so x ≤ 5',
'البؤرة يسار الدليل، والقطع يفتح جهة البؤرة':
    'The focus is left of the directrix, and the parabola opens toward the focus',
'الرأس في النص بين البؤرة والدليل':
    'The vertex is halfway between the focus and the directrix',
'y مربعة لأنه يفتح يسار':
    'y is squared because it opens left',
'القوس يفتح لتحت والرأس فوق':
    'The arch opens down and the vertex is at the top',
'النقطة (6, 0) على القوس، نعوّضها':
    'The point (6, 0) is on the arch, so we substitute it',
'نعوّض y = 9':
    'Substitute y = 9',
'لا تنسى تقسم على 4.':
    'Do not forget to divide by 4.',
'البؤرة دايم داخل القطع، والدليل برا.':
    'The focus is always inside the parabola, and the directrix is outside.',
'لو $x$ هي المربعة: المحور رأسي ويفتح فوق أو تحت. لو $y$ هي المربعة: المحور أفقي ويفتح يمين أو يسار.':
    'If $x$ is squared: the axis is vertical and it opens up or down. If $y$ is squared: the axis is horizontal and it opens right or left.',
'التعريف: أي نقطة \u2066P\u2069 على القطع بعدها عن البؤرة \u2066F =\u2069 بعدها عن الدليل \u2066(FP = PM)\u2069، والبؤرة داخل القطع':
    'Definition: any point P on the parabola is the same distance from the focus F as from the directrix (FP = PM), and the focus is inside the parabola',
'اتجاه القطع حسب المتغير المربع وإشارة \u2066p\u2069، والخط المتقطع هو الدليل':
    'The direction of the parabola depends on the squared variable and the sign of p; the dashed line is the directrix',
'مثال القوس \u2066x² = −3(y − 12)\u2069: على ارتفاع \u20669\u2069 أقدام النقطتين \u2066(−3, 9)\u2069 و \u2066(3, 9)\u2069، فالعرض \u20666\u2069 أقدام':
    'The arch example x² = −3(y − 12): at a height of 9 feet the two points are (−3, 9) and (3, 9), so the width is 6 feet',

# ---- Lesson 12.2 ----
'القطع الناقص شكل بيضاوي له نقطتين ثابتتين جواه اسمهم البؤرتين، وأي نقطة عليه مجموع بعدها عن البؤرتين ثابت. له محورين: محور أكبر (الأطول) وعليه البؤرتين والرأسين، ومحور أصغر (الأقصر)، وملتقاهم هو المركز. في الدرس بنتعلم معادلته القياسية لما يكون أفقي أو رأسي، والعلاقة بين $a$ و $b$ و $c$، ونطلّع المركز والرؤوس والبؤرتين وأطراف المحور الأصغر والمجال والمدى، ونحسب الاختلاف المركزي $e$، ونكتب المعادلة من معلومات معطاة، ونرسم نص قطع لو كانت المعادلة فيها جذر.':
    'An ellipse is an oval shape with two fixed points inside it called the foci, and for any point on it the sum of its distances from the two foci is constant. It has two axes: the major axis (the longer one), which holds the foci and the vertices, and the minor axis (the shorter one), and they meet at the center. In this lesson we learn its standard equation when it is horizontal or vertical and the relation between $a$, $b$ and $c$; we find the center, vertices, foci, endpoints of the minor axis, domain and range; we find the eccentricity $e$, write the equation from given information, and draw half an ellipse when the equation has a square root.',
'التعريف: القطع الناقص هو كل النقاط في المستوى اللي مجموع بعدها عن نقطتين ثابتتين (البؤرتين Foci) ثابت ويساوي $2a$.':
    'Definition: an ellipse is all the points in the plane whose distances from two fixed points (the foci) add up to a constant equal to $2a$.',
'له محورين تماثل: المحور الأكبر (Major axis) الأطول، والمحور الأصغر (Minor axis) الأقصر. والبؤرتين دايم على المحور الأكبر. نص المحور الأكبر هو المركز (Center)، وطرفينه هم الرؤوس (Vertices). وانتبه: رسمه مو دالة.':
    'It has two axes of symmetry: the major axis, the longer one, and the minor axis, the shorter one. The foci are always on the major axis. The midpoint of the major axis is the center, and its endpoints are the vertices. Careful: its graph is not a function.',
'في القطع الناقص: $a$ أكبر رقم (نص المحور الأكبر)، و $b$ نص المحور الأصغر، و $c$ بعد البؤرة عن المركز، والعلاقة $c^2=a^2-b^2$.':
    'In an ellipse: $a$ is the biggest number (half the major axis), $b$ is half the minor axis, $c$ is the distance from the focus to the center, and $c^2=a^2-b^2$.',
'ونعرف نوعه من المقام الأكبر: لو الرقم الأكبر تحت $x^2$ فهو أفقي، ولو تحت $y^2$ فهو رأسي. والاختلاف المركزي (Eccentricity) $e=\\frac ca$ ودايم أقل من $1$.':
    'We tell its type from the bigger denominator: if the bigger number is under $x^2$ it is horizontal, and if it is under $y^2$ it is vertical. The eccentricity is $e=\\frac ca$ and is always less than $1$.',
'ولو جت معادلة فيها جذر مثل $\\frac y2=\\sqrt{1-\\frac{x^2}{25}}$: نربع الطرفين عشان نلقى القطع، بس الرسم يكون نصه بس حسب إشارة الجذر.':
    'If the equation has a square root, like $\\frac y2=\\sqrt{1-\\frac{x^2}{25}}$: square both sides to find the ellipse, but the graph is only half of it, depending on the sign of the root.',
'Standard form: لو فيه حدود $x$ و $y$ عادية، جمّع وكمّل المربع لكل متغير (وأضف نفس المقدار للطرف الثاني مضروب في المعامل)، ثم اقسم عشان الطرف اليمين يصير $1$.':
    'Standard form: if there are ordinary $x$ and $y$ terms, group them and complete the square for each variable (and add the same amount, times the coefficient, to the other side), then divide so the right side becomes $1$.',
'Type: المقام الأكبر تحت $x^2$ ← أفقي، تحت $y^2$ ← رأسي. والمركز $(h,k)$.':
    'Type: bigger denominator under $x^2$ → horizontal, under $y^2$ → vertical. The center is $(h,k)$.',
'$a^2$ = المقام الأكبر، $b^2$ = الأصغر، و $c^2=a^2-b^2$.':
    '$a^2$ = the bigger denominator, $b^2$ = the smaller one, and $c^2=a^2-b^2$.',
'الرؤوس على بعد $a$ من المركز، والبؤرتين على بعد $c$، وأطراف المحور الأصغر على بعد $b$. و $e=\\frac ca$.':
    'The vertices are a distance $a$ from the center, the foci a distance $c$, and the endpoints of the minor axis a distance $b$. And $e=\\frac ca$.',
'Domain و Range: من أطراف القطع، مثل $[h-a,h+a]$ للأفقي.':
    'Domain and range: from the edges of the ellipse, like $[h-a,h+a]$ for a horizontal one.',
'25 تحت x² وهو الأكبر ← أفقي':
    '25 is under x² and it is the bigger one → horizontal',
'الرؤوس على بعد a، والبؤرتين على بعد c من المركز':
    'The vertices are a distance a, and the foci a distance c, from the center',
'نضيف 4×4 و 9×9 للطرف الثاني':
    'Add 4×4 and 9×9 to the other side',
'نقسم على 36':
    'Divide by 36',
'9 تحت x² وهو الأكبر ← أفقي':
    '9 is under x² and it is the bigger one → horizontal',
'من المركز ± a و ± c و ± b':
    'From the center: ± a, ± c and ± b',
'البؤرتين على محور y ← رأسي، والمركز نص المسافة بينهم':
    'The foci are on the y-axis → vertical, and the center is halfway between them',
'نربع الطرفين ونرتب':
    'Square both sides and rearrange',
'النص الفوقي بس':
    'Only the upper half',
'في القطع الناقص نطرح (الجمع للقطع الزائد).':
    'For an ellipse we subtract (adding is for the hyperbola).',
'a هو الأكبر دايم، ومكانه يحدد النوع.':
    'a is always the bigger one, and its position decides the type.',
'نشوف وين الرقم الأكبر: تحت $x^2$ ← المحور الأكبر أفقي والرؤوس $(h\\pm a,k)$. تحت $y^2$ ← رأسي والرؤوس $(h,k\\pm a)$.':
    'Look where the bigger number is: under $x^2$ → the major axis is horizontal and the vertices are $(h\\pm a,k)$. Under $y^2$ → vertical and the vertices are $(h,k\\pm a)$.',
'القطع الناقص: مجموع بعدي أي نقطة \u2066P\u2069 عن البؤرتين ثابت = \u20662a\u2069، والبؤرتين على المحور الأكبر':
    'The ellipse: the sum of the distances from any point P to the two foci is constant = 2a, and the foci are on the major axis',
'مثال الملف: \u2066(x − 2)²/9 + (y + 3)²/4 = 1\u2069، أفقي، والبؤرتين \u2066(2 ± √5, −3)\u2069 بالأخضر':
    'Example from the notes: (x − 2)²/9 + (y + 3)²/4 = 1, horizontal, with foci (2 ± √5, −3) in green',
'النص الفوقي بس، لأن \u2066y/2 = √(1 − x²/25)\u2069 يعني \u2066y ≥ 0\u2069':
    'Only the upper half, because y/2 = √(1 − x²/25) means y ≥ 0',

# ---- Lesson 12.3 ----
'القطع الزائد شكل من فرعين منفصلين يفتحون عكس بعض، وله بؤرتين مثل القطع الناقص، بس هنا الثابت هو الفرق بين بعد أي نقطة عن البؤرتين، مو المجموع. ويقرب كل فرع من خطين مستقيمين يمرون بالمركز اسمهم خطوط التقارب. في الدرس بنتعلم معادلته القياسية (أفقي أو رأسي حسب الحد الموجب)، والعلاقة $c^2=a^2+b^2$، ونطلّع المركز والرؤوس والبؤرتين ومعادلات خطوط التقارب والمجال والمدى، ونكتب المعادلة من معلومات معطاة، ونرسم فرع واحد لو كانت المعادلة فيها جذر.':
    'A hyperbola is a shape with two separate branches that open away from each other. It has two foci like the ellipse, but here the constant is the difference between the distances of any point from the two foci, not the sum. Each branch gets closer to two straight lines through the center called the asymptotes. In this lesson we learn its standard equation (horizontal or vertical depending on the positive term) and the relation $c^2=a^2+b^2$; we find the center, vertices, foci, the equations of the asymptotes, the domain and range; we write the equation from given information, and draw one branch when the equation has a square root.',
'التعريف: القطع الزائد هو كل النقاط في المستوى اللي القيمة المطلقة للفرق بين بعدها عن نقطتين ثابتتين (البؤرتين) ثابتة وتساوي $2a$.':
    'Definition: a hyperbola is all the points in the plane for which the absolute value of the difference of their distances from two fixed points (the foci) is a constant equal to $2a$.',
'الفرق عن القطع الناقص: هنا المعادلة فيها طرح بين $x^2$ و $y^2$، والعلاقة $c^2=a^2+b^2$ (جمع). والمحور اللي يربط الرأسين اسمه المحور القاطع (Transverse axis).':
    'The difference from the ellipse: here the equation has a subtraction between $x^2$ and $y^2$, and the relation is $c^2=a^2+b^2$ (addition). The axis joining the two vertices is called the transverse axis.',
'نعرف النوع من الحد الموجب: لو $x^2$ موجب فهو أفقي، ولو $y^2$ موجب فهو رأسي. ومقام الحد الموجب هو $a^2$، ومقام السالب هو $b^2$ (حتى لو أصغر).':
    'We tell the type from the positive term: if $x^2$ is positive it is horizontal, and if $y^2$ is positive it is vertical. The denominator of the positive term is $a^2$, and the denominator of the negative term is $b^2$ (even if it is smaller).',
'وللقطع الزائد خطوط تقارب (Asymptotes) تمر دايم بالمركز $(h,k)$: معادلتها $y-k=m(x-h)$، والميل $m=\\pm\\frac ba$ للأفقي و $m=\\pm\\frac ab$ للرأسي.':
    'A hyperbola has asymptotes that always pass through the center $(h,k)$: their equation is $y-k=m(x-h)$, with slope $m=\\pm\\frac ba$ for a horizontal one and $m=\\pm\\frac ab$ for a vertical one.',
'والاختلاف المركزي $e=\\frac ca$ هنا دايم أكبر من $1$.':
    'The eccentricity $e=\\frac ca$ here is always greater than $1$.',
'Standard form: كمّل المربع، ثم اقسم عشان الطرف اليمين يصير $1$ (لو طلع سالب، اقسم على السالب فيتبدل الحدين).':
    'Standard form: complete the square, then divide so the right side becomes $1$ (if it comes out negative, divide by the negative, which swaps the two terms).',
'Type: الحد الموجب يحدد النوع، ومقامه $a^2$، ومقام السالب $b^2$، و $c^2=a^2+b^2$.':
    "Type: the positive term decides the type; its denominator is $a^2$, the negative term's denominator is $b^2$, and $c^2=a^2+b^2$.",
'الرؤوس على بعد $a$ من المركز، والبؤرتين على بعد $c$ (على المحور القاطع).':
    'The vertices are a distance $a$ from the center, and the foci a distance $c$ (on the transverse axis).',
'Asymptotes: $y-k=\\pm\\frac ba(x-h)$ للأفقي، أو $\\pm\\frac ab$ للرأسي.':
    'Asymptotes: $y-k=\\pm\\frac ba(x-h)$ for a horizontal one, or $\\pm\\frac ab$ for a vertical one.',
'Domain و Range: للأفقي $D=(-\\infty,h-a]\\cup[h+a,\\infty)$ و $R=(-\\infty,\\infty)$، وللرأسي بالعكس.':
    'Domain and range: for a horizontal one $D=(-\\infty,h-a]\\cup[h+a,\\infty)$ and $R=(-\\infty,\\infty)$, and the reverse for a vertical one.',
'نقسم على 100، و y² موجب ← رأسي':
    'Divide by 100; y² is positive → vertical',
'رأسي: خطوط التقارب y = ±(a/b)x':
    'Vertical: the asymptotes are y = ±(a/b)x',
'نكمّل المربع لكل متغير':
    'Complete the square for each variable',
'القسمة على سالب قلبت الحدين':
    'Dividing by a negative swapped the two terms',
'x² موجب ← أفقي':
    'x² is positive → horizontal',
'من المركز ± a و ± c':
    'From the center: ± a and ± c',
'البؤرتين على محور x ← أفقي':
    'The foci are on the x-axis → horizontal',
'أفقي: الميل = b/a':
    'Horizontal: slope = b/a',
'نعوّض b = 2a':
    'Substitute b = 2a',
'نربع الطرفين':
    'Square both sides',
'الفرع الفوقي بس':
    'Only the upper branch',
'في الزائد الإشارة تحدد، مو الحجم.':
    'In a hyperbola the sign decides, not the size.',
'الميل يتغير حسب النوع.':
    'The slope changes with the type.',
'الناقص: جمع في المعادلة، $c^2=a^2-b^2$، و $e<1$. الزائد: طرح، $c^2=a^2+b^2$، و $e>1$، وله خطوط تقارب.':
    'Ellipse: addition in the equation, $c^2=a^2-b^2$, and $e<1$. Hyperbola: subtraction, $c^2=a^2+b^2$, $e>1$, and it has asymptotes.',
'القطع الزائد: \u2066|PF′ − PF| = 2a.\u2069 والخطوط المتقطعة = خطوط التقارب \u2066y = ±(b/a)x\u2069 وتمر بالمركز':
    'The hyperbola: |PF′ − PF| = 2a. The dashed lines are the asymptotes y = ±(b/a)x, and they pass through the center',
'مثال الملف: \u2066(x − 1)²/4 − (y − 2)²/9 = 1\u2069، وخطوط التقارب \u20663x − 2y + 1 = 0\u2069 و \u20663x + 2y − 7 = 0\u2069':
    'Example from the notes: (x − 1)²/4 − (y − 2)²/9 = 1, with asymptotes 3x − 2y + 1 = 0 and 3x + 2y − 7 = 0',
'الفرع الفوقي بس، لأن \u2066y/3 = √(1 + x²/16)\u2069 يعني \u2066y ≥ 0\u2069':
    'Only the upper branch, because y/3 = √(1 + x²/16) means y ≥ 0',

# ---- Lesson 13.1 ----
'المتتابعة قائمة أرقام مرتبة، مثل $2,4,6,8,\\dots$، وكل رقم فيها اسمه حد، ونعتبرها دالة مدخلها رقم الحد ($1,2,3,\\dots$) ومخرجها قيمته. وغالبًا يكون لها قانون اسمه الحد النوني $a_n$ يعطيك أي حد تبيه. في هذا الدرس بنطلّع الحدود من القانون، والقانون من الحدود، وبنشوف المتتابعات التعاودية اللي كل حد فيها يعتمد على اللي قبله. بعدها نجمع حدود المتتابعة (المجاميع الجزئية $S_n$)، ونتعلم رمز المجموع $\\Sigma$ اللي نكتب فيه المجموع باختصار.':
    "A sequence is an ordered list of numbers, like $2,4,6,8,\\dots$, and each number in it is called a term. We think of it as a function whose input is the term number ($1,2,3,\\dots$) and whose output is the term's value. It usually has a formula called the nth term $a_n$ that gives you any term you want. In this lesson we find terms from the formula and the formula from the terms, and look at recursive sequences, where each term depends on the one before it. Then we add the terms of a sequence (the partial sums $S_n$), and learn the sigma notation $\\Sigma$ for writing a sum in short form.",
'أي قائمة أرقام مرتبة نقدر نشوفها كدالة: المدخلات $1,2,3,\\dots$ والمخرجات هي أرقام القائمة. فالمتتابعة (Sequence) هي دالة مجالها الأعداد الطبيعية.':
    'Any ordered list of numbers can be seen as a function: the inputs are $1,2,3,\\dots$ and the outputs are the numbers in the list. So a sequence is a function whose domain is the natural numbers.',
'نكتب الحدود $a_1,a_2,a_3,\\dots,a_n$ بدل $a(1),a(2),\\dots$. و $a_1$ الحد الأول، و $a_n$ الحد النوني (nth term). مثلًا $2,4,6,8,\\dots$ حدها النوني $a_n=2n$، فالحد رقم 103 هو $a_{103}=2(103)=206$.':
    'We write the terms $a_1,a_2,a_3,\\dots,a_n$ instead of $a(1),a(2),\\dots$. $a_1$ is the first term and $a_n$ is the nth term. For example $2,4,6,8,\\dots$ has nth term $a_n=2n$, so term number 103 is $a_{103}=2(103)=206$.',
'المتتابعة التعاودية (Recursive): بعض المتتابعات ما لها قانون مباشر، والحد فيها يعتمد على الحدود اللي قبله. مثل متتابعة فيبوناتشي.':
    'Recursive sequences: some sequences have no direct formula, and each term depends on the terms before it, like the Fibonacci sequence.',
'المجاميع الجزئية (Partial sums): $S_n$ هو مجموع أول $n$ حدود. و $S_1,S_2,S_3,\\dots$ تكوّن متتابعة المجاميع الجزئية.':
    'Partial sums: $S_n$ is the sum of the first $n$ terms, and $S_1,S_2,S_3,\\dots$ form the sequence of partial sums.',
'رمز المجموع $\\Sigma$ (Sigma): نكتب فيه المجموع باختصار. الحرف $k$ اسمه دليل الجمع (index of summation): نعوّض فيه من البداية للنهاية ونجمع.':
    'Sigma notation $\\Sigma$: a short way to write a sum. The letter $k$ is called the index of summation: substitute values from the start to the end and add.',
'لإيجاد الحد النوني من حدود معطاة: دوّر على النمط في البسط والمقام والإشارة كل واحد لحاله.':
    'To find the nth term from given terms: look for the pattern in the numerator, the denominator and the sign, each one separately.',
'إشارة متناوبة ($-,+,-,+$) ← فيها $(-1)^n$. وإذا بدأت موجبة ← $(-1)^{n+1}$.':
    'Alternating sign ($-,+,-,+$) → it has $(-1)^n$. If it starts positive → $(-1)^{n+1}$.',
'للمجموع الجزئي $S_n$: احسب $S_1,S_2,S_3,S_4$ ودوّر على النمط.':
    'For the partial sum $S_n$: find $S_1,S_2,S_3,S_4$ and look for the pattern.',
'نعوّض n = 1, 2, 3, 4, 5':
    'Substitute n = 1, 2, 3, 4, 5',
'الإشارة تتناوب بسبب (−1)ⁿ':
    'The sign alternates because of (−1)ⁿ',
'100 زوجي فالإشارة موجبة':
    '100 is even, so the sign is positive',
'نعوّض الحد اللي قبله':
    'Substitute the term before it',
'كل حد من اللي قبله':
    'Each term from the one before it',
'نعوّض n = 1, 2, 3, 4':
    'Substitute n = 1, 2, 3, 4',
'الحدود اللي في النص تروح مع بعض':
    'The terms in the middle cancel each other',
'نبدأ k من 1 ونوقف عند 7':
    'Start k at 1 and stop at 7',
'نقدر نغيّر بداية الدليل ونعدّل العبارة':
    'We can change where the index starts and adjust the expression',
'الثابت ينجمع 6 مرات.':
    'The constant is added 6 times.',
'القانون المباشر يعطيك أي حد على طول (مثل $a_{100}$). التعاودي لازم تحسب الحدود اللي قبله واحد واحد.':
    'The direct formula gives you any term right away (like $a_{100}$). With a recursive one you must find the terms before it one by one.',
'رمز المجموع Σ: نعوّض \u2066k = 1, 2, …, n\u2069 في العبارة ونجمع، وهذا مثال الملف':
    'Sigma notation Σ: substitute k = 1, 2, …, n into the expression and add. This is the example from the notes',

# ---- Lesson 13.2 ----
'المتتابعة الحسابية نوع خاص من المتتابعات: تبدأ برقم وتضيف له نفس العدد كل مرة، مثل $13,7,1,-5,\\dots$ اللي ننقص فيها $6$ كل مرة. الرقم الأول اسمه الحد الأول $a$، والعدد اللي نضيفه اسمه الفرق المشترك $d$. في الدرس بنتعلم قانون الحد النوني اللي يعطيك أي حد بدون ما تعد الحدود كلها، ونطلّع المتتابعة لو أعطونا حدين منها، وبعدها قانون مجموع أول $n$ حدود (فكرة Gauss)، ونستخدمه نحسب مجاميع ونطلّع عدد الحدود.':
    "An arithmetic sequence is a special kind of sequence: it starts with a number and adds the same amount each time, like $13,7,1,-5,\\dots$, where we subtract $6$ each time. The first number is called the first term $a$, and the amount we add is called the common difference $d$. In this lesson we learn the nth term formula, which gives you any term without counting all the terms, and find the sequence when given two of its terms. Then comes the formula for the sum of the first $n$ terms (Gauss's idea), which we use to find sums and the number of terms.",
'المتتابعة الحسابية (Arithmetic): نبدأ برقم $a$ ونضيف له نفس الثابت $d$ كل مرة: $a,\\ a+d,\\ a+2d,\\ a+3d,\\dots$':
    'An arithmetic sequence: start with a number $a$ and add the same constant $d$ each time: $a,\\ a+d,\\ a+2d,\\ a+3d,\\dots$',
'$a$ الحد الأول، و $d$ الفرق المشترك (Common difference) لأن الفرق بين أي حدين متتاليين $=d$. والحد النوني $a_n=a+(n-1)d$.':
    '$a$ is the first term, and $d$ is the common difference, because the difference between any two consecutive terms $=d$. The nth term is $a_n=a+(n-1)d$.',
'المجموع الجزئي: Gauss وهو صغير جمع $1+2+\\cdots+100$ بسرعة: كتب المجموع مرة عادي ومرة بالعكس وجمعهم، فطلع كل زوج $101$. نفس الفكرة تعطينا قانون مجموع أي متتابعة حسابية.':
    'The partial sum: as a child, Gauss added $1+2+\\cdots+100$ quickly: he wrote the sum once forwards and once backwards and added them, so every pair came to $101$. The same idea gives us the formula for the sum of any arithmetic sequence.',
'$S_n$ = متوسط الحد الأول والأخير × عدد الحدود. ولو ما تعرف الحد الأخير، استخدم القانون اللي فيه $d$.':
    '$S_n$ = the average of the first and last terms × the number of terms. If you do not know the last term, use the formula with $d$.',
'طلّع $a$ و $d$ ($d$ = الحد الثاني − الأول).':
    'Find $a$ and $d$ ($d$ = second term − first term).',
'لو معطى حدين: اكتب كل واحد بشكل $a+(n-1)d$، واطرح المعادلتين عشان تطلع $d$، ثم عوّض وطلع $a$.':
    'If two terms are given: write each one in the form $a+(n-1)d$, subtract the two equations to get $d$, then substitute to get $a$.',
'للمجموع: لو تعرف الحد الأخير بس، طلّع ترتيبه $n$ من $a_n=a+(n-1)d$ أول.':
    'For the sum: if you only know the last term, first find its position $n$ from $a_n=a+(n-1)d$.',
'لو المطلوب عدد الحدود اللي مجموعها معطى: عوّض في $S_n$ وحل معادلة تربيعية، وارفض $n$ السالبة.':
    'If you are asked for the number of terms with a given sum: substitute into $S_n$, solve a quadratic equation, and reject a negative $n$.',
'd = الحد الثاني − الأول':
    'd = second term − first term',
'نعوّض n = 300':
    'Substitute n = 300',
'نكتب الحدين بقانون a_n':
    'Write the two terms with the a_n formula',
'نطرح المعادلتين عشان تروح a':
    'Subtract the two equations so a cancels',
'نعوّض d':
    'Substitute d',
'نحتاج ترتيب الحد الأخير':
    'We need the position of the last term',
'نطلّع ترتيب الحد الأخير':
    'Find the position of the last term',
'a = 5 و d = 2، و S_n = 572':
    'a = 5 and d = 2, and S_n = 572',
'نفك ونرتب':
    'Expand and rearrange',
'الحد الأول ما فيه d، فنضرب في n − 1.':
    'The first term has no d, so we multiply by n − 1.',
'159 قيمة الحد الأخير، مو عدد الحدود.':
    '159 is the value of the last term, not the number of terms.',
'$S_n=\\frac n2[2a+(n-1)d]$ لما تعرف $d$. و $S_n=n\\left(\\frac{a+a_n}2\\right)$ لما تعرف الحد الأخير.':
    '$S_n=\\frac n2[2a+(n-1)d]$ when you know $d$. $S_n=n\\left(\\frac{a+a_n}2\\right)$ when you know the last term.',
'فكرة \u2066Gauss\u2069: نكتب المجموع مرة عادي ومرة بالعكس ونجمع':
    "Gauss's idea: write the sum once forwards and once backwards, then add",

# ---- Lesson 13.3 ----
'المتتابعة الهندسية تبدأ برقم وتضربه في نفس العدد كل مرة، مثل $5,15,45,135,\\dots$ اللي نضرب فيها في $3$. الرقم الأول هو $a$، والعدد اللي نضرب فيه اسمه النسبة المشتركة $r$. في الدرس بنتعلم قانون الحد النوني، ونطلّع المتتابعة من حدين، ونحسب مجموع أول $n$ حدود. بعدها نشوف وش يصير لما نجمع حدود لا نهائية (متسلسلة لا نهائية): لو $|r|<1$ يقرب المجموع من رقم ثابت نقدر نحسبه، ونستخدم هالفكرة نحول الكسر العشري الدوري لكسر عادي.':
    'A geometric sequence starts with a number and multiplies it by the same amount each time, like $5,15,45,135,\\dots$, where we multiply by $3$. The first number is $a$, and the number we multiply by is called the common ratio $r$. In this lesson we learn the nth term formula, find the sequence from two terms, and find the sum of the first $n$ terms. Then we see what happens when we add infinitely many terms (an infinite series): if $|r|<1$ the sum gets closer to a fixed number that we can find, and we use this idea to turn a repeating decimal into a fraction.',
'المتتابعة الهندسية (Geometric): تبدأ برقم $a$ وتضرب كل مرة في نفس الثابت $r\\ne0$: $a,\\ ar,\\ ar^2,\\ ar^3,\\dots$. (الحسابية نجمع، والهندسية نضرب.) وتجي كثير في المال ونمو السكان.':
    'A geometric sequence: start with a number $a$ and multiply each time by the same constant $r\\ne0$: $a,\\ ar,\\ ar^2,\\ ar^3,\\dots$ (Arithmetic adds, geometric multiplies.) It comes up a lot with money and population growth.',
'$a$ الحد الأول، و $r$ النسبة المشتركة (Common ratio) لأن نسبة أي حد للي قبله $=r$. والحد النوني $a_n=ar^{n-1}$.':
    '$a$ is the first term, and $r$ is the common ratio, because the ratio of any term to the one before it $=r$. The nth term is $a_n=ar^{n-1}$.',
'المجموع الجزئي: نضرب $S_n$ في $r$ ونطرح من $S_n$، فكل الحدود اللي في النص تروح ويبقى $S_n-rS_n=a-ar^n$، ومنها القانون.':
    'The partial sum: multiply $S_n$ by $r$ and subtract it from $S_n$; all the terms in the middle cancel, leaving $S_n-rS_n=a-ar^n$, which gives the formula.',
'المتسلسلة اللانهائية (Infinite series): نكمل الجمع بلا نهاية. مثل الكيكة: تاكل نصها، بعدين نص الباقي، وهكذا. المجموع يقرب من $1$ ولا يتعداه. لو $S_n$ تقرب من رقم $S$ نقول المتسلسلة متقاربة (Converges) و $S$ مجموعها، وإلا فهي متباعدة (Diverges).':
    'An infinite series: keep adding forever. Like a cake: you eat half, then half of what is left, and so on. The total gets closer to $1$ and never goes past it. If $S_n$ gets closer to a number $S$, we say the series converges and $S$ is its sum; otherwise it diverges.',
'المتسلسلة الهندسية اللانهائية: لو $|r|<1$ فإن $r^n$ تقرب من صفر، فالمجموع $S=\\frac a{1-r}$. ولو $|r|\\ge1$ تكون متباعدة.':
    'An infinite geometric series: if $|r|<1$ then $r^n$ gets closer to zero, so the sum is $S=\\frac a{1-r}$. If $|r|\\ge1$ it diverges.',
'طلّع $a$ و $r$ ($r$ = الحد الثاني ÷ الأول).':
    'Find $a$ and $r$ ($r$ = second term ÷ first term).',
'لو معطى حدين: اكتب كل واحد $ar^{n-1}$ واقسم المعادلتين عشان تروح $a$ ويطلع $r$، ثم عوّض.':
    'If two terms are given: write each one as $ar^{n-1}$ and divide the two equations so $a$ cancels and you get $r$, then substitute.',
'للمجموع لين حد معيّن: $ar^n$ هو الحد اللي بعد الأخير، فتقدر تستخدم $S_n=\\frac{a-ar^n}{1-r}$ مباشرة.':
    'For the sum up to a given term: $ar^n$ is the term after the last one, so you can use $S_n=\\frac{a-ar^n}{1-r}$ directly.',
'للمتسلسلة اللانهائية: تأكد أول إن $|r|<1$، بعدين $S=\\frac a{1-r}$.':
    'For an infinite series: first make sure $|r|<1$, then $S=\\frac a{1-r}$.',
'r = الحد الثاني ÷ الأول':
    'r = second term ÷ first term',
'نعوّض r':
    'Substitute r',
'نعوّض n = 5':
    'Substitute n = 5',
'من شكل المجموع: a هو الحد الأول':
    'From the form of the sum: a is the first term',
'نبسط':
    'Simplify',
'نفصل الجزء اللي يتكرر':
    'Separate the repeating part',
'كل حد = اللي قبله ÷ 100':
    'Each term = the one before it ÷ 100',
'|r| < 1، فنستخدم S = a/(1 − r)':
    '|r| < 1, so we use S = a/(1 − r)',
'الحد الأول $a$ ما فيه $r$.':
    'The first term $a$ has no $r$.',
'القانون يشتغل بس لما $|r|<1$.':
    'The formula only works when $|r|<1$.',
'الحسابية: نجمع $d$ ثابت، و $a_n=a+(n-1)d$. الهندسية: نضرب في $r$ ثابت، و $a_n=ar^{n-1}$.':
    'Arithmetic: add a constant $d$, and $a_n=a+(n-1)d$. Geometric: multiply by a constant $r$, and $a_n=ar^{n-1}$.',
'الكيكة: كل مرة ناكل نص الباقي، والمجموع يقرب من \u20661\u2069 ولا يتعداه':
    'The cake: each time we eat half of what is left, and the total gets closer to 1 and never goes past it',

# ---- Step explanations added in the full audit ----
'نفس الطريقة: نضرب في π/180 ونختصر':
    'Same method: multiply by π/180 and simplify',
'الإشارة السالبة تبقى مثل ما هي':
    'The negative sign stays as it is',
'نحوّل زاوية الصغير للراديان لأن s = rθ يبغى راديان':
    'Convert the small gear\'s angle to radians, because s = rθ needs radians',
'الترسين يقطعون نفس طول القوس: r θ للكبير = r θ للصغير':
    'Both gears cover the same arc length: r θ of the large = r θ of the small',
'نرجعها للدرجات بالضرب في 180/π':
    'Convert back to degrees by multiplying by 180/π',
'السرعة الخطية v = rω':
    'Linear speed v = rω',
'المقابل ÷ الوتر، المجاور ÷ الوتر، المقابل ÷ المجاور':
    'Opposite ÷ hypotenuse, adjacent ÷ hypotenuse, opposite ÷ adjacent',
'tan = المقابل ÷ المجاور، و cot مقلوبه':
    'tan = opposite ÷ adjacent, and cot is its reciprocal',
'نرسم المثلث ونطلّع الضلع الثالث بفيثاغورس':
    'Draw the triangle and find the third side with Pythagoras',
'نضرب طرفين في وسطين':
    'Cross-multiply',
'sec نفس إشارة cos، و cos سالب في الربع الثاني':
    'sec has the same sign as cos, and cos is negative in QII',
'نطرح 360 عشان نوصل لزاوية Coterminal أصغر':
    'Subtract 360 to reach a smaller coterminal angle',
'نكتب v ككسر على 1: المجاور ÷ الوتر':
    'Write v as a fraction over 1: adjacent ÷ hypotenuse',
'المقابل = √(1 − v²) بفيثاغورس، وسالب في الربع الثالث':
    'Opposite = √(1 − v²) by Pythagoras, negative in QIII',
'نوحّد المقامات ونجمع':
    'Use a common denominator and add',
'فردية × زوجية = فردية':
    'Odd × even = odd',
'زوجية × زوجية = زوجية':
    'Even × even = even',
'ما تساوي f(x) ولا −f(x)':
    'It equals neither f(x) nor −f(x)',
'tan = sin ÷ cos، و cos²t = 1 − sin²t':
    'tan = sin ÷ cos, and cos²t = 1 − sin²t',
'sec = 1 ÷ cos، و sin²t = 1 − cos²t':
    'sec = 1 ÷ cos, and sin²t = 1 − cos²t',
'قيم sin عند النقاط الخمس':
    'Values of sin at the five points',
'الزاوية من 0 إلى 2π تعطينا دورة كاملة':
    'The angle from 0 to 2π gives one full period',
'نقسم الدورة لأربعة أجزاء، و −2 تقلب القيم':
    'Split the period into four parts; −2 flips the values',
'نعد نقاط التقاطع على الرسم':
    'Count the intersection points on the graph',
'نضرب قيم sin في −2':
    'Multiply the sin values by −2',
'يبدأ من قيمة صغرى، فنستخدم −cos':
    'It starts at a minimum, so we use −cos',
'نفس الرسم بـ sin مع إزاحة':
    'The same graph using sin with a shift',
'cos/sin = cot و 1/sin = csc':
    'cos/sin = cot and 1/sin = csc',
'نعوّض x = sin θ، و 1 − sin²θ = cos²θ':
    'Substitute x = sin θ, and 1 − sin²θ = cos²θ',
'180 + 60 في الثالث و 360 − 60 في الرابع':
    '180 + 60 in QIII and 360 − 60 in QIV',
'180 − 45 في الثاني و 360 − 45 في الرابع':
    '180 − 45 in QII and 360 − 45 in QIV',
'sin ما يطلع برا [−1, 1]':
    'sin never goes outside [−1, 1]',
'نحلل التربيعية':
    'Factor the quadratic',
'|u| = √(a² + b²)':
    '|u| = √(a² + b²)',
'cos 270 = 0 و sin 270 = −1':
    'cos 270 = 0 and sin 270 = −1',
'330 في الربع الرابع: cos موجب و sin سالب':
    '330 is in QIV: cos positive and sin negative',
'ناخذ الجذر':
    'Take the square root',
'نعوّض y = 2':
    'Substitute y = 2',
'نعوّض y = 2 في وحدة من المعادلات':
    'Substitute y = 2 into one of the equations',
'نجمع: x و y راحوا، والجملة خطأ':
    'Add: x and y cancel, and the statement is false',
'نحل الثانية لـ y':
    'Solve the second equation for y',
'أو نحلها لـ x':
    'Or solve it for x',
'نعوّض y في الأولى ونحلل':
    'Substitute y into the first equation and factor',
'نعوّض كل x في y = x + 4':
    'Substitute each x into y = x + 4',
'نعوّض x = 0 في الأولى':
    'Substitute x = 0 into the first equation',
'نطرح عشان تروح x² و y²':
    'Subtract so that x² and y² cancel',
'نعوّض y = 6/x في الثانية ونضرب في x²':
    'Substitute y = 6/x into the second equation and multiply by x²',
'تربيعية في x² نحللها':
    'A quadratic in x², factor it',
'نطلّع y لكل x':
    'Find y for each x',
'نحل الخطية لـ y ونعوّض في الدائرة':
    'Solve the line for y and substitute into the circle',
'نعوّض كل x في y = 5 − 2x':
    'Substitute each x into y = 5 − 2x',
'نخلي 1 قائد في الصف الثاني ونصفّر تحته':
    'Make a leading 1 in row 2 and clear below it',
'نصفّر تحت أول 1':
    'Clear the entries below the first 1',
'نصفّر فوق وتحت الـ 1 الثاني':
    'Clear above and below the second 1',
'نصفّر x في الصف الثاني والثالث':
    'Clear x in rows 2 and 3',
'نخلي 1 قائد ونصفّر فوقه وتحته':
    'Make a leading 1 and clear above and below it',
'أعمدة A لازم تساوي صفوف B':
    'The columns of A must equal the rows of B',
'نحسب كل عنصر':
    'Compute each entry',
'صف من C في عمود من D':
    'A row of C times a column of D',
'نضرب كل عنصر في ½':
    'Multiply each entry by ½',
'المجال بين الرأسين، والمدى بين طرفي المحور الأصغر':
    'The domain is between the vertices, the range between the ends of the minor axis',
'أفقي: x ما يجي بين الرأسين':
    'Horizontal: x never lies between the vertices',
'نعوّض n = 100':
    'Substitute n = 100',
'نعوّض a₂ = 9':
    'Substitute a₂ = 9',

# ---- Step explanations added in the full audit ----

}
