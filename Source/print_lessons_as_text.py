"""Print lessons as plain text, in the order they appear on the site, to proofread them.

Usage: python3 Source/print_lessons_as_text.py            (every lesson)
       python3 Source/print_lessons_as_text.py 12.1 12.2  (only these lessons)
Run Source/build_site.py first so it reads the latest Assets/JS/LessonsData.js.
"""
import sys,re,json,os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','Assets','JS','LessonsData.js'),encoding='utf-8').read()
m=re.search(r'const L=(\[.*?\]);\n',s,re.S)
L=json.loads(m.group(1))
want=sys.argv[1:]
for l in L:
    if want and l['s'] not in want: continue
    print('#####',l['s'],l['t'],'|',l['ar']); print('INTRO:',l['intro'])
    for t,i in l['flow']:
        if t=='o': print(f'[o{i}]',l['ov'][i])
        elif t=='i': r=l['info'][i]; print(f'[i{i}] INFO',r[0],':',r[1],'|',r[2])
        elif t=='k': r=l['key'][i]; print(f'[k{i}] KEY',r[0],':',r[1],'|',r[2])
        elif t=='s': print(f'[s{i}] STEP',l['steps'][i])
        elif t=='e':
            e=l['ex'][i]; print(f'[e{i}] EX',e['q'])
            for st in e.get('s',[]): print('    ',st[0],'||',st[1])
            if e.get('a'): print('    ANS',e['a'])
        elif t=='m': x=l['mist'][i]; print(f'[m{i}] MIST',x)
        elif t=='d': x=l['diff'][i]; print(f'[d{i}] DIFF',x)
        elif t=='f': print(f'[f{i}] FIG', re.sub('<[^>]+>',' ',l['dg'][i])[:150].strip())
        elif t=='g': print(f'[g{i}] PLOT', re.sub('<[^>]+>',' ',l['gs'][i])[:100].strip())
        elif t=='T': print('[T] TABLE')
