# Genera t3-esquema.tex: esquema (mapa conceptual) de la unitat 3 de 5é de Primària per a repassar.
# Dues pàgines A4 apaïsades: 1) la divisió (divisor de dues i de tres xifres, problemes amb diverses operacions);
# 2) múltiples, divisors i criteris de divisibilitat. Colors de cada punt dels apunts interactius.
# Ús: python3 esquema.py && pdflatex t3-esquema.tex (dues vegades). En castellà: python3 esquema-es.py
# i pdflatex t3-esquema-es.tex.
import os
ES = os.environ.get('FM_LANG') == 'es'
def T(va, es): return es if ES else va
HERE = os.path.dirname(os.path.abspath(__file__))
COLS = {'s1': '3B82F6', 's2': '8B5CF6', 's3': 'F97316', 's4': '16A34A', 's5': 'EC4899', 's6': '0EA5E9'}
OK, KO = r'{\color{verd}\faCheck}', r'{\color{red!80!black}\faTimes}'

# ---------------------------------------------------------------- dibuix
def P(p): return '(%.3f,%.3f)' % p
def text(p, t, anchor='center', font='\\footnotesize', extra=''):
    return '\\node[anchor=%s,font=%s,inner sep=1pt%s] at %s {%s};\n' % (anchor, font, extra, P(p), t)
def panel(x0, y0, x1, y1, col, title, icon):
    return ('\\fill[%s!6,rounded corners=4mm] %s rectangle %s;\n' % (col, P((x0, y0)), P((x1, y1))) +
            '\\begin{scope}\\clip[rounded corners=4mm] %s rectangle %s;\\fill[%s] %s rectangle %s;\\end{scope}\n' % (P((x0, y0)), P((x1, y1)), col, P((x0, y1 - 0.85)), P((x1, y1))) +
            '\\draw[%s,line width=1.3pt,rounded corners=4mm] %s rectangle %s;\n' % (col, P((x0, y0)), P((x1, y1))) +
            '\\node[anchor=west,text=white,font=\\large\\bfseries] at %s {%s};\n' % (P((x0 + 0.35, y1 - 0.43)), title) +
            '\\node[anchor=east,text=white,font=\\large] at %s {%s};\n' % (P((x1 - 0.35, y1 - 0.43)), icon))
def subt(x, y, t, col, x1=None):
    s = '\\node[anchor=west,font=\\small\\bfseries,text=%s!75!black,inner sep=0pt] (st) at %s {%s};\n' % (col, P((x, y)), t)
    if x1: s += '\\draw[%s!45,line width=.8pt] ([xshift=2mm]st.east) -- %s;\n' % (col, P((x1, y)))
    return s
def card(x0, y0, x1, y1, col, t, font='\\footnotesize', fill='white'):
    return ('\\draw[%s!55,fill=%s,line width=.7pt,rounded corners=2.5mm] %s rectangle %s;\n' % (col, fill, P((x0, y0)), P((x1, y1))) +
            '\\node[anchor=west,font=%s,text width=%.2fcm,inner sep=0pt] at %s {%s};\n' % (font, x1 - x0 - 0.4, P((x0 + 0.2, (y0 + y1) / 2)), t))
def caixa(x0, y0, x1, y1, col, t, icon='\\faLightbulb[regular]', font='\\footnotesize'):
    return card(x0, y0, x1, y1, col, '{\\color{%s}%s}\\ %s' % (col, icon, t), font)
def passos(x, y, w, items, col, font='\\footnotesize', sep='2pt'):
    body = ''.join('\\item %s\n' % i for i in items)
    return ('\\node[anchor=north west,font=%s,text width=%.2fcm,inner sep=0pt] at %s {\\begin{enumerate}[label=\\protect\\pas{%s}{\\arabic*},leftmargin=1.5em,labelsep=.4em,itemsep=%s,topsep=0pt,parsep=0pt]\n%s\\end{enumerate}};\n'
            % (font, w, P((x, y)), col, sep, body))
def chip(x, y, t, col, fill=None, font='\\footnotesize\\bfseries', w=None):
    return '\\node[draw=%s!70,fill=%s,rounded corners=1.5mm,font=%s,inner sep=2.5pt%s] at %s {%s};\n' % (
        col, fill or 'white', font, (',minimum width=%.2fcm' % w) if w else '', P((x, y)), t)
def tag(x, y, t, col, w=None, font='\\footnotesize\\bfseries'):
    return '\\node[fill=%s,text=white,rounded corners=1.6mm,font=%s,inner sep=3pt%s] at %s {%s};\n' % (col, font, (',minimum width=%.2fcm' % w) if w else '', P((x, y)), t)
def root(x, y, t):
    return '\\node[fill=navy,text=white,rounded corners=2.5mm,font=\\large\\bfseries,inner xsep=10pt,inner ysep=5pt] (root) at %s {%s};\n' % (P((x, y)), t)
def branca(x, ytop, side, lab):
    if side == 0:
        return '\\draw[navy,line width=1.2pt,-{Stealth[length=7pt]}] (%.2f,0 |- root.south) -- %s;\n' % (x, P((x, ytop + 0.05)))
    a = 'root.west' if side < 0 else 'root.east'
    return ('\\draw[navy,line width=1.2pt,-{Stealth[length=7pt]},rounded corners=3mm] (%s) -| %s node[pos=0.25,above,font=\\footnotesize\\itshape,text=muted,inner sep=2pt] {%s};\n'
            % (a, P((x, ytop + 0.05)), lab))

# ---------------------------------------------------------------- divisió llarga
def longdiv(D, d):
    ds = [int(c) for c in str(D)]; n = len(ds); k = 0; cur = 0
    while k < n and cur < d: cur = cur * 10 + ds[k]; k += 1
    steps = []; i = k - 1; cs = str(cur); qs = ''
    while True:
        q = cur // d; prod = q * d; rem = cur - prod
        steps.append(dict(end=i, cs=cs, q=q, prod=prod, rem=rem, down=ds[i + 1] if i + 1 < n else None))
        qs += str(q)
        if i + 1 >= n: break
        i += 1; cs = str(rem) + str(ds[i]); cur = rem * 10 + ds[i]
    q, r = int(qs), steps[-1]['rem']
    assert q == D // d and r == D % d, (D, d)
    return q, r, steps

def galera(ox, oy, D, d, col, cw=0.42, rh=0.56, font='\\large'):
    """divisió amb la disposició de l'escola, amb les restes escrites. Torna (tikz, geometria)."""
    q, r, steps = longdiv(D, d)
    ds, dd, qq = str(D), str(d), str(q)
    n = len(ds); x0 = ox + n * cw + 0.3; bw = max(len(dd), len(qq)) * cw + 0.18
    cx = lambda c: ox + c * cw + cw / 2
    o = []
    for c, ch in enumerate(ds): o.append('\\node[anchor=base,font=%s\\bfseries,text=navy] at (%.3f,%.3f) {%s};\n' % (font, cx(c), oy, ch))
    for j, ch in enumerate(dd): o.append('\\node[anchor=base,font=%s\\bfseries,text=%s!85!black] at (%.3f,%.3f) {%s};\n' % (font, col, x0 + j * cw + cw / 2, oy, ch))
    o.append('\\draw[navy,line width=1.1pt] (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f);\n' % (x0 - 0.12, oy + 0.46, x0 - 0.12, oy - 0.2, x0 - 0.12 + bw, oy - 0.2))
    for j, ch in enumerate(qq): o.append('\\node[anchor=base,font=%s\\bfseries,text=%s] at (%.3f,%.3f) {%s};\n' % (font, col, x0 + j * cw + cw / 2, oy - rh, ch))
    for s_, st in enumerate(steps):
        e = st['end']; c0 = e - len(st['cs']) + 1
        ps, rs = str(st['prod']), str(st['rem'])
        yp, yr = oy - (2 * s_ + 1) * rh, oy - (2 * s_ + 2) * rh
        for j, ch in enumerate(ps): o.append('\\node[anchor=base,font=%s,text=muted] at (%.3f,%.3f) {%s};\n' % (font, cx(e - len(ps) + 1 + j), yp, ch))
        o.append('\\node[anchor=base,font=\\normalsize,text=muted] at (%.3f,%.3f) {$-$};\n' % (cx(e - len(ps) + 1) - 0.3, yp))
        o.append('\\draw[muted!70,line width=.7pt] (%.3f,%.3f) -- (%.3f,%.3f);\n' % (ox + min(c0, e - len(ps) + 1) * cw - 0.04, yp - 0.13, ox + (e + 1) * cw + 0.02, yp - 0.13))
        for j, ch in enumerate(rs): o.append('\\node[anchor=base,font=%s\\bfseries,text=navy] at (%.3f,%.3f) {%s};\n' % (font, cx(e - len(rs) + 1 + j), yr, ch))
        if st['down'] is not None: o.append('\\node[anchor=base,font=%s\\bfseries,text=verd] at (%.3f,%.3f) {%d};\n' % (font, cx(e + 1), yr, st['down']))
    g = dict(q=q, r=r, x0=x0, bw=bw, xdiv=(ox + n * cw / 2), xdvs=x0 + len(dd) * cw / 2, yq=oy - rh,
             yr=oy - 2 * len(steps) * rh, xr=cx(n - 1), bottom=oy - 2 * len(steps) * rh, xq=lambda j: x0 + j * cw + cw / 2)
    return ''.join(o), g

# ================================================================= pàgina 1: la divisió
def pagina1():
    o = [root(13.85, 15.45, T('La divisió', 'La división'))]
    o += branca(4.3, 14.6, -1, T('dues xifres', 'dos cifras')), branca(23.4, 14.6, 1, T('per a què serveix?', '¿para qué sirve?'))
    o.append(branca(13.85, 14.6, 0, ''))
    o.append(text((14.0, 14.85), T('tres xifres', 'tres cifras'), 'west', '\\footnotesize\\itshape', ',text=muted'))

    # ---------- DIVISOR DE DUES XIFRES
    o.append(panel(0, 0, 8.6, 14.6, 's1', T('Divisor de dues xifres', 'Divisor de dos cifras'), '\\faDivide'))
    o.append(text((0.3, 13.25), T(r'Dividir és \textbf{repartir en parts iguals}. Una divisió té quatre termes:', r'Dividir es \textbf{repartir en partes iguales}. Una división tiene cuatro términos:'),
                  'west', '\\footnotesize', ',text width=8.0cm'))
    g_, g = galera(0.75, 11.55, 875, 23, 's1')
    o.append(g_)
    lab = lambda p, t, a, c: text(p, '\\textit{%s}' % t, a, '\\scriptsize', ',text=%s' % c)
    o.append(lab((g['xdiv'], 12.05), T('dividend', 'dividendo'), 'south', 'navy'))
    o.append(lab((g['xdvs'], 12.05), T('divisor', 'divisor'), 'south', 's1!80!black'))
    o.append(lab((g['x0'] + g['bw'] / 2, g['yq'] - 0.18), T('$\\uparrow$ quocient', '$\\uparrow$ cociente'), 'north', 's1!80!black'))
    o.append(lab((g['xr'] + 0.3, g['yr'] + 0.12), T('$\\leftarrow$ residu', '$\\leftarrow$ resto'), 'west', 'navy'))
    o.append(passos(4.25, 12.55, 4.1, [T(r"Agafem tantes xifres com té el divisor: \textbf{87}. Si no hi cap, n'agafem una més.", r'Cogemos tantas cifras como tiene el divisor: \textbf{87}. Si no cabe, cogemos una más.'),
                                       T(r'Quantes vegades hi cap el 23? \textbf{3} (3 × 23 = 69).', r'¿Cuántas veces cabe el 23? \textbf{3} (3 × 23 = 69).'),
                                       T(r'Restem: 87 − 69 = \textbf{18}.', r'Restamos: 87 − 69 = \textbf{18}.'),
                                       T(r'Baixem la xifra següent ({\color{verd}\textbf{5}}) i tornem a començar: 185 : 23 = \textbf{8}.', r'Bajamos la cifra siguiente ({\color{verd}\textbf{5}}) y volvemos a empezar: 185 : 23 = \textbf{8}.')], 's1', '\\scriptsize'))
    o.append(subt(0.3, 8.75, T('Exacta o entera?', '¿Exacta o entera?'), 's1', 8.3))
    o.append(card(0.3, 7.0, 4.2, 8.3, 's1', T(r'\textbf{Exacta}: el residu és \textbf{0}.\\[2pt] 96 : 24 = 4, residu 0', r'\textbf{Exacta}: el resto es \textbf{0}.\\[2pt] 96 : 24 = 4, resto 0'), '\\scriptsize'))
    o.append(card(4.4, 7.0, 8.3, 8.3, 's1', T(r'\textbf{Entera}: el residu no és 0.\\[2pt] 875 : 23 = 38, residu 1', r'\textbf{Entera}: el resto no es 0.\\[2pt] 875 : 23 = 38, resto 1'), '\\scriptsize'))
    o.append(subt(0.3, 6.45, T('La prova', 'La prueba'), 's1', 8.3))
    o.append('\\node[fill=s1!14,draw=s1!70,rounded corners=2.5mm,font=\\footnotesize\\bfseries,inner sep=5pt] at (4.3,5.6) {%s};\n'
             % T('divisor × quocient + residu = dividend', 'divisor × cociente + resto = dividendo'))
    o.append(text((4.3, 4.85), r'23 × 38 + 1 = 874 + 1 = \textbf{875}\ ' + OK, 'center', '\\footnotesize'))
    o.append(text((0.3, 4.15), T(r'{\color{s1}\faExclamationTriangle}\ El residu ha de ser sempre \textbf{més menut que el divisor}. Si no, encara hi cap una vegada més!',
                                 r'{\color{s1}\faExclamationTriangle}\ El resto tiene que ser siempre \textbf{menor que el divisor}. Si no, ¡todavía cabe una vez más!'), 'west', '\\scriptsize', ',text width=8.0cm'))
    o.append(subt(0.3, 3.3, T('Tanteja amb la taula del divisor', 'Tantea con la tabla del divisor'), 's1', 8.3))
    for k in range(1, 5):
        x = -0.68 + k * 1.98
        o.append(chip(x, 2.45, '%d × 23 = %d' % (k, 23 * k), 's1', 's1!22' if k == 3 else 'white', '\\scriptsize\\bfseries', 1.8))
    o.append(text((0.3, 1.7), T(r'87 està entre 69 i 92: hi cap \textbf{3} vegades. També pots arredonir: 87 : 23 $\approx$ 80 : 20 = 4, però 4 × 23 = 92 passa de 87. Massa! Posa 3.',
                                r'87 está entre 69 y 92: cabe \textbf{3} veces. También puedes redondear: 87 : 23 $\approx$ 80 : 20 = 4, pero 4 × 23 = 92 pasa de 87. ¡Demasiado! Pon 3.'),
                  'north west', '\\scriptsize', ',text width=8.0cm'))

    # ---------- DIVISOR DE TRES XIFRES
    x0, x1 = 9.0, 18.7
    o.append(panel(x0, 0, x1, 14.6, 's2', T('Divisor de tres xifres', 'Divisor de tres cifras'), '\\faCalculator'))
    o.append(text((9.3, 13.2), T(r'Es fa \textbf{igual}: agafem 3 xifres del dividend (o 4 si el divisor no hi cap) i \textbf{tantegem} arredonint el divisor a les centenes.',
                                 r'Se hace \textbf{igual}: cogemos 3 cifras del dividendo (o 4 si el divisor no cabe) y \textbf{tanteamos} redondeando el divisor a las centenas.'),
                  'west', '\\footnotesize', ',text width=9.1cm'))
    g_, g = galera(9.75, 11.4, 7384, 312, 's2')
    o.append(g_)
    o.append(tag(g['xdvs'], 12.15, r'312 $\approx$ 300', 's2', font='\\scriptsize\\bfseries'))
    o.append(passos(13.65, 12.25, 4.75, [T(r'738 : 312 $\rightarrow$ 700 : 300 $\approx$ \textbf{2}.\\ 2 × 312 = 624, no passa de 738 ' + OK, r'738 : 312 $\rightarrow$ 700 : 300 $\approx$ \textbf{2}.\\ 2 × 312 = 624, no pasa de 738 ' + OK),
                                         T(r'Restem i baixem el 4: 1144 : 312 $\rightarrow$ 1100 : 300 $\approx$ \textbf{3}.\\ 3 × 312 = 936 ' + OK, r'Restamos y bajamos el 4: 1144 : 312 $\rightarrow$ 1100 : 300 $\approx$ \textbf{3}.\\ 3 × 312 = 936 ' + OK),
                                         T(r'Quocient \textbf{23}, residu \textbf{208}\\ (208 és més menut que 312 ' + OK + ')', r'Cociente \textbf{23}, resto \textbf{208}\\ (208 es menor que 312 ' + OK + ')')], 's2', '\\scriptsize', '3pt'))
    o.append(subt(9.3, 8.6, T('I si la xifra no va bé?', '¿Y si la cifra no va bien?'), 's2', 18.4))
    o.append(card(9.3, 6.95, 13.75, 8.2, 's2', T(r'{\color{s2}\faArrowDown}\ \textbf{Massa gran}: el producte passa del que tens. \textbf{Baixa-la 1.}', r'{\color{s2}\faArrowDown}\ \textbf{Demasiado grande}: el producto pasa de lo que tienes. \textbf{Bájala 1.}'), '\\scriptsize'))
    o.append(card(13.95, 6.95, 18.4, 8.2, 's2', T(r'{\color{s2}\faArrowUp}\ \textbf{Massa menuda}: la resta és més gran que el divisor. \textbf{Puja-la 1.}', r'{\color{s2}\faArrowUp}\ \textbf{Demasiado pequeña}: la resta es mayor que el divisor. \textbf{Súbela 1.}'), '\\scriptsize'))
    o.append(subt(9.3, 6.4, T('Compte amb els zeros del quocient!', '¡Cuidado con los ceros del cociente!'), 's2', 18.4))
    g_, g = galera(9.75, 5.55, 25375, 125, 's2', rh=0.5)
    o.append(g_)
    o.append('\\draw[red!80!black,line width=1pt] (%.3f,%.3f) circle (0.24);\n' % (g['xq'](1), g['yq'] + 0.13))
    o.append(text((14.1, 5.75), T(r'Restem 253 − 250 = 3 i baixem el 7: \textbf{37} és més menut que 125, \textbf{no hi cap}.\\[3pt] Escrivim un \textbf{{\color{red!80!black}0} al quocient} i baixem la xifra següent: 375 : 125 = 3.\\[3pt] 25\,375 : 125 = \textbf{203}',
                                  r'Restamos 253 − 250 = 3 y bajamos el 7: \textbf{37} es menor que 125, \textbf{no cabe}.\\[3pt] Escribimos un \textbf{{\color{red!80!black}0} en el cociente} y bajamos la cifra siguiente: 375 : 125 = 3.\\[3pt] 25\,375 : 125 = \textbf{203}'),
                  'north west', '\\scriptsize', ',text width=4.3cm'))
    o.append(caixa(9.3, 0.3, 18.4, 1.75, 's2', T(r'\textbf{Fes la prova}: 312 × 23 + 208 = 7384 \ i \ 125 × 203 + 0 = 25\,375. Si et dona el dividend, està bé!',
                                              r'\textbf{Haz la prueba}: 312 × 23 + 208 = 7384 \ y \ 125 × 203 + 0 = 25\,375. Si te da el dividendo, ¡está bien!'), font='\\scriptsize'))

    # ---------- PROBLEMES
    x0, x1 = 19.1, 27.7
    o.append(panel(x0, 0, x1, 14.6, 's3', T('Problemes', 'Problemas'), '\\faPuzzlePiece'))
    o.append(passos(19.4, 13.45, 8.0, [T(r'\textbf{Llig} a poc a poc: quines dades tens i què et pregunten?', r'\textbf{Lee} despacio: ¿qué datos tienes y qué te preguntan?'),
                                       T(r'\textbf{Pensa} quines operacions cal fer i en quin ordre.', r'\textbf{Piensa} qué operaciones hay que hacer y en qué orden.'),
                                       T(r'\textbf{Calcula} pas a pas.', r'\textbf{Calcula} paso a paso.'),
                                       T(r'\textbf{Comprova} que té sentit i escriu la resposta amb les unitats.', r'\textbf{Comprueba} que tiene sentido y escribe la respuesta con las unidades.')], 's3', '\\footnotesize', '2pt'))
    o.append(subt(19.4, 10.5, T('Un exemple amb dues operacions', 'Un ejemplo con dos operaciones'), 's3', 27.4))
    o.append(text((19.4, 10.15), T(r'Una classe compra \textbf{3 caixes} de \textbf{24 retoladors} i els reparteix entre \textbf{18 alumnes}. Quants retoladors rep cada alumne?',
                                  r'Una clase compra \textbf{3 cajas} de \textbf{24 rotuladores} y los reparte entre \textbf{18 alumnos}. ¿Cuántos rotuladores recibe cada alumno?'),
                  'north west', '\\footnotesize', ',text width=8.0cm'))
    o.append(chip(21.3, 8.5, '3 × 24 = 72', 's3', 's3!15', '\\small\\bfseries', 2.6))
    o.append(chip(25.4, 8.5, '72 : 18 = 4', 's3', 's3!15', '\\small\\bfseries', 2.6))
    o.append('\\draw[s3!80!black,line width=1.3pt,-{Stealth[length=6pt]}] (22.75,8.5) -- (23.95,8.5);\n')
    o.append(text((21.3, 8.05), T('retoladors en total', 'rotuladores en total'), 'north', '\\scriptsize\\itshape', ',text=muted'))
    o.append(text((25.4, 8.05), T('per a cada alumne', 'para cada alumno'), 'north', '\\scriptsize\\itshape', ',text=muted'))
    o.append(text((23.55, 7.3), T(r'Resposta: cada alumne rep \textbf{4 retoladors}.', r'Respuesta: cada alumno recibe \textbf{4 rotuladores}.'), 'center', '\\footnotesize'))
    o.append(subt(19.4, 6.7, T('Què fem amb el residu?', '¿Qué hacemos con el resto?'), 's3', 27.4))
    o.append(text((19.4, 6.3), T(r'130 : 25 = 5, residu 5. La mateixa divisió, tres respostes:', r'130 : 25 = 5, resto 5. La misma división, tres respuestas:'), 'west', '\\scriptsize'))
    rows = [('\\faBus', T('130 persones van d\'excursió en autobusos de 25 places.', '130 personas van de excursión en autobuses de 25 plazas.'), T('6 autobusos', '6 autobuses'), T('un més que el quocient!', '¡el cociente más 1!')),
            ('\\faIcon{ticket-alt}', T('Tens 130 € i cada entrada val 25 €.', 'Tienes 130 € y cada entrada vale 25 €.'), T('5 entrades', '5 entradas'), T('el quocient', 'el cociente')),
            ('\\faCandyCane', T('Fem bosses de 25 caramels amb 130 caramels.', 'Hacemos bolsas de 25 caramelos con 130 caramelos.'), T('en sobren 5', 'sobran 5'), T('el residu', 'el resto'))]
    for k, (ic, t, a, w) in enumerate(rows):
        yt = 5.9 - k * 1.2; yb = yt - 1.05; ym = (yt + yb) / 2
        o.append('\\draw[s3!55,fill=white,line width=.7pt,rounded corners=2.5mm] (19.4,%.2f) rectangle (27.4,%.2f);\n' % (yb, yt))
        o.append(text((19.85, ym), '{\\color{s3}%s}' % ic, 'center', '\\large'))
        o.append(text((20.35, ym), t, 'west', '\\scriptsize', ',text width=3.55cm'))
        o.append(tag(25.8, ym + 0.16, a, 's3', 2.4, '\\scriptsize\\bfseries'))
        o.append(text((25.8, ym - 0.32), w, 'center', '\\scriptsize\\itshape', ',text=muted'))
    o.append(caixa(19.4, 0.3, 27.4, 1.9, 's3', T(r'\textbf{Estima abans de calcular}: 72 : 18 $\approx$ 70 : 20, entre 3 i 4. Si et dona 40, alguna cosa ha fallat!',
                                                r'\textbf{Estima antes de calcular}: 72 : 18 $\approx$ 70 : 20, entre 3 y 4. Si te da 40, ¡algo ha fallado!'), font='\\scriptsize'))
    return ''.join(o)

# ================================================================= pàgina 2: múltiples i divisors
def pagina2():
    o = [root(13.85, 15.45, T('Múltiples i divisors', 'Múltiplos y divisores'))]
    o += branca(4.5, 14.6, -1, T('multiplicar', 'multiplicar')), branca(23.25, 14.6, 1, T('sense dividir', 'sin dividir'))
    o.append(branca(13.9, 14.6, 0, ''))
    o.append(text((14.05, 14.85), T('residu 0', 'resto 0'), 'west', '\\footnotesize\\itshape', ',text=muted'))

    # ---------- MÚLTIPLES
    o.append(panel(0, 0, 9.0, 14.6, 's4', T("Múltiples d'un nombre", 'Múltiplos de un número'), '\\faFrog'))
    o.append(text((0.3, 13.2), T(r"Els \textbf{múltiples} d'un nombre s'obtenen \textbf{multiplicant-lo} per 1, 2, 3, 4… Són els salts de la granota!",
                                 r'Los \textbf{múltiplos} de un número se obtienen \textbf{multiplicándolo} por 1, 2, 3, 4… ¡Son los saltos de la rana!'),
                  'west', '\\footnotesize', ',text width=8.4cm'))
    u, X0, yl = 0.27, 0.75, 10.7
    X = lambda v: X0 + v * u
    o.append('\\draw[navy,line width=1.3pt,-{Stealth[length=6pt]}] (%.2f,%.2f) -- (%.2f,%.2f);\n' % (X(0) - 0.25, yl, X(29.5), yl))
    o.append('\\draw[navy!60,line width=.6pt] %s;\n' % ' '.join('(%.3f,%.2f) -- ++(0,0.14)' % (X(v), yl - 0.07) for v in range(29) if v % 4))
    for v in range(0, 29, 4):
        o.append('\\draw[navy,line width=1pt] (%.3f,%.2f) -- ++(0,0.3);\n' % (X(v), yl - 0.15))
        o.append(text((X(v), yl - 0.25), '\\textbf{%d}' % v, 'north', '\\footnotesize', ',text=%s' % ('navy' if v == 0 else 's4!80!black')))
        if v < 28:
            o.append('\\draw[s4,line width=1.2pt,-{Stealth[length=4pt]}] (%.3f,%.2f) .. controls (%.3f,%.2f) and (%.3f,%.2f) .. (%.3f,%.2f);\n'
                     % (X(v) + 0.04, yl + 0.18, X(v) + 0.25, yl + 1.05, X(v + 4) - 0.25, yl + 1.05, X(v + 4) - 0.04, yl + 0.18))
            o.append(text((X(v + 2), yl + 0.98), '+4', 'south', '\\scriptsize\\bfseries', ',text=s4!80!black'))
    o.append(text((X(0), yl + 0.2), '{\\color{s4!80!black}\\faFrog}', 'south', '\\normalsize'))
    o.append(text((0.3, 9.65), T(r"Múltiples de 4: \textbf{4, 8, 12, 16, 20, 24, 28…}\\ No s'acaben mai: en té \textbf{infinits}. El primer és el mateix nombre (1 × 4 = 4).",
                                r'Múltiplos de 4: \textbf{4, 8, 12, 16, 20, 24, 28…}\\ No se acaban nunca: tiene \textbf{infinitos}. El primero es el mismo número (1 × 4 = 4).'),
                  'north west', '\\footnotesize', ',text width=8.4cm'))
    o.append(subt(0.3, 7.95, T('És múltiple?', '¿Es múltiplo?'), 's4', 8.7))
    o.append(text((0.3, 7.55), T(r'Fes la divisió: si és \textbf{exacta} (residu 0), és múltiple.', r'Haz la división: si es \textbf{exacta} (resto 0), es múltiplo.'), 'west', '\\footnotesize'))
    o.append(card(0.3, 5.7, 4.45, 7.1, 's4', T(r'72 : 8 = 9, residu \textbf{0}\\[2pt]' + OK + r'\ 72 \textbf{és} múltiple de 8', r'72 : 8 = 9, resto \textbf{0}\\[2pt]' + OK + r'\ 72 \textbf{es} múltiplo de 8'), '\\scriptsize'))
    o.append(card(4.6, 5.7, 8.7, 7.1, 's4', T(r'50 : 8 = 6, residu \textbf{2}\\[2pt]' + KO + r'\ 50 \textbf{no és} múltiple de 8', r'50 : 8 = 6, resto \textbf{2}\\[2pt]' + KO + r'\ 50 \textbf{no es} múltiplo de 8'), '\\scriptsize'))
    o.append(subt(0.3, 5.15, T('Múltiples comuns', 'Múltiplos comunes'), 's4', 8.7))
    XC = lambda v: 0.95 + v * 0.205
    for k, (a, y) in enumerate(((4, 4.5), (6, 3.8))):
        o.append(text((0.3, y), '\\textbf{%d:}' % a, 'west', '\\footnotesize'))
        for v in range(a, 37, a):
            com = v % 12 == 0
            o.append(chip(XC(v), y, str(v), 's4', 's4!30' if com else 'white', '\\scriptsize\\bfseries', 0.62))
    o.append(text((0.3, 3.35), T(r'Els que estan en les dues files són els \textbf{múltiples comuns}: \textbf{12, 24, 36…}', r'Los que están en las dos filas son los \textbf{múltiplos comunes}: \textbf{12, 24, 36…}'), 'north west', '\\scriptsize', ',text width=8.4cm'))
    o.append(caixa(0.3, 0.3, 8.7, 2.45, 's4', T(r"\textbf{A la vida real}: l'autobús passa \textbf{cada 15 minuts}: 8:00, 8:15, 8:30, 8:45… La Laia va a la piscina cada 3 dies i el Pau cada 4: coincideixen \textbf{cada 12 dies}, el primer múltiple comú de 3 i 4.",
                                               r'\textbf{En la vida real}: el autobús pasa \textbf{cada 15 minutos}: 8:00, 8:15, 8:30, 8:45… Laia va a la piscina cada 3 días y Pau cada 4: coinciden \textbf{cada 12 días}, el primer múltiplo común de 3 y 4.'), '\\faBus', '\\scriptsize'))

    # ---------- DIVISORS
    x0, x1 = 9.4, 18.4
    o.append(panel(x0, 0, x1, 14.6, 's5', T("Divisors d'un nombre", 'Divisores de un número'), '\\faThLarge'))
    o.append(text((9.7, 13.2), T(r"Un nombre és \textbf{divisor} d'un altre si el divideix \textbf{exactament} (residu 0). El 3 és divisor de 12 perquè 12 : 3 = 4.",
                                 r'Un número es \textbf{divisor} de otro si lo divide \textbf{exactamente} (resto 0). El 3 es divisor de 12 porque 12 : 3 = 4.'),
                  'west', '\\footnotesize', ',text width=8.4cm'))
    o.append(subt(9.7, 12.2, T('Amb 12 quadrets fem rectangles', 'Con 12 cuadraditos hacemos rectángulos'), 's5', 18.1))
    q = 0.27
    for (xa, cols_, rows_) in ((9.8, 12, 1), (13.35, 6, 2), (15.3, 4, 3)):
        yb = 10.5
        o.append('\\filldraw[fill=s5!28,draw=s5!80!black,line width=.9pt] (%.3f,%.3f) rectangle (%.3f,%.3f);\n' % (xa, yb, xa + cols_ * q, yb + rows_ * q))
        ls = ['(%.3f,%.3f) -- ++(0,%.3f)' % (xa + i * q, yb, rows_ * q) for i in range(1, cols_)] + ['(%.3f,%.3f) -- ++(%.3f,0)' % (xa, yb + j * q, cols_ * q) for j in range(1, rows_)]
        if ls: o.append('\\draw[s5!80!black,line width=.4pt] %s;\n' % ' '.join(ls))
        o.append(text((xa + cols_ * q / 2, yb - 0.08), '\\textbf{%d × %d}' % (rows_, cols_), 'north', '\\scriptsize', ',text=s5!80!black'))
    o.append(text((17.4, 10.95), T(r'Amb 5 files\\en sobren 2 ' + KO, r'Con 5 filas\\sobran 2 ' + KO), 'center', '\\scriptsize', ',align=center,text=muted'))
    o.append(text((9.7, 9.55), T(r'Divisors de 12: \textbf{1, 2, 3, 4, 6 i 12}', r'Divisores de 12: \textbf{1, 2, 3, 4, 6 y 12}'), 'west', '\\footnotesize'))
    o.append(subt(9.7, 8.85, T("Busca'ls per parelles", 'Búscalos por parejas'), 's5', 18.1))
    vals = [1, 2, 3, 4, 6, 12]; XD = lambda k: 11.0 + k * 1.15; yd = 6.7
    for i, j, hgt in ((0, 5, 1.75), (1, 4, 1.12), (2, 3, 0.52)):
        xa, xb = XD(i), XD(j)
        o.append('\\draw[s5!80!black,line width=1.1pt] (%.3f,%.2f) .. controls (%.3f,%.2f) and (%.3f,%.2f) .. (%.3f,%.2f);\n' % (xa, yd + 0.28, xa, yd + 0.28 + hgt, xb, yd + 0.28 + hgt, xb, yd + 0.28))
        o.append(text(((xa + xb) / 2, yd + 0.28 + 0.75 * hgt), '\\textbf{%d × %d}' % (vals[i], vals[j]), 'center', '\\scriptsize', ',fill=s5!6,text=s5!80!black'))
    for k, v in enumerate(vals):
        o.append('\\node[circle,fill=s5,text=white,font=\\small\\bfseries,inner sep=0pt,minimum size=0.55cm] at (%.3f,%.2f) {%d};\n' % (XD(k), yd, v))
    o.append(text((9.7, 6.1), T(r'Prova 1, 2, 3… i fes parelles que donen 12. Quan es repeteixen (4 × 3), ja els tens tots.',
                                r'Prueba 1, 2, 3… y haz parejas que den 12. Cuando se repiten (4 × 3), ya los tienes todos.'),
                  'north west', '\\scriptsize', ',text width=8.4cm'))
    o.append(subt(9.7, 5.0, T('Múltiple o divisor?', '¿Múltiplo o divisor?'), 's5', 18.1))
    o.append('\\node[fill=s5!16,draw=s5!70,rounded corners=2.5mm,font=\\large\\bfseries,inner sep=6pt] at (13.9,4.15) {12 = 3 × 4};\n')
    o.append(text((12.35, 4.15), T(r'12 és \textbf{múltiple}\\de 3 i de 4', r'12 es \textbf{múltiplo}\\de 3 y de 4'), 'east', '\\scriptsize', ',align=right'))
    o.append(text((15.45, 4.15), T(r'3 i 4 són \textbf{divisors}\\de 12', r'3 y 4 son \textbf{divisores}\\de 12'), 'west', '\\scriptsize'))
    o.append(text((13.9, 3.4), T(r"L'1 és divisor de tots els nombres, i cada nombre és divisor d'ell mateix.", r'El 1 es divisor de todos los números, y cada número es divisor de sí mismo.'), 'north', '\\scriptsize', ',text width=8.2cm,align=center,text=muted'))
    o.append(caixa(9.7, 0.3, 18.1, 2.3, 's5', T(r"\textbf{Nombres primers}: només tenen \textbf{2 divisors}, l'1 i ell mateix: 2, 3, 5, 7, 11, 13, 17, 19, 23… El 12 no és primer: en té 6.",
                                                r'\textbf{Números primos}: solo tienen \textbf{2 divisores}, el 1 y él mismo: 2, 3, 5, 7, 11, 13, 17, 19, 23… El 12 no es primo: tiene 6.'), '\\faStar', '\\scriptsize'))

    # ---------- CRITERIS DE DIVISIBILITAT
    x0, x1 = 18.8, 27.7
    o.append(panel(x0, 0, x1, 14.6, 's6', T('Criteris de divisibilitat', 'Criterios de divisibilidad'), '\\faSearch'))
    o.append(text((19.1, 13.2), T(r'Per a saber si un nombre és divisible per 2, 5, 10 o 3 \textbf{sense fer la divisió}, mirem les seues xifres:',
                                  r'Para saber si un número es divisible entre 2, 5, 10 o 3 \textbf{sin hacer la división}, miramos sus cifras:'),
                  'west', '\\footnotesize', ',text width=8.3cm'))
    hi = lambda s: s[:-1] + '{\\color{s6!85!black}\\textbf{%s}}' % s[-1]
    crit = [('2', T(r"L'última xifra és \textbf{0, 2, 4, 6 o 8}: el nombre és \textbf{parell}.", r'La última cifra es \textbf{0, 2, 4, 6 u 8}: el número es \textbf{par}.'),
             hi('346') + ' ' + OK + r'\qquad ' + hi('351') + ' ' + KO),
            ('5', T(r"L'última xifra és \textbf{0 o 5}.", r'La última cifra es \textbf{0 o 5}.'), hi('235') + ' ' + OK + r'\qquad ' + hi('452') + ' ' + KO),
            ('10', T(r"L'última xifra és \textbf{0}.", r'La última cifra es \textbf{0}.'), hi('470') + ' ' + OK + r'\qquad ' + hi('405') + ' ' + KO),
            ('3', T(r'La \textbf{suma de les xifres} és múltiple de 3.', r'La \textbf{suma de las cifras} es múltiplo de 3.'),
             r'372: 3+7+2 = 12 ' + OK + r'\quad 410: 4+1+0 = 5 ' + KO)]
    for k, (n, rule, ex) in enumerate(crit):
        yt = 12.35 - k * 2.3; yb = yt - 2.0; ym = (yt + yb) / 2
        o.append('\\draw[s6!55,fill=white,line width=.7pt,rounded corners=2.5mm] (19.1,%.2f) rectangle (27.4,%.2f);\n' % (yb, yt))
        o.append('\\node[circle,fill=s6,text=white,font=\\large\\bfseries,inner sep=0pt,minimum size=1.05cm] at (19.85,%.2f) {%s};\n' % (ym, n))
        o.append(text((20.6, ym + 0.4), T(r'\textbf{Per %s}: ' % n, r'\textbf{Entre %s}: ' % n) + rule, 'west', '\\footnotesize', ',text width=6.6cm'))
        o.append(text((20.6, ym - 0.5), ex, 'west', '\\footnotesize', ',text width=6.6cm'))
    o.append(caixa(19.1, 0.3, 27.4, 2.55, 's6', T(r'\textbf{A la vida real}: 28 alumnes volen fer equips iguals sense que en sobre cap. Poden fer equips de 2, 4, 7 o 14: \textbf{els divisors de 28}!',
                                                 r'\textbf{En la vida real}: 28 alumnos quieren hacer equipos iguales sin que sobre ninguno. Pueden hacer equipos de 2, 4, 7 o 14: ¡\textbf{los divisores de 28}!'), '\\faUsers', '\\scriptsize'))
    assert [v for v in range(1, 13) if 12 % v == 0] == vals and [v for v in range(2, 28) if 28 % v == 0] == [2, 4, 7, 14]
    assert 72 % 8 == 0 and 50 % 8 == 2 and 3 * 24 == 72 and 72 // 18 == 4 and divmod(130, 25) == (5, 5)
    return ''.join(o)

def doc():
    t = T('Esquema per a repassar', 'Esquema para repasar')
    tit = T('La divisió. Múltiples i divisors', 'La división. Múltiplos y divisores')
    cap = '\\capcalera{' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + T('Esquema per a repassar · Unitat 3', 'Esquema para repasar · Unidad 3') + '}{' + tit + '}\n'
    return r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
''' + T(r'\usepackage[catalan]{babel}', r'\usepackage[spanish,es-minimal,es-noshorthands]{babel}') + r'''
\usepackage[lining]{nunito}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{textcomp}
\DeclareUnicodeCharacter{2212}{\textminus}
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
\AtBeginDocument{\hypersetup{pdftitle={''' + t + ' · ' + T('Unitat 3: ', 'Unidad 3: ') + tit + T('. 5é de Primària', '. 5º de Primaria') + r'''}}}
\definecolor{navy}{HTML}{1B2748}
\definecolor{muted}{HTML}{5D6685}
\definecolor{verd}{HTML}{16A34A}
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
\fancyfoot[R]{\scriptsize\color{muted}''' + t + T(' · Unitat 3 · 5é de Primària', r' · Unidad 3 · 5\textsuperscript{o} de Primaria') + r'''\qquad\href{https://creativecommons.org/licenses/by-nc-sa/4.0/''' + T('deed.ca', 'deed.es') + r'''}{\ccbyncsa}\ \ CC BY-NC-SA 4.0 · fentmates.org\qquad\small\thepage}
\begin{document}
''' + cap + r'''\vspace{2mm}
\noindent\begin{tikzpicture}[x=1cm,y=1cm]
\useasboundingbox (0,0) rectangle (27.7,15.9);
''' + pagina1() + r'''\end{tikzpicture}
\newpage
''' + cap + r'''\vspace{2mm}
\noindent\begin{tikzpicture}[x=1cm,y=1cm]
\useasboundingbox (0,0) rectangle (27.7,15.9);
''' + pagina2() + r'''\end{tikzpicture}
\end{document}
'''

name = 't3-esquema' + T('', '-es') + '.tex'
open(os.path.join(HERE, name), 'w', encoding='utf-8').write(doc())
print('escrit', name)
