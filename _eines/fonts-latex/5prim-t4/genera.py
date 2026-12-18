# Genera t4-fitxa-exercicis.tex i t4-fitxa-solucions.tex
# (5é de Primària, Unitat 4: Les figures geomètriques)
# Ús (des d'aquesta carpeta):  python3 genera.py && pdflatex t4-fitxa-exercicis.tex && pdflatex t4-fitxa-solucions.tex
# Versió en castellà: python3 genera-es.py (executa aquest fitxer amb FM_LANG=es; cada text és T(valencià, castellà))
# i compila t4-fitxa-exercicis-es.tex i t4-fitxa-solucions-es.tex.
#
# Cada exercici és (estrelles, TeX). El mateix TeX serveix per a les dues fitxes: les respostes van dins de
# \resp{amplada}{resposta}, \vf{V/F}, \marca{0/1} o \ifsol ... \else ... \fi, i a la fitxa d'exercicis es
# veuen buides. Els apartats segueixen els 9 punts dels apunts interactius (materials/5prim/geometria.html),
# amb el color de cada punt. Les simetries i les translacions es fan sobre quadrícula.
# Els càlculs es comproven amb CHK().
import os, math
ES = os.environ.get('FM_LANG') == 'es'   # genera-es.py l'executa amb FM_LANG=es
def T(va, es): return es if ES else va
HERE = os.path.dirname(os.path.abspath(__file__))
NCHK = [0]
def CHK(c, *info):
    NCHK[0] += 1
    assert c, info

# ---------------------------------------------------------------- utilitats TeX
def tasks(n, items, extra=''):
    return '\\begin{tasks}[%s](%d)\n' % (extra, n) + ''.join('  \\task %s\n' % i for i in items) + '\\end{tasks}'
def recorda(t): return '\\recorda{%s}' % t
def R(w, a): return '\\resp{%s}{%s}' % (w, a)
def centre(x): return '\\par\\smallskip{\\centering %s\\par}\\smallskip ' % x
def costat(txt, fig, w=0.52):
    """text a l'esquerra i figura a la dreta"""
    return ('\\par\\smallskip\\noindent\\begin{minipage}[c]{%.2f\\linewidth}%s\\end{minipage}\\hfill'
            '\\begin{minipage}[c]{%.2f\\linewidth}\\centering %s\\end{minipage}\\par' % (w, txt, 0.97 - w, fig))
def fila(*figs):
    return '\\par\\smallskip{\\centering ' + '\\hfill'.join(figs) + '\\par}\\smallskip '

# ---------------------------------------------------------------- geometria
def P(x, y): return (x, y)
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def nrm(a): return math.hypot(*a)
def unit(a): n = nrm(a); return (a[0] / n, a[1] / n)
def dist(a, b): return nrm(sub(a, b))
def pol(c, r, deg): return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))
def ang(v): return math.degrees(math.atan2(v[1], v[0]))
def C(p): return '(%.3f,%.3f)' % p
def rot(pts, deg, c=(0, 0)):
    a = math.radians(deg)
    return [(c[0] + (x - c[0]) * math.cos(a) - (y - c[1]) * math.sin(a), c[1] + (x - c[0]) * math.sin(a) + (y - c[1]) * math.cos(a)) for x, y in pts]
def norm0(pts):
    mx = min(p[0] for p in pts); my = min(p[1] for p in pts)
    return [(x - mx, y - my) for x, y in pts]
def angle_at(V, A, B):
    u, v = sub(A, V), sub(B, V)
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (nrm(u) * nrm(v))))

def tz(cmds, s=1, extra=''):
    return ('\\begin{tikzpicture}[x=%scm,y=%scm,baseline=(current bounding box.center),line join=round,line cap=round%s]\n' % (s, s, extra)
            + '\n'.join(cmds) + '\n\\end{tikzpicture}')

def ticks(A, B, n, s=1):
    d = unit(sub(B, A)); nn = (-d[1], d[0]); M = mul(add(A, B), .5); h = 0.12 / s; o = []
    for j in range(n):
        c = add(M, mul(d, (j - (n - 1) / 2) * 0.1 / s))
        o.append('\\draw[navy,line width=1.1pt] %s -- %s;' % (C(add(c, mul(nn, h))), C(sub(c, mul(nn, h)))))
    return o
def rmark(V, A, B, q=0.28, col='amb'):
    u = mul(unit(sub(A, V)), q); v = mul(unit(sub(B, V)), q)
    return ['\\filldraw[fill=%s!30,draw=%s,line width=.8pt] %s -- %s -- %s -- %s -- cycle;' % (col, col, C(V), C(add(V, u)), C(add(add(V, u), v)), C(add(V, v)))]
def amark(V, A, B, r=0.42, lab=None, col='amb', lr=None):
    a0, a1 = ang(sub(A, V)), ang(sub(B, V))
    d = (a1 - a0) % 360
    if d > 180: a0, a1, d = a1, a0, 360 - d
    o = ['\\filldraw[fill=%s!30,draw=%s,line width=.8pt] %s -- %s arc[start angle=%.2f,delta angle=%.2f,radius=%.3f] -- cycle;' % (col, col, C(V), C(pol(V, r, a0)), a0, d, r)]
    if lab: o.append('\\node[font=\\scriptsize\\bfseries,text=%s!70!black] at %s {%s};' % (col, C(pol(V, lr or r + 0.32, a0 + d / 2)), lab))
    return o
def poly(pts, fill='sc!18', draw='sc', lw='1.3pt', extra=''):
    return ['\\filldraw[fill=%s,draw=%s,line width=%s%s] %s -- cycle;' % (fill, draw, lw, extra, ' -- '.join(C(p) for p in pts))]
def dots(pts, col='navy', r='1.6pt'): return ['\\fill[%s] %s circle (%s);' % (col, C(p), r) for p in pts]
def lab(p, t, pos='', font='\\small'): return ['\\node[font=%s%s] at %s {%s};' % (font, (',' + pos) if pos else '', C(p), t)]

# ---- quadrícula (1 quadret = Q cm) ----
Q = 0.5
def grid(w, h): return ['\\draw[gridc,line width=.35pt,step=1] (0,0) grid (%d,%d);' % (w, h), '\\draw[gridc!70!navy,line width=.6pt,rounded corners=1pt] (0,0) rectangle (%d,%d);' % (w, h)]
def gpoly(pts, fill='sc!35', draw='sc!80!black', extra=''): return poly(pts, fill, draw, '1.3pt', extra) + dots(pts, 'sc!60!black', '1.8pt')
def spoly(pts): return poly(pts, 'solc!20', 'solc', '1.4pt') + dots(pts, 'solc', '1.8pt')
def axis(a, b): return ['\\draw[navy,line width=1.4pt,dash pattern=on 5pt off 3pt] %s -- %s;' % (C(a), C(b))]
def cells(rows, x0=0, y0=0, colors=None, sol_from=None):
    """rows: llista de cadenes (de dalt a baix); cada lletra és un color, '.' buit"""
    o = []; H = len(rows)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == '.': continue
            o.append('\\fill[%s] (%d,%d) rectangle ++(1,1);' % (colors[ch], x0 + i, y0 + H - 1 - j))
    return o
def area(w, h, inner=(), sol=(), txt=None):
    """requadre per a dibuixar (mida real, en cm). inner: sempre; sol: només a les solucions"""
    o = ['\\begin{scope}\\clip[rounded corners=3mm] (0,0) rectangle (%.2f,%.2f);' % (w, h),
         '\\draw[gridc!60,line width=.3pt,step=0.5] (0,0) grid (%.2f,%.2f);' % (w, h), '\\end{scope}',
         '\\draw[sc!70,line width=1pt,rounded corners=3mm] (0,0) rectangle (%.2f,%.2f);' % (w, h)]
    if txt: o.append('\\node[font=\\small\\bfseries,text=sc!80!black,fill=white,rounded corners=2pt,inner sep=2pt,anchor=north east] at (%.2f,%.2f) {%s};' % (w - 0.15, h - 0.15, txt))
    o += list(inner)
    if sol: o.append('\\ifsol\n' + '\n'.join(sol) + '\n\\fi')
    return tz(o, 1)

S_ = []  # [(color, títol, icona, [(estrelles, tex)])]

# =====================================================================
# 1. Triangles
# =====================================================================
def tri_draw(pts, tk=(), rt=(), ag=(), s=1):
    o = poly(pts)
    for i, j, n in tk: o += ticks(pts[i], pts[j], n, s)
    for v in rt: o += rmark(pts[v], pts[(v + 1) % 3], pts[(v + 2) % 3], 0.26)
    for v, l in ag: o += amark(pts[v], pts[(v + 1) % 3], pts[(v + 2) % 3], 0.4, l)
    return o
def tri_angles(al, be, base):
    """triangle amb base AB i angles al (A) i be (B)"""
    ga = 180 - al - be
    AC = base * math.sin(math.radians(be)) / math.sin(math.radians(ga))
    return [(0, 0), (base, 0), pol((0, 0), AC, al)]

T_eq = [(0, 0), (2.4, 0), (1.2, 2.078)]
T_iso = [(0, 0), (2.0, 0), (1.0, 2.6)]
T_esc = [(0, 0), (2.9, 0), (0.7, 1.8)]
T_iso2 = norm0(rot([(0, 0), (2.8, 0), (1.4, 1.1)], 28))
CHK(abs(dist(T_iso2[0], T_iso2[2]) - dist(T_iso2[1], T_iso2[2])) < 1e-9)
E1 = [tz(tri_draw(T_eq, [(0, 1, 1), (1, 2, 1), (2, 0, 1)])), tz(tri_draw(T_iso, [(1, 2, 1), (2, 0, 1)])), tz(tri_draw(T_esc)), tz(tri_draw(T_iso2, [(1, 2, 2), (2, 0, 2)]))]
T_ac = tri_angles(70, 60, 2.7); T_rt = tri_angles(90, 35, 2.2); T_ob = tri_angles(120, 25, 2.5)
E2 = [tz(tri_draw(T_ac, ag=[(0, '70°'), (1, '60°'), (2, '50°')])), tz(tri_draw(T_rt, rt=[0])), tz(tri_draw(T_ob, ag=[(0, '120°')]))]
E3 = [(50, 60), (90, 35), (110, 40), (60, 60)]
CHK([180 - a - b for a, b in E3] == [70, 55, 30, 60])
NA = lambda g: T('acutangle', 'acutángulo') if g < 90 else (T('rectangle', 'rectángulo') if g == 90 else T('obtusangle', 'obtusángulo'))
def mx(a, b): return max(a, b, 180 - a - b)
S_.append(('s1', T('Triangles', 'Triángulos'), '\\faShapes', [
 (1, T(r"Classifica aquests triangles segons els seus \textbf{costats}. Les marquetes indiquen els costats que són iguals.", r"Clasifica estos triángulos según sus \textbf{lados}. Las marquitas indican los lados que son iguales.")
     + tasks(4, [E1[i] + r'\\[4pt]' + R('2.6cm', n) for i, n in enumerate([T('equilàter', 'equilátero'), T('isòsceles', 'isósceles'), T('escalé', 'escaleno'), T('isòsceles', 'isósceles')])], 'label-align=left')),
 (1, T(r"Classifica aquests triangles segons els seus \textbf{angles}.", r"Clasifica estos triángulos según sus \textbf{ángulos}.")
     + tasks(3, [E2[i] + r'\\[4pt]' + R('3cm', n) for i, n in enumerate([T('acutangle', 'acutángulo'), T('rectangle', 'rectángulo'), T('obtusangle', 'obtusángulo')])])
     + recorda(T(r"Segons els angles, un triangle és \textbf{acutangle} (3 angles aguts), \textbf{rectangle} (1 angle recte) o \textbf{obtusangle} (1 angle obtús).", r"Según sus ángulos, un triángulo es \textbf{acutángulo} (3 ángulos agudos), \textbf{rectángulo} (1 ángulo recto) u \textbf{obtusángulo} (1 ángulo obtuso)."))),
 (2, T(r"Coneixem dos angles d'un triangle. Calcula el tercer angle i digues quina mena de triangle és segons els angles.", r"Conocemos dos ángulos de un triángulo. Calcula el tercer ángulo y di qué tipo de triángulo es según sus ángulos.")
     + tasks(2, [T(r"%d° i %d°\ \ $\rightarrow$\ \ %s\ \ %s", r"%d° y %d°\ \ $\rightarrow$\ \ %s\ \ %s") % (a, b, R('1.4cm', '%d°' % (180 - a - b)), R('2.6cm', NA(mx(a, b)))) for a, b in E3])
     + recorda(T(r"Els tres angles de qualsevol triangle sumen sempre \textbf{180°}.", r"Los tres ángulos de cualquier triángulo suman siempre \textbf{180°}."))),
 (2, T(r"Veritat (V) o mentida (M)?", r"¿Verdadero (V) o falso (F)?")
     + tasks(1, [T(r"\vf{V}\ \ Un triangle equilàter té els tres angles iguals.", r"\vf{V}\ \ Un triángulo equilátero tiene los tres ángulos iguales."), T(r"\vf{M}\ \ Un triangle pot tindre dos angles obtusos.", r"\vf{F}\ \ Un triángulo puede tener dos ángulos obtusos."),
                 T(r"\vf{V}\ \ Un triangle rectangle pot ser isòsceles.", r"\vf{V}\ \ Un triángulo rectángulo puede ser isósceles."), T(r"\vf{M}\ \ Un triangle escalé té dos costats iguals.", r"\vf{F}\ \ Un triángulo escaleno tiene dos lados iguales.")])),
 (3, T(r"Pot existir un triangle així? Si pot ser, dibuixa'l a mà alçada; si no, explica per què.", r"¿Puede existir un triángulo así? Si puede ser, dibújalo a mano alzada; si no, explica por qué.")
     + tasks(3, [T(r"equilàter i rectangle", r"equilátero y rectángulo"), T(r"isòsceles i obtusangle", r"isósceles y obtusángulo"), T(r"escalé i rectangle", r"escaleno y rectángulo")])
     + r"\ifsol\par" + tasks(3, [T(r"\solt{No: els 3 angles d'un equilàter fan 60°, cap no és recte.}", r"\solt{No: los 3 ángulos de un equilátero miden 60°, ninguno es recto.}"),
                                r"\solt{Sí.}\\[2pt]" + tz(poly([(0, 0), (2.6, 0), (1.3, 0.55)], 'solc!20', 'solc') + ticks((0, 0), (1.3, 0.55), 1) + ticks((2.6, 0), (1.3, 0.55), 1)),
                                r"\solt{Sí.}\\[2pt]" + tz(poly([(0, 0), (2.0, 0), (0, 1.5)], 'solc!20', 'solc') + rmark((0, 0), (1, 0), (0, 1), 0.24, 'solc'))])
     + r"\else\par\vspace{2.2cm}\fi"),
]))

# =====================================================================
# 2. Construïm triangles
# =====================================================================
def arcs_through(Cc, r, P_, sp=14):
    a = ang(sub(P_, Cc)); return '\\draw[solc!70,line width=.8pt] %s arc[start angle=%.2f,end angle=%.2f,radius=%.3f];' % (C(pol(Cc, r, a - sp)), a - sp, a + sp, r)
def tri_sol(A, B, Cp, labs='ABC', extra=()):
    o = ['\\draw[solc,line width=1.3pt,fill=solc!12] %s -- %s -- %s -- cycle;' % (C(A), C(B), C(Cp))] + list(extra) + dots([A, B, Cp], 'solc', '2pt')
    for p, l, d in zip([A, B, Cp], labs, ['below left', 'below right', 'above']): o += ['\\node[%s,font=\\small\\bfseries,text=solc] at %s {%s};' % (d, C(p), l)]
    return o
# 3 costats: 6, 5, 4
x = (25 - 16 + 36) / 12; y = math.sqrt(25 - x * x)
O6 = (5.5, 1.0); A6, B6, C6 = O6, add(O6, (6, 0)), add(O6, (x, y))
CHK(abs(dist(A6, C6) - 5) < 1e-9 and abs(dist(B6, C6) - 4) < 1e-9)
# 2 costats i l'angle: 6 i 4 amb 50°
O7 = (5.5, 1.0); A7, B7, C7 = O7, add(O7, (6, 0)), pol(O7, 4, 50)
c7 = dist(B7, C7); CHK(abs(c7 - 4.6) < 0.05)
# 1 costat i 2 angles: 7 cm, 40° i 60°
O8 = (5.0, 1.0); T8 = [add(O8, p) for p in tri_angles(40, 60, 7)]
CHK(abs(angle_at(T8[2], T8[0], T8[1]) - 80) < 1e-6)
def ok3(a, b, c): s = sorted([a, b, c]); return s[2] < s[0] + s[1]
E9 = [(3, 4, 5), (2, 3, 7), (5, 5, 5), (4, 4, 8)]
CHK([ok3(*t) for t in E9] == [True, False, True, False])
S_.append(('s2', T('Construïm triangles', 'Construimos triángulos'), '\\faDraftingCompass', [
 (1, T(r"Construeix amb el regle i el compàs un triangle amb costats de \textbf{6\,cm}, \textbf{5\,cm} i \textbf{4\,cm}.", r"Construye con la regla y el compás un triángulo con lados de \textbf{6\,cm}, \textbf{5\,cm} y \textbf{4\,cm}.")
     + recorda(T(r"Dibuixa el costat de 6\,cm. Obri el compàs 5\,cm, punxa en un extrem i fes un arc. Obri'l 4\,cm, punxa en l'altre extrem i fes un altre arc. On es tallen hi ha el tercer vèrtex.", r"Dibuja el lado de 6\,cm. Abre el compás 5\,cm, pincha en un extremo y traza un arco. Ábrelo 4\,cm, pincha en el otro extremo y traza otro arco. Donde se cortan está el tercer vértice."))
     + centre(area(17, 5.5, sol=tri_sol(A6, B6, C6, extra=[arcs_through(A6, 5, C6), arcs_through(B6, 4, C6)])))),
 (2, T(r"Construeix un triangle amb dos costats de \textbf{6\,cm} i \textbf{4\,cm} que formen un angle de \textbf{50°}. Fes servir el transportador. Després, mesura el tercer costat: ", r"Construye un triángulo con dos lados de \textbf{6\,cm} y \textbf{4\,cm} que formen un ángulo de \textbf{50°}. Usa el transportador. Después, mide el tercer lado: ") + R('2.2cm', T('uns 4,6 cm', 'unos 4,6 cm')) + '.'
     + centre(area(17, 5, sol=tri_sol(A7, B7, C7, extra=amark(A7, B7, C7, 0.6, '50°', 'solc'))))),
 (2, T(r"Construeix un triangle amb un costat de \textbf{7\,cm} i, als seus extrems, angles de \textbf{40°} i \textbf{60°}. Quant fa el tercer angle? ", r"Construye un triángulo con un lado de \textbf{7\,cm} y, en sus extremos, ángulos de \textbf{40°} y \textbf{60°}. ¿Cuánto mide el tercer ángulo? ") + R('1.6cm', '80°')
     + centre(area(17, 5.5, sol=tri_sol(*T8, extra=amark(T8[0], T8[1], T8[2], 0.6, '40°', 'solc') + amark(T8[1], T8[2], T8[0], 0.6, '60°', 'solc'))))),
 (3, T(r"Es pot construir un triangle amb aquestes mides? Encercla \textbf{Sí} o \textbf{No}.", r"¿Se puede construir un triángulo con estas medidas? Rodea \textbf{Sí} o \textbf{No}.")
     + tasks(2, [T(r"%d\,cm, %d\,cm i %d\,cm\ \ \ \sino{%d}", r"%d\,cm, %d\,cm y %d\,cm\ \ \ \sino{%d}") % (a, b, c, int(ok3(a, b, c))) for a, b, c in E9])
     + recorda(T(r"Només es pot construir si el costat més llarg és \textbf{més curt} que els altres dos junts.", r"Solo se puede construir si el lado más largo es \textbf{más corto} que los otros dos juntos."))
     + T(r"\ifsol\par\solt{b) 2 + 3 = 5, que és menys que 7.\quad d) 4 + 4 = 8: els arcs es toquen just damunt del costat i no hi ha triangle.}\fi", r"\ifsol\par\solt{b) 2 + 3 = 5, que es menos que 7.\quad d) 4 + 4 = 8: los arcos se tocan justo encima del lado y no hay triángulo.}\fi")),
]))

# =====================================================================
# 3. Quadrilàters
# =====================================================================
QS = [(T('quadrat', 'cuadrado'), [(0, 0), (3, 0), (3, 3), (0, 3)]), (T('rectangle', 'rectángulo'), [(0, 0), (5, 0), (5, 3), (0, 3)]), (T('rombe', 'rombo'), [(2, 0), (4, 2), (2, 4), (0, 2)]),
      ('romboide', [(0, 0), (4, 0), (5, 3), (1, 3)]), (T('trapezi rectangle', '{\\small trapecio rectángulo}'), [(0, 0), (5, 0), (3, 3), (0, 3)]), (T('trapezi isòsceles', '{\\small trapecio isósceles}'), [(0, 0), (6, 0), (4, 3), (2, 3)]),
      ('trapezoide', [(0, 0), (4, 1), (5, 4), (1, 3)])]
def qfig(pts, w=7, h=5):
    mx = max(p[0] for p in pts); my = max(p[1] for p in pts)
    o = (w - mx) // 2; v = (h - my) // 2
    return tz(grid(w, h) + gpoly([(px + o, py + v) for px, py in pts]), Q)
S_.append(('s3', T('Quadrilàters', 'Cuadriláteros'), '\\faVectorSquare', [
 (1, T(r"Escriu el nom de cada quadrilàter. Compta els quadrets per a saber si els costats són iguals o paral·lels.", r"Escribe el nombre de cada cuadrilátero. Cuenta los cuadraditos para saber si los lados son iguales o paralelos.")
     + tasks(4, [qfig(p) + r'\\[3pt]' + R('3.2cm', n) for n, p in QS], 'after-item-skip=8pt')),
 (1, T(r"Completa la taula.", r"Completa la tabla.")
     + centre(T(r'''\renewcommand{\arraystretch}{1.55}\begin{tabular}{|l|c|c|c|}\hline\rowcolor{sc!18}
 & \textbf{Parells de costats paral·lels} & \textbf{Com són els costats?} & \textbf{Angles rectes}\\\hline
\textbf{Quadrat} & \resp{1cm}{2} & \resp{3cm}{4 iguals} & \resp{1cm}{4}\\\hline
\textbf{Rectangle} & \resp{1cm}{2} & \resp{3cm}{iguals 2 a 2} & \resp{1cm}{4}\\\hline
\textbf{Rombe} & \resp{1cm}{2} & \resp{3cm}{4 iguals} & \resp{1cm}{0}\\\hline
\textbf{Romboide} & \resp{1cm}{2} & \resp{3cm}{iguals 2 a 2} & \resp{1cm}{0}\\\hline
\textbf{Trapezi} & \resp{1cm}{1} & \resp{3cm}{depén del trapezi} & \resp{1cm}{0 o 2}\\\hline
\end{tabular}''', r'''\renewcommand{\arraystretch}{1.55}\begin{tabular}{|l|c|c|c|}\hline\rowcolor{sc!18}
 & \textbf{Pares de lados paralelos} & \textbf{¿Cómo son los lados?} & \textbf{Ángulos rectos}\\\hline
\textbf{Cuadrado} & \resp{1cm}{2} & \resp{3cm}{4 iguales} & \resp{1cm}{4}\\\hline
\textbf{Rectángulo} & \resp{1cm}{2} & \resp{3cm}{iguales 2 a 2} & \resp{1cm}{4}\\\hline
\textbf{Rombo} & \resp{1cm}{2} & \resp{3cm}{4 iguales} & \resp{1cm}{0}\\\hline
\textbf{Romboide} & \resp{1cm}{2} & \resp{3cm}{iguales 2 a 2} & \resp{1cm}{0}\\\hline
\textbf{Trapecio} & \resp{1cm}{1} & \resp{3cm}{según el trapecio} & \resp{1cm}{0 o 2}\\\hline
\end{tabular}''')) + r'\par\vspace*{12pt}'),
 (2, T(r"Veritat (V) o mentida (M)?", r"¿Verdadero (V) o falso (F)?")
     + tasks(2, [T(r"\vf{V}\ \ Tots els quadrats són rombes.", r"\vf{V}\ \ Todos los cuadrados son rombos."), T(r"\vf{M}\ \ Un trapezi té 2 parells de costats paral·lels.", r"\vf{F}\ \ Un trapecio tiene 2 pares de lados paralelos."),
                 T(r"\vf{V}\ \ El rectangle té 4 angles rectes.", r"\vf{V}\ \ El rectángulo tiene 4 ángulos rectos."), T(r"\vf{M}\ \ El romboide té els 4 costats iguals.", r"\vf{F}\ \ El romboide tiene los 4 lados iguales."),
                 T(r"\vf{V}\ \ El quadrat és un paral·lelogram.", r"\vf{V}\ \ El cuadrado es un paralelogramo."), T(r"\vf{M}\ \ El trapezoide té 2 costats paral·lels.", r"\vf{F}\ \ El trapezoide tiene 2 lados paralelos.")])),
 (3, T(r"Dibuixa al quadriculat, unint punts de la quadrícula: \textbf{a)} un rectangle que no siga quadrat, \textbf{b)} un rombe, \textbf{c)} un trapezi isòsceles i \textbf{d)} un trapezoide.", r"Dibuja en la cuadrícula, uniendo puntos de la cuadrícula: \textbf{a)} un rectángulo que no sea cuadrado, \textbf{b)} un rombo, \textbf{c)} un trapecio isósceles y \textbf{d)} un trapezoide.")
     + centre(tz(grid(34, 8) + sum((lab((x, -0.9), '\\textbf{%s)}' % l) for x, l in zip((4, 12, 20.5, 30), 'abcd')), []) + ['\\ifsol'] + spoly([(1, 2), (7, 2), (7, 6), (1, 6)]) + spoly([(12, 1), (14, 4), (12, 7), (10, 4)]) + spoly([(17, 2), (24, 2), (22, 6), (19, 6)])
                 + spoly([(27, 1), (32, 2), (33, 7), (28, 5)]) + ['\\fi'], Q))),
]))

# =====================================================================
# 4. Construïm quadrats i rectangles
# =====================================================================
def pair(a1, a2, L=1.3):
    o = []
    for a, c in ((a1, (0, 0)), (a2, (0.25, 0.1))):
        p, q = pol(c, -L, a), pol(c, L, a)
        o.append('\\draw[navy,line width=1.2pt] %s -- %s;' % (C(p), C(q)))
    return o
PR = [(0, 90, True), (20, 75, False), (35, 125, True), (30, 30, False)]
def pairfig(a1, a2, perp):
    o = ['\\draw[navy,line width=1.2pt] %s -- %s;' % (C(pol((0, 0), -1.3, a1)), C(pol((0, 0), 1.3, a1)))]
    if a1 == a2: o.append('\\draw[navy,line width=1.2pt] %s -- %s;' % (C(add(pol((0, 0), -1.3, a1), pol((0, 0), .6, a1 + 90))), C(add(pol((0, 0), 1.3, a1), pol((0, 0), .6, a1 + 90)))))
    else: o.append('\\draw[navy,line width=1.2pt] %s -- %s;' % (C(pol((0, 0), -1.1, a2)), C(pol((0, 0), 1.1, a2))))
    if perp: o.append('\\ifsol ' + ' '.join(rmark((0, 0), pol((0, 0), 1, a1), pol((0, 0), 1, a2), 0.25, 'solc')) + ' \\fi')
    return tz(o + ['\\path (-1.4,-1.2) rectangle (1.4,1.2);'])
SQ = [(1.5, 0.9), (5.5, 0.9), (5.5, 4.9), (1.5, 4.9)]
RC = [(1.0, 0.9), (7.0, 0.9), (7.0, 3.9), (1.0, 3.9)]
RP = [(1.0, 0.8), (5.0, 0.8), (5.0, 3.8), (1.0, 3.8)]
CHK(2 * (4 + 3) == 14)
def qsol(pts, labs):
    o = ['\\draw[solc,line width=1.3pt,fill=solc!12] %s -- cycle;' % ' -- '.join(C(p) for p in pts)]
    for i in range(4): o += rmark(pts[i], pts[(i + 1) % 4], pts[(i + 3) % 4], 0.3, 'solc')
    for (p, t, d) in labs: o.append('\\node[%s,font=\\small\\bfseries,text=solc] at %s {%s};' % (d, C(p), t))
    return o
S_.append(('s4', T('Construïm quadrats i rectangles', 'Construimos cuadrados y rectángulos'), '\\faRulerCombined', [
 (1, T(r"Quines parelles de rectes són \textbf{perpendiculars} (es tallen fent un angle recte)? Marca-les amb una creu.", r"¿Qué parejas de rectas son \textbf{perpendiculares} (se cortan formando un ángulo recto)? Márcalas con una cruz.")
     + tasks(4, [pairfig(*p) + r'\\[2pt]\marca{%d}' % int(p[2]) for p in PR])),
 (2, T(r"Construeix amb el regle i l'escaire \textbf{a)} un quadrat de \textbf{4\,cm} de costat i \textbf{b)} un rectangle de \textbf{6\,cm} de llarg i \textbf{3\,cm} d'ample.", r"Construye con la regla y la escuadra \textbf{a)} un cuadrado de \textbf{4\,cm} de lado y \textbf{b)} un rectángulo de \textbf{6\,cm} de largo y \textbf{3\,cm} de ancho.")
     + recorda(T(r"Dibuixa la base. Posa l'escaire damunt de la base, amb l'angle recte en un extrem, i traça la perpendicular. Mesura-hi l'altre costat i repeteix-ho a l'altre extrem.", r"Dibuja la base. Pon la escuadra sobre la base, con el ángulo recto en un extremo, y traza la perpendicular. Mide en ella el otro lado y repítelo en el otro extremo."))
     + fila(area(7.0, 6.0, txt='a)', sol=qsol(SQ, [((3.5, 0.9), '4 cm', 'below')])), area(8.0, 6.0, txt='b)', sol=qsol(RC, [((4, 0.9), '6 cm', 'below'), ((7.0, 2.4), '3 cm', 'right')])))),
 (3, T(r"La Marta vol un rectangle que tinga una vora de \textbf{14\,cm} en total (el perímetre) i un costat de \textbf{4\,cm}. Quant ha de fer l'altre costat? ", r"Marta quiere un rectángulo que tenga un borde de \textbf{14\,cm} en total (el perímetro) y un lado de \textbf{4\,cm}. ¿Cuánto tiene que medir el otro lado? ") + R('1.6cm', '3 cm') + T(r" Construeix-lo.", r" Constrúyelo.")
     + r"\ifsol\par\solt{4 + 4 = 8; \ 14 − 8 = 6; \ 6 : 2 = 3 cm.}\fi"
     + centre(area(6.5, 4.5, sol=qsol(RP, [((3, 0.8), '4 cm', 'below'), ((5, 2.3), '3 cm', 'right')])))),
]))

# =====================================================================
# 5. Circumferència i cercle
# =====================================================================
def elem_fig():
    o = ['\\draw[s5,line width=1.6pt] (0,0) circle (1.9);', '\\draw[amb,line width=1.6pt] (0,0) -- %s;' % C(pol((0, 0), 1.9, 60)),
         '\\draw[blau,line width=1.6pt] %s -- %s;' % (C(pol((0, 0), 1.9, 180)), C(pol((0, 0), 1.9, 0))),
         '\\draw[verd,line width=1.6pt] %s -- %s;' % (C(pol((0, 0), 1.9, 205)), C(pol((0, 0), 1.9, 300))),
         '\\draw[lila,line width=3.2pt] %s arc[start angle=95,end angle=165,radius=1.9];' % C(pol((0, 0), 1.9, 95)),
         '\\fill[navy] (0,0) circle (2.2pt);']
    calls = [((0, 0), (-0.9, 0.9), 'a'), (pol((0, 0), 1.1, 60), (1.9, 1.9), 'b'), (pol((0, 0), 1.2, 0), (2.9, 0.5), 'c'), (pol((0, 0), 1.6, 250), (0.9, -2.6), 'd'), (pol((0, 0), 1.9, 130), (-2.2, 2.2), 'e')]
    for p, q, t in calls:
        o.append('\\draw[muted,line width=.6pt,-{Latex[length=4pt]}] %s -- %s;' % (C(q), C(add(p, mul(unit(sub(q, p)), 0.12)))))
        o.append('\\node[circle,fill=white,draw=muted,inner sep=1.5pt,font=\\small\\bfseries] at %s {%s};' % (C(q), t))
    return tz(o)
def obj(kind):
    o = []
    if kind == 'anell': o = ['\\draw[yellow!70!orange,line width=4pt] (0,0) circle (0.75);', '\\fill[cyan!60!blue] (0,0.78) circle (0.18);']
    elif kind == 'moneda': o = ['\\filldraw[fill=yellow!55!orange,draw=orange!80!black,line width=1.2pt] (0,0) circle (0.8);', '\\draw[orange!70!black,line width=.6pt] (0,0) circle (0.62);', '\\node[font=\\bfseries\\large,text=orange!50!black] at (0,0) {1};']
    elif kind == 'cercol': o = ['\\draw[magenta!80,line width=3pt] (0,0) circle (0.85);', '\\draw[white,line width=1pt,dash pattern=on 4pt off 6pt] (0,0) circle (0.85);']
    elif kind == 'pizza':
        o = ['\\filldraw[fill=orange!35,draw=orange!70!black,line width=1.2pt] (0,0) circle (0.85);', '\\fill[yellow!40] (0,0) circle (0.72);']
        o += ['\\fill[red!70] %s circle (0.13);' % C(pol((0, 0), r, a)) for r, a in [(0.4, 20), (0.45, 140), (0.35, 260), (0.15, 200), (0.55, 320), (0.5, 80)]]
    elif kind == 'galeta':
        o = ['\\filldraw[fill=brown!40,draw=brown!70!black,line width=1.2pt] (0,0) circle (0.8);']
        o += ['\\fill[brown!80!black] %s circle (0.08);' % C(pol((0, 0), r, a)) for r, a in [(0.4, 30), (0.5, 150), (0.3, 250), (0.1, 90), (0.55, 300), (0.25, 200)]]
    elif kind == 'roda':
        o = ['\\draw[gray!80!black,line width=2.5pt] (0,0) circle (0.85);']
        o += ['\\draw[gray,line width=.4pt] (0,0) -- %s;' % C(pol((0, 0), 0.83, a)) for a in range(0, 360, 30)]
        o += ['\\fill[gray!80!black] (0,0) circle (0.08);']
    return tz(o + ['\\path (-1,-1) rectangle (1,1);'])
OBJ = [('anell', T('circumferència', 'circunferencia')), ('moneda', T('cercle', 'círculo')), ('cercol', T('circumferència', 'circunferencia')), ('pizza', T('cercle', 'círculo')), ('galeta', T('cercle', 'círculo')), ('roda', T('circumferència', 'circunferencia'))]
TB = [(3, None), (5, None), (None, 8), (None, 14), (12, None), (None, 30)]
def rd(r, d):
    if r is None: CHK(d % 2 == 0); return (d // 2, d, 'r')
    return (r, 2 * r, 'd')
S_.append(('s5', T('Circumferència i cercle', 'Circunferencia y círculo'), '\\faCircle[regular]', [
 (1, T(r"Escriu el nom de cada element de la circumferència.", r"Escribe el nombre de cada elemento de la circunferencia.")
     + costat(tasks(1, [r"%s" % R('3.6cm', n) for n in T(['centre', 'radi', 'diàmetre', 'corda', 'arc'], ['centro', 'radio', 'diámetro', 'cuerda', 'arco'])], 'label-format=\\bfseries\\color{sc},after-item-skip=9pt'), elem_fig(), 0.45)),
 (1, T(r"S'assembla més a una \textbf{circumferència} (només la vora) o a un \textbf{cercle} (tota la superfície)?", r"¿Se parece más a una \textbf{circunferencia} (solo el borde) o a un \textbf{círculo} (toda la superficie)?")
     + tasks(6, [obj(k) + r'\\[2pt]{\small\textit{%s}\strut}\\[1pt]' % T({'anell': 'anell', 'moneda': 'moneda', 'cercol': 'cèrcol', 'pizza': 'pizza', 'galeta': 'galeta', 'roda': 'roda de bici'}, {'anell': 'anillo', 'moneda': 'moneda', 'cercol': 'aro', 'pizza': 'pizza', 'galeta': 'galleta', 'roda': 'rueda de bici'})[k] + R('2.2cm', '{\\footnotesize %s}' % n) for k, n in OBJ], 'label-width=1.1em,item-indent=1.2em,column-sep=2pt')),
 (2, T(r"Completa la taula.", r"Completa la tabla.")
     + centre(r'\renewcommand{\arraystretch}{1.6}\begin{tabular}{|l|' + 'c|' * len(TB) + T(r'}\hline\rowcolor{sc!18}\textbf{Radi} & ', r'}\hline\rowcolor{sc!18}\textbf{Radio} & ')
              + ' & '.join((r'%d\,cm' % rd(r, d)[0]) if r is not None else R('1.2cm', '%d cm' % rd(r, d)[0]) for r, d in TB) + T(r'\\\hline\textbf{Diàmetre} & ', r'\\\hline\textbf{Diámetro} & ')
              + ' & '.join((r'%d\,cm' % rd(r, d)[1]) if d is not None else R('1.2cm', '%d cm' % rd(r, d)[1]) for r, d in TB) + r'\\\hline\end{tabular}')
     + recorda(T(r"El \textbf{diàmetre} fa el doble que el radi: \ diàmetre = 2 × radi.", r"El \textbf{diámetro} mide el doble que el radio: \ diámetro = 2 × radio."))),
 (2, T(r"Mesura amb el regle el radi d'aquesta circumferència. Quant fa el diàmetre?", r"Mide con la regla el radio de esta circunferencia. ¿Cuánto mide el diámetro?")
     + costat(T(r"Radi: ", r"Radio: ") + R('2cm', '2,5 cm') + T(r"\\[12pt]Diàmetre: ", r"\\[12pt]Diámetro: ") + R('2cm', '5 cm'),
              tz(['\\draw[s5,line width=1.4pt] (0,0) circle (2.5);', '\\fill[navy] (0,0) circle (2pt);', '\\node[below left,font=\\small] at (0,0) {O};',
                  '\\ifsol\\draw[solc,line width=1.3pt] (0,0) -- (2.5,0);\\node[above,font=\\small\\bfseries,text=solc] at (1.25,0) {2,5 cm};\\fi']), 0.5)),
 (3, T(r"Pensa i respon.", r"Piensa y responde.")
     + tasks(1, [T(r"Una pizza fa 30\,cm de diàmetre. Quant fa el radi? ", r"Una pizza mide 30\,cm de diámetro. ¿Cuánto mide el radio? ") + R('2cm', '15 cm'),
                 T(r"Posem 4 monedes en fila, tocant-se. Cada moneda té 1\,cm de radi. Quant fa la fila? ", r"Ponemos 4 monedas en fila, tocándose. Cada moneda tiene 1\,cm de radio. ¿Cuánto mide la fila? ") + R('2cm', '8 cm'),
                 T(r"Quina és la corda més llarga d'una circumferència de 5\,cm de radi? Quant fa? ", r"¿Cuál es la cuerda más larga de una circunferencia de 5\,cm de radio? ¿Cuánto mide?\newline ") + R('3.6cm', T('{\\small el diàmetre, 10 cm}', '{\\small el diámetro, 10 cm}'))])
     + r"\ifsol\par" + centre(tz(['\\draw[solc,line width=1.1pt,fill=solc!12] (%d,0) circle (1);' % (2 * i + 1) for i in range(4)] + ['\\draw[solc,|-|,line width=.8pt] (0,-1.4) -- (8,-1.4) node[midway,below,font=\\small\\bfseries] {8 cm};'], 0.5)) + r"\fi"),
]))
CHK(30 // 2 == 15 and 4 * 2 * 1 == 8 and 2 * 5 == 10)

# =====================================================================
# 6. Com dibuixem una circumferència?
# =====================================================================
def circ_sol(c, r, extra=()): return ['\\draw[solc,line width=1.3pt] %s circle (%.2f);' % (C(c), r)] + list(extra)
OA = (3.5, 3.5); OB = (3.0, 3.5)
FL = (3.5, 3.5); FR = 2.5
def flower():
    o = ['\\draw[solc,line width=1.1pt] %s circle (%.2f);' % (C(FL), FR)]
    cols = ['pink', 'orange', 'yellow', 'green', 'cyan', 'violet']
    for k in range(6):
        Pk = pol(FL, FR, 90 + 60 * k)
        o.append('\\fill[%s!45] %s arc[start angle=%.1f,delta angle=60,radius=%.2f] arc[start angle=%.1f,delta angle=60,radius=%.2f];'
                 % (cols[k], C(FL), ang(sub(FL, pol(FL, FR, 90 + 60 * k + 60))), FR, ang(sub(Pk, pol(FL, FR, 90 + 60 * k - 60))), FR))
    for k in range(6):
        Pk = pol(FL, FR, 90 + 60 * k)
        a0 = 90 + 60 * k + 180 - 60
        o.append('\\draw[solc,line width=.9pt] %s arc[start angle=%.1f,delta angle=120,radius=%.2f];' % (C(pol(Pk, FR, a0)), a0, FR))
    return o
S_.append(('s6', T('Com dibuixem una circumferència?', '¿Cómo dibujamos una circunferencia?'), '\\faPencil*', [
 (1, T(r"Dibuixa amb el compàs, en cada requadre: \textbf{a)} una circumferència de centre O i \textbf{3\,cm} de radi; \textbf{b)} una circumferència de centre P i \textbf{5\,cm} de diàmetre.", r"Dibuja con el compás, en cada recuadro: \textbf{a)} una circunferencia de centro O y \textbf{3\,cm} de radio; \textbf{b)} una circunferencia de centro P y \textbf{5\,cm} de diámetro.")
     + recorda(T(r"Obri el compàs amb la mida del \textbf{radi}, punxa en el centre i fes una volta sencera. Si et donen el diàmetre, primer parteix-lo per 2.", r"Abre el compás con la medida del \textbf{radio}, pincha en el centro y da una vuelta entera. Si te dan el diámetro, primero divídelo entre 2."))
     + fila(area(7.0, 7.0, inner=dots([OA], 'navy', '2pt') + lab(add(OA, (-0.25, -0.25)), 'O'), txt='a)', sol=circ_sol(OA, 3, ['\\draw[solc,line width=1pt] %s -- %s node[midway,above,font=\\scriptsize\\bfseries] {3 cm};' % (C(OA), C(add(OA, (3, 0))))])),
            area(6.0, 7.0, inner=dots([OB], 'navy', '2pt') + lab(add(OB, (-0.25, -0.25)), 'P'), txt='b)', sol=circ_sol(OB, 2.5, ['\\draw[solc,line width=1pt] %s -- %s node[midway,above,font=\\scriptsize\\bfseries] {2,5 cm};' % (C(OB), C(add(OB, (2.5, 0))))])))
     + T(r"\ifsol\par\solt{b) El radi és la meitat del diàmetre: 5 : 2 = 2,5 cm.}\fi", r"\ifsol\par\solt{b) El radio es la mitad del diámetro: 5 : 2 = 2,5 cm.}\fi")),
 (2, T(r"Quant has d'obrir el compàs per a dibuixar una circumferència de \textbf{9\,cm} de diàmetre? ", r"¿Cuánto tienes que abrir el compás para dibujar una circunferencia de \textbf{9\,cm} de diámetro? ") + R('2cm', '4,5 cm')
     + T(r"\ \ I una de \textbf{12\,cm} de diàmetre? ", r"\ \ ¿Y una de \textbf{12\,cm} de diámetro? ") + R('2cm', '6 cm')),
 (2, T(r"Fes una \textbf{diana}: dibuixa tres circumferències amb el mateix centre O.", r"Haz una \textbf{diana}: dibuja tres circunferencias con el mismo centro O.")
     + costat(T(r'''\begin{enumerate}[leftmargin=1.4em,itemsep=2pt,label=\textbf{\arabic*.}]
\item Obri el compàs \textbf{1\,cm}, punxa en O i fes una volta.
\item Obri'l \textbf{2\,cm} i fes-ne una altra.
\item Obri'l \textbf{3\,cm} i fes l'última.
\item Pinta-la de colors!
\end{enumerate}\par\smallskip{\small Totes tenen el mateix centre: són \textbf{concèntriques}.}''', r'''\begin{enumerate}[leftmargin=1.4em,itemsep=2pt,label=\textbf{\arabic*.}]
\item Abre el compás \textbf{1\,cm}, pincha en O y da una vuelta.
\item Ábrelo \textbf{2\,cm} y haz otra.
\item Ábrelo \textbf{3\,cm} y haz la última.
\item ¡Píntala de colores!
\end{enumerate}\par\smallskip{\small Todas tienen el mismo centro: son \textbf{concéntricas}.}'''),
            area(7.0, 7.0, inner=dots([(3.5, 3.5)], 'navy', '2pt') + lab((3.25, 3.25), 'O'),
                 sol=['\\fill[red!40] (3.5,3.5) circle (3);', '\\fill[white] (3.5,3.5) circle (2);', '\\fill[red!40] (3.5,3.5) circle (1);'] + ['\\draw[solc,line width=1.2pt] (3.5,3.5) circle (%d);' % r for r in (1, 2, 3)]), 0.5)),
 (3, T(r"Fes una \textbf{flor de 6 pètals} seguint aquests passos:", r"Haz una \textbf{flor de 6 pétalos} siguiendo estos pasos:") + costat(T(r'''\begin{enumerate}[leftmargin=1.4em,itemsep=1pt,label=\textbf{\arabic*.}]
\item Dibuixa una circumferència de 2,5\,cm de radi.
\item Sense obrir ni tancar el compàs, punxa en un punt de la circumferència i fes un arc per dins.
\item Punxa on l'arc talla la circumferència i fes-ne un altre.
\item Repeteix-ho fins a tornar al principi.
\item Pinta els pètals!
\end{enumerate}''', r'''\begin{enumerate}[leftmargin=1.4em,itemsep=1pt,label=\textbf{\arabic*.}]
\item Dibuja una circunferencia de 2,5\,cm de radio.
\item Sin abrir ni cerrar el compás, pincha en un punto de la circunferencia y traza un arco por dentro.
\item Pincha donde el arco corta la circunferencia y traza otro.
\item Repítelo hasta volver al principio.
\item ¡Pinta los pétalos!
\end{enumerate}'''), area(7.0, 7.0, sol=flower()), 0.5)),
]))

# =====================================================================
# 7. Posicions relatives
# =====================================================================
def lines_fig():
    o = ['\\filldraw[fill=s7!12,draw=s7,line width=1.5pt] (0,0) circle (1.5);', '\\fill[navy] (0,0) circle (1.8pt);', '\\node[below left,font=\\small] at (0,0) {O};']
    L = [('r', (-3.2, 2.15), (3.2, 2.15)), ('s', (1.5, -2.2), (1.5, 2.6)), ('t', pol((0, 0.4), -3, -20), pol((0, 0.4), 3, -20)), ('u', (-3.4, -2.0), (-1.6, 2.6))]
    for n, a, b in L:
        o.append('\\draw[navy,line width=1.2pt] %s -- %s node[pos=1.04,font=\\small\\bfseries] {%s};' % (C(a), C(b), n))
    o.append('\\ifsol')
    o += dots([(1.5, 0)], 'red', '2.6pt')
    # t: recta que passa per (0,0.4) amb direcció -20°
    d = (math.cos(math.radians(-20)), math.sin(math.radians(-20))); p0 = (0, 0.4)
    bq = 2 * (p0[0] * d[0] + p0[1] * d[1]); cq = p0[0] ** 2 + p0[1] ** 2 - 1.5 ** 2; disc = math.sqrt(bq * bq - 4 * cq)
    o += dots([add(p0, mul(d, (-bq + sg * disc) / 2)) for sg in (1, -1)], 'red', '2.6pt')
    # u: comprova que és exterior
    a, b = (-3.4, -2.0), (-1.6, 2.6); dd = abs((b[0] - a[0]) * (a[1]) - (a[0]) * (b[1] - a[1])) / dist(a, b)
    CHK(dd > 1.5, dd)
    o.append('\\fi')
    return tz(o)
CC = [('sec', (0, 0), 0.8, (1.0, 0), 0.6), ('conc', (0, 0), 0.95, (0, 0), 0.5), ('ext', (-0.25, 0), 0.6, (1.35, 0), 0.5), ('tanI', (0, 0), 0.95, (0.45, 0), 0.5),
      ('tanE', (0, 0), 0.7, (1.2, 0), 0.5), ('int', (0, 0), 0.95, (-0.2, 0.15), 0.4)]
CN = T({'ext': 'exteriors', 'tanE': 'tangents exteriors', 'sec': 'secants', 'tanI': 'tangents interiors', 'int': 'interiors', 'conc': 'concèntriques'},
       {'ext': 'exteriores', 'tanE': 'tangentes exteriores', 'sec': 'secantes', 'tanI': 'tangentes interiores', 'int': 'interiores', 'conc': 'concéntricas'})
def classC(c1, r1, c2, r2):
    D = dist(c1, c2); e = 1e-6
    if abs(D - (r1 + r2)) < e: return 'tanE'
    if D > r1 + r2: return 'ext'
    if D < e: return 'conc'
    if abs(D - abs(r1 - r2)) < e: return 'tanI'
    if D < abs(r1 - r2): return 'int'
    return 'sec'
for k, c1, r1, c2, r2 in CC: CHK(classC(c1, r1, c2, r2) == k, k)
def ccfig(c1, r1, c2, r2):
    return tz(['\\filldraw[fill=s7!12,draw=s7,line width=1.3pt] %s circle (%.2f);' % (C(c1), r1), '\\filldraw[fill=blau!10,fill opacity=.8,draw=blau,line width=1.3pt] %s circle (%.2f);' % (C(c2), r2),
               '\\path (-1.1,-1.05) rectangle (2.0,1.05);'], 1)
E30 = [(5, 'tanE'), (8, 'ext'), (1, 'tanI'), (0, 'conc'), (4, 'sec')]
for D, k in E30: CHK(classC((0, 0), 3, (D, 0), 2) == k)
S_.append(('s7', T('Posicions relatives', 'Posiciones relativas'), '\\faGlobe', [
 (1, T(r"Com és cada recta respecte de la circumferència? Escriu \textit{exterior}, \textit{tangent} o \textit{secant} i quants punts tenen en comú.", r"¿Cómo es cada recta respecto a la circunferencia? Escribe \textit{exterior}, \textit{tangente} o \textit{secante} y cuántos puntos tienen en común.")
     + costat(T(r'\renewcommand{\arraystretch}{1.7}\begin{tabular}{|c|c|c|}\hline\rowcolor{sc!18}\textbf{Recta} & \textbf{Posició} & \textbf{Punts en comú}\\\hline', r'\renewcommand{\arraystretch}{1.7}\begin{tabular}{|c|c|c|}\hline\rowcolor{sc!18}\textbf{Recta} & \textbf{Posición} & \textbf{Puntos en común}\\\hline')
              + ''.join(r'\textbf{%s} & %s & %s\\\hline' % (n, R('2.4cm', p), R('1cm', str(k))) for n, p, k in [('r', 'exterior', 0), ('s', T('tangent', 'tangente'), 1), ('t', T('secant', 'secante'), 2), ('u', 'exterior', 0)]) + r'\end{tabular}',
              lines_fig(), 0.52)),
 (1, T(r"Com són aquestes parelles de circumferències?", r"¿Cómo son estas parejas de circunferencias?")
     + tasks(3, [ccfig(c1, r1, c2, r2) + r'\\[3pt]' + R('3.6cm', CN[k]) for k, c1, r1, c2, r2 in CC], 'after-item-skip=8pt')
     + recorda(T(r"\textbf{Exteriors}: no es toquen. \textbf{Tangents}: es toquen en 1 punt (per fora o per dins). \textbf{Secants}: es tallen en 2 punts. \textbf{Interiors}: una dins de l'altra sense tocar-se. \textbf{Concèntriques}: tenen el mateix centre.", r"\textbf{Exteriores}: no se tocan. \textbf{Tangentes}: se tocan en 1 punto (por fuera o por dentro). \textbf{Secantes}: se cortan en 2 puntos. \textbf{Interiores}: una dentro de la otra sin tocarse. \textbf{Concéntricas}: tienen el mismo centro."))),
 (2, T(r"Dibuixa amb el regle una recta \textbf{tangent} a la circumferència (en blau), una de \textbf{secant} (en roig) i una d'\textbf{exterior} (en verd).", r"Dibuja con la regla una recta \textbf{tangente} a la circunferencia (en azul), una \textbf{secante} (en rojo) y una \textbf{exterior} (en verde).")
     + centre(tz(['\\filldraw[fill=s7!12,draw=s7,line width=1.4pt] (0,0) circle (1.6);', '\\fill[navy] (0,0) circle (1.8pt);', '\\path (-3.3,-2.4) rectangle (3.3,2.4);',
                '\\ifsol', '\\draw[blue!80!black,line width=1.3pt] (-3,1.6) -- (3,1.6);', '\\fill[red] (0,1.6) circle (2.4pt);',
                '\\draw[red!80!black,line width=1.3pt] (-3,-1.6) -- (3,0.2);', '\\draw[green!50!black,line width=1.3pt] (-3.2,-2.3) -- (3.2,-2.0);', '\\fi']))),
 (2, T(r"Completa les frases.", r"Completa las frases.")
     + tasks(1, [T(r"Dues circumferències \textbf{secants} tenen ", r"Dos circunferencias \textbf{secantes} tienen ") + R('1cm', '2') + T(r" punts en comú.", r" puntos en común."), T(r"Dues circumferències \textbf{tangents} tenen ", r"Dos circunferencias \textbf{tangentes} tienen ") + R('1cm', '1') + T(r" punt en comú.", r" punto en común."),
                 T(r"Una recta \textbf{exterior} i una circumferència tenen ", r"Una recta \textbf{exterior} y una circunferencia tienen ") + R('1cm', '0') + T(r" punts en comú.", r" puntos en común."), T(r"Dues circumferències \textbf{concèntriques} tenen el mateix ", r"Dos circunferencias \textbf{concéntricas} tienen el mismo ") + R('2cm', T('centre', 'centro')) + '.'])),
 (3, T(r"Dues circumferències tenen radis de \textbf{3\,cm} i \textbf{2\,cm}. Com són si la distància entre els seus centres és…", r"Dos circunferencias tienen radios de \textbf{3\,cm} y \textbf{2\,cm}. ¿Cómo son si la distancia entre sus centros es de…")
     + tasks(3, [r"%d\,cm?\ \ %s" % (D, R('3.4cm', '{\\small %s}' % CN[k])) for D, k in E30])
     + T(r"\ifsol\par\solt{3 + 2 = 5: si els centres estan a 5 cm, es toquen per fora; a més de 5 cm, no es toquen. 3 − 2 = 1: a 1 cm, es toquen per dins; entre 1 i 5 cm, es tallen.}\else\par{\small\textit{Pista: fes un dibuix amb el compàs al quadern.}}\fi", r"\ifsol\par\solt{3 + 2 = 5: si los centros están a 5 cm, se tocan por fuera; a más de 5 cm, no se tocan. 3 − 2 = 1: a 1 cm, se tocan por dentro; entre 1 y 5 cm, se cortan.}\else\par{\small\textit{Pista: haz un dibujo con el compás en el cuaderno.}}\fi")),
]))

# =====================================================================
# 8. Simetries (sobre quadrícula)
# =====================================================================
def on_grid(pts, w, h): return all(0 <= x <= w and 0 <= y <= h for x, y in pts)
def refl_v(pts, x0): return [(2 * x0 - x, y) for x, y in pts]
def refl_h(pts, y0): return [(x, 2 * y0 - y) for x, y in pts]
def refl_d(pts): return [(y, x) for x, y in pts]
AX = [('a', [(3, 5), (5, 3), (4, 3), (4, 1), (2, 1), (2, 3), (1, 3)], ((3, 0), (3, 6)), True),
      ('b', [(1, 1), (5, 1), (5, 2), (2, 2), (2, 5), (1, 5)], ((3, 0), (3, 6)), False),
      ('c', [(1, 3), (3, 5), (5, 3), (3, 1)], ((0, 3), (6, 3)), True),
      ('d', [(1, 1), (4, 1), (5, 4), (2, 4)], ((3, 0), (3, 6)), False),
      ('e', [(1, 1), (5, 2), (2, 5)], ((0, 0), (6, 6)), True)]
def is_sym(pts, ax):
    (a, b) = ax
    if a[0] == b[0]: im = refl_v(pts, a[0])
    elif a[1] == b[1]: im = refl_h(pts, a[1])
    else: im = refl_d(pts)
    return sorted(im) == sorted(pts)
for n, p, ax, s in AX: CHK(is_sym(p, ax) == s, n)
HEART = ['.RRR.', 'RRRRR', 'RRRRR', 'RRRRR', '.RRRR', '..RRR', '...RR', '....R']
ROCKET = ['...R', '..RR', '..BB', '..GB', '..GG', '.RGG', 'RRGG', 'R.YY', '...Y']
COLS = {'R': 'red!65', 'B': 'cyan!55', 'G': 'gray!45', 'Y': 'yellow!80!orange'}
def mirror_rows(rows): return [r + r[::-1] for r in rows]
def paint(rows, w, h, x0, y0):
    full = mirror_rows(rows); hw = len(rows[0])
    o = grid(w, h) + cells(rows, x0, y0, COLS)
    o.append('\\ifsol')
    o += cells([r[hw:] for r in full], x0 + hw, y0, COLS)
    o.append('\\fi')
    o += ['\\draw[gridc,line width=.35pt,step=1] (0,0) grid (%d,%d);' % (w, h)] + axis((x0 + hw, -0.4), (x0 + hw, h + 0.4))
    return tz(o, Q)
SH1 = [(1, 1), (5, 2), (5, 5), (3, 7), (2, 4)]
BOAT = [(2, 5), (11, 5), (9, 7), (4, 7)]
DI = [(1, 4), (1, 7), (3, 7), (4, 5)]
def simple(pts):
    """el polígon no es talla a si mateix"""
    E = [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    for i in range(len(E)):
        for j in range(i + 2, len(E)):
            if i == 0 and j == len(E) - 1: continue
            (p1, p2), (q1, q2) = E[i], E[j]
            d1, d2, d3, d4 = cr(p1, p2, q1), cr(p1, p2, q2), cr(q1, q2, p1), cr(q1, q2, p2)
            if d1 == d2 == d3 == d4 == 0:  # alineats: es solapen?
                k = 0 if p1[0] != p2[0] else 1
                if max(min(p1[k], p2[k]), min(q1[k], q2[k])) <= min(max(p1[k], p2[k]), max(q1[k], q2[k])): return False
            elif d1 * d2 <= 0 and d3 * d4 <= 0: return False
    return True
EN1 = [(2, 1), (6, 1), (6, 3), (4, 3), (4, 5), (6, 5), (6, 8), (3, 8), (3, 6), (1, 6), (1, 4), (2, 4)]
EN2 = [(2, 1), (7, 1), (7, 3), (5, 3), (5, 5), (7, 5), (7, 8), (4, 8), (1, 5), (3, 4)]
CHK(simple(EN1) and simple(EN2) and on_grid(EN1 + refl_v(EN1, 7), 14, 9) and on_grid(EN2 + refl_v(EN2, 7), 14, 9))
CHK(all(y > x for x, y in DI))
SHAPES = [(T('quadrat', 'cuadrado'), [(0, 0), (2, 0), (2, 2), (0, 2)], [((-0.4, 1), (2.4, 1)), ((1, -0.4), (1, 2.4)), ((-0.3, -0.3), (2.3, 2.3)), ((-0.3, 2.3), (2.3, -0.3))], '4'),
          (T('rectangle', 'rectángulo'), [(0, 0), (3, 0), (3, 1.8), (0, 1.8)], [((-0.4, 0.9), (3.4, 0.9)), ((1.5, -0.4), (1.5, 2.2))], '2'),
          (T('triangle equilàter', 'triángulo equilátero'), [(0, 0), (2.4, 0), (1.2, 2.078)], [((1.2, -0.4), (1.2, 2.4))] + [(pol(p, -0.45, a), pol(p, 2.25, a)) for p, a in [((0, 0), 30), ((2.4, 0), 150)]], '3'),
          (T('triangle isòsceles', 'triángulo isósceles'), [(0, 0), (2, 0), (1, 2.5)], [((1, -0.4), (1, 2.8))], '1'),
          ('romboide', [(0, 0), (2.4, 0), (3.2, 1.6), (0.8, 1.6)], [], '0'),
          (T('cercle', 'círculo'), None, None, T('infinits', 'infinitos'))]
def shape_fig(pts, axes):
    if pts is None:
        o = ['\\filldraw[fill=sc!25,draw=sc!80!black,line width=1.3pt] (1.1,1.1) circle (1.05);', '\\ifsol']
        o += ['\\draw[solc,line width=.9pt,dash pattern=on 3pt off 2pt] %s -- %s;' % (C(pol((1.1, 1.1), -1.35, a)), C(pol((1.1, 1.1), 1.35, a))) for a in range(0, 180, 30)]
        return tz(o + ['\\fi', '\\path (-0.75,-0.55) rectangle (3.15,2.85);'])
    o = poly(pts, 'sc!25', 'sc!80!black') + ['\\ifsol'] + ['\\draw[solc,line width=1.1pt,dash pattern=on 4pt off 2pt] %s -- %s;' % (C(a), C(b)) for a, b in axes] + ['\\fi']
    return tz(o + ['\\path (-0.5,-0.5) rectangle (3.4,2.9);'])
S_.append(('s8', T('Simetries', 'Simetrías'), '\\faArrowsAltH', [
 (1, T(r"En quines figures la línia de punts és un \textbf{eix de simetria}? Marca-les amb una creu.", r"¿En qué figuras la línea de puntos es un \textbf{eje de simetría}? Márcalas con una cruz.")
     + tasks(5, [tz(grid(6, 6) + gpoly(p) + axis(*ax), 0.42) + r'\\[3pt]\marca{%d}' % int(s) for n, p, ax, s in AX], 'label-width=1.1em,item-indent=1.2em')
     + recorda(T(r"Una figura és \textbf{simètrica} si, doblegant-la per l'eix, les dues meitats encaixen. Cada punt i el seu simètric estan a la \textbf{mateixa distància} de l'eix.", r"Una figura es \textbf{simétrica} si, al doblarla por el eje, las dos mitades encajan. Cada punto y su simétrico están a la \textbf{misma distancia} del eje."))),
 (2, T(r"Pinta els quadrets que falten perquè els dibuixos siguen simètrics respecte de l'eix.", r"Pinta los cuadraditos que faltan para que los dibujos sean simétricos respecto al eje.")
     + fila(paint(HEART, 14, 10, 2, 1), paint(ROCKET, 12, 11, 2, 1))),
 (2, T(r"Dibuixa la figura simètrica respecte de l'eix. Compta els quadrets des de cada punt fins a l'eix.", r"Dibuja la figura simétrica respecto al eje. Cuenta los cuadraditos desde cada punto hasta el eje.")
     + fila(tz(grid(14, 9) + gpoly(SH1) + axis((7, -0.4), (7, 9.4)) + ['\\ifsol'] + spoly(refl_v(SH1, 7)) + ['\\fi'], Q),
            tz(grid(14, 9) + gpoly([(x, y - 1) for x, y in BOAT]) + axis((-0.4, 4), (14.4, 4)) + ['\\ifsol'] + spoly(refl_h([(x, y - 1) for x, y in BOAT], 4)) + ['\\fi'], Q))),
 (3, T(r"Dibuixa la figura simètrica respecte de l'eix. Fixa't bé en les \textbf{entrades} i les \textbf{eixides} de cada figura: vés punt a punt!", r"Dibuja la figura simétrica respecto al eje. Fíjate bien en las \textbf{entradas} y las \textbf{salidas} de cada figura: ¡ve punto a punto!")
     + fila(*[tz(grid(14, 9) + gpoly(F) + axis((7, -0.4), (7, 9.4)) + ['\\ifsol'] + spoly(refl_v(F, 7)) + ['\\fi'], Q) for F in (EN1, EN2)])),
 (3, T(r"Dibuixa tots els \textbf{eixos de simetria} de cada figura i escriu quants en té.", r"Dibuja todos los \textbf{ejes de simetría} de cada figura y escribe cuántos tiene.")
     + tasks(3, [shape_fig(p, a) + r'\\[2pt]{\small %s:}\ ' % n + R('1.6cm', k) for n, p, a, k in SHAPES], 'after-item-skip=10pt')),
 (3, T(r"Ara l'eix és \textbf{inclinat}. Dibuixa la figura simètrica.", r"Ahora el eje está \textbf{inclinado}. Dibuja la figura simétrica.") + costat(T(r"{\small\textit{Pista: compta els quadrets en diagonal fins a l'eix, o gira el full perquè l'eix quede vertical.}}", r"{\small\textit{Pista: cuenta los cuadraditos en diagonal hasta el eje, o gira la hoja para que el eje quede vertical.}}"),
            tz(grid(9, 9) + gpoly(DI) + axis((-0.3, -0.3), (9.3, 9.3)) + ['\\ifsol'] + spoly(refl_d(DI)) + ['\\fi'], Q), 0.5)),
]))

# =====================================================================
# 9. Translacions (sobre quadrícula)
# =====================================================================
def tr(pts, v): return [(x + v[0], y + v[1]) for x, y in pts]
def moure(dx, dy):
    p = []
    if ES:
        if dx: p.append('%d cuadraditos a la %s' % (abs(dx), 'derecha' if dx > 0 else 'izquierda'))
        if dy: p.append('%d%s %s' % (abs(dy), '' if dx else ' cuadraditos', 'hacia arriba' if dy > 0 else 'hacia abajo'))
        return ' y '.join(p)
    if dx: p.append('%d quadrets a la %s' % (abs(dx), 'dreta' if dx > 0 else 'esquerra'))
    if dy: p.append('%d%s %s' % (abs(dy), '' if dx else ' quadrets', 'amunt' if dy > 0 else 'avall'))
    return ' i '.join(p)
def nlab(p, t, col='navy'): return ['\\node[font=\\small\\bfseries,text=%s] at %s {%s};' % (col, C(p), t)]
F36a = [(1, 5), (4, 5), (1, 7)]; V36a = (9, -4)
F36b = [(11, 4), (13, 4), (13, 6), (12, 7), (11, 6)]; V36b = (-6, -3)
F37a = [(1, 1), (3, 1), (3, 3), (2, 4), (1, 3)]; V37a = (6, 0)
F37b = [(1, 7), (4, 7), (2, 9)]; V37b = (4, -5)
F38 = [(1, 1), (3, 1), (4, 3), (2, 4)]; V38 = (9, 2)
F39 = [(2, 3), (4, 3), (2, 5)]; V1, V2 = (5, 2), (-3, -4)
MOT = [(0, 0), (2, 0), (2, 2), (1, 3), (0, 2)]
PEIX = [(0, 3), (2, 5), (4, 5), (5, 4), (6, 5), (6, 1), (5, 2), (4, 1), (2, 1)]
CHK(simple(PEIX) and on_grid(tr(PEIX, (22, 0)), 34, 6))
CHK(on_grid(tr(F36a, V36a), 16, 9) and on_grid(tr(F36b, V36b), 16, 9) and on_grid(tr(F37a, V37a), 12, 6) and on_grid(tr(F37b, V37b), 12, 10)
    and on_grid(tr(F38, V38), 16, 9) and on_grid(tr(F39, V1), 16, 10) and on_grid(tr(tr(F39, V1), V2), 16, 10))
CHK(add(V1, V2) == (2, -2))
def arrow(a, b, col='amb'): return ['\\draw[%s,line width=2.2pt,-{Latex[length=7pt,width=7pt]}] %s -- %s;' % (col, C(a), C(b))]
S_.append(('s9', T('Translacions', 'Traslaciones'), '\\faLongArrowAltRight', [
 (1, T(r"Quin moviment ha fet cada figura per a passar de la posició 1 a la 2?", r"¿Qué movimiento ha hecho cada figura para pasar de la posición 1 a la 2?")
     + centre(tz(grid(16, 9) + gpoly(F36a) + nlab(add(F36a[0], (0.9, 0.6)), '1') + gpoly(tr(F36a, V36a), 'sc!15', 'sc!80!black', ',dashed') + nlab(add(tr(F36a, V36a)[0], (0.9, 0.6)), '2')
                 + poly(F36b, 'blau!25', 'blau') + nlab(add(F36b[0], (1, 1)), '1', 'blau') + poly(tr(F36b, V36b), 'blau!10', 'blau', '1.3pt', ',dashed') + nlab(add(tr(F36b, V36b)[0], (1, 1)), '2', 'blau'), Q))
     + tasks(1, [T(r"El triangle s'ha mogut ", r"El triángulo se ha movido ") + R('7.5cm', moure(*V36a)) + '.', T(r"La casa blava s'ha mogut ", r"La casa azul se ha movido ") + R('7.5cm', moure(*V36b)) + '.'])),
 (2, T(r"Trasllada cada figura com t'indica el missatge.", r"Traslada cada figura como te indica el mensaje.")
     + fila(r'\begin{tabular}[t]{c}\textbf{a)} ' + moure(*V37a) + r'\\[2pt]' + tz(grid(12, 6) + gpoly(F37a) + ['\\ifsol'] + spoly(tr(F37a, V37a)) + ['\\fi'], Q) + r'\end{tabular}',
            r'\begin{tabular}[t]{c}\textbf{b)} ' + moure(*V37b) + r'\\[2pt]' + tz(grid(12, 10) + gpoly(F37b) + ['\\ifsol'] + spoly(tr(F37b, V37b)) + ['\\fi'], Q) + r'\end{tabular}')
     + recorda(T(r"En una \textbf{translació} la figura \textbf{llisca}: no gira ni es capgira. Tots els punts es mouen igual. Mou-los un a un i després uneix-los.", r"En una \textbf{traslación} la figura \textbf{se desliza}: no gira ni se da la vuelta. Todos los puntos se mueven igual. Muévelos uno a uno y después únelos."))),
 (2, T(r"Trasllada la figura seguint la \textbf{fletxa}. ", r"Traslada la figura siguiendo la \textbf{flecha}. ") 
     + centre(tz(grid(16, 9) + gpoly(F38) + arrow((4, 6), add((4, 6), V38)) + ['\\ifsol'] + spoly(tr(F38, V38)) + ['\\fi'], Q))
     + T(r"Quin moviment marca la fletxa? ", r"¿Qué movimiento marca la flecha? ") + R('7cm', moure(*V38))),
 (2, T(r"Continua la \textbf{sanefa}: cada figura és la d'abans moguda 4 quadrets a la dreta.", r"Continúa la \textbf{cenefa}: cada figura es la anterior movida 4 cuadraditos a la derecha.")
     + centre(tz(grid(34, 5) + sum((gpoly(tr(MOT, (1 + 4 * k, 1))) for k in range(2)), []) + ['\\ifsol'] + sum((spoly(tr(MOT, (1 + 4 * k, 1))) for k in range(2, 8)), []) + ['\\fi'], Q))),
 (3, T(r"Continua aquesta altra sanefa: cada peix és l'anterior mogut \textbf{7 quadrets a la dreta}. Compte amb les \textbf{entrades} i les \textbf{eixides}!", r"Continúa esta otra cenefa: cada pez es el anterior movido \textbf{7 cuadraditos a la derecha}. ¡Cuidado con las \textbf{entradas} y las \textbf{salidas}!")
     + centre(tz(grid(34, 6) + sum((gpoly(tr(PEIX, (1 + 7 * k, 0))) for k in range(2)), []) + ['\\ifsol'] + sum((spoly(tr(PEIX, (1 + 7 * k, 0))) for k in range(2, 4)), []) + ['\\fi'], Q))),
 (3, T(r"Fes dues translacions seguides: primer mou el triangle \textbf{5 quadrets a la dreta i 2 amunt}; després mou el nou triangle \textbf{3 quadrets a l'esquerra i 4 avall}.", r"Haz dos traslaciones seguidas: primero mueve el triángulo \textbf{5 cuadraditos a la derecha y 2 hacia arriba}; después mueve el nuevo triángulo \textbf{3 cuadraditos a la izquierda y 4 hacia abajo}.")
     + costat(T(r"Quin moviment porta directament del primer triangle a l'últim?\\[8pt]", r"¿Qué movimiento lleva directamente del primer triángulo al último?\\[8pt]") + R('6cm', moure(*add(V1, V2))),
              tz(grid(16, 10) + gpoly(F39) + ['\\ifsol'] + spoly(tr(F39, V1)) + poly(tr(tr(F39, V1), V2), 'solc!40', 'solc', '1.4pt') + arrow(F39[0], tr(tr(F39, V1), V2)[0], 'solc') + ['\\fi'], Q), T(0.42, 0.5))),
]))

# =====================================================================
COLS_SEC = {'s1': 'EC4899', 's2': '8B5CF6', 's3': '0EA5E9', 's4': '14B8A6', 's5': 'EF4444', 's6': '6366F1', 's7': 'CA8A04', 's8': 'F97316', 's9': '22C55E'}
TIT = T("Les figures geomètriques", "Las figuras geométricas")
CURS = T("5é de Primària", r"5\textsuperscript{o} de Primaria")

def preamble(sol):
    t = T('Solucions de la fitxa', 'Soluciones de la ficha') if sol else T("Fitxa d'exercicis", 'Ficha de ejercicios')
    meta = T(r'''\usepackage[hidelinks,pdftitle={%s de la unitat 4: %s. 5é de Primària},pdfsubject={Matemàtiques 5é de Primària},pdfkeywords={triangles, quadrilàters, regle i compàs, circumferència, cercle, radi, diàmetre, corda, arc, posicions relatives, tangent, secant, simetria, translació}]{hyperref}''',
             r'''\usepackage[hidelinks]{hyperref}
\AtBeginDocument{\hypersetup{pdftitle={%s de la unidad 4: %s. 5º de Primaria},pdfsubject={Matemáticas 5º de Primaria},pdfkeywords={triángulos, cuadriláteros, regla y compás, circunferencia, círculo, radio, diámetro, cuerda, arco, posiciones relativas, tangente, secante, simetría, traslación}}}''') % (t, TIT)
    return r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
''' + T(r'\usepackage[catalan]{babel}', r'\usepackage[spanish,es-minimal,es-noshorthands]{babel}') + r'''
\usepackage[lining]{nunito}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{textcomp}
\DeclareUnicodeCharacter{2212}{\textminus}
\usepackage[a4paper,top=2.2cm,bottom=2.1cm,left=1.7cm,right=1.7cm,headheight=1.3cm,headsep=0.4cm,footskip=1cm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage[table]{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\usepackage{fontawesome5}
\usepackage{ccicons}
\usepackage{fancyhdr}
\usepackage{tasks}
\usepackage{enumitem}
\usepackage{needspace}
\usepackage[most]{tcolorbox}
\usepackage{array}
''' + meta + r'''

\definecolor{navy}{HTML}{1B2748}
\definecolor{muted}{HTML}{5D6685}
\definecolor{soft}{HTML}{FDF2F8}
\definecolor{gridc}{HTML}{9CC7EA}
\definecolor{solc}{HTML}{1D4ED8}
\definecolor{amb}{HTML}{F59E0B}
\definecolor{blau}{HTML}{2563EB}
\definecolor{verd}{HTML}{16A34A}
\definecolor{lila}{HTML}{9333EA}
''' + ''.join('\\definecolor{%s}{HTML}{%s}\n' % kv for kv in COLS_SEC.items()) + r'''\colorlet{sc}{s1}

\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\linespread{1.1}
\settasks{label=\alph*), label-format=\bfseries\color{sc}, label-width=1.3em, item-indent=1.8em, column-sep=0.6em, after-item-skip=6pt, before-skip=4pt, after-skip=4pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[C]{\small\color{muted}''' + t + T(' · Unitat 4 · ', ' · Unidad 4 · ') + CURS + r'''}
\fancyfoot[L]{\scriptsize\color{muted}\href{https://creativecommons.org/licenses/by-nc-sa/4.0/''' + T('deed.ca', 'deed.es') + r'''}{\ccbyncsa}\ \ CC BY-NC-SA 4.0 · fentmates.org}
\fancyfoot[R]{\small\color{muted}\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\newcommand{\seccio}[2]{}
\newcommand{\estrelles}[1]{}

\def\fmneed{16}
\input{../comu/fentmates.tex}
\fmcurs{5prim}
% primera pàgina: només el logo de la Generalitat al peu (aquesta fitxa no és d'un centre concret)
\fancypagestyle{primera}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}
  \fancyfoot[L]{\raisebox{-0.32\height}{\includegraphics[height=0.78cm]{logo-gva.png}}}
  \fancyfoot[R]{\scriptsize\color{muted}\href{https://creativecommons.org/licenses/by-nc-sa/4.0/''' + T('deed.ca', 'deed.es') + r'''}{\ccbyncsa}\ \ CC BY-NC-SA 4.0 · fentmates.org\qquad\small\thepage}}

% ---------- apartats amb el color de cada punt dels apunts ----------
\renewcommand{\seccio}[4]{\colorlet{sc}{#1}%
  \begin{tcolorbox}[colback=#1,colframe=#1,coltext=white,arc=3mm,boxrule=0pt,left=2.5mm,right=3mm,top=1.6mm,bottom=1.6mm]
  \tikz[baseline=(n.base)]\node[circle,fill=white,text=#1,font=\large\bfseries,inner sep=1.5pt,minimum size=1.7em](n){#2};\ \ {\Large\bfseries #3}\hfill{\Large #4}
  \end{tcolorbox}\par\vspace{4pt}}
% cada exercici va sencer en una caixa: no es parteix mai entre dues pàgines
\newenvironment{exbloc}{\par\medskip\noindent\vbox\bgroup\hsize\linewidth\parskip4pt\relax}{\par\egroup\par}
\renewcommand{\estrelles}[1]{{\color{sc}\ifcase#1\or\faStar\faStar[regular]\faStar[regular]\or\faStar\faStar\faStar[regular]\or\faStar\faStar\faStar\fi}}
\newcounter{exer}
\newcommand{\ex}[1]{\stepcounter{exer}\noindent
  \tikz[baseline=(b.base)]\node[fill=sc,text=white,rounded corners=3pt,font=\bfseries,inner sep=3pt,minimum width=1.7em](b){\theexer};\ \ {\small\estrelles{#1}}\ \ }
\newcommand{\recorda}[1]{\par\smallskip\begin{tcolorbox}[colback=sc!7,colframe=sc!55,arc=2.5mm,boxrule=0.6pt,left=2.5mm,right=2.5mm,top=1mm,bottom=1mm]\small{\color{sc}\faLightbulb[regular]}\ \textbf{''' + T('Recorda', 'Recuerda') + r''':}\ #1\end{tcolorbox}}

% ---------- respostes ----------
\newif\ifsol
\newcommand{\mano}{\fontfamily{ComicNeue-TLF}\fontseries{b}\selectfont}
\newlength{\fmw}
\newcommand{\resp}[2]{\ifsol\settowidth{\fmw}{\mano #2}\ifdim\fmw<#1\setlength{\fmw}{#1}\else\addtolength{\fmw}{3mm}\fi\underline{\makebox[\fmw][c]{\mano\color{solc}#2}}\else\underline{\makebox[#1]{\rule{0pt}{1.2em}}}\fi}
\newcommand{\solt}[1]{{\mano\color{solc}#1}}
\newcommand{\caixa}[1]{\tikz[baseline=-3.5pt]{\draw[navy,line width=.8pt,rounded corners=2pt] (0,-0.25) rectangle (0.5,0.25);\ifsol\node[font=\mano,text=solc] at (0.25,0) {#1};\fi}}
\newcommand{\vf}[1]{\caixa{#1}}
\newcommand{\marca}[1]{\tikz[baseline=-3.5pt]{\draw[navy,line width=.8pt,rounded corners=2pt] (0,-0.25) rectangle (0.5,0.25);\ifsol\ifnum#1=1 \draw[solc,line width=1.6pt] (0.1,-0.15)--(0.4,0.15) (0.1,0.15)--(0.4,-0.15);\fi\fi}}
\newcommand{\sino}[1]{\tikz[baseline=-3.5pt]{\node[font=\small\bfseries,inner sep=2pt] (s) at (0,0) {Sí}; \node[font=\small\bfseries,inner sep=2pt] (n) at (1.1,0) {No};
  \ifsol\ifnum#1=1 \draw[solc,line width=1.2pt] (s) ellipse (0.36 and 0.26);\else\draw[solc,line width=1.2pt] (n) ellipse (0.4 and 0.26);\fi\fi}}
'''

def build(sol):
    out = [preamble(sol), '\\sol%s\n' % ('true' if sol else 'false')]
    out.append(r'''
\begin{document}
\thispagestyle{primera}

\capcalera{''' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + (T('Solucions de la fitxa · Unitat 4', 'Soluciones de la ficha · Unidad 4') if sol else T("Fitxa d'exercicis · Unitat 4", 'Ficha de ejercicios · Unidad 4')) + r'''}{''' + TIT + r'''}
\makeatletter\gdef\fm@cursnom{''' + T('5é Primària', r'5\textsuperscript{o} Primaria') + r'''}\makeatother
''')
    if not sol:
        out.append('\\vspace{8pt}\n\\noindent %s: \\rule{%s}{0.4pt}\\hfill %s: \\rule{1.8cm}{0.4pt}\\hfill %s: \\rule{2.4cm}{0.4pt}\n' % T(('Nom', '9.2cm', 'Curs', 'Data'), ('Nombre', '8.4cm', 'Curso', 'Fecha')))
    out.append(r'''\vspace{8pt}

\begin{tcolorbox}[colback=soft,colframe=soft,arc=2.5mm,left=3mm,right=3mm,top=1.5mm,bottom=1.5mm]
\small ''' + (T(r"Les respostes estan escrites en \solt{blau}. Els dibuixos de les construccions són a mida real; els que es fan a mà alçada o al quadriculat poden tindre altres solucions correctes (per exemple, en els exercicis 5, 13 i 28).",
                    r"Las respuestas están escritas en \solt{azul}. Los dibujos de las construcciones están a tamaño real; los que se hacen a mano alzada o en la cuadrícula pueden tener otras soluciones correctas (por ejemplo, en los ejercicios 5, 13 y 28).")
             if sol else T(r"Exercicis de tres nivells:\quad \estrelles{1}\ fàcil \qquad \estrelles{2}\ mitjà \qquad \estrelles{3}\ repte.\\[2pt] Tin a mà el \textbf{regle}, l'\textbf{escaire}, el \textbf{compàs}, el \textbf{transportador} i colors. Llig bé cada exercici i fes els dibuixos amb cura!",
                           r"Ejercicios de tres niveles:\quad \estrelles{1}\ fácil \qquad \estrelles{2}\ medio \qquad \estrelles{3}\ reto.\\[2pt] Ten a mano la \textbf{regla}, la \textbf{escuadra}, el \textbf{compás}, el \textbf{transportador} y colores. ¡Lee bien cada ejercicio y haz los dibujos con cuidado!")) + r'''
\end{tcolorbox}
''')
    for i, (col, title, ico, exs) in enumerate(S_, 1):
        out.append('\n%% =====================================================\n\\par\\bigskip\\colorlet{sc}{%s}\n' % col)
        for k, (st, q) in enumerate(exs):
            head = '\\seccio{%s}{%d}{%s}{%s}\n' % (col, i, title, ico) if k == 0 else ''
            out.append('\\begin{exbloc}\n%s\\ex{%d} %s\n\\end{exbloc}\n\n' % (head, st, q))
    if not sol:
        out.append('\\vfill\n\\begin{center}\\color{muted}\\small\\faCheckCircle[regular]\\ \\ %s\\end{center}\n' % T('Molt bé! Si et costa algun exercici, torna a mirar els apunts interactius de la unitat.', '¡Muy bien! Si te cuesta algún ejercicio, vuelve a mirar los apuntes interactivos de la unidad.'))
    out.append('\n\\end{document}\n')
    name = ('t4-fitxa-solucions' if sol else 't4-fitxa-exercicis') + T('', '-es') + '.tex'
    open(os.path.join(HERE, name), 'w', encoding='utf-8').write(''.join(out))

build(False); build(True)
print(sum(len(s[3]) for s in S_), 'exercicis,', NCHK[0], 'comprovacions')
