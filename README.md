# MATH012 Study

A study site for **Math 012**, lectures 5.1 – 13.3. Every lesson is explained in Arabic, with diagrams and four worked examples. All content comes from the lecture notes.

**Live site:** https://its-gravitas.github.io/MATH012/

## What's in each lesson

- **Overview:** a short paragraph that says what the topic is and what the lesson does with it.
- **Explanation:** the rules, notes and diagrams, in the same order as the lecture file.
- **Worked examples:** four examples, each a different kind of question, with every step explained.

The site also has search, a chapter filter and bookmarks for review.

## Lectures

| Chapter | Lectures |
|---|---|
| 5 | 5.1 Angle measure · 5.2 Trigonometry of right triangles · 5.3 Trigonometric functions of angles |
| 6 | 6.2 – 6.5 Trigonometric functions of real numbers, graphs and inverse functions |
| 7 | 7.1 – 7.5 Identities, addition, double-angle and half-angle formulas, trigonometric equations |
| 9 | 9.1 – 9.2 Vectors in two dimensions and the dot product |
| 10 | 10.1 Systems of linear equations in two variables · 10.4 Systems of nonlinear equations |
| 11 | 11.1 Matrices and systems · 11.2 Algebra of matrices · 11.3 Inverses and matrix equations · 11.4 Determinants |
| 12 | 12.1 Parabolas · 12.2 Ellipses · 12.3 Hyperbolas |
| 13 | 13.1 Sequences and summation notation · 13.2 Arithmetic sequences · 13.3 Geometric sequences |

## Project layout

```
index.html                 The built site (served by GitHub Pages)
src/
  build.py                 Builds index.html from the files below
  template.html            Page layout and scripts
  style.css                Site styles
  content/ch05.py … ch13.py   Lesson text, rules and examples, one file per chapter
  diagrams/                Diagram code for the lessons
  overviews.py             The overview paragraph of each lesson
  lesson_order.py          The order of the parts inside each lesson
  review_fixes.py          Wording and order fixes from the clarity review
tools/dump_lessons.py      Prints lessons as plain text for proofreading
```

To rebuild the site after editing anything in `src/`:

```
python3 src/build.py
```

## Credits

Made by **GRAVITAS** · [Telegram](https://t.me/ItsGRAVITAS) · [GitHub](https://github.com/Its-GRAVITAS)
