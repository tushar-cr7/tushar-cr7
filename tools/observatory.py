"""Original vector drawings for Tushar Joshi. No fonts or network needed."""
from math import cos, sin, pi
from random import Random
from xml.sax.saxutils import escape

NIGHT = "#0b1a22"
INK = "#061119"
BONE = "#fff2d5"
MINT = "#98e1d1"
ORANGE = "#ff642e"
SAND = "#faeac9"


def path(d, fill="none", stroke="none", width=1, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'


def dot(x, y, radius, color, extra=""):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{color}" {extra}/>'


def label(x, y, value, size, color=BONE, anchor="start", weight=600, mono=False, spacing=0):
    family = "Consolas,Menlo,monospace" if mono else "Arial,Helvetica,sans-serif"
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{spacing}" text-anchor="{anchor}" fill="{color}">{escape(str(value))}</text>')


def svg(title, w, h, bg, layers, css=""):
    # Motion is opt-in. A client ignoring CSS sees the complete, final illustration.
    style = '<style>@media (prefers-reduced-motion:no-preference){' + css + '}</style>' if css else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>\n{style}\n'
            f'<path fill="{bg}" d="M0 0H{w}V{h}H0Z"/>\n' + "\n".join(layers) + '\n</svg>\n')


def star(x, y, size, color):
    return path("M0-12Q1-1 10 0Q1 1 0 12Q-1 1-10 0Q-1-1 0-12", color,
                extra=f'transform="translate({x} {y}) scale({size / 12:.2f})"')


def wordmark():
    # Drawn on a 100-unit cap grid. Shared open counters and steep terminals.
    glyphs = {
        'T': (82, 'M0 0H84V21H54V100H29V21H0Z'),
        'u': (78, 'M0 25H24V69Q24 83 36 83Q51 83 51 65V25H75V100H52V90Q44 102 28 102Q0 102 0 73Z'),
        's': (72, 'M68 47H46Q44 39 34 39Q24 39 24 45C24 56 69 46 69 76Q69 102 34 102Q2 102 0 76H23Q24 85 36 85Q46 85 46 79C46 67 2 77 2 48Q2 23 35 23Q65 23 68 47Z'),
        'h': (79, 'M0 0H24V35Q32 23 49 23Q75 23 75 52V100H51V57Q51 43 39 43Q24 43 24 61V100H0Z'),
        'a': (78, 'M3 49Q5 23 39 23Q73 23 73 51V85L75 100H52L50 92Q42 102 25 102Q0 102 0 79C0 48 50 62 50 48Q50 40 38 40Q28 40 26 49ZM50 66C44 70 23 68 23 78Q23 85 33 85Q50 85 50 69Z'),
        'r': (50, 'M0 25H23V40Q29 22 50 24V47Q24 43 24 68V100H0Z'),
        'J': (76, 'M47 0H72V65Q72 102 35 102Q0 102 0 68V62H24V68Q24 81 35 81Q47 81 47 66Z'),
        'o': (83, 'M0 62Q0 23 40 23Q80 23 80 62Q80 102 40 102Q0 102 0 62ZM24 62Q24 83 40 83Q56 83 56 62Q56 42 40 42Q24 42 24 62Z'),
        'i': (28, 'M0 25H24V100H0ZM0 0H24V18H0Z'),
    }
    parts = []
    for word in ('Tushar', 'Joshi'):
        x = 0
        for letter in word:
            if letter == 'u':
                x -= 13
            width, outline = glyphs[letter]
            parts.append(path(outline, BONE, extra=f'fill-rule="evenodd" transform="translate({x})"'))
            x += width + 2
        if word == 'Tushar':
            top = ''.join(parts)
            parts = []
    return (f'<g transform="translate(46 94) scale(1.24)">{top}</g>'
            f'<g transform="translate(45 229) scale(1.24)">{"".join(parts)}{dot(366, 87, 14, ORANGE)}</g>')


def terrain(rng, points, floor, shade, highlights, rough=8, step=6):
    """Jagged ridge with fragmentary, offset strata on its sunlit face."""
    ridge, hatch = [], []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for x in range(x0, x1, step):
            y = round(y0 + (y1-y0) * (x-x0)/(x1-x0) + rng.uniform(-rough, rough))
            ridge.append(f'{x} {y}')
            if y0 > y1 or rng.random() < .18:
                length = rng.randint(6, 46)
                hatch.append(f'M{x} {y}l{-length} {length+7} 12 -7Z')
    ridge.append('%s %s' % points[-1])
    return (path('M'+' '.join(ridge)+f'V{floor}H{points[0][0]}Z', shade)
            + path(''.join(hatch), highlights, extra='opacity=".65"'))


def dish():
    """Front rim, mesh, receiver and truss, rotated around the rim centre."""
    a = [f'<g transform="rotate(-31)">']
    a += [path('M-195 0Q-148 99 0 95Q145 99 195 0Z', INK, BONE, 2)]
    for x in range(-180, 181, 20):
        t = x/195
        a.append(path(f'M{x} 0L{int(.84*x)} {int(95-68*t*t)}L{x+14} 0', 'none', '#57777b', 2))
    a += [path('M-194 3Q0 142 194 3M-187 12Q0 146 187 12', 'none', INK, 6),
          '<ellipse rx="197" ry="49" fill="#123039" stroke="#061119" stroke-width="9"/>']
    for radius in range(22, 198, 19):
        y = 26*(1-(radius/197)**2)
        a.append(f'<ellipse cy="{y:.1f}" rx="{radius}" ry="{radius*.25:.1f}" fill="none" stroke="#689390" stroke-width="1.3"/>')
    for j in range(40):
        t = j*pi/20
        x, y = 197*cos(t), 49*sin(t)
        a.append(path(f'M0 26Q{x*.56:.1f} {26+y*.53:.1f} {x:.1f} {y:.1f}', 'none', '#accfc0', 1.1))
    a += ['<ellipse rx="197" ry="49" fill="none" stroke="#fff2d5" stroke-width="3"/>',
          path('M-163 25L-7-109H7L163 25M0-106L-33-45M0-106L22 49', 'none', INK, 7),
          path('M-164 21L-6-110H7L163 23M0-105L21 47', 'none', BONE, 2),
          path('M-10-121H10L16-95H-16ZM-6-141H6V-118H-6Z', INK, BONE, 2),
          path('M-15-111H15M-15-103H15M-18-96H18', 'none', INK, 4),
          dot(0, -141, 5, BONE), dot(0,-141,3,ORANGE), '</g>']
    stand = [
        path('M-41 225L27 77H60L126 226ZM-13 205H91L41 116Z', INK, extra='fill-rule="evenodd"'),
        path('M-20 206L72 172L4 139L53 111M101 206L10 172L82 142L30 107M36 102V228M53 102V228', 'none', INK, 7),
        path('M-38 220L30 75M-14 205L36 106M91 204L51 96M-21 205L71 172L3 139', 'none', BONE, 2),
        path('M-34 186H113V194H-34ZM-56 212H139V242H-56ZM15 73H71V119H15Z', INK),
        path('M-32 186V171H111V186M-23 177H107', 'none', INK, 2),
        path(''.join(f'M{x} 173V186' for x in range(-30,112,10)), 'none', INK, 2),
        dot(43,91,23,INK), dot(43,91,16,'#657573'),dot(43,91,11,INK),dot(43,91,4,ORANGE)]
    return ''.join(stand+a)


def sky(rng, w, h, amount):
    stars = []
    for _ in range(amount):
        x, y = rng.randrange(w), rng.randrange(h)
        if x < 560 and h > 200:
            continue
        stars.append(f'M{x} {y}h1')
    return path(''.join(stars), 'none', BONE, 1.6, 'opacity=".7"')


def hero(compact=False):
    r = Random(77)
    a = [sky(r,1080,360,260),
         dot(883,206,160,ORANGE),
         path('M629 336A256 256 0 0 1 1086 82M583 278Q804 -53 1069 35', 'none','#c8decb',1,'opacity=".45"'),
         path('M527 265Q818 -3 1106 78M581 350Q767 111 1116 77', 'none',BONE,1,'stroke-dasharray="4 6" opacity=".5"'),
         dot(987,44,5,BONE), star(684,66,11,BONE),star(1038,99,8,BONE),
         star(591,216,7,MINT), star(492,290,7,ORANGE)]
    # Thin striations break the disc into a sunset, behind the antenna.
    for y in range(240,370,8):
        a.append(path(f'M714 {y}H1045', 'none', NIGHT, (y-200)//24))
    a += [terrain(r,[(0,498),(312,480),(424,430),(499,390),(558,368),(582,385),(646,291),(720,332),(823,274),(927,351),(1031,240),(1080,282)],520,'#446967','#9fb4a3'),
          terrain(r,[(0,503),(322,491),(524,414),(681,335),(755,392),(858,343),(915,379),(1080,312)],520,'#193941','#527978',6),
          '<g transform="translate(805 214)">'+dish()+'</g>',
          terrain(r,[(0,476),(177,496),(288,481),(488,453),(567,457),(722,416),(810,422),(930,418),(1080,365)],520, INK, '#284047',5),
          wordmark(),
          label(49,57,'BACKEND / DEV TOOLS' if compact else 'BACKEND  /  DEVELOPER TOOLS',
                37 if compact else 23,MINT,mono=True,spacing=1.7),
          label(50,421 if compact else 416,'SUMMER 2027',41 if compact else 25,'#ff8954',mono=True),
          path('M50 449H342', 'none','#66847f',1.6),
          path('M50 449H98', 'none',ORANGE,4),
          path('M594 9L732 93','none',MINT,1.5, 'stroke-dasharray="2 7"'),
          star(609,18,10,BONE)]
    if not compact:
        a += [label(214,416,'/',25,MINT,mono=True), label(240,416,'INTERNSHIPS',25,BONE,mono=True)]
    for i in range(3):
        a.append(path('M609 18L731 93','none',BONE,4,
                      f'pathLength="100" stroke-linecap="round" stroke-dasharray="5 110" stroke-dashoffset="5" class="pulse p{i}"'))
    a.append(dot(732,93,4,ORANGE))
    return svg('Tushar Joshi — backend and developer tools, seeking Summer 2027 internships',1080,510,NIGHT,a,
               '@keyframes receive{0%{stroke-dashoffset:5}42%,100%{stroke-dashoffset:-100}}'
               '.pulse{animation:receive 3.8s linear infinite}.p1{animation-delay:.42s}.p2{animation-delay:.84s}')


def close():
    r = Random(28)
    return svg('The observatory at sunset',1080,147,NIGHT,[
        sky(r,1080,125,115),dot(364,104,71,ORANGE),star(750,38,8,BONE),star(180,24,5,BONE),
        path('M0 133Q333 -31 806 36T1110 10','none',BONE,1,'opacity=".55" stroke-dasharray="4 5"'),
        terrain(r,[(0,50),(111,103),(192,46),(275,105),(393,83),(475,102),(584,54),(645,76),(788,90),(928,62),(1080,71)],151,'#3c6566','#83a799',4),
        terrain(r,[(0,80),(107,64),(259,124),(341,109),(454,133),(654,89),(767,121),(943,94),(1080,28)],151,'#17373e','#497576',4),
        '<g transform="translate(840 58) scale(.235)">'+dish()+'</g>',
        terrain(r,[(0,86),(170,112),(335,137),(581,132),(815,104),(970,112),(1080,73)],155,INK,'#27343a',4)])
