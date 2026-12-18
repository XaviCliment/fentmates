# Genera t4-esquema.tex: esquema (mapa conceptual) de la unitat 4 de 5é de Primària per a repassar.
# Dues pàgines A4 apaïsades: 1) les figures (triangles, quadrilàters, circumferència i com es construeixen);
# 2) posicions relatives, simetries i translacions. Colors de cada punt dels apunts interactius.
# Ús: python3 esquema.py && pdflatex t4-esquema.tex (dues vegades). En castellà: python3 esquema-es.py
# i pdflatex t4-esquema-es.tex.
import os, math
ES = os.environ.get('FM_LANG') == 'es'
def T(va, es): return es if ES else va
HERE = os.path.dirname(os.path.abspath(__file__))
COLS = {'s1': 'EC4899', 's2': '8B5CF6', 's3': '0EA5E9', 's4': '14B8A6', 's5': 'EF4444', 's6': '6366F1', 's7': 'CA8A04', 's8': 'F97316', 's9': '22C55E'}

# ---------------------------------------------------------------- geometria
def P(p): return '(%.3f,%.3f)' % p
def add(p, q, k=1): return (p[0] + k * q[0], p[1] + k * q[1])
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def unit(p, q):
    d = sub(q, p); n = math.hypot(*d); return (d[0] / n, d[1] / n)
def mid(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def poly(pts, col, fill=25, lw='1.1pt'):
    return '\\filldraw[fill=%s!%d,draw=%s!80!black,line width=%s,line join=round] %s -- cycle;\n' % (col, fill, col, lw, ' -- '.join(P(p) for p in pts))
def ticks(p, q, n=1, L=0.11):
    m = mid(p, q); u = unit(p, q); v = (-u[1], u[0]); out = ''
    for k in range(n):
        c = add(m, u, (k - (n - 1) / 2) * 0.09)
        out += '\\draw[navy,line width=.9pt] %s -- %s;\n' % (P(add(c, v, -L)), P(add(c, v, L)))
    return out
def par(p, q, n=1, a=0.11, b=0.09):
    """fletxetes de costats paral·lels"""
    m = mid(p, q); u = unit(p, q); v = (-u[1], u[0]); out = ''
    for k in range(n):
        c = add(m, u, (k - (n - 1) / 2) * 0.1 + a / 2)
        out += '\\draw[navy,line width=.8pt] %s -- %s -- %s;\n' % (P(add(add(c, u, -a), v, b)), P(c), P(add(add(c, u, -a), v, -b)))
    return out
def rmark(v, p, q, s=0.2):
    u1 = unit(v, p); u2 = unit(v, q)
    return '\\draw[navy,line width=.7pt] %s -- %s -- %s;\n' % (P(add(v, u1, s)), P(add(add(v, u1, s), u2, s)), P(add(v, u2, s)))
def amark(v, p, q, r=0.3, col='amb'):
    a1 = math.degrees(math.atan2(p[1] - v[1], p[0] - v[0])); a2 = math.degrees(math.atan2(q[1] - v[1], q[0] - v[0]))
    if a2 - a1 > 180: a2 -= 360
    if a1 - a2 > 180: a1 -= 360
    a1, a2 = min(a1, a2), max(a1, a2)
    return '\\filldraw[fill=%s!55,draw=%s!80!black,line width=.6pt] %s -- ++(%.1f:%.2f) arc[start angle=%.1f,end angle=%.1f,radius=%.2f] -- cycle;\n' % (col, col, P(v), a1, r, a1, a2, r)
def dot(p, col='navy', r='1.6pt'): return '\\fill[%s] %s circle (%s);\n' % (col, P(p), r)
def text(p, t, anchor='center', font='\\footnotesize', extra=''):
    return '\\node[anchor=%s,font=%s,inner sep=1pt%s] at %s {%s};\n' % (anchor, font, extra, P(p), t)
def nom(x, y, name, cap, w=2.6, col='navy'):
    """nom en negreta i explicació curta davall d'un dibuix"""
    return (text((x, y), '\\textbf{%s}' % name, 'north', '\\footnotesize', ',text=%s' % col) +
            text((x, y - 0.42), cap, 'north', '\\scriptsize', ',align=center,text width=%.2fcm,text=muted' % w))

def panel(x0, y0, x1, y1, col, title, icon):
    return ('\\fill[%s!6,rounded corners=4mm] %s rectangle %s;\n' % (col, P((x0, y0)), P((x1, y1))) +
            '\\begin{scope}\\clip[rounded corners=4mm] %s rectangle %s;\\fill[%s] %s rectangle %s;\\end{scope}\n' % (P((x0, y0)), P((x1, y1)), col, P((x0, y1 - 0.85)), P((x1, y1))) +
            '\\draw[%s,line width=1.3pt,rounded corners=4mm] %s rectangle %s;\n' % (col, P((x0, y0)), P((x1, y1))) +
            '\\node[anchor=west,text=white,font=\\large\\bfseries] at %s {%s};\n' % (P((x0 + 0.35, y1 - 0.43)), title) +
            '\\node[anchor=east,text=white,font=\\large] at %s {%s};\n' % (P((x1 - 0.35, y1 - 0.43)), icon))
def subt(x, y, t, col, x1=None):
    """subtítol dins d'un tauler, amb una ratlla fins a x1"""
    s = '\\node[anchor=west,font=\\small\\bfseries,text=%s!75!black,inner sep=0pt] (st) at %s {%s};\n' % (col, P((x, y)), t)
    if x1: s += '\\draw[%s!45,line width=.8pt] ([xshift=2mm]st.east) -- %s;\n' % (col, P((x1, y)))
    return s
def tag(x, y, t, col, w=None):
    return '\\node[fill=%s,text=white,rounded corners=1.6mm,font=\\footnotesize\\bfseries,inner sep=3pt%s] at %s {%s};\n' % (col, (',minimum width=%.2fcm' % w) if w else '', P((x, y)), t)
def caixa(x0, y0, x1, y1, col, t, icon='\\faLightbulb[regular]', font='\\footnotesize'):
    return ('\\draw[%s!55,fill=white,line width=.7pt,rounded corners=2.5mm] %s rectangle %s;\n' % (col, P((x0, y0)), P((x1, y1))) +
            '\\node[anchor=west,font=%s,text width=%.2fcm,inner sep=0pt] at %s {{\\color{%s}%s}\\ %s};\n' % (font, x1 - x0 - 0.5, P((x0 + 0.25, (y0 + y1) / 2)), col, icon, t))
def passos(x, y, w, items, col, font='\\footnotesize'):
    body = ''.join('\\item %s\n' % i for i in items)
    return ('\\node[anchor=north west,font=%s,text width=%.2fcm,inner sep=0pt] at %s {\\begin{enumerate}[label=\\protect\\pas{%s}{\\arabic*},leftmargin=1.5em,labelsep=.4em,itemsep=1pt,topsep=0pt,parsep=0pt]\n%s\\end{enumerate}};\n'
            % (font, w, P((x, y)), col, body))
def grid(x0, y0, nx, ny, q=0.5):
    # línies una a una: així la quadrícula comença just a (x0, y0) i els vèrtexs cauen sobre els nusos
    ls = ['%s -- %s' % (P((x0 + i * q, y0)), P((x0 + i * q, y0 + ny * q))) for i in range(1, nx)] + ['%s -- %s' % (P((x0, y0 + j * q)), P((x0 + nx * q, y0 + j * q))) for j in range(1, ny)]
    return ('\\draw[gridc!80,line width=.35pt] %s;\n' % ' '.join(ls) +
            '\\draw[gridc!70!navy,line width=.6pt,rounded corners=1pt] %s rectangle %s;\n' % (P((x0, y0)), P((x0 + nx * q, y0 + ny * q))))
def G(x0, y0, pts, q=0.5): return [(x0 + q * a, y0 + q * b) for a, b in pts]
def root(x, y, t):
    return '\\node[fill=navy,text=white,rounded corners=2.5mm,font=\\large\\bfseries,inner xsep=10pt,inner ysep=5pt] (root) at %s {%s};\n' % (P((x, y)), t)
def branca(x, ytop, side, lab):
    """fletxa del node central fins al tauler"""
    if side == 0:
        return '\\draw[navy,line width=1.2pt,-{Stealth[length=7pt]}] (%.2f,0 |- root.south) -- %s;\n' % (x, P((x, ytop + 0.05)))
    a = 'root.west' if side < 0 else 'root.east'
    return ('\\draw[navy,line width=1.2pt,-{Stealth[length=7pt]},rounded corners=3mm] (%s) -| %s node[pos=0.25,above,font=\\footnotesize\\itshape,text=muted,inner sep=2pt] {%s};\n'
            % (a, P((x, ytop + 0.05)), lab))

# ================================================================= pàgina 1
def pagina1():
    o = [root(13.85, 15.45, T('Les figures planes', 'Las figuras planas'))]
    o += branca(4.2, 14.6, -1, T('3 costats', '3 lados')), branca(23.5, 14.6, 1, T('una línia corba', 'una línea curva'))
    o.append(branca(13.85, 14.6, 0, ''))
    o.append(text((14.0, 14.85), T('4 costats', '4 lados'), 'west', '\\footnotesize\\itshape', ',text=muted'))

    # ---------- TRIANGLES
    o.append(panel(0, 0, 8.4, 14.6, 's1', T('Triangles', 'Triángulos'), '\\faShapes'))
    A, B, C = (0.55, 11.65), (3.35, 11.65), (1.35, 13.35)
    o.append(poly([A, B, C], 's1'))
    o.append(amark(A, B, C, 0.38))
    for p, l, a in ((A, 'A', 'south west'), (B, 'B', 'south east'), (C, 'C', 'south')):
        o.append(dot(p)); o.append(text(add(p, (-0.05 if a == 'south west' else 0.05, 0) if a != 'south' else (0, 0.05)), '\\textbf{%s}' % l, 'north east' if l == 'A' else ('north west' if l == 'B' else 'south'), '\\footnotesize'))
    o.append(text((1.95, 11.45), T('costat', 'lado'), 'north', '\\scriptsize\\itshape', ',text=s1!80!black'))
    o.append(text((0.98, 11.95), T('angle', 'ángulo'), 'west', '\\scriptsize\\itshape', ',text=amb!80!black'))
    o.append(text((1.55, 13.38), T('vèrtex', 'vértice'), 'west', '\\scriptsize\\itshape', ',text=muted'))
    o.append(text((3.85, 12.55), T(r'Un \textbf{triangle} és un polígon de \textbf{3 costats}.\\[3pt] També té 3 vèrtexs i 3 angles.',
                                    r'Un \textbf{triángulo} es un polígono de \textbf{3 lados}.\\[3pt] También tiene 3 vértices y 3 ángulos.'),
                   'west', '\\footnotesize', ',text width=4.3cm'))
    o.append(subt(0.35, 10.8, T('Segons els costats', 'Según sus lados'), 's1', 8.05))
    cx = (1.4, 4.2, 7.0); y = 8.95
    t1 = [(cx[0] - 0.8, y), (cx[0] + 0.8, y), (cx[0], y + 1.386)]
    t2 = [(cx[1] - 0.55, y), (cx[1] + 0.55, y), (cx[1], y + 1.45)]
    t3 = [(cx[2] - 0.95, y), (cx[2] + 0.8, y), (cx[2] - 0.35, y + 1.2)]
    o.append(poly(t1, 's1') + ticks(t1[0], t1[1]) + ticks(t1[1], t1[2]) + ticks(t1[2], t1[0]))
    o.append(poly(t2, 's1') + ticks(t2[1], t2[2]) + ticks(t2[2], t2[0]))
    o.append(poly(t3, 's1'))
    o.append(nom(cx[0], 8.75, T('Equilàter', 'Equilátero'), T('3 costats iguals', '3 lados iguales')))
    o.append(nom(cx[1], 8.75, T('Isòsceles', 'Isósceles'), T('2 costats iguals', '2 lados iguales')))
    o.append(nom(cx[2], 8.75, T('Escalé', 'Escaleno'), T('cap costat igual', 'ningún lado igual')))
    o.append(subt(0.35, 7.6, T('Segons els angles', 'Según sus ángulos'), 's1', 8.05))
    y = 5.8
    a1 = [(cx[0] - 0.8, y), (cx[0] + 0.75, y), (cx[0] + 0.1, y + 1.3)]
    a2 = [(cx[1] - 0.7, y), (cx[1] + 0.85, y), (cx[1] - 0.7, y + 1.25)]
    a3 = [(cx[2] - 1.05, y), (cx[2] + 1.1, y), (cx[2] - 0.6, y + 0.65)]
    o.append(poly(a1, 's1') + amark(a1[0], a1[1], a1[2], 0.26) + amark(a1[1], a1[2], a1[0], 0.26) + amark(a1[2], a1[0], a1[1], 0.26))
    o.append(poly(a2, 's1') + rmark(a2[0], a2[1], a2[2], 0.22))
    o.append(poly(a3, 's1') + amark(a3[2], a3[0], a3[1], 0.26))
    o.append(nom(cx[0], 5.6, T('Acutangle', 'Acutángulo'), T('3 angles aguts\\\\(menys de 90°)', '3 ángulos agudos\\\\(menos de 90°)')))
    o.append(nom(cx[1], 5.6, T('Rectangle', 'Rectángulo'), T('1 angle recte\\\\(90°)', '1 ángulo recto\\\\(90°)')))
    o.append(nom(cx[2], 5.6, T('Obtusangle', 'Obtusángulo'), T('1 angle obtús\\\\(més de 90°)', '1 ángulo obtuso\\\\(más de 90°)')))
    o.append(caixa(0.3, 3.65, 8.1, 4.35, 's1', T(r"Els 3 angles d'un triangle sumen sempre \textbf{180°}.", r'Los 3 ángulos de un triángulo suman siempre \textbf{180°}.')))
    # construcció amb regle i compàs
    o.append(subt(0.35, 3.15, T('Construir-lo amb regle i compàs', 'Construirlo con regla y compás'), 's2', 8.05))
    A, B = (0.5, 0.75), (3.3, 0.75); rA, rB = 2.2, 1.9
    cxx = (2.8 ** 2 + rA ** 2 - rB ** 2) / (2 * 2.8); C = (A[0] + cxx, A[1] + math.sqrt(rA ** 2 - cxx ** 2))
    aA = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0])); aB = math.degrees(math.atan2(C[1] - B[1], C[0] - B[0]))
    o.append('\\draw[s2,line width=.9pt,dashed] %s arc[start angle=%.1f,end angle=%.1f,radius=%.2f];\n' % (P(add(A, (math.cos(math.radians(aA - 20)) * rA, math.sin(math.radians(aA - 20)) * rA))), aA - 20, aA + 20, rA))
    o.append('\\draw[s2,line width=.9pt,dashed] %s arc[start angle=%.1f,end angle=%.1f,radius=%.2f];\n' % (P(add(B, (math.cos(math.radians(aB - 20)) * rB, math.sin(math.radians(aB - 20)) * rB))), aB - 20, aB + 20, rB))
    o.append('\\draw[s1!80!black,line width=.9pt] %s -- %s -- %s;\n' % (P(A), P(C), P(B)))
    o.append('\\draw[navy,line width=1.5pt] %s -- %s;\n' % (P(A), P(B)))
    o.append(dot(A) + dot(B) + dot(C, 's2', '2.2pt'))
    o.append(text(add(A, (0, -0.08)), '\\textbf{A}', 'north', '\\scriptsize') + text(add(B, (0, -0.08)), '\\textbf{B}', 'north', '\\scriptsize') + text(add(C, (0, 0.12)), '\\textbf{C}', 'south', '\\scriptsize'))
    o.append(passos(3.75, 2.8, 4.45, [T("Dibuixa un costat amb el regle.", "Dibuja un lado con la regla."),
                                      T("Obri el compàs amb el 2n costat i fes un arc des d'A.", "Abre el compás con el 2.º lado y haz un arco desde A."),
                                      T("Fes el mateix amb el 3r costat des de B.", "Haz lo mismo con el 3.\\textsuperscript{er} lado desde B."),
                                      T("On es tallen els arcs hi ha el vèrtex C.", "Donde se cortan los arcos está el vértice C.")], 's2', '\\scriptsize'))

    # ---------- QUADRILÀTERS
    x0, x1 = 8.8, 18.9
    o.append(panel(x0, 0, x1, 14.6, 's3', T('Quadrilàters', 'Cuadriláteros'), '\\faVectorSquare'))
    o.append(text((9.1, 13.05), T(r'Un \textbf{quadrilàter} és un polígon de \textbf{4 costats}. Els classifiquem mirant si tenen \textbf{costats paral·lels}: no es toquen mai, com les vies del tren.',
                                   r'Un \textbf{cuadrilátero} es un polígono de \textbf{4 lados}. Los clasificamos mirando si tienen \textbf{lados paralelos}: no se tocan nunca, como las vías del tren.'),
                   'west', '\\footnotesize', ',text width=7.7cm'))
    for yy in (12.75, 13.35):
        o.append('\\draw[s3!80!black,line width=1.2pt] (17.25,%.2f) -- (18.55,%.2f);\n' % (yy, yy) + par((17.25, yy), (18.55, yy)))
    for k in range(5):
        o.append('\\draw[muted!60,line width=1.5pt] (%.2f,12.62) -- (%.2f,13.48);\n' % (17.35 + k * 0.28, 17.35 + k * 0.28))
    cx = [x0 + 10.1 / 8 * k for k in (1, 3, 5, 7)]
    o.append(tag(13.85, 12.0, T(r'Paral·lelograms \textmd{· 2 parells de costats paral·lels}', r'Paralelogramos \textmd{· 2 pares de lados paralelos}'), 's3', 9.6))
    y = 9.95
    q1 = [(cx[0] - 0.65, y), (cx[0] + 0.65, y), (cx[0] + 0.65, y + 1.3), (cx[0] - 0.65, y + 1.3)]
    q2 = [(cx[1] - 1.0, y + 0.1), (cx[1] + 1.0, y + 0.1), (cx[1] + 1.0, y + 1.2), (cx[1] - 1.0, y + 1.2)]
    q3 = [(cx[2], y - 0.05), (cx[2] + 0.72, y + 0.65), (cx[2], y + 1.35), (cx[2] - 0.72, y + 0.65)]
    q4 = [(cx[3] - 1.0, y + 0.1), (cx[3] + 0.6, y + 0.1), (cx[3] + 1.0, y + 1.2), (cx[3] - 0.6, y + 1.2)]
    for q, eq in ((q1, 1), (q2, 0), (q3, 1), (q4, 0)):
        o.append(poly(q, 's3') + par(q[0], q[1]) + par(q[3], q[2]) + par(q[0], q[3], 2) + par(q[1], q[2], 2))
    for v in range(4):
        o.append(rmark(q1[v], q1[v - 1], q1[(v + 1) % 4], 0.18) + rmark(q2[v], q2[v - 1], q2[(v + 1) % 4], 0.18))
    o.append(nom(cx[0], 9.75, T('Quadrat', 'Cuadrado'), T('4 costats iguals\\\\4 angles rectes', '4 lados iguales\\\\4 ángulos rectos'), 2.5))
    o.append(nom(cx[1], 9.75, T('Rectangle', 'Rectángulo'), T('costats iguals\\\\2 a 2\\\\4 angles rectes', 'lados iguales\\\\2 a 2\\\\4 ángulos rectos'), 2.5))
    o.append(nom(cx[2], 9.75, T('Rombe', 'Rombo'), T('4 costats iguals\\\\sense angles rectes', '4 lados iguales\\\\sin ángulos rectos'), 2.5))
    o.append(nom(cx[3], 9.75, T('Romboide', 'Romboide'), T('costats iguals\\\\2 a 2\\\\sense angles rectes', 'lados iguales\\\\2 a 2\\\\sin ángulos rectos'), 2.5))
    o.append(tag(cx[1], 7.6, T(r'Trapezis \textmd{· 1 parell de costats paral·lels}', r'Trapecios \textmd{· 1 par de lados paralelos}'), 's3', 7.05))
    o.append(tag(cx[3], 7.6, T(r'Trapezoides', r'Trapezoides'), 's3', 2.5))
    y = 5.65
    r1 = [(cx[0] - 0.9, y), (cx[0] + 0.9, y), (cx[0] + 0.15, y + 1.2), (cx[0] - 0.9, y + 1.2)]
    r2 = [(cx[1] - 1.0, y), (cx[1] + 1.0, y), (cx[1] + 0.5, y + 1.2), (cx[1] - 0.5, y + 1.2)]
    r3 = [(cx[2] - 1.0, y), (cx[2] + 1.0, y), (cx[2] + 0.7, y + 1.2), (cx[2] - 0.25, y + 1.2)]
    r4 = [(cx[3] - 0.8, y + 0.15), (cx[3] + 0.9, y - 0.05), (cx[3] + 0.6, y + 1.3), (cx[3] - 0.5, y + 0.95)]
    for r in (r1, r2, r3):
        o.append(poly(r, 's3') + par(r[0], r[1]) + par(r[3], r[2]))
    o.append(poly(r4, 's3'))
    o.append(rmark(r1[0], r1[1], r1[3], 0.18) + rmark(r1[3], r1[0], r1[2], 0.18) + ticks(r2[0], r2[3]) + ticks(r2[1], r2[2]))
    o.append(nom(cx[0], 5.45, T('Rectangle', 'Rectángulo'), T('2 angles rectes', '2 ángulos rectos'), 2.5))
    o.append(nom(cx[1], 5.45, T('Isòsceles', 'Isósceles'), T('2 costats iguals', '2 lados iguales'), 2.5))
    o.append(nom(cx[2], 5.45, T('Escalé', 'Escaleno'), T('cap costat igual', 'ningún lado igual'), 2.5))
    o.append(nom(cx[3], 5.45, T('Trapezoide', 'Trapezoide'), T('cap costat\\\\paral·lel', 'ningún lado\\\\paralelo'), 2.5))
    o.append('\\draw[s3!40,line width=.8pt,dashed] (%.2f,4.6) -- (%.2f,7.9);\n' % ((cx[2] + cx[3]) / 2, (cx[2] + cx[3]) / 2))
    # construcció amb regle, escaire i compàs (com als apunts: D amb el compàs i C amb dos arcs)
    o.append(subt(9.1, 3.95, T("Construir quadrats i rectangles", 'Construir cuadrados y rectángulos'), 's4', 18.6))
    A, B, C, D = (9.95, 0.8), (12.65, 0.8), (12.65, 2.75), (9.95, 2.75)
    bw, hh = B[0] - A[0], D[1] - A[1]
    o.append('\\fill[s4!10] %s rectangle %s;\n' % (P(A), P(C)))
    o.append('\\fill[s4!30,draw=s4!80!black,line width=.8pt,opacity=.8] %s -- (10.6,0.8) -- (9.95,3.45) -- cycle;\n' % P(A))
    def arc(c, r, a1, a2): return '\\draw[s6,line width=.9pt] %s arc[start angle=%d,end angle=%d,radius=%.2f];\n' % (P(add(c, (r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))))), a1, a2, r)
    o.append(arc(A, hh, 78, 102) + arc(B, hh, 76, 104) + arc(D, bw, -10, 10))
    o.append('\\draw[s4!80!black,line width=1.1pt] %s -- %s -- %s;\n' % (P(B), P(C), P(D)))
    o.append('\\draw[navy,line width=1.5pt] %s -- %s %s -- (9.95,3.45);\n' % (P(B), P(A), P(A)))
    for v, p1, p2 in ((A, B, D), (B, C, A), (C, D, B), (D, A, C)):
        o.append(rmark(v, p1, p2, 0.2))
    o.append(dot(A) + dot(B) + dot(C, 's6', '2.2pt') + dot(D, 's6', '2.2pt'))
    o.append(text(add(A, (-0.05, -0.05)), '\\textbf{A}', 'north east', '\\scriptsize') + text(add(B, (0.05, -0.05)), '\\textbf{B}', 'north west', '\\scriptsize'))
    o.append(text(add(C, (0.12, 0.05)), '\\textbf{C}', 'south west', '\\scriptsize') + text(add(D, (-0.08, 0.05)), '\\textbf{D}', 'south east', '\\scriptsize'))
    o.append(text((11.3, 0.72), T('base', 'base'), 'north', '\\scriptsize\\itshape', ',text=muted'))
    o.append(text((9.75, 1.55), T('altura', 'altura'), 'east', '\\scriptsize\\itshape', ',text=muted'))
    o.append(text((10.35, 1.55), T('escaire', 'escuadra'), 'west', '\\scriptsize\\itshape', ',text=s4!70!black'))
    o.append(text((13.35, 3.6), T(r'\textbf{Perpendiculars}: es tallen fent un angle recte (90°), com una L.', r'\textbf{Perpendiculares}: se cortan en ángulo recto (90°), como una L.'),
                  'north west', '\\scriptsize', ',text width=5.3cm'))
    o.append(passos(13.35, 2.95, 5.3, [T('Amb el regle, dibuixa la base AB.', 'Con la regla, dibuja la base AB.'),
                                      T("Amb l'escaire, traça la perpendicular en A.", 'Con la escuadra, traza la perpendicular en A.'),
                                      T("Amb el compàs, marca D a la perpendicular (a la mida de l'altura).", 'Con el compás, marca D en la perpendicular (la altura).'),
                                      T('Busca C amb dos arcs, des de B i des de D, i uneix-lo.', 'Busca C con dos arcos (desde B y desde D) y únelo.')], 's4', '\\scriptsize'))

    # ---------- CIRCUMFERÈNCIA I CERCLE
    x0, x1 = 19.3, 27.7
    o.append(panel(x0, 0, x1, 14.6, 's5', T('Circumferència i cercle', 'Circunferencia y círculo'), '\\faCircle[regular]'))
    c1, c2 = (21.4, 12.75), (25.6, 12.75)
    o.append('\\draw[s5,line width=2.4pt] %s circle (0.8);\n' % P(c1) + dot(c1, 'navy', '1.4pt'))
    o.append('\\filldraw[fill=s5!30,draw=s5,line width=2.4pt] %s circle (0.8);\n' % P(c2) + dot(c2, 'navy', '1.4pt'))
    o.append(nom(c1[0], 11.75, T('Circumferència', 'Circunferencia'), T('només la \\textbf{línia}: com un anell', 'solo la \\textbf{línea}: como un anillo'), 3.8, 's5!80!black'))
    o.append(nom(c2[0], 11.75, T('Cercle', 'Círculo'), T('la \\textbf{superfície}: com una moneda', 'la \\textbf{superficie}: como una moneda'), 3.8, 's5!80!black'))
    O, r = (21.45, 7.75), 1.9
    def pt(a): return (O[0] + r * math.cos(math.radians(a)), O[1] + r * math.sin(math.radians(a)))
    o.append('\\filldraw[fill=white,draw=s5!80!black,line width=1.2pt] %s circle (%.2f);\n' % (P(O), r))
    o.append('\\draw[lila,line width=3pt] %s arc[start angle=60,end angle=120,radius=%.2f];\n' % (P(pt(60)), r))
    o.append('\\draw[blau,line width=1.4pt] %s -- %s;\n' % (P(pt(150)), P(pt(330))))
    o.append('\\draw[amb!90!black,line width=1.4pt] %s -- %s;\n' % (P(O), P(pt(15))))
    o.append('\\draw[verd,line width=1.4pt] %s -- %s;\n' % (P(pt(215)), P(pt(290))))
    o.append(dot(pt(150), 'blau') + dot(pt(330), 'blau') + dot(pt(15), 'amb!90!black') + dot(pt(215), 'verd') + dot(pt(290), 'verd') + dot(O, 'navy', '2pt'))
    o.append(text(add(O, (-0.1, 0.12)), '\\textbf{O}', 'south east', '\\scriptsize'))
    o.append(text((22.45, 8.4), '\\textbf{%s}' % T('radi', 'radio'), 'south', '\\scriptsize', ',text=amb!80!black'))
    o.append(text((20.3, 7.9), '\\textbf{%s}' % T('diàmetre', 'diámetro'), 'south', '\\scriptsize', ',text=blau,rotate=-30'))
    o.append(text((21.0, 6.15), '\\textbf{%s}' % T('corda', 'cuerda'), 'south', '\\scriptsize', ',text=verd!80!black,rotate=-50'))
    o.append(text((21.45, 9.7), '\\textbf{%s}' % T('arc', 'arco'), 'south', '\\scriptsize', ',text=lila'))
    els = [('navy', T('Centre', 'Centro'), T('el punt del mig', 'el punto del medio')),
           ('amb!90!black', T('Radi', 'Radio'), T('del centre a la circumferència', 'del centro a la circunferencia')),
           ('blau', T('Diàmetre', 'Diámetro'), T('la travessa pel centre', 'la atraviesa por el centro')),
           ('verd', T('Corda', 'Cuerda'), T('uneix dos punts de la circumferència', 'une dos puntos de la circunferencia')),
           ('lila', T('Arc', 'Arco'), T('un tros de circumferència', 'un trozo de circunferencia'))]
    for k, (c, n, d) in enumerate(els):
        yy = (10.45, 9.5, 8.55, 7.6, 6.45)[k]
        o.append('\\fill[%s] (23.55,%.2f) circle (3pt);\n' % (c, yy - 0.12))
        o.append(text((23.8, yy), '\\textbf{%s}\\\\{\\color{muted}%s}' % (n, d), 'north west', '\\scriptsize', ',text width=3.7cm'))
    o.append(caixa(19.6, 4.3, 27.4, 5.3, 's5', T(r'\textbf{diàmetre = 2 $\times$ radi}. El diàmetre és la corda més llarga.', r'\textbf{diámetro = 2 $\times$ radio}. El diámetro es la cuerda más larga.'), '\\faLightbulb[regular]'))
    # com es dibuixa
    o.append(subt(19.6, 3.75, T('Dibuixar-la amb el compàs', 'Dibujarla con el compás'), 's6', 27.4))
    N, Pn, H = (20.0, 1.0), (21.5, 1.0), (20.75, 3.0)
    o.append('\\draw[muted,line width=2.4pt,line cap=round] %s -- %s;\n' % (P(add(N, (0.05, 0.25))), P(H)))
    o.append('\\draw[navy,line width=1.2pt] %s -- %s;\n' % (P(N), P(add(N, (0.05, 0.25)))))
    o.append('\\draw[s6,line width=2.4pt,line cap=round] %s -- %s;\n' % (P(H), P(add(Pn, (-0.06, 0.3)))))
    o.append('\\fill[amb!80!black] %s -- %s -- %s -- cycle;\n' % (P(Pn), P(add(Pn, (-0.13, 0.33))), P(add(Pn, (0.03, 0.36)))))
    o.append('\\filldraw[fill=white,draw=navy,line width=.9pt] %s circle (0.13);\n' % P(H) + '\\draw[navy,line width=1.6pt] %s -- ++(0,0.35);\n' % P(add(H, (0, 0.13))))
    o.append(dot(N, 'navy', '1.8pt'))
    o.append('\\draw[|-|,amb!80!black,line width=.7pt] (20.0,0.62) -- (21.5,0.62) node[midway,below=-1pt,font=\\scriptsize\\bfseries] {%s};\n' % T('radi', 'radio'))
    o.append(passos(22.05, 3.35, 5.4, [T('Marca el centre amb un punt.', 'Marca el centro con un punto.'),
                                       T('Obri el compàs amb la mida del \\textbf{radi} (mira-la al regle).', 'Abre el compás con la medida del \\textbf{radio} (mírala en la regla).'),
                                       T('Punxa al centre i fes una volta sencera, sense obrir ni tancar el compàs.', 'Pincha en el centro y da una vuelta entera, sin abrir ni cerrar el compás.')], 's6', '\\scriptsize'))
    o.append(text((22.05, 0.9), T(r'{\color{s6}\faExclamationTriangle}\ Et donen el diàmetre? Parteix-lo per 2!', r'{\color{s6}\faExclamationTriangle}\ ¿Te dan el diámetro? ¡Divídelo entre 2!'),
                  'north west', '\\scriptsize', ',text width=5.4cm'))
    return ''.join(o)

# ================================================================= pàgina 2
def pagina2():
    o = [root(13.85, 15.45, T('Posicions i moviments', 'Posiciones y movimientos'))]
    o += branca(4.7, 14.6, -1, T('on es toquen?', '¿dónde se tocan?')), branca(23.4, 14.6, 1, T('lliscar', 'deslizar'))
    o.append(branca(14.25, 14.6, 0, ''))
    o.append(text((14.4, 14.85), T('mirall', 'espejo'), 'west', '\\footnotesize\\itshape', ',text=muted'))

    # ---------- POSICIONS RELATIVES
    o.append(panel(0, 0, 9.4, 14.6, 's7', T('Posicions relatives', 'Posiciones relativas'), '\\faGlobe'))
    o.append(text((0.3, 13.25), T(r'Per a saber com estan, comptem els \textbf{punts en comú} (on es toquen: els punts rojos).', r'Para saber cómo están, contamos los \textbf{puntos en común} (donde se tocan: los puntos rojos).'),
                  'west', '\\footnotesize', ',text width=8.8cm'))
    o.append(subt(0.3, 12.45, T('Una recta i una circumferència', 'Una recta y una circunferencia'), 's7', 9.1))
    cx = (1.57, 4.7, 7.83); cy, r = 10.9, 0.72
    def circ(c, rr, col='s7'):
        return '\\filldraw[fill=%s!18,draw=%s!85!black,line width=1.2pt] %s circle (%.2f);\n' % (col, col, P(c), rr)
    RED = 'red!85!black'
    for k in range(3): o.append(circ((cx[k], cy), r))
    o.append('\\draw[navy,line width=1.3pt] (%.2f,%.2f) -- (%.2f,%.2f);\n' % (cx[0] - 1.25, cy + 1.0, cx[0] + 1.25, cy + 1.0))
    o.append('\\draw[navy,line width=1.3pt] (%.2f,%.2f) -- (%.2f,%.2f);\n' % (cx[1] - 1.25, cy + r, cx[1] + 1.25, cy + r) + dot((cx[1], cy + r), RED, '2.4pt'))
    a, b = (cx[2] - 1.25, cy + 0.75), (cx[2] + 1.25, cy - 0.3)
    o.append('\\draw[navy,line width=1.3pt] %s -- %s;\n' % (P(a), P(b)))
    # punts de tall de la secant
    u = unit(a, b); d = sub(a, (cx[2], cy)); B_ = d[0] * u[0] + d[1] * u[1]; Cc = d[0] ** 2 + d[1] ** 2 - r * r
    for sgn in (-1, 1):
        t = -B_ + sgn * math.sqrt(B_ * B_ - Cc); o.append(dot(add(a, u, t), RED, '2.4pt'))
    o.append(nom(cx[0], 9.95, T('Exterior', 'Exterior'), T('0 punts:\\\\no es toquen', '0 puntos:\\\\no se tocan'), 2.8))
    o.append(nom(cx[1], 9.95, T('Tangent', 'Tangente'), T('1 punt:\\\\la toca en un punt', '1 punto:\\\\la toca en un punto'), 2.8))
    o.append(nom(cx[2], 9.95, T('Secant', 'Secante'), T('2 punts:\\\\la travessa', '2 puntos:\\\\la atraviesa'), 2.8))
    o.append(subt(0.3, 8.35, T('Dues circumferències', 'Dos circunferencias'), 's7', 9.1))
    def parella(c, k, R1, c2, R2, pts):
        # primer els dos fons i després les dues vores: així no se'n tapa cap tros
        s = '\\fill[s7!18] %s circle (%.2f);\n\\fill[blau!12] %s circle (%.2f);\n' % (P(c), R1, P(c2), R2)
        s += '\\draw[s7!85!black,line width=1.2pt] %s circle (%.2f);\n\\draw[blau,line width=1.2pt] %s circle (%.2f);\n' % (P(c), R1, P(c2), R2)
        return s + ''.join(dot(p, RED, '2.2pt') for p in pts)
    y1, y2 = 7.2, 3.95
    def inter(c1, r1, c2, r2):
        dx, dy = c2[0] - c1[0], c2[1] - c1[1]; d = math.hypot(dx, dy); a_ = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(r1 * r1 - a_ * a_, 0))
        m = (c1[0] + a_ * dx / d, c1[1] + a_ * dy / d)
        return [(m[0] - h * dy / d, m[1] + h * dx / d), (m[0] + h * dy / d, m[1] - h * dx / d)]
    R1, R2 = 0.62, 0.45
    o.append(parella((cx[0] - 0.62, y1), 0, R1, (cx[0] + 0.72, y1), R2, []))
    o.append(parella((cx[1] - 0.5, y1), 0, R1, (cx[1] - 0.5 + R1 + R2, y1), R2, [(cx[1] - 0.5 + R1, y1)]))
    o.append(parella((cx[2] - 0.35, y1), 0, R1, (cx[2] + 0.45, y1), R2, inter((cx[2] - 0.35, y1), R1, (cx[2] + 0.45, y1), R2)))
    o.append(nom(cx[0], 6.4, T('Exteriors', 'Exteriores'), T('0 punts:\\\\separades', '0 puntos:\\\\separadas'), 2.8))
    o.append(nom(cx[1], 6.4, T('Tangents exteriors', 'Tangentes exteriores'), T('1 punt:\\\\es toquen per fora', '1 punto:\\\\se tocan por fuera'), 2.8))
    o.append(nom(cx[2], 6.4, T('Secants', 'Secantes'), T('2 punts:\\\\es tallen', '2 puntos:\\\\se cortan'), 2.8))
    R1 = 0.72
    o.append(parella((cx[0], y2), 0, R1, (cx[0] + R1 - 0.4, y2), 0.4, [(cx[0] + R1, y2)]))
    o.append(parella((cx[1], y2), 0, R1, (cx[1] + 0.2, y2 + 0.05), 0.35, []))
    o.append(parella((cx[2], y2), 0, R1, (cx[2], y2), 0.38, []) + dot((cx[2], y2), 'navy', '1.6pt'))
    o.append(nom(cx[0], 3.05, T('Tangents interiors', 'Tangentes interiores'), T('1 punt:\\\\es toquen per dins', '1 punto:\\\\se tocan por dentro'), 2.8))
    o.append(nom(cx[1], 3.05, T('Interiors', 'Interiores'), T('0 punts:\\\\una dins de l\'altra', '0 puntos:\\\\una dentro de la otra'), 2.8))
    o.append(nom(cx[2], 3.05, T('Concèntriques', 'Concéntricas'), T('0 punts:\\\\el mateix centre', '0 puntos:\\\\el mismo centro'), 2.8))
    # truc
    o.append('\\draw[s7!55,fill=white,line width=.7pt,rounded corners=2.5mm] (0.3,0.3) rectangle (9.1,1.45);\n')
    for k, (n, t) in enumerate([('0', T('no es tallen', 'no se cortan')), ('1', T('tangents', 'tangentes')), ('2', T('secants', 'secantes'))]):
        x = 0.55 + k * 2.95
        o.append('\\node[circle,fill=%s,text=white,font=\\bfseries,inner sep=0pt,minimum size=0.62cm] at (%.2f,0.875) {%s};\n' % (RED, x + 0.3, n))
        o.append(text((x + 0.72, 0.875), '\\textbf{%s}\\\\%s' % (T('punt' if n == '1' else 'punts', 'punto' if n == '1' else 'puntos'), t), 'west', '\\scriptsize', ',text width=1.9cm'))

    # ---------- SIMETRIES
    x0, x1 = 9.8, 18.7
    o.append(panel(x0, 0, x1, 14.6, 's8', T('Simetries', 'Simetrías'), '\\faArrowsAltH'))
    o.append(text((10.1, 13.15), T(r"Una figura és \textbf{simètrica} si, en doblegar-la per una línia, les dues meitats encaixen. Aquesta línia és l'\textbf{eix de simetria}: funciona com un \textbf{mirall}.",
                                    r'Una figura es \textbf{simétrica} si, al doblarla por una línea, las dos mitades encajan. Esa línea es el \textbf{eje de simetría}: funciona como un \textbf{espejo}.'),
                   'west', '\\footnotesize', ',text width=8.3cm'))
    gx, gy = 10.25, 7.5
    o.append(grid(gx, gy, 16, 8))
    F = [(2, 1), (6, 1), (6, 3), (4, 3), (4, 5), (7, 5), (4, 7), (2, 7)]
    o.append(poly(G(gx, gy, F), 's8', 35, '1.2pt'))
    o.append(poly(G(gx, gy, [(16 - a, b) for a, b in F]), 'blau', 22, '1.2pt'))
    o.append('\\draw[navy,line width=1.3pt,dash pattern=on 5pt off 3pt] (%.2f,%.2f) -- (%.2f,%.2f);\n' % (gx + 4, gy - 0.3, gx + 4, gy + 4.3))
    o.append(text((gx + 4, gy + 4.3), T('eix', 'eje'), 'south', '\\scriptsize\\bfseries'))
    A_, A2 = G(gx, gy, [(6, 3)])[0], G(gx, gy, [(10, 3)])[0]
    o.append('\\draw[red!80!black,line width=1pt,<->,>={Stealth[length=4pt]}] %s -- %s;\n' % (P(add(A_, (0.06, 0))), P(add(A2, (-0.06, 0)))))
    o.append(text(add(A_, (0.5, 0.02)), '\\textbf{2}', 'south', '\\scriptsize', ',text=red!80!black') + text(add(A2, (-0.5, 0.02)), '\\textbf{2}', 'south', '\\scriptsize', ',text=red!80!black'))
    o.append(dot(A_, 's8!80!black', '2pt') + dot(A2, 'blau', '2pt'))
    o.append(text(add(A_, (-0.07, -0.05)), '\\textbf{A}', 'north east', '\\scriptsize') + text(add(A2, (0.07, -0.05)), "\\textbf{A'}", 'north west', '\\scriptsize'))
    o.append(passos(10.1, 7.05, 8.3, [T("Compta els quadrets de cada punt fins a l'eix.", "Cuenta los cuadraditos de cada punto hasta el eje."),
                                       T("Compta'n els mateixos a l'altre costat i marca el punt simètric.", "Cuenta los mismos al otro lado y marca el punto simétrico."),
                                       T("Uneix els punts nous en el mateix ordre.", "Une los puntos nuevos en el mismo orden.")], 's8', '\\footnotesize'))
    o.append(subt(10.1, 4.65, T('Eixos de simetria', 'Ejes de simetría'), 's8', 18.4))
    cx = [x0 + 8.9 / 10 * k for k in (1, 3, 5, 7, 9)]; cy = 3.35
    def ax(p, q): return '\\draw[blau,line width=.9pt,dash pattern=on 3pt off 2pt] %s -- %s;\n' % (P(p), P(q))
    s = 0.55
    o.append(poly([(cx[0] - s, cy - s), (cx[0] + s, cy - s), (cx[0] + s, cy + s), (cx[0] - s, cy + s)], 's8', 25))
    o.append(ax((cx[0], cy - s - .2), (cx[0], cy + s + .2)) + ax((cx[0] - s - .2, cy), (cx[0] + s + .2, cy)) + ax((cx[0] - s - .14, cy - s - .14), (cx[0] + s + .14, cy + s + .14)) + ax((cx[0] - s - .14, cy + s + .14), (cx[0] + s + .14, cy - s - .14)))
    o.append(poly([(cx[1] - .75, cy - .42), (cx[1] + .75, cy - .42), (cx[1] + .75, cy + .42), (cx[1] - .75, cy + .42)], 's8', 25))
    o.append(ax((cx[1], cy - .62), (cx[1], cy + .62)) + ax((cx[1] - .95, cy), (cx[1] + .95, cy)))
    L = 1.25; h = L * math.sqrt(3) / 2; tA, tB, tC = (cx[2] - L / 2, cy - h / 3), (cx[2] + L / 2, cy - h / 3), (cx[2], cy + 2 * h / 3)
    o.append(poly([tA, tB, tC], 's8', 25))
    for v, w1, w2 in ((tA, tB, tC), (tB, tC, tA), (tC, tA, tB)):
        m = mid(w1, w2); u_ = unit(v, m); o.append(ax(add(v, u_, -0.15), add(m, u_, 0.18)))
    o.append(poly([(cx[3] - .75, cy - .45), (cx[3] + .35, cy - .45), (cx[3] + .75, cy + .45), (cx[3] - .35, cy + .45)], 's8', 25))
    o.append('\\filldraw[fill=s8!25,draw=s8!80!black,line width=1.1pt] (%.2f,%.2f) circle (0.6);\n' % (cx[4], cy))
    for k in range(6):
        a = math.radians(k * 30); o.append(ax((cx[4] - 0.75 * math.cos(a), cy - 0.75 * math.sin(a)), (cx[4] + 0.75 * math.cos(a), cy + 0.75 * math.sin(a))))
    for k, (n, c) in enumerate([(T('quadrat', 'cuadrado'), '4'), (T('rectangle', 'rectángulo'), '2'), (T('triangle\\\\equilàter', 'triángulo\\\\equilátero'), '3'),
                                (T('romboide', 'romboide'), T('cap', 'ninguno')), (T('cercle', 'círculo'), T('infinits', 'infinitos'))]):
        o.append(text((cx[k], 2.35), '\\textbf{\\color{blau}%s}\\\\%s' % (c, n), 'north', '\\scriptsize', ',align=center,text width=1.75cm'))
    o.append(caixa(10.1, 0.3, 18.4, 1.15, 's8', T(r"La figura simètrica queda \textbf{capgirada}, com al mirall.", r"La figura simétrica queda \textbf{dada la vuelta}, como en el espejo."), '\\faLightbulb[regular]', '\\scriptsize'))

    # ---------- TRANSLACIONS
    x0, x1 = 19.1, 27.7
    o.append(panel(x0, 0, x1, 14.6, 's9', T('Translacions', 'Traslaciones'), '\\faLongArrowAltRight'))
    o.append(text((19.4, 13.15), T(r'Fer una \textbf{translació} és fer \textbf{lliscar} una figura, sense girar-la ni capgirar-la.',
                                    r'Hacer una \textbf{traslación} es \textbf{deslizar} una figura, sin girarla ni darle la vuelta.'),
                   'west', '\\footnotesize', ',text width=8cm'))
    gx, gy = 19.4, 7.5
    o.append(grid(gx, gy, 16, 9))
    H = [(1, 1), (5, 1), (5, 3), (3, 5), (1, 3)]; V = (9, 3)
    H2 = [(a + V[0], b + V[1]) for a, b in H]
    o.append(poly(G(gx, gy, H), 's9', 30, '1.2pt') + poly(G(gx, gy, H2), 'blau', 22, '1.2pt'))
    for p, q in zip(G(gx, gy, H), G(gx, gy, H2)):
        if p != G(gx, gy, H)[3]:
            o.append('\\draw[amb!80!black,line width=.6pt,dashed,-{Stealth[length=4pt]}] %s -- %s;\n' % (P(p), P(add(q, unit(p, q), -0.08))))
    p, q = G(gx, gy, [H[3]])[0], G(gx, gy, [H2[3]])[0]
    o.append('\\draw[amb!90!black,line width=2pt,-{Stealth[length=8pt]}] %s -- %s;\n' % (P(p), P(add(q, unit(p, q), -0.1))))
    o.append('\\node[fill=white,draw=amb,rounded corners=1.5mm,font=\\scriptsize\\bfseries,inner sep=2.5pt] at (23.1,11.85) {%s};\n' % T('9 a la dreta i 3 amunt', '9 a la derecha y 3 arriba'))
    o.append(text((19.4, 6.75), T(r'\textbf{Tots els punts es mouen igual}: la mateixa distància i en la mateixa direcció. Una \textbf{fletxa} ens diu el moviment.',
                                   r'\textbf{Todos los puntos se mueven igual}: la misma distancia y en la misma dirección. Una \textbf{flecha} nos dice el movimiento.'),
                  'west', '\\footnotesize', ',text width=8cm'))
    o.append(subt(19.4, 5.55, T('Com es fa?', '¿Cómo se hace?'), 's9', 27.4))
    o.append(passos(19.4, 5.1, 8.0, [T('Llig el moviment: quants quadrets i cap on.', 'Lee el movimiento: cuántos cuadraditos y hacia dónde.'),
                                     T('Mou cada vèrtex aqueixos quadrets.', 'Mueve cada vértice esos cuadraditos.'),
                                     T('Uneix els punts nous: la figura és igual, però en un altre lloc.', 'Une los puntos nuevos: la figura es igual, pero en otro lugar.')], 's9', '\\footnotesize'))
    o.append('\\draw[s9!55,fill=white,line width=.7pt,rounded corners=2.5mm] (19.4,0.3) rectangle (27.4,2.55);\n')
    o.append(text((19.65, 2.15), T('Simetria o translació?', '¿Simetría o traslación?'), 'west', '\\footnotesize\\bfseries', ',text=s9!70!black'))
    # mini dibuixos: mirall i lliscar
    f = [(0, 0), (0.42, 0), (0.42, 0.22), (0.19, 0.22), (0.19, 0.45), (0, 0.45)]
    def sh(pts, dx, dy, col, fl=False): return poly([((-a if fl else a) + dx, b + dy) for a, b in pts], col, 30, '.9pt')
    o.append(sh(f, 19.75, 1.18, 's8') + sh(f, 21.15, 1.18, 'blau', True) + '\\draw[navy,dashed,line width=.8pt] (20.45,1.08) -- (20.45,1.73);\n')
    o.append(text((21.55, 1.4), T(r'\textbf{Simetria}: com un mirall, la figura es capgira.', r'\textbf{Simetría}: como un espejo, la figura se da la vuelta.'), 'west', '\\scriptsize', ',text width=5.75cm'))
    o.append(sh(f, 19.75, 0.45, 's9') + sh(f, 20.73, 0.45, 'blau') + '\\draw[amb!90!black,line width=1pt,-{Stealth[length=4pt]}] (20.25,0.67) -- (20.68,0.67);\n')
    o.append(text((21.55, 0.67), T(r'\textbf{Translació}: la figura llisca i no gira.', r'\textbf{Traslación}: la figura se desliza y no gira.'), 'west', '\\scriptsize', ',text width=5.75cm'))
    return ''.join(o)

def doc():
    t = T('Esquema per a repassar', 'Esquema para repasar')
    return r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
''' + T(r'\usepackage[catalan]{babel}', r'\usepackage[spanish,es-minimal,es-noshorthands]{babel}') + r'''
\usepackage[lining]{nunito}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{textcomp}
\usepackage[a4paper,landscape,top=0.9cm,bottom=1.3cm,left=1cm,right=1cm,footskip=0.7cm]{geometry}
\usepackage{amsmath}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\usepackage{fontawesome5}
\usepackage{ccicons}
\usepackage{fancyhdr}
\usepackage{enumitem}
\usepackage[most]{tcolorbox}
\usepackage[hidelinks]{hyperref}
\AtBeginDocument{\hypersetup{pdftitle={''' + t + ' · ' + T('Unitat 4: Les figures geomètriques. 5é de Primària', 'Unidad 4: Las figuras geométricas. 5º de Primaria') + r'''}}}
\definecolor{navy}{HTML}{1B2748}
\definecolor{muted}{HTML}{5D6685}
\definecolor{gridc}{HTML}{9CC7EA}
\definecolor{amb}{HTML}{F59E0B}
\definecolor{blau}{HTML}{2563EB}
\definecolor{verd}{HTML}{16A34A}
\definecolor{lila}{HTML}{9333EA}
''' + ''.join('\\definecolor{%s}{HTML}{%s}\n' % kv for kv in COLS.items()) + r'''
\setlength{\parindent}{0pt}
\hyphenpenalty=10000 \exhyphenpenalty=10000
\tikzset{every node/.append style={align=left}}
\newcommand{\pas}[2]{\tikz[baseline=(n.base)]\node[circle,fill=#1,text=white,font=\scriptsize\bfseries,inner sep=0pt,minimum size=1.15em](n){#2};}
\newcommand{\seccio}[2]{}
\input{../comu/fentmates.tex}
\fmcurs{5prim}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\raisebox{-0.32\height}{\includegraphics[height=0.62cm]{logo-gva.png}}}
\fancyfoot[R]{\scriptsize\color{muted}''' + t + T(' · Unitat 4 · 5é de Primària', r' · Unidad 4 · 5\textsuperscript{o} de Primaria') + r'''\qquad\href{https://creativecommons.org/licenses/by-nc-sa/4.0/''' + T('deed.ca', 'deed.es') + r'''}{\ccbyncsa}\ \ CC BY-NC-SA 4.0 · fentmates.org\qquad\small\thepage}
\begin{document}
\capcalera{''' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + T('Esquema per a repassar · Unitat 4', 'Esquema para repasar · Unidad 4') + '}{' + T('Les figures geomètriques', 'Las figuras geométricas') + r'''}
\vspace{2mm}
\noindent\begin{tikzpicture}[x=1cm,y=1cm]
\useasboundingbox (0,0) rectangle (27.7,15.9);
''' + pagina1() + r'''\end{tikzpicture}
\newpage
\capcalera{''' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + T('Esquema per a repassar · Unitat 4', 'Esquema para repasar · Unidad 4') + '}{' + T('Les figures geomètriques', 'Las figuras geométricas') + r'''}
\vspace{2mm}
\noindent\begin{tikzpicture}[x=1cm,y=1cm]
\useasboundingbox (0,0) rectangle (27.7,15.9);
''' + pagina2() + r'''\end{tikzpicture}
\end{document}
'''

name = 't4-esquema' + T('', '-es') + '.tex'
open(os.path.join(HERE, name), 'w', encoding='utf-8').write(doc())
print('escrit', name)
