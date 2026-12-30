# Genera t5-esquema.tex: esquema (mapa conceptual) de la unitat 5 de 5é de Primària per a repassar.
# Dues pàgines A4 apaïsades: 1) parts i lectura de les fraccions i comparació amb la unitat; 2) comparació de fraccions i
# fracció d'un nombre. Colors de cada punt dels apunts interactius.
# Ús: python3 esquema.py && pdflatex t5-esquema.tex (dues vegades). En castellà: python3 esquema-es.py
# i pdflatex t5-esquema-es.tex.
import os
ES = os.environ.get('FM_LANG') == 'es'
def T(va, es): return es if ES else va
HERE = os.path.dirname(os.path.abspath(__file__))
COLS = {'s1': '3B82F6', 's2': '8B5CF6', 's3': 'F97316', 's4': '16A34A', 's5': 'EC4899'}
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

def fr(n, d): return '\\fr{%s}{%s}' % (n, d)
def pastis(cx, cy, r, d, n, col):
    o = ''.join('\\fill[%s!55] (%.3f,%.3f) -- ++(%.2f:%.3f) arc (%.2f:%.2f:%.3f) -- cycle;\n' % (col, cx, cy, 90 - 360 * i / d, r, 90 - 360 * i / d, 90 - 360 * (i + 1) / d, r) for i in range(n))
    if d > 1: o += ''.join('\\draw[navy,line width=.7pt] (%.3f,%.3f) -- ++(%.2f:%.3f);\n' % (cx, cy, 90 - 360 * i / d, r) for i in range(d))
    return o + '\\draw[navy,line width=1pt] (%.3f,%.3f) circle (%.3f);\n' % (cx, cy, r)
def barra(x, y, w, h, d, n, col):
    s = w / d
    return ''.join('\\draw[navy,line width=.7pt%s] (%.3f,%.3f) rectangle ++(%.3f,%.3f);\n' % (',fill=%s!55' % col if i < n else ',fill=white', x + i * s, y, s, h) for i in range(d)) + '\\draw[navy,line width=1.2pt] (%.3f,%.3f) rectangle ++(%.3f,%.3f);\n' % (x, y, w, h)
def formula(x, y, t, col, font='\\normalsize\\bfseries'):
    return '\\node[fill=%s!14,draw=%s!70,rounded corners=2.5mm,font=%s,inner sep=5pt] at %s {%s};\n' % (col, col, font, P((x, y)), t)

# ================================================================= pàgina 1: què és una fracció, com es llig i la unitat
def pagina1():
    o = [root(13.85, 15.45, T('Les fraccions', 'Las fracciones'))]
    o += branca(4.3, 14.6, -1, T('què són?', '¿qué son?')), branca(23.4, 14.6, 1, T('i la unitat?', '¿y la unidad?'))
    o.append(branca(13.85, 14.6, 0, ''))
    o.append(text((14.0, 14.85), T('com es lligen?', '¿cómo se leen?'), 'west', '\\footnotesize\\itshape', ',text=muted'))

    # ---------- PARTS
    o.append(panel(0, 0, 8.6, 14.6, 's1', T('Parts de la fracció', 'Partes de la fracción'), '\\faPizzaSlice'))
    o.append(text((0.3, 13.15), T(r"Una \textbf{fracció} representa una o més parts d'una \textbf{unitat} que hem partit en \textbf{parts iguals}.", r'Una \textbf{fracción} representa una o más partes de una \textbf{unidad} que hemos partido en \textbf{partes iguales}.'), 'west', '\\footnotesize', ',text width=8.0cm'))
    o.append(pastis(2.2, 10.75, 1.45, 4, 3, 's1'))
    o.append('\\node[font=\\Huge\\bfseries,text=s1] at (4.75,11.4) {3};\n\\draw[navy,line width=1.8pt] (4.3,10.75) -- (5.2,10.75);\n\\node[font=\\Huge\\bfseries,text=navy] at (4.75,10.1) {4};\n')
    o.append(text((5.45, 11.45), T(r'\textbf{numerador}\\ parts que agafem', r'\textbf{numerador}\\ partes que cogemos'), 'west', '\\scriptsize', ',text=s1!80!black'))
    o.append(text((5.45, 10.05), T(r'\textbf{denominador}\\ parts iguals', r'\textbf{denominador}\\ partes iguales'), 'west', '\\scriptsize'))
    o.append(subt(0.3, 8.6, T('Les parts han de ser iguals', 'Las partes tienen que ser iguales'), 's1', 8.3))
    o.append(barra(0.6, 7.2, 3.2, .7, 4, 1, 's1')); o.append(text((2.2, 6.75), T(r'un quart ', r'un cuarto ') + OK, 'center', '\\scriptsize'))
    o.append('\\draw[navy,line width=.7pt,fill=s1!55] (4.8,7.2) rectangle ++(1.5,.7);\\draw[navy,line width=.7pt,fill=white] (6.3,7.2) rectangle ++(.7,.7) (7,7.2) rectangle ++(.6,.7) (7.6,7.2) rectangle ++(.4,.7);\\draw[navy,line width=1.2pt] (4.8,7.2) rectangle ++(3.2,.7);\n')
    o.append(text((6.4, 6.75), T(r'no és un quart ', r'no es un cuarto ') + KO, 'center', '\\scriptsize'))
    o.append(subt(0.3, 5.9, T("Fraccions d'una col·lecció", 'Fracciones de una colección'), 's1', 8.3))
    for k in range(9): o.append(text((0.75 + k * .62, 5.1), '{\\color{%s}\\faIcon{apple-alt}}' % ('verd' if k < 5 else 'red!80!black'), 'center', '\\large'))
    o.append(text((6.35, 5.1), T('verdes: ', 'verdes: ') + fr(5, 9), 'west', '\\footnotesize'))
    o.append(text((0.3, 4.35), T(r'5 verdes i 4 roges fan \textbf{9 en total}: el denominador és 9, no 4!', r'5 verdes y 4 rojas hacen \textbf{9 en total}: ¡el denominador es 9, no 4!'), 'north west', '\\scriptsize', ',text width=8.0cm'))
    o.append(caixa(0.3, 0.3, 8.3, 2.7, 's1', T(r"\textbf{A la vida real}: hem gastat 5 ous d'una caixa de 12, %s de la caixa. Ha plogut 3 dies de la setmana: %s de la setmana." % (fr(5, 12), fr(3, 7)), r'\textbf{En la vida real}: hemos gastado 5 huevos de una caja de 12, %s de la caja. Ha llovido 3 días de la semana: %s de la semana.' % (fr(5, 12), fr(3, 7))), '\\faGlobeEurope'))

    # ---------- LECTURA
    x0, x1 = 9.0, 18.7
    o.append(panel(x0, 0, x1, 14.6, 's5', T('Com es lligen?', '¿Cómo se leen?'), '\\faComments'))
    o.append(passos(9.3, 13.45, 9.0, [T(r'Diem el \textbf{numerador}: un, dos, tres, quatre…', r'Decimos el \textbf{numerador}: un, dos, tres, cuatro…'),
                                      T(r'Diem el \textbf{denominador} amb el seu nom. Si el numerador passa d\textquotesingle 1, en \textbf{plural}.', r'Decimos el \textbf{denominador} con su nombre. Si el numerador pasa de 1, en \textbf{plural}.')], 's5'))
    DV = T(['mig · mitjos', 'terç · terços', 'quart · quarts', 'cinqué · cinquens', 'sisé · sisens', 'seté · setens', 'huité · huitens', 'nové · novens', 'desé · desens', 'onzé · onzens', 'dotzé · dotzens'],
           ['medio · medios', 'tercio · tercios', 'cuarto · cuartos', 'quinto · quintos', 'sexto · sextos', 'séptimo · séptimos', 'octavo · octavos', 'noveno · novenos', 'décimo · décimos', 'onceavo · onceavos', 'doceavo · doceavos'])
    for k, t in enumerate(DV):
        c, f = k // 6, k % 6; x = 9.3 + c * 4.6; y = 11.2 - f * 1.12
        o.append('\\draw[s5!55,fill=white,line width=.7pt,rounded corners=2.5mm] (%.2f,%.2f) rectangle ++(4.5,.98);\n' % (x, y - .49))
        o.append(pastis(x + .5, y, .36, k + 2, 1, 's5'))
        o.append(text((x + 1.0, y), '\\textbf{%d}' % (k + 2), 'west', '\\footnotesize', ',text=s5!80!black'))
        o.append(text((x + 1.55, y), t, 'west', '\\scriptsize'))
    o.append(subt(9.3, 4.4, T('Exemples', 'Ejemplos'), 's5', 18.4))
    for x, n, d, t in ((9.5, 3, 4, T('tres quarts', 'tres cuartos')), (12.7, 2, 5, T('dos cinquens', 'dos quintos')), (15.9, 1, 8, T('un huité', 'un octavo'))):
        o.append(text((x, 3.5), fr(n, d) + '\\ \\ ' + t, 'west', '\\footnotesize'))
    o.append(caixa(9.3, 0.3, 18.4, 2.7, 's5', T(r"\textbf{Cada dia en diem}: \textbf{mitja} hora (%s), un \textbf{quart} d'hora (%s), tres \textbf{quarts} de quilo de taronges (%s)." % (fr(1, 2), fr(1, 4), fr(3, 4)), r'\textbf{Cada día las decimos}: \textbf{media} hora (%s), un \textbf{cuarto} de hora (%s), tres \textbf{cuartos} de kilo de naranjas (%s).' % (fr(1, 2), fr(1, 4), fr(3, 4))), '\\faGlobeEurope'))

    # ---------- UNITAT
    x0, x1 = 19.1, 27.7
    o.append(panel(x0, 0, x1, 14.6, 's2', T('Comparem amb la unitat', 'Comparamos con la unidad'), '\\faBalanceScale'))
    o.append(text((19.4, 13.15), T(r'La \textbf{unitat} és el tot. Per a comparar-la amb una fracció, mirem el \textbf{numerador} i el \textbf{denominador}.', r'La \textbf{unidad} es el todo. Para compararla con una fracción, miramos el \textbf{numerador} y el \textbf{denominador}.'), 'west', '\\footnotesize', ',text width=8.0cm'))
    rows = [(3, '<', T('Pròpia', 'Propia'), T('numerador \\textbf{menor}: no arriba a la unitat', 'numerador \\textbf{menor}: no llega a la unidad')),
            (4, '=', T('Igual a la unitat', 'Igual a la unidad'), T('numerador i denominador \\textbf{iguals}', 'numerador y denominador \\textbf{iguales}')),
            (7, '>', T('Impròpia', 'Impropia'), T('numerador \\textbf{major}: passa de la unitat', 'numerador \\textbf{mayor}: pasa de la unidad'))]
    for k, (n, s, a, t) in enumerate(rows):
        y = 11.3 - k * 1.95
        o.append('\\draw[s2!55,fill=white,line width=.7pt,rounded corners=2.5mm] (19.4,%.2f) rectangle (27.4,%.2f);\n' % (y - .87, y + .87))
        if n > 4: o.append(pastis(20.1, y, .52, 4, 4, 's2') + pastis(21.25, y, .52, 4, 3, 's2'))
        else: o.append(pastis(20.7, y, .65, 4, n, 's2'))
        o.append(text((22.65, y), fr(n, 4) + ' $%s$ \\textbf{1}' % s, 'center', '\\normalsize'))
        o.append(text((23.5, y), '{\\footnotesize\\color{s2!85!black}\\textbf{%s}}\\\\[1pt]%s' % (a, t), 'west', '\\scriptsize', ',text width=3.8cm'))
    o.append(subt(19.4, 5.9, T('A la recta', 'En la recta'), 's2', 27.4))
    X = lambda v: 19.8 + v * 3.4
    o.append('\\draw[navy,line width=1.2pt,-{Stealth[length=6pt]}] (19.6,4.55) -- (27.3,4.55);\n')
    for i in range(9):
        o.append('\\draw[navy,line width=%spt] (%.3f,%.2f) -- ++(0,%.2f);\n' % (('1.2', X(i / 4), 4.38, .34) if i % 4 == 0 else ('.6', X(i / 4), 4.46, .18)))
        if i % 4 == 0: o.append(text((X(i / 4), 4.3), '\\textbf{%d}' % (i // 4), 'north'))
    for n in (3, 7): o.append('\\fill[s2] (%.3f,4.55) circle (.1);\n' % X(n / 4) + text((X(n / 4), 4.75), fr(n, 4), 'south', '\\scriptsize'))
    o.append(text((19.4, 3.75), T(r'Abans de l\textquotesingle 1, pròpies; després de l\textquotesingle 1, impròpies.', r'Antes del 1, propias; después del 1, impropias.'), 'north west', '\\scriptsize', ',text width=8.0cm'))
    o.append(caixa(19.4, 0.3, 27.4, 2.7, 's2', T(r"\textbf{A la vida real}: tens 1 litre de llet i la recepta en demana %s de litre. En falta %s de litre!" % (fr(5, 4), fr(1, 4)), r'\textbf{En la vida real}: tienes 1 litro de leche y la receta pide %s de litro. ¡Falta %s de litro!' % (fr(5, 4), fr(1, 4))), '\\faGlobeEurope'))
    return ''.join(o)

# ================================================================= pàgina 2: comparar fraccions i fracció d'un nombre
def pagina2():
    o = [root(13.85, 15.45, T('Comparar i calcular', 'Comparar y calcular'))]
    o += branca(6.0, 14.6, -1, T('quina és major?', '¿cuál es mayor?')), branca(22.5, 14.6, 1, T('de quant?', '¿de cuánto?'))
    # ---------- COMPARACIÓ
    o.append(panel(0, 0, 17.0, 14.6, 's3', T('Comparació de fraccions', 'Comparación de fracciones'), '\\faNotEqual'))
    o.append(subt(0.3, 13.25, T('Gràficament', 'Gráficamente'), 's3', 16.7))
    o.append(barra(0.4, 12.1, 6.6, .6, 4, 3, 's3') + barra(0.4, 11.2, 6.6, .6, 8, 5, 's3'))
    o.append(text((7.2, 12.4), fr(3, 4), 'west', '\\scriptsize') + text((7.2, 11.5), fr(5, 8), 'west', '\\scriptsize'))
    o.append('\\draw[navy,dashed,line width=.9pt] (5.35,11.05) -- (5.35,12.85) (4.525,11.05) -- (4.525,11.95);\n')
    o.append(text((8.1, 11.95), T(r'Dibuixem les dues fraccions en \textbf{unitats iguals}. És major la que ocupa \textbf{més}.', r'Dibujamos las dos fracciones en \textbf{unidades iguales}. Es mayor la que ocupa \textbf{más}.'), 'west', '\\footnotesize', ',text width=5.7cm'))
    o.append(formula(15.4, 11.95, fr(3, 4) + ' $>$ ' + fr(5, 8), 's3'))
    for x, tit, a, b, d1, d2, t, w in ((0.3, T('Mateix denominador', 'Mismo denominador'), 5, 3, 8, 8, T(r'Els trossos són \textbf{igual de grans}. És major la que té el \textbf{numerador més gran}: té més trossos.', r'Los trozos son \textbf{igual de grandes}. Es mayor la que tiene el \textbf{numerador más grande}: tiene más trozos.'), T('més trossos', 'más trozos')),
                                    (8.65, T('Mateix numerador', 'Mismo numerador'), 3, 3, 4, 8, T(r'Hi ha els \textbf{mateixos trossos}. És major la que té el \textbf{denominador més menut}: són trossos més grans.', r'Hay los \textbf{mismos trozos}. Es mayor la que tiene el \textbf{denominador más pequeño}: son trozos más grandes.'), T('trossos més grans', 'trozos más grandes'))):
        o.append(subt(x, 10.45, tit, 's3', x + 8.05))
        o.append(pastis(x + 1.1, 8.95, .9, d1, a, 's3') + pastis(x + 6.6, 8.95, .9, d2, b, 's3'))
        o.append(formula(x + 3.85, 8.95, fr(a, d1) + ' $>$ ' + fr(b, d2), 's3'))
        o.append(text((x + 1.1, 7.95), w, 'north', '\\scriptsize\\itshape', ',text=muted'))
        o.append(text((x, 7.4), t, 'north west', '\\footnotesize', ',text width=7.9cm'))
    o.append(subt(0.3, 5.85, T('Crea fraccions majors o menors', 'Crea fracciones mayores o menores'), 's3', 16.7))
    c = [T('amb denominador 8', 'con denominador 8'), T('amb numerador 3', 'con numerador 3')]
    for x, t, big, sm in ((0.3, c[0], [(4, 8), (5, 8), (6, 8)], [(1, 8), (2, 8)]), (8.65, c[1], [(3, 7), (3, 6), (3, 5)], [(3, 9), (3, 10), (3, 11)])):
        o.append('\\draw[s3!55,fill=white,line width=.7pt,rounded corners=2.5mm] (%.2f,3.1) rectangle ++(8.05,2.4);\n' % x)
        o.append(text((x + .3, 4.75), fr(3, 8), 'west', '\\large') + text((x + .3, 3.75), t.replace(' ', '\\\\', 1), 'west', '\\scriptsize'))
        o.append(text((x + 3.0, 4.9), T('\\textbf{majors:} ', '\\textbf{mayores:} ') + ',\\ '.join(fr(*f) for f in big) + '…', 'west', '\\scriptsize'))
        o.append(text((x + 3.0, 3.75), T('\\textbf{menors:} ', '\\textbf{menores:} ') + ',\\ '.join(fr(*f) for f in sm) + ('…' if len(sm) == 3 else ''), 'west', '\\scriptsize'))
        for f in big: assert f[0] * 8 > 3 * f[1]
        for f in sm: assert f[0] * 8 < 3 * f[1]
    o.append(caixa(0.3, 0.3, 8.35, 2.7, 's3', T(r'\textbf{Compte!} Un denominador més gran no fa la fracció més gran: %s $>$ %s. Si partim la pizza entre 10, els trossos són menuts.' % (fr(1, 3), fr(1, 10)), r'\textbf{¡Cuidado!} Un denominador más grande no hace la fracción más grande: %s $>$ %s. Si partimos la pizza entre 10, los trozos son pequeños.' % (fr(1, 3), fr(1, 10))), '\\faExclamationTriangle', '\\scriptsize'))
    o.append(caixa(8.65, 0.3, 16.7, 2.7, 's3', T(r"\textbf{A la vida real}: en una cursa, l'Hugo ha fet %s del recorregut i l'Aina, %s. Va davant l'Hugo!" % (fr(11, 12), fr(7, 12)), r'\textbf{En la vida real}: en una carrera, Hugo ha hecho %s del recorrido y Aina, %s. ¡Va delante Hugo!' % (fr(11, 12), fr(7, 12))), '\\faGlobeEurope', '\\scriptsize'))

    # ---------- FRACCIÓ D'UN NOMBRE
    x0, x1 = 17.4, 27.7
    o.append(panel(x0, 0, x1, 14.6, 's4', T("Fracció d'un nombre", 'Fracción de un número'), '\\faIcon{apple-alt}'))
    o.append(formula(22.55, 12.95, fr(3, 4) + T(' de 20 = 15', ' de 20 = 15'), 's4', '\\large\\bfseries'))
    for g in range(4):
        x = 17.75 + g * 2.42
        o.append('\\draw[%s,line width=1pt,rounded corners=2.5mm] (%.2f,10.1) rectangle ++(2.3,1.75);\n' % ('s4,fill=s4!20' if g < 3 else 'muted!50,fill=white', x))
        for j in range(5): o.append(text((x + 1.15 + (((j % 3) - 1) * .62 if j < 3 else (j - 3.5) * .62), 11.35 if j < 3 else 10.65), '{\\color{%s}\\faIcon{apple-alt}}' % ('s4!85!black' if g < 3 else 'muted!45'), 'center', '\\normalsize'))
    o.append(passos(17.75, 9.65, 9.6, [T(r'\textbf{Dividim} entre el denominador: fem les parts iguals.\\ 20 : 4 = \textbf{5} en cada part', r'\textbf{Dividimos} entre el denominador: hacemos las partes iguales.\\ 20 : 4 = \textbf{5} en cada parte'),
                                       T(r'\textbf{Multipliquem} pel numerador: agafem les parts que volem.\\ 5 × 3 = \textbf{15}', r'\textbf{Multiplicamos} por el numerador: cogemos las partes que queremos.\\ 5 × 3 = \textbf{15}')], 's4', '\\footnotesize', '4pt'))
    o.append(subt(17.7, 6.95, T('Un problema', 'Un problema'), 's4', 27.4))
    o.append(text((17.7, 6.6), T(r'Un llibre té \textbf{240 pàgines} i la Marta n\textquotesingle{}ha llegit %s. Quantes n\textquotesingle{}ha llegit? Quantes li\textquotesingle{}n falten?' % fr(3, 5), r'Un libro tiene \textbf{240 páginas} y Marta ha leído %s. ¿Cuántas ha leído? ¿Cuántas le faltan?' % fr(3, 5)), 'north west', '\\footnotesize', ',text width=9.6cm'))
    for x, a, b in ((19.2, '240 : 5 = 48', T('una part', 'una parte')), (22.55, '48 × 3 = 144', T('ha llegit', 'ha leído')), (25.9, '240 − 144 = 96', T("li'n falten", 'le faltan'))):
        o.append(chip(x, 4.45, a, 's4', 's4!15', '\\footnotesize\\bfseries', 2.7)); o.append(text((x, 4.05), b, 'north', '\\scriptsize\\itshape', ',text=muted'))
    for x in (20.62, 23.92): o.append('\\draw[s4!80!black,line width=1.2pt,-{Stealth[length=5pt]}] (%.2f,4.45) -- ++(.5,0);\n' % x)
    o.append(caixa(17.7, 0.3, 27.4, 3.1, 's4', T(r"\textbf{A la vida real}: tres quarts d'hora són %s de 60 minuts: 60 : 4 = 15 i 15 × 3 = \textbf{45 minuts}. I si una jaqueta de 60\,€ està rebaixada %s, ens lleven 15\,€ i paguem \textbf{45\,€}." % (fr(3, 4), fr(1, 4)), r'\textbf{En la vida real}: tres cuartos de hora son %s de 60 minutos: 60 : 4 = 15 y 15 × 3 = \textbf{45 minutos}. Y si una chaqueta de 60\,€ está rebajada %s, nos quitan 15\,€ y pagamos \textbf{45\,€}.' % (fr(3, 4), fr(1, 4))), '\\faGlobeEurope', '\\scriptsize'))
    return ''.join(o)

def doc():
    t = T('Esquema per a repassar', 'Esquema para repasar')
    tit = T('Les fraccions. Comparació', 'Las fracciones. Comparación')
    cap = '\\capcalera{' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + T('Esquema per a repassar · Unitat 5', 'Esquema para repasar · Unidad 5') + '}{' + tit + '}\n'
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
\AtBeginDocument{\hypersetup{pdftitle={''' + t + ' · ' + T('Unitat 5: ', 'Unidad 5: ') + tit + T('. 5é de Primària', '. 5º de Primaria') + r'''}}}
\definecolor{navy}{HTML}{1B2748}
\definecolor{muted}{HTML}{5D6685}
\definecolor{verd}{HTML}{16A34A}
''' + ''.join('\\definecolor{%s}{HTML}{%s}\n' % kv for kv in COLS.items()) + r'''
\setlength{\parindent}{0pt}
\hyphenpenalty=10000 \exhyphenpenalty=10000
\tikzset{every node/.append style={align=left}}
\newcommand{\pas}[2]{\tikz[baseline=(n.base)]\node[circle,fill=#1,text=white,font=\scriptsize\bfseries,inner sep=0pt,minimum size=1.15em](n){#2};}
\newcommand{\fr}[2]{\ensuremath{\dfrac{\text{\bfseries #1}}{\text{\bfseries #2}}}}
\newcommand{\seccio}[2]{}
\input{../comu/fentmates.tex}
\fmcurs{5prim}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[R]{\scriptsize\color{muted}''' + t + T(' · Unitat 5 · 5é de Primària', r' · Unidad 5 · 5\textsuperscript{o} de Primaria') + r'''\qquad\href{https://creativecommons.org/licenses/by-nc-sa/4.0/''' + T('deed.ca', 'deed.es') + r'''}{\ccbyncsa}\ \ CC BY-NC-SA 4.0 · fentmates.org\qquad\small\thepage}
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

name = 't5-esquema' + T('', '-es') + '.tex'
open(os.path.join(HERE, name), 'w', encoding='utf-8').write(doc())
print('escrit', name)
