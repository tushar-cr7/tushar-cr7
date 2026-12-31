"""Signal history, policy illustration and repository maps, in README reading order."""
from collections import Counter
from datetime import date, timedelta
from math import cos, sin, pi

from observatory import BONE, INK, MINT, NIGHT, ORANGE, SAND, dot, label, path, svg


def trace(compact=False):
    # heisenscope v0.1.0, eval/data/heldout/inputs.ndjson.gz, h00, tests/scheduling.test.js
    # "returns the primary response before the fallback" at b4d61ad.
    runs = 'PPPPPPFPPPPFPPPPPPPP'
    a = ['<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">'
         '<path d="M20 0H0V20" fill="none" stroke="#243b41" stroke-width="1"/></pattern></defs>',
         path("M0 0H840V252H0Z", "url(#grid)"),
         label(28,40,"20 runs on one commit",35 if compact else 29),
         label(812,39,"H00" if compact else "FLAKY ZOO / H00",29 if compact else 21,MINT,"end",mono=True),
         path("M26 60H814M26 198H814",stroke="#50716f")]
    d = "M20 165"
    for i, outcome in enumerate(runs):
        x = 40 + 40*i
        if outcome == 'P':
            d += f'H{x+18}'
            a.append(dot(x,165,6,MINT))
        else:
            d += f'H{x-16}L{x-9} 178L{x} 100L{x+9} 184L{x+16} 165'
            a.append(path(f'M{x} 109V200',stroke=ORANGE,width=1.4,extra='stroke-dasharray="3 5"'))
            a.append(path(f'M{x} 89l11 11-11 11-11-11Z',ORANGE))
            side = -1 if i == 6 else 1
            a.append(label(x+side*22,108,"Suspected" if i == 6 else "Flaky",34 if compact else 27,'#ff9863',
                           'end' if side < 0 else 'start',700))
        if i in (0, 6, 11, 19):
            a.append(label(x,236,f'{i+1:02}',30 if compact else 22,BONE,'middle',mono=True))
    a += [path(d+'H820',stroke=MINT,width=3,extra='stroke-linejoin="round"'),
          '<g class="scan">'+path('M40 62V197',stroke=MINT,width=2)+
          path('M33 62H47L40 71Z',MINT)+'</g>']
    return svg('Flaky Zoo, cohort h00. The scheduling test failed on runs 7 and 12 of 20.',
               840,252,NIGHT,a,
               '@keyframes scan{0%{transform:translateX(0)}84%,100%{transform:translateX(760px)}}'
               '.scan{animation:scan 8s linear infinite}')


def gate(compact=False):
    # An example from the six-hour retry cooldown in backend/app/domain/policy.py.
    rust = '#ae3614'
    a = [label(26,36,'RETRY REQUEST',29 if compact else 21,INK,mono=True),
         label(814,36,'POLICY CHECK',29 if compact else 21,INK,'end',mono=True),
         path('M26 51H286M554 51H814',stroke='#978e72'),
         label(26,108,'2 hours',48,INK,weight=700,spacing=-2),
         label(28,143,'since last retry',30 if compact else 24,INK,weight=400),
         label(812,108,'Blocked',48,rust,'end',700,spacing=-2),
         label(812,143,'record denial',30 if compact else 24,INK,'end',400)]
    # Aperture housing. The request ends at the shutter. Only the audit trace continues.
    for x in range(452,394,-7):
        a.append(f'<ellipse cx="{x}" cy="113" rx="65" ry="90" fill="{INK}" stroke="{SAND}" stroke-width="1.8"/>')
    for radius, color in [(65,ORANGE),(53,INK),(46,SAND),(43,INK)]:
        a.append(f'<ellipse cx="393" cy="113" rx="{radius}" ry="{radius*1.38:g}" fill="{color}"/>')
    for i in range(40):
        t = i*pi/20
        a.append(path(f'M{393+54*cos(t):.1f} {113+75*sin(t):.1f}L{393+61*cos(t):.1f} {113+84*sin(t):.1f}',
                      stroke=INK,width=2 if i % 5 else 4))
    for i in range(8):
        t = i*pi/4
        a.append(path(f'M{393+42*cos(t):.1f} {113+59*sin(t):.1f}L{393+14*sin(t):.1f} {113-19*cos(t):.1f}',
                      stroke='#9a9983',width=1.6))
    a += [path('M26 171H208C258 171 260 113 310 113H391',stroke=INK,width=4),
          path('M26 171H208C258 171 260 113 310 113H391',stroke=ORANGE,width=7,
               extra='pathLength="100" class="request" stroke-linecap="round"'),
          dot(393,113,22,ORANGE),path('M381 113H405',stroke=INK,width=6),
          path('M516 113C574 113 563 171 627 171H813',stroke=rust,width=3,extra='stroke-dasharray="7 6"'),
          path('M804 162L814 171L804 180',stroke=rust,width=4),
          label(421,238,'6 h cooldown',32 if compact else 25,INK,'middle',700),
          label(27,238,'XGBoost',32 if compact else 23,INK,weight=700),
          label(813,238,'Audit log',32 if compact else 23,INK,'end',700)]
    return svg('Example retry two hours after the last attempt. The six-hour cooldown blocks it and the denial is logged.',
               840,261,SAND,a,
               '@keyframes retry{0%{stroke-dashoffset:9}54%,100%{stroke-dashoffset:-100}}'
               '.request{stroke-dasharray:9 115;animation:retry 4.5s ease-in-out infinite}')


def routes(compact=False):
    # One line per system. Matching station shapes keep the routes distinct without color.
    w, h = (480,452) if compact else (840,344)
    routes = [('Heisenscope',('TypeScript','Express','MongoDB','Vitest'),MINT),
              ('REVORA',('Python','FastAPI','PostgreSQL','pytest'),'#ff9162'),
              ('DailyFlow',('TypeScript','Electron','SQLite','Vitest'),'#fbd680')]
    a = []
    for row,(title,tech,color) in enumerate(routes):
        y = (79+row*151) if compact else 94+row*91
        start = 27 if compact else 189
        xs = [63,185,306,422] if compact else [266,430,598,754]
        a.append(label(22 if compact else 24,y-28 if compact else y+8,title,26 if compact else 24,BONE,weight=700))
        a.append(path(f'M{start} {y}H{w-24}',stroke=color,width=4))
        for j,(x,word) in enumerate(zip(xs,tech)):
            if row == 0:
                mark = dot(x,y,9,NIGHT,f'stroke="{color}" stroke-width="4"')
            elif row == 1:
                mark = path(f'M{x} {y-12}l12 12-12 12-12-12Z',NIGHT,color,4)
            else:
                mark = path(f'M{x-8} {y-8}h16v16h-16Z',NIGHT,color,4)
            a.extend([mark,label(x,y+40,word,19 if compact else 22,BONE,'middle',500)])
        if not compact and row == 0:
            for x,heading in zip(xs,['LANGUAGE','RUNTIME / API','STORAGE','TESTS']):
                a.append(label(x,41,heading,17,MINT,'middle',mono=True,spacing=.6))
        if row != 2 and compact:
            a.append(path(f'M22 {y+72}H458',stroke='#395259'))
    return svg('Languages, APIs, storage and tests used in Heisenscope, REVORA and DailyFlow',w,h,NIGHT,a)


def series(source, key):
    end = date.fromisoformat(source['as_of'])
    start = end - timedelta(days=83)
    counts = Counter(source[key])
    return start, [counts[(start+timedelta(days=i)).isoformat()] for i in range(84)]


def activity(state, compact=False):
    """Aligned 84-day windows, each ending on its own source's most recent successful refresh."""
    w, h = (480,454) if compact else (840,354)
    a = []
    for row, (source,key,name,color) in enumerate([
        ('github','commits','Project commits',MINT),('leetcode','calendar','LeetCode submissions','#ff9460')
    ]):
        data = state[source]
        start, values = series(data,key)
        y = (162 if compact else 123) + row*(224 if compact else 174)
        left, right = 26, w-26
        unit = (right-left)/84
        peak = max(max(values),1)
        a += [label(left,y-114 if compact else y-80,name,25,BONE),
              label(right,y-114 if compact else y-80,str(sum(values)),33,color,'end',700),
              path(f'M{left} {y}H{right}',stroke='#517270',width=2)]
        for i in range(13):
            x = round(left+i*7*unit,2)
            a.append(path(f'M{x} {y+7}v-69',stroke='#2c444b',width=1.5))
        for i,value in enumerate(values):
            x = round(left+(i+.5)*unit,2)
            if value:
                height = round(value*(90 if compact else 61)/peak,2)
                a.append(path(f'M{x} {y}v-{height}',stroke=color,width=round(unit*.69,2)))
            else:
                a.append(dot(x,y-2,1.3,'#698683'))
        for i, value in enumerate([start.isoformat(),'84 DAYS',data['as_of']]):
            a.append(label([left,w//2,right][i],y+32,value,18 if compact else 19,
                           '#c3d9cf',['start','middle','end'][i],mono=True))
    return svg('Daily project commits and LeetCode submissions, with independent scales and dates',w,h,NIGHT,a)
