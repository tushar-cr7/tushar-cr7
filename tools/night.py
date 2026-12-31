"""Original NIGHT SHIFT pixel sprites, diagrams and charts. No external fonts or scripts."""
from collections import defaultdict
from datetime import date, timedelta
from random import Random
from xml.sax.saxutils import escape

INK, NAVY, PAPER = "#090a27", "#171545", "#fff5dc"
AQUA, GOLD, PINK = "#52eef8", "#ffb45d", "#f3a1ff"
LILAC, GREEN, RED = "#c7c4ff", "#85f5b0", "#ff6979"
NAMES = ("HEISENSCOPE", "REVORA", "DAILYFLOW")
TINT = AQUA, GOLD, PINK

# Five-bit rows, seven per glyph. The titles are paths so all clients use the same lettering.
LETTERS = {
    'A':'0e11111f111111', 'B':'1e11111e11111e', 'C':'0f10101010100f', 'D':'1e11111111111e',
    'E':'1f10101e10101f', 'F':'1f10101e101010', 'G':'0f10101711110f', 'H':'1111111f111111',
    'I':'1f04040404041f', 'J':'0702020212120c', 'K':'11121418141211', 'L':'1010101010101f',
    'M':'111b1515111111', 'N':'11191513111111', 'O':'0e11111111110e', 'P':'1e11111e101010',
    'Q':'0e11111115120d', 'R':'1e11111e141211', 'S':'0f10100e01011e', 'T':'1f040404040404',
    'U':'1111111111110e', 'V':'111111110a0a04', 'W':'1111111515150a', 'X':'11110a040a1111',
    'Y':'11110a04040404', 'Z':'1f01020408101f', ' ':'00000000000000', '/':'01010204081010',
    '0':'0e11131519110e', '1':'040c040404040e', '2':'0e11010204081f', '3':'1e01010e01011e',
    '4':'02060a121f0202', '5':'1f10101e01011e', '6':'0e10101e11110e', '7':'1f010204080808',
    '8':'0e11110e11110e', '9':'0e11110f01010e', '+':'0004041f040400', '>':'00100804081000'
}


def rect(x,y,w,h,c):
    return f'<path fill="{c}" d="M{x} {y}h{w}v{h}h-{w}Z"/>'


def label(x,y,s,size,color=PAPER,anchor="start",weight=700):
    return (f'<text x="{x}" y="{y}" font-family="Consolas,Menlo,monospace" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
            f'fill="{color}">{escape(str(s))}</text>')


def group(parts, x=0, y=0, scale=1, cls=""):
    return f'<g transform="translate({x} {y}) scale({scale})" class="{cls}">' + ''.join(parts) + '</g>'


def pixels(rows, palette, x=0, y=0, scale=1):
    shapes = defaultdict(list)
    for j,row in enumerate(rows):
        i = 0
        while i < len(row):
            start = i
            while i < len(row) and row[i] == row[start]:
                i += 1
            if row[start] in palette:
                w = i-start
                shapes[palette[row[start]]].append(f'M{start} {j}h{w}v1h-{w}Z')
    return group([f'<path fill="{c}" d="{"".join(d)}"/>' for c,d in shapes.items()], x,y,scale)


def title(x,y,s,k=3,color=PAPER,center=False):
    font = [bytes.fromhex(LETTERS[c]) for c in s]
    rows = ['0'.join(f'{g[j]:05b}' for g in font) for j in range(7)]
    return pixels(rows,{'1':color},x-len(rows[0])*k/2 if center else x,y,k)


def svg(name,w,h,layers,css="",bg=INK):
    motion = f'<style>@media (prefers-reduced-motion:no-preference){{{css}}}</style>' if css else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="title"><title id="title">{escape(name)}</title>\n'
            + motion + '\n' + rect(0,0,w,h,bg) + '\n' + '\n'.join(layers) + '\n</svg>\n')


ICONS = [
    ['a..............a','aab..........baa','.aabbbbbbbbbbaa.','.baaaaaaaaaaaab.','bbaaabbbbbaaabb.',
     'baaaaabbaaaaaab.','ba.pp.abba.pp.ab','ba.pp.abba.pp.ab','baaaaabbaaaaaab.','.baaaabbbaaaab..',
     '..bbbbwgwbbbb...','..baabgggbaab...','..baaabgbaaab...','...baaaaaaab....','....bbbabbb.....','.....g...g......'],
    ['.....aaaaaa.....','...aabbbbbbaa...','..abbwwwwwwbba..','.abwbbbaabbbwba.',
     '.abwbaaaaaabwba.','abwbbaabbaabbwba','abwbabbbbbbabwba',
     'abwbaabwwbaabwba','abwbaabwwbaabwba','abwbaabbbbaabwba','abwbbaabbaabbwba','.abwbaaaaaabwba.',
     '.abwbbbaabbbwba.','..abbwwwwwwbba..','...aabbbbbbaa...','.....aaaaaa.....'],
    ['.aaaaaaaaaaaaaa.','awwwwwwwwwwwwwwa','awbbbbbbbbbbbbaa','awb...........ba',
     'awb......gggg.ba','awb.ggg.gggg..ba','awb..gggg.....ba','awb....g......ba',
     'awb...ggg.....ba','awbbbbbbbbbbbbaa','aaaaaaaaaaaaaaab','bbbbbbbbbbbbbbbb',
     '...baaaaaaaab...','..bbbbbbbbbbbb..','.awwwwwwwwwwwwa.','bbbbbbbbbbbbbbbb']
]
CAT = ['..o.....o..........','..go...og..........','..ggggggg..........','..gogggog..........',
       '..g.ggg.g.......gg.','..gwwwwwg......ggg.','...gwwwgggggg..go..','...ggwggogogg..go..',
       '...ogwggogogggggg..','...ggwggggggogo....','...gg.gggggggg.....','...ww.ww..wwww.....']


def cat(x,y,k):
    return pixels(CAT,{'g':GOLD,'o':'#df572c','w':PAPER},x,y,k)


def icon(i,x,y,k):
    pal = dict(a=TINT[i],b=('#3560ac','#a74429','#753996')[i],w=PAPER,g=GREEN if i==2 else GOLD,p=INK)
    return pixels(ICONS[i],pal,x,y,k)


def stop(i):
    c = TINT[i]
    a = [rect(0,0,300,4,c),rect(0,84,300,4,c),rect(0,4,4,80,c),rect(296,4,4,80,c),
         icon(i,12,19,3),title(173,34,NAMES[i],3,c,True)]
    return svg('Jump to '+NAMES[i],300,88,a,bg=('#101a3b','#28162e','#211441')[i])


def skyline(seed,width,y,low,high,base,lights):
    r = Random(seed)
    outline, windows = [],defaultdict(list)
    x = 0
    while x < width:
        w,h = r.randrange(12,38),r.randrange(low,high)
        t = y-h
        outline.append(f'M{x} {y}v-{h}h{w}v{h}Z')
        if r.random()<.5:
            outline.append(f'M{x+4} {t}v-7h7v7Z')
            windows[RED].append(f'M{x+6} {t-9}h2v2h-2Z')
        for j in range(t+4,y,8):
            for i in range(x+3,x+w-3,6):
                if r.random() < .28:
                    windows[r.choice(lights)].append(f'M{i} {j}h3v3h-3Z')
        x += w+2
    return (f'<path d="{"".join(outline)}" fill="{base}"/>' +
            ''.join(f'<path d="{"".join(v)}" fill="{c}"/>' for c,v in windows.items()))


def train():
    body = []
    for start in [0,77,154]:
        body += [rect(start,3,75,22,'#674cbd'),rect(start+2,1,69,4,PAPER),
                 rect(start,6,75,11,INK),rect(start,19,75,3,GOLD)]
        for i in range(6):
            body.append(rect(start+4+i*11,8,8,7,AQUA if i%3 else '#608dee'))
        for i in (6,59):
            body.append(rect(start+i,25,9,4,INK))
    body += [rect(224,6,8,18,'#8150bf'),rect(229,9,4,8,AQUA),rect(231,18,5,4,PAPER)]
    return ''.join(body)


def rail(finish=False,compact=False,dawn=False):
    # A three-stop commuter train. The carriage slows at each illuminated stop.
    a = []
    for j,c in enumerate(['#191349','#32226c','#55309a','#9b4aaa','#f17488','#ffac73'] if finish
                         else ['#09092c','#120f43','#201759','#34257b','#5031a9','#d86baa']):
        a.append(rect(0,22*j,960,22,c))
    r=Random(107)
    a.append('<path fill="#cfc2ff" d="'+''.join(f'M{r.randrange(960)} {r.randrange(75)}h2v2h-2Z' for _ in range(55))+'"/>')
    a += ['<circle cx="811" cy="69" r="46" fill="#ffd480"/>' if finish else
          '<circle cx="845" cy="47" r="31" fill="#ffeaca"/><circle cx="834" cy="38" r="30" fill="#2a1e66"/>',
          skyline(20,960,124,20,74,'#242360',('#8069e8','#a997ff')),
          skyline(17,960,124,10,49,INK,('#418ac9','#ee9282')),
          rect(0,121,960,23,INK),rect(0,122,960,3,'#a98efd'),
          '<g class="rail">'+group([train()],510,93)+'</g>']
    for i,x in enumerate([527,700,873]):
        a += [rect(x,112,7,22,INK),rect(x-3,110,13,13,TINT[i]),rect(x,113,7,7,INK)]
    a += [rect(0,0,414,144,INK)]
    for i in range(6):
        a.append(rect(414+i*8,0,8,144-i*24,INK))
    if dawn:
        a.extend([cat(16,44,5), title(126,38,'LAST TRAIN',4,GOLD),
                  label(126,106,'Thanks for riding.',22,PAPER)])
    elif finish:
        a.extend([cat(22,43,5),title(140,38,'SHIFT CLEAR',4,GOLD),label(140,106,'03 / 03',32,PAPER)])
    elif compact:
        a.extend([rect(20,22,378,100,'#b33b69'),rect(20,16,378,98,GOLD),rect(26,22,366,86,INK),
                  title(49,29,'PLAY',3,GOLD),title(49,60,'NIGHT SHIFT',4,PAPER),
                  '<path fill="#ffd283" d="M339 42v42l28-21Z"/>'])
    else:
        a.extend([rect(20,22,378,100,'#b33b69'),rect(20,16,378,98,GOLD),
                  rect(26,22,366,86,INK),title(48,38,'PLAY NIGHT SHIFT',3.45,GOLD),
                  label(48,93,'3 stops / 3 decisions',22,PAPER),
                  '<path fill="#ffd283" d="M354 62v32l21-16Z"/>'])
    css = ('@keyframes commute{0%{transform:translateX(-340px)}22%,30%{transform:translateX(-203px)}'
           '47%,55%{transform:translateX(-30px)}72%,80%{transform:translateX(143px)}'
           '100%{transform:translateX(470px)}}.rail{animation:commute 11s linear infinite}')
    return svg('Last train at sunrise' if dawn else 'Shift clear, three stops complete' if finish else 'Play Night Shift, three engineering decisions',
               688 if compact else 960,144,a,css)


def routes(compact=False):
    """Three lines of evidence, with stops arranged by technology role."""
    w,h=(500,462) if compact else (906,304)
    a=[]
    stations=[('TypeScript','Express','MongoDB','Vitest'),('Python','FastAPI','PostgreSQL','pytest'),
              ('TypeScript','Electron','SQLite','Vitest')]
    xs=[68,184,316,438] if compact else [320,483,646,809]
    if not compact:
        for x,col in zip(xs,('LANGUAGE','API / APP','STORAGE','TESTS')):
            a.append(label(x,32,col,18,LILAC,'middle'))
    for i,row in enumerate(stations):
        c=TINT[i]
        y=81+150*i if compact else 78+83*i
        if compact:
            a.extend([icon(i,21,y-64,3),title(90,y-49,NAMES[i],3,c)])
        else:
            a.extend([icon(i,14,y-18,3),title(78,y-5,NAMES[i],2.25,c)])
        x0=24 if compact else 236
        a.append(rect(x0,y,w-x0-24,4,c))
        for x,word in zip(xs,row):
            a.extend([rect(x-8,y-6,16,16,c),rect(x-4,y-2,8,8,INK),label(x,y+39,word,18 if compact else 22,PAPER,'middle')])
    return svg('Project tools from language to tests',w,h,a)


def flow(i):
    """Animate exactly the transition under discussion, including the blocked path."""
    c=TINT[i]
    css=''
    a=[rect(0,0,720,4,c)]
    if i==0:
        # h00, tests/scheduling.test.js, "returns the primary response before the fallback".
        runs='PPPPPPFPPPPFPPPPPPPP'
        a.extend([title(24,24,'ONE COMMIT',3,c),label(696,46,'20 RUNS',25,PAPER,'end')])
        for n,outcome in enumerate(runs):
            x=32+34*n
            if outcome=='P':
                a.append(rect(x,111,15,15,c))
            else:
                a += [rect(x,73,15,53,RED),label(x+7,166,n+1,28,PAPER,'middle')]
        a += [rect(23,132,674,3,'#635d8f'),label(24,166,'PASS',21,c),label(694,166,'FAIL',21,RED,'end'),
              '<g class="sweep">'+rect(36,60,4,78,PAPER)+'</g>']
        css='@keyframes sweep{0%{transform:translateX(0)}90%,100%{transform:translateX(646px)}}.sweep{animation:sweep 7s steps(19) infinite}'
    elif i==1:
        a += [title(22,24,'RETRY',3,c),title(697-7*18,24,'BLOCKED',3,RED),icon(1,311,30,6),
              rect(22,84,274,4,c),rect(422,84,272,4,'#664474'),label(22,158,'2h elapsed',25),
              label(699,158,'6h required',25,PAPER,'end'),'<g class="request">'+rect(30,76,20,20,PAPER)+'</g>',
              '<path fill="none" stroke="#ff6979" stroke-width="9" d="M469 65l40 40m-40 0 40-40"/>']
        css='@keyframes ask{0%{transform:translateX(0)}48%,68%{transform:translateX(252px)}100%{transform:translateX(0)}}.request{animation:ask 4s ease-in-out infinite}'
    else:
        for j,(x,txt) in enumerate([(106,'REACT'),(348,'IPC'),(600,'SQLITE')]):
            a += [title(x,137,txt,3,c,True),rect(x-50,37,100,68,'#6443a6'),rect(x-44,43,88,56,INK)]
            if j==0:
                a.append(icon(2,x-32,39,4))
            elif j==1:
                a.append(label(x,83,'{ }',32,AQUA,'middle'))
            else:
                for y in (51,67,83):
                    a.extend([rect(x-32,y,64,10,c),rect(x+17,y+2,6,5,INK)])
        a += [rect(156,69,142,4,'#925cd6'),rect(398,69,152,4,'#925cd6'),
              '<g class="payload">'+rect(161,62,17,17,PAPER)+'</g>']
        css='@keyframes ipc{0%{transform:translateX(0)}40%,57%{transform:translateX(178px)}95%,100%{transform:translateX(370px)}}.payload{animation:ipc 4s ease-in-out infinite}'
    return svg(('Failures on runs 7 and 12','Retry blocked during cooldown','Validated task request over IPC')[i],720,188,a,css)


def series(source,key):
    end = date.fromisoformat(source['as_of'])
    start = end-timedelta(days=83)
    return start,[source[key].get((start+timedelta(days=i)).isoformat(),0) for i in range(84)]


def activity(state,compact=False):
    """Every building is one UTC date. Windows are proportional to the count."""
    w,h = (480,416) if compact else (900,376)
    a=[]
    for row,(src,key,name,c) in enumerate([('github','commits','Project commits',AQUA),
                                          ('leetcode','calendar','LeetCode submissions',GOLD)]):
        data=state[src]
        start,values=series(data,key)
        y=(h//2)*row
        a += [rect(0,y,w,h//2,[NAVY,'#211336'][row]),label(20,y+38,name,24,c),
              label(w-20,y+38,sum(values),30,PAPER,'end')]
        unit=(w-40)/84
        ground=y+h//2-43
        peak=max(max(values),1)
        for n,count in enumerate(values):
            x=round(20+n*unit,1)
            if not n%7:
                a.append(rect(x,ground-88,1,96,'#564989'))
            if count:
                high=round((ground-y-60)*count/peak,2)
                a.append(rect(x,ground-high,round(unit-1.6,1),high,c))
                for j in range(7,int(high),8):
                    a.append(rect(x+1,ground-j,round(unit-3.6,1),2,'#4b3874'))
            else:
                a.append(rect(x,ground-2,3,2,'#8e87af'))
        for x,s,align in [(20,start.isoformat(),'start'),(w//2,'84 DAYS','middle'),(w-20,data['as_of'],'end')]:
            a.append(label(x,ground+30,s,18,LILAC,align))
    return svg('An 84-day skyline of public project commits and LeetCode submissions',w,h,a)


def button(i,option):
    choices=(('PASS BUILD','KEEP RED'),('REUSE KEY','NEW KEY'),('BOTH TASKS','ONLY TASK A'))
    txt=choices[i][int(option=='B')]
    c=TINT[i]
    a=[rect(0,0,390,102,c),rect(4,4,382,88,INK),rect(16,17,62,62,c),
       title(37,34,option,4,INK),title(103,34,txt,4,PAPER)]
    return svg(f'{option} / {txt}',390,102,a)


def progress(i):
    layers=[rect(26,36,663,4,'#493975')]
    for j in range(3):
        x=30+228*j
        tint=TINT[j] if j<=i else '#575683'
        layers += [rect(x-15,24,206,28,INK),rect(x-6,29,16,16,tint),rect(x-2,33,8,8,INK if j>=i else PAPER),
                   label(x+21,44,['Scope','Vault','Home'][j],23,PAPER if i==j else LILAC)]
        if i==j:
            layers.append(rect(x-15,63,146,4,tint))
    return svg(f'Stop {i+1} of 3',720,80,layers)


def lost():
    return svg('Signal lost. Try again.',720,136,[
        rect(0,0,720,5,RED),cat(26,37,5),title(155,35,'SIGNAL LOST',4,RED),
        label(156,103,'Try this stop again',24),rect(0,132,720,4,RED)])


def goal():
    # The ball is its own sprite. Keyframes sample a parabolic shot into the far net.
    layers=[rect(0,0,720,205,'#392779'),rect(0,75,720,112,'#8b479b'),
            rect(0,128,720,70,'#ff8772'),'<circle cx="507" cy="123" r="71" fill="#ffce84"/>',
            skyline(87,720,183,20,80,NAVY,('#d86897',GOLD)),
            rect(0,181,720,65,INK),rect(0,185,720,5,GREEN),
            title(26,20,'ROOFTOP FC',4),label(26,82,'07  /  Full time',21,PAPER),
            cat(38,115,6),rect(540,88,132,6,PAPER),rect(540,88,6,97,PAPER),rect(667,88,6,97,PAPER)]
    for x in range(550,668,12):
        layers.append(rect(x,95,2,86,'#9992bb'))
    for y in range(101,182,12):
        layers.append(rect(546,y,122,2,'#9992bb'))
    ball=pixels(['..www..','.wooww.','wooooww','wwoowww','owwwwoo','.owwwo.','..woo..'],
                {'w':PAPER,'o':INK},0,0,4)
    layers += ['<g class="ball">'+group([ball],603,123)+'</g>',title(576,205,'GOAL',3,GOLD)]
    frames=[]
    for j in range(21):
        t=j/20
        x=round(-465*(1-t))
        y=round(31*(1-t)-407*t*(1-t))
        frames.append(f'{10+3*j}%{{transform:translate({x}px,{y}px)}}')
    css=('@keyframes shot{0%{transform:translate(-465px,31px)}'+''.join(frames)+
         '80%,100%{transform:translate(0,30px)}}.ball{animation:shot 3.8s linear infinite}')
    return svg('The orange cat scores a goal on the rooftop at sunrise.',720,244,layers,css)
