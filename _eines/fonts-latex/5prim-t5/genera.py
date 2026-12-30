# Genera t5-fitxa-exercicis.tex i t5-fitxa-solucions.tex
# (5é de Primària, Unitat 5: Les fraccions. Comparació)
# Ús (des d'aquesta carpeta):  python3 genera.py && pdflatex t5-fitxa-exercicis.tex && pdflatex t5-fitxa-solucions.tex
# Versió en castellà: python3 genera-es.py (executa aquest fitxer amb FM_LANG=es; cada text és T(valencià, castellà))
# i compila t5-fitxa-exercicis-es.tex i t5-fitxa-solucions-es.tex.
#
# Cada exercici és (estrelles, TeX). El mateix TeX serveix per a les dues fitxes: les respostes van dins de
# \resp{amplada}{resposta}, \vf{V/M}, \marca{0/1}, \sino{0/1}, \enc{text}{0/1} o \ifsol ... \else ... \fi, i a la fitxa
# d'exercicis es veuen buides. Els apartats segueixen els 4 punts dels apunts interactius (materials/5prim/fraccions.html),
# amb el color de cada punt. Molts exercicis són situacions de la vida real.
# Les fraccions s'escriuen amb F(n, d) i, per a completar, amb FR(n, d); pastis() i barra() les dibuixen (sol=True: pintades
# només a les solucions). Els resultats es calculen o es comproven amb CHK().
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
def N(n):
    """nombres: 4 xifres sense separador; de 5 en amunt, grups de tres amb espai fi"""
    s = str(n)
    if n < 10000: return s
    g = []
    while s: g.insert(0, s[-3:]); s = s[:-3]
    return '\\,'.join(g)
def solt(t): return '\\ifsol\\par\\solt{%s}\\fi' % t
def tz(cmds, s=1, extra=''):
    return ('\\begin{tikzpicture}[x=%scm,y=%scm,baseline=(current bounding box.center),line join=round,line cap=round%s]\n' % (s, s, extra)
            + '\n'.join(cmds) + '\n\\end{tikzpicture}')

# ---------------------------------------------------------------- fraccions
from fractions import Fraction as Fq
def F(n, d): return '\\fr{%s}{%s}' % (n, d)
def FR(n, d): return '\\fresp{%s}{%s}' % (n, d)      # fracció per a completar
def pastis(d, n, r=0.85, sol=False, units=1):
    """cercle partit en d parts amb n pintades; sol=True: només pintades a les solucions; units: quantes unitats"""
    o = []
    for u in range(units):
        cx = u * (2 * r + 0.25); on = []
        for i in range(d):
            if u * d + i < n: on.append('\\fill[%s] (%.3f,0) -- ++(%.2f:%.3f) arc (%.2f:%.2f:%.3f) -- cycle;' % ('solc!45' if sol else 'sc!55', cx, 90 - 360 * i / d, r, 90 - 360 * i / d, 90 - 360 * (i + 1) / d, r))
        o.append(('\\ifsol %s\\fi' if sol else '%s') % ''.join(on))
        if d > 1: o += ['\\draw[navy,line width=.8pt] (%.3f,0) -- ++(%.2f:%.3f);' % (cx, 90 - 360 * i / d, r) for i in range(d)]
        o.append('\\draw[navy,line width=1.1pt] (%.3f,0) circle (%.3f);' % (cx, r))
    return tz(o)
def barra(d, n, w=3.4, h=0.7, sol=False, units=1, rows=1):
    o = []; c = d // rows; s = w / c
    for u in range(units):
        x0 = u * w
        on = ['\\fill[%s] (%.3f,%.3f) rectangle ++(%.3f,%.3f);' % ('solc!45' if sol else 'sc!55', x0 + (i % c) * s, -(i // c) * h, s, h) for i in range(d) if u * d + i < n]
        o.append(('\\ifsol %s\\fi' if sol else '%s') % ''.join(on))
        for i in range(d): o.append('\\draw[navy,line width=.7pt] (%.3f,%.3f) rectangle ++(%.3f,%.3f);' % (x0 + (i % c) * s, -(i // c) * h, s, h))
        o.append('\\draw[navy,line width=1.4pt] (%.3f,%.3f) rectangle ++(%.3f,%.3f);' % (x0, -(rows - 1) * h, w, rows * h))
    return tz(o)
def sg(a, b):
    a, b = Fq(*a), Fq(*b)
    return '$<$' if a < b else '$>$' if a > b else '$=$'
def signe(x): return '\\signe{%s}' % x
NV = 'zero un dos tres quatre cinc sis set huit nou deu onze dotze'.split(); NE = 'cero un dos tres cuatro cinco seis siete ocho nueve diez once doce'.split()
DVA = {2: ('mig', 'mitjos'), 3: ('terç', 'terços'), 4: ('quart', 'quarts'), 5: ('cinqué', 'cinquens'), 6: ('sisé', 'sisens'), 7: ('seté', 'setens'), 8: ('huité', 'huitens'), 9: ('nové', 'novens'), 10: ('desé', 'desens'), 11: ('onzé', 'onzens'), 12: ('dotzé', 'dotzens')}
DES = {2: ('medio', 'medios'), 3: ('tercio', 'tercios'), 4: ('cuarto', 'cuartos'), 5: ('quinto', 'quintos'), 6: ('sexto', 'sextos'), 7: ('séptimo', 'séptimos'), 8: ('octavo', 'octavos'), 9: ('noveno', 'novenos'), 10: ('décimo', 'décimos'), 11: ('onceavo', 'onceavos'), 12: ('doceavo', 'doceavos')}
def llig(n, d): return T(NV[n] + ' ' + DVA[d][n > 1], NE[n] + ' ' + DES[d][n > 1])
def de(n, d, N_):
    CHK(N_ % d == 0, n, d, N_); return N_ // d * n
def op(n, d, N_): return '%s : %d = %s' % (N(N_), d, N(N_ // d)) + ('' if n == 1 else ';\\ %s × %d = %s' % (N(N_ // d), n, N(de(n, d, N_))))

S_ = []  # [(color, títol, icona, [(estrelles, tex)])]

# =====================================================================
# 1. Fraccions: parts i lectura
# =====================================================================
def fig4(items): return '\\par\\smallskip\\noindent ' + ''.join('\\begin{minipage}[t]{%.3f\\linewidth}\\centering %s\\end{minipage}' % (1 / len(items), i) for i in items) + '\\par'
G1 = [(pastis(4, 3), 3, 4), (barra(5, 2), 2, 5), (pastis(8, 5), 5, 8), (barra(12, 7, rows=2, h=.6), 7, 12)]
G2 = [(pastis(3, 2, sol=True), 2, 3), (barra(6, 5, sol=True), 5, 6), (pastis(8, 3, sol=True), 3, 8), (barra(10, 7, sol=True, rows=2, h=.6), 7, 10)]
def desig(cuts, circ=False):
    if circ: return tz(['\\fill[sc!55] (0,0) -- (90:.85) arc (90:-50:.85) -- cycle;'] + ['\\draw[navy,line width=.8pt] (0,0) -- (%d:.85);' % a for a in cuts] + ['\\draw[navy,line width=1.1pt] (0,0) circle (.85);'])
    return tz(['\\fill[sc!55] (0,0) rectangle (%.2f,.7);' % cuts[0]] + ['\\draw[navy,line width=.7pt] (%.2f,0) -- ++(0,.7);' % c for c in cuts] + ['\\draw[navy,line width=1.4pt] (0,0) rectangle (3.4,.7);'])
ROW3 = [((5, 9), None), ((1, 7), None), (None, (7, 10)), (None, (4, 11)), ((3, 2), None)]
def bandera():
    o = []; cols = ['red!60'] * 3 + ['blau!60'] * 5 + ['yellow!75'] * 2
    for i, c in enumerate(cols): o.append('\\ifsol\\fill[%s] (%d,%d) rectangle ++(1,1);\\fi\\draw[navy,line width=.8pt] (%d,%d) rectangle ++(1,1);' % (c, i % 5, -(i // 5), i % 5, -(i // 5)))
    return tz(o, .85)
S_.append(('s1', T('Fraccions: parts i lectura', 'Fracciones: partes y lectura'), '\\faPizzaSlice', [
 (1, T('Quina fracció està pintada? Escriu-la amb xifres i amb lletres.', '¿Qué fracción está pintada? Escríbela con cifras y con letras.')
     + fig4([g + '\\\\[7pt]' + FR(n, d) + '\\\\[5pt]' + R('3.3cm', llig(n, d)) for g, n, d in G1])
     + recorda(T(r'el \textbf{denominador} (baix) diu en quantes parts \textbf{iguals} partim la unitat. El \textbf{numerador} (dalt) diu quantes n\textquotesingle{}agafem.', r'el \textbf{denominador} (abajo) dice en cuántas partes \textbf{iguales} partimos la unidad. El \textbf{numerador} (arriba) dice cuántas cogemos.'))),
 (1, T('Pinta la fracció que s\'indica en cada figura.', 'Pinta la fracción que se indica en cada figura.')
     + fig4([F(n, d) + '\\\\[7pt]' + g for g, n, d in G2])),
 (1, T('Completa la taula.', 'Completa la tabla.')
     + centre('\\renewcommand{\\arraystretch}{2.3}\\begin{tabular}{|l|' + 'w{c}{2.55cm}|' * 5 + '}\\hline \\cellcolor{sc!18}\\textbf{%s} & ' % T('Fracció', 'Fracción')
              + ' & '.join(F(*a) if a else FR(*b) for a, b in ROW3) + '\\\\\\hline \\cellcolor{sc!18}\\textbf{%s} & ' % T('Es llig', 'Se lee')
              + ' & '.join(R('2.2cm', llig(*a)) if a else llig(*b) for a, b in ROW3) + '\\\\\\hline\\end{tabular}')),
 (2, T(r'Marca amb una creu les figures que tenen pintat \textbf{un quart}. Pensa si les parts són iguals!', r'Marca con una cruz las figuras que tienen pintado \textbf{un cuarto}. ¡Piensa si las partes son iguales!')
     + fig4([g + '\\\\[7pt]\\marca{%d}' % k for g, k in ((pastis(4, 1), 1), (desig([1.5, 2.2, 2.8]), 0), (barra(4, 1), 1), (desig([90, -50, -120, 170], True), 0))])
     + solt(T('A la segona i a la quarta figura les quatre parts no són iguals.', 'En la segunda y en la cuarta figura las cuatro partes no son iguales.'))),
 (2, T(r"Per a fer truites hem gastat \textbf{5 ous} d'una caixa de \textbf{12}. Quina fracció de la caixa hem gastat? I quina fracció queda?", r'Para hacer tortillas hemos gastado \textbf{5 huevos} de una caja de \textbf{12}. ¿Qué fracción de la caja hemos gastado? ¿Y qué fracción queda?')
     + tasks(2, [T('Hem gastat: ', 'Hemos gastado: ') + FR(5, 12), T('Queden: ', 'Quedan: ') + FR(7, 12)])),
 (2, T('Escriu la fracció que correspon a cada situació.', 'Escribe la fracción que corresponde a cada situación.')
     + tasks(2, [T('3 dies de la setmana: ', '3 días de la semana: ') + FR(3, 7), T("5 mesos de l'any: ", '5 meses del año: ') + FR(5, 12), T("9 hores d'un dia: ", '9 horas de un día: ') + FR(9, 24), T("25 minuts d'una hora: ", '25 minutos de una hora: ') + FR(25, 60)], 'after-item-skip=9pt')),
 (2, T(r"A l'equip d'atletisme de l'escola hi ha \textbf{5 xiques} i \textbf{4 xics}. Quina fracció de l'equip són xiques? ", r'En el equipo de atletismo de la escuela hay \textbf{5 chicas} y \textbf{4 chicos}. ¿Qué fracción del equipo son chicas? ')
     + FR(5, 9) + solt(T('En total són 5 + 4 = 9 persones: el denominador és 9, no 4.', 'En total son 5 + 4 = 9 personas: el denominador es 9, no 4.'))),
 (3, T('Dissenya la bandera del teu equip: pinta ', 'Diseña la bandera de tu equipo: pinta ') + F(3, 10) + T(r' de \textbf{roig}, ', r' de \textbf{rojo}, ') + F(5, 10) + T(r' de \textbf{blau} i la resta de \textbf{groc}. Quina fracció és groga? ', r' de \textbf{azul} y el resto de \textbf{amarillo}. ¿Qué fracción es amarilla? ') + FR(2, 10)
     + centre(bandera()) + solt(T('Els quadres es poden triar de moltes maneres: 3 de rojos, 5 de blaus i 2 de grocs.', 'Los cuadros se pueden elegir de muchas maneras: 3 rojos, 5 azules y 2 amarillos.'))),
]))
CHK(3 + 5 + 2 == 10 and 5 + 7 == 12)

# =====================================================================
# 2. Comparació de fraccions amb la unitat
# =====================================================================
L9 = [(3, 7), (9, 9), (8, 5), (12, 11), (6, 10), (4, 4), (1, 8), (15, 6)]
TIP = [T('pròpia', 'propia'), T('igual a 1', 'igual a 1'), T('impròpia', 'impropia')]
def tip(n, d): return TIP[0 if n < d else 1 if n == d else 2]
L10 = [(5, 6), (7, 4), (3, 3), (2, 9), (10, 7), (11, 12), (8, 8), (100, 99)]
def recta(sol_pts, d=4, U=4.4, m=3):
    o = ['\\draw[navy,line width=1.2pt,-{Stealth[length=6pt]}] (-0.2,0) -- (%.2f,0);' % (m * U + .5)]
    for i in range(m * d + 1):
        b = i % d == 0
        o.append('\\draw[navy,line width=%spt] (%.3f,%.2f) -- ++(0,%.2f);' % ('1.2' if b else '.6', i * U / d, -.17 if b else -.1, .34 if b else .2))
        if b: o.append('\\node[font=\\bfseries,anchor=north] at (%.3f,-.22) {%d};' % (i * U / d, i // d))
    o.append('\\ifsol')
    for n in sol_pts: o.append('\\fill[solc] (%.3f,0) circle (.1);\\node[anchor=south,text=solc,font=\\mano\\small] at (%.3f,.12) {%s};' % (n * U / d, n * U / d, F(n, d)))
    o.append('\\else\\path (0,1);\\fi')
    return tz(o)
S_.append(('s2', T('Comparació de fraccions amb la unitat', 'Comparación de fracciones con la unidad'), '\\faBalanceScale', [
 (1, T(r'Escriu davall de cada fracció si és \textbf{pròpia}, \textbf{impròpia} o \textbf{igual a 1}.', r'Escribe debajo de cada fracción si es \textbf{propia}, \textbf{impropia} o \textbf{igual a 1}.')
     + tasks(4, [F(n, d) + '\\\\[5pt]' + R('2.3cm', tip(n, d)) for n, d in L9], 'after-item-skip=9pt')
     + recorda(T(r'\textbf{pròpia}: numerador menor que el denominador (menor que 1). \textbf{Impròpia}: numerador major que el denominador (major que 1).', r'\textbf{propia}: numerador menor que el denominador (menor que 1). \textbf{Impropia}: numerador mayor que el denominador (mayor que 1).'))),
 (1, T('Escriu el signe que falta: $<$, $=$ o $>$.', 'Escribe el signo que falta: $<$, $=$ o $>$.')
     + tasks(4, [F(n, d) + '\\ ' + signe(sg((n, d), (1, 1))) + r'\ \textbf{1}' for n, d in L10], 'after-item-skip=9pt')),
 (2, T('Cada figura sencera és una unitat. Quina fracció està pintada?', 'Cada figura entera es una unidad. ¿Qué fracción está pintada?')
     + fig4([pastis(4, 5, .75, units=2) + '\\\\[7pt]' + FR(5, 4), barra(5, 8, 2.5, units=2) + '\\\\[7pt]' + FR(8, 5), pastis(3, 6, .75, units=2) + '\\\\[7pt]' + FR(6, 3)])
     + solt(T('Totes tres són majors que la unitat: són impròpies.', 'Las tres son mayores que la unidad: son impropias.'))),
 (2, T('Situa aquestes fraccions a la recta: ', 'Sitúa estas fracciones en la recta: ') + ',\\ \\ '.join(F(n, 4) for n in (1, 4, 7, 10)) + T('. Quines són majors que la unitat? ', '. ¿Cuáles son mayores que la unidad? ')
     + R('2.4cm', F(7, 4) + T(' i ', ' y ') + F(10, 4)) + centre(recta([1, 4, 7, 10]))),
 (2, T(r"Tens \textbf{un brik d'1 litre} de llet. En tens prou per a cada recepta? Encercla \textbf{Sí} o \textbf{No}.", r'Tienes \textbf{un brik de 1 litro} de leche. ¿Tienes bastante para cada receta? Rodea \textbf{Sí} o \textbf{No}.')
     + tasks(3, [T('Flam: ', 'Flan: ') + F(3, 4) + ' L\\\\[4pt]\\sino{1}', T('Crema: ', 'Natillas: ') + F(5, 4) + ' L\\\\[4pt]\\sino{0}', T('Arròs amb llet: ', 'Arroz con leche: ') + F(4, 4) + ' L\\\\[4pt]\\sino{1}'])
     + solt(T('Flam: en sobra 1/4 de litre. Crema: en falta 1/4 de litre. Arròs amb llet: hi ha just.', 'Flan: sobra 1/4 de litro. Natillas: falta 1/4 de litro. Arroz con leche: hay justo.'))),
 (2, T('Quant falta per a arribar a la unitat?', '¿Cuánto falta para llegar a la unidad?')
     + tasks(1, [T('El Marc ha recorregut ', 'Marc ha recorrido ') + F(7, 10) + T(" d'una cursa. Li falten ", ' de una carrera. Le faltan ') + FR(3, 10) + T(' de la cursa.', ' de la carrera.'),
                 T('La bateria del mòbil està a ', 'La batería del móvil está a ') + F(5, 8) + T('. Li falten ', '. Le faltan ') + FR(3, 8) + T(' per a estar plena.', ' para estar llena.'),
                 T('Ja hem pintat ', 'Ya hemos pintado ') + F(4, 9) + T(' del mural. En queden ', ' del mural. Quedan ') + FR(5, 9) + T(' per pintar.', ' por pintar.')], 'after-item-skip=9pt')),
 (3, T('Completa cada fracció.', 'Completa cada fracción.')
     + tasks(1, [T('El numerador més gran que fa que la fracció siga pròpia: ', 'El numerador más grande que hace que la fracción sea propia: ') + '\\frn{6}{7}',
                 T('El numerador més menut que fa que la fracció siga impròpia: ', 'El numerador más pequeño que hace que la fracción sea impropia: ') + '\\frn{8}{7}',
                 T('El denominador que fa que la fracció siga igual a la unitat: ', 'El denominador que hace que la fracción sea igual a la unidad: ') + '\\frd{7}{7}'], 'after-item-skip=9pt')),
 (3, T(r"Per a una festa hem comprat \textbf{3 pizzes} partides en \textbf{8 trossos} iguals cadascuna. Hi ha \textbf{19 convidats} i cadascun es menja un tros. Quina fracció de pizza es mengen entre tots? ", r'Para una fiesta hemos comprado \textbf{3 pizzas} partidas en \textbf{8 trozos} iguales cada una. Hay \textbf{19 invitados} y cada uno se come un trozo. ¿Qué fracción de pizza se comen entre todos? ')
     + FR(19, 8) + T(r'\par\smallskip Quantes pizzes senceres es mengen? ', r'\par\smallskip ¿Cuántas pizzas enteras se comen? ') + R('1cm', '2') + T('\\quad Quina fracció de pizza sobra? ', '\\quad ¿Qué fracción de pizza sobra? ') + FR(5, 8)
     + solt(T('2 pizzes són 16 trossos i de la tercera se\'n mengen 3: en sobren 8 − 3 = 5.', '2 pizzas son 16 trozos y de la tercera se comen 3: sobran 8 − 3 = 5.'))),
]))
CHK(divmod(19, 8) == (2, 3) and 3 * 8 - 19 == 5)

# =====================================================================
# 3. Comparació de fraccions
# =====================================================================
G17 = [((3, 4), (5, 8)), ((2, 5), (1, 2)), ((2, 3), (4, 6))]
D18 = [((3, 7), (5, 7)), ((8, 9), (4, 9)), ((1, 6), (5, 6)), ((9, 10), (7, 10))]
N19 = [((3, 5), (3, 8)), ((2, 9), (2, 3)), ((7, 12), (7, 10)), ((5, 6), (5, 11))]
CHK([sg(*p) for p in G17] == ['$>$', '$<$', '$=$'] and [sg(*p) for p in D18] == ['$<$', '$>$', '$<$', '$>$'] and [sg(*p) for p in N19] == ['$>$', '$<$', '$<$', '$>$'])
def cmpt(L): return tasks(4, [F(*a) + '\\ ' + signe(sg(a, b)) + '\\ ' + F(*b) for a, b in L])
O1 = [(5, 9), (2, 9), (8, 9), (4, 9)]; O2 = [(3, 5), (3, 10), (3, 4), (3, 8)]
def ordre(L, s, rev=False): return (' %s ' % signe(s)).join(FR(*x) for x in sorted(L, key=lambda t: Fq(*t), reverse=rev))
CHK(all(Fq(n, 9) > Fq(4, 9) for n in (5, 6, 7, 8, 9)) and all(Fq(5, d) > Fq(5, 8) for d in range(1, 8)) and all(Fq(3, d) < Fq(3, 7) for d in (8, 9, 10, 11)) and all(Fq(n, 12) < Fq(7, 12) for n in range(1, 7)))
POD = [('Aina', 'Aina', 7), ('Hugo', 'Hugo', 11), ('Lola', 'Lola', 5), ('Nil', 'Nil', 9)]
CHK([Fq(4, d) for d in (8, 7, 6)] == sorted(Fq(4, d) for d in range(1, 20) if Fq(4, 9) < Fq(4, d) < Fq(4, 5)))
OB = T('Per exemple', 'Por ejemplo')
S_.append(('s3', T('Comparació de fraccions', 'Comparación de fracciones'), '\\faNotEqual', [
 (1, T(r'\textbf{Gràficament.} Pinta les dues fraccions i escriu el signe: $<$, $=$ o $>$.', r'\textbf{Gráficamente.} Pinta las dos fracciones y escribe el signo: $<$, $=$ o $>$.')
     + fig4([barra(a[1], a[0], 4.6, .62, True) + '\\\\[5pt]' + barra(b[1], b[0], 4.6, .62, True) + '\\\\[8pt]' + F(*a) + '\\ ' + signe(sg(a, b)) + '\\ ' + F(*b) for a, b in G17])),
 (1, T(r'\textbf{Mateix denominador.} Escriu el signe que falta.', r'\textbf{Mismo denominador.} Escribe el signo que falta.') + cmpt(D18)
     + recorda(T(r'amb el \textbf{mateix denominador}, és major la que té el \textbf{numerador més gran}: té més trossos.', r'con el \textbf{mismo denominador}, es mayor la que tiene el \textbf{numerador más grande}: tiene más trozos.'))),
 (1, T(r'\textbf{Mateix numerador.} Escriu el signe que falta.', r'\textbf{Mismo numerador.} Escribe el signo que falta.') + cmpt(N19)
     + recorda(T(r'amb el \textbf{mateix numerador}, és major la que té el \textbf{denominador més menut}: els trossos són més grans.', r'con el \textbf{mismo numerador}, es mayor la que tiene el \textbf{denominador más pequeño}: los trozos son más grandes.'))),
 (2, T('Ordena les fraccions.', 'Ordena las fracciones.')
     + tasks(1, [T('De menor a major: ', 'De menor a mayor: ') + ',\\ '.join(F(*x) for x in O1) + '\\quad$\\rightarrow$\\quad ' + ordre(O1, '$<$'),
                 T('De major a menor: ', 'De mayor a menor: ') + ',\\ '.join(F(*x) for x in O2) + '\\quad$\\rightarrow$\\quad ' + ordre(O2, '$>$', True)], 'after-item-skip=10pt')),
 (2, T(r'\textbf{Crea fraccions.} Escriu dues fraccions que complisquen cada condició.', r'\textbf{Crea fracciones.} Escribe dos fracciones que cumplan cada condición.')
     + tasks(2, [T('Majors que ', 'Mayores que ') + F(4, 9) + T(' amb denominador 9: ', ' con denominador 9: ') + '\\\\[6pt]' + FR(5, 9) + T('\\ i\\ ', '\\ y\\ ') + FR(7, 9),
                 T('Menors que ', 'Menores que ') + F(7, 12) + T(' amb denominador 12: ', ' con denominador 12: ') + '\\\\[6pt]' + FR(3, 12) + T('\\ i\\ ', '\\ y\\ ') + FR(6, 12),
                 T('Majors que ', 'Mayores que ') + F(5, 8) + T(' amb numerador 5: ', ' con numerador 5: ') + '\\\\[6pt]' + FR(5, 7) + T('\\ i\\ ', '\\ y\\ ') + FR(5, 6),
                 T('Menors que ', 'Menores que ') + F(3, 7) + T(' amb numerador 3: ', ' con numerador 3: ') + '\\\\[6pt]' + FR(3, 8) + T('\\ i\\ ', '\\ y\\ ') + FR(3, 10)], 'after-item-skip=10pt')
     + solt(T('Hi ha altres respostes bones. a) Numerador major que 4. b) Numerador menor que 7. c) Denominador menor que 8. d) Denominador major que 7.', 'Hay otras respuestas buenas. a) Numerador mayor que 4. b) Numerador menor que 7. c) Denominador menor que 8. d) Denominador mayor que 7.'))),
 (2, T('Escriu un nombre que faça certa cada comparació.', 'Escribe un número que haga cierta cada comparación.')
     + tasks(4, ['\\frn{6}{8}\\ $>$\\ ' + F(5, 8), '\\frn{2}{11}\\ $<$\\ ' + F(4, 11), '\\frd{3}{9}\\ $<$\\ ' + F(3, 5), '\\frd{2}{4}\\ $>$\\ ' + F(2, 7)])
     + solt(T('Hi ha altres respostes. a) 6 o més. b) Menys de 4. c) 6 o més. d) Un denominador de l\'1 al 6.', 'Hay otras respuestas. a) 6 o más. b) Menos de 4. c) 6 o más. d) Un denominador del 1 al 6.'))),
 (2, T('La Laia i el Pau han comprat dues pizzes iguals. La Laia s\'ha menjat ', 'Laia y Pau han comprado dos pizzas iguales. Laia se ha comido ') + F(5, 8) + T(' de la seua i el Pau, ', ' de la suya y Pau, ') + F(3, 8) + T(' de la seua. Qui ha menjat més? ', ' de la suya. ¿Quién ha comido más? ') + R('1.8cm', T('la Laia', 'Laia'))
     + T(r'\par\smallskip A qui li queda més pizza? ', r'\par\smallskip ¿A quién le queda más pizza? ') + R('1.8cm', T('al Pau', 'a Pau')) + solt(T('5/8 > 3/8. A la Laia li queden 3/8 i al Pau, 5/8.', '5/8 > 3/8. A Laia le quedan 3/8 y a Pau, 5/8.'))),
 (2, T("Dues botelles iguals: la blava té aigua fins a ", 'Dos botellas iguales: la azul tiene agua hasta ') + F(2, 3) + T(' i la verda, fins a ', ' y la verde, hasta ') + F(2, 5) + T('. Quina té més aigua? ', '. ¿Cuál tiene más agua? ') + R('2cm', T('la blava', 'la azul')) + T(' Per què? ', ' ¿Por qué? ')
     + T(r'\ifsol\par\solt{Totes dues tenen 2 parts, però els terços són més grans que els cinquens: 2/3 > 2/5.}\else\par\vspace{1.2cm}\fi', r'\ifsol\par\solt{Las dos tienen 2 partes, pero los tercios son más grandes que los quintos: 2/3 > 2/5.}\else\par\vspace{1.2cm}\fi')),
 (2, T(r"En una cursa popular, quan sona la sirena cada corredor ha fet aquesta part del recorregut. Qui va primer, segon, tercer i quart?", r'En una carrera popular, cuando suena la sirena cada corredor ha hecho esta parte del recorrido. ¿Quién va primero, segundo, tercero y cuarto?')
     + centre('\\qquad '.join('\\textbf{%s}: %s' % (v, F(n, 12)) for v, _, n in POD))
     + centre('\\quad '.join('%d%s ' % (i, T(['r', 'n', 'r', 't'][i - 1], '.º')) + R('2.2cm', p[0]) for i, p in enumerate(sorted(POD, key=lambda p: -p[2]), 1)))),
 (3, T('El Biel diu: «', 'Biel dice: «') + F(1, 8) + T(' de coca és més que ', ' de bizcocho es más que ') + F(1, 6) + T(', perquè 8 és més gran que 6». Té raó? Explica-ho amb un dibuix o amb paraules.', ', porque 8 es más grande que 6». ¿Tiene razón? Explícalo con un dibujo o con palabras.')
     + T(r'\ifsol\par\solt{No. Si partim la coca en 8 trossos, cada tros és més menut que si la partim en 6: 1/8 < 1/6.}\else\par\vspace{2cm}\fi', r'\ifsol\par\solt{No. Si partimos el bizcocho en 8 trozos, cada trozo es más pequeño que si lo partimos en 6: 1/8 < 1/6.}\else\par\vspace{2cm}\fi')),
 (3, T(r'\textbf{Endevina, endevinalla.} Soc una fracció amb numerador 4. Soc major que ', r'\textbf{Adivina, adivinanza.} Soy una fracción con numerador 4. Soy mayor que ') + F(4, 9) + T(' i menor que ', ' y menor que ') + F(4, 5) + T('. Quines fraccions puc ser? ', '. ¿Qué fracciones puedo ser? ')
     + FR(4, 6) + '\\ \\ ' + FR(4, 7) + '\\ \\ ' + FR(4, 8)),
]))

# =====================================================================
# 4. Fracció d'un nombre
# =====================================================================
def grups(n, d, k):
    o = []
    for g in range(d):
        x = g * 1.95
        o.append('\\ifsol%s\\fi\\draw[sc!70,line width=1pt,rounded corners=2.5mm] (%.2f,0) rectangle ++(1.8,1.25);' % ('\\fill[solc!18,rounded corners=2.5mm] (%.2f,0) rectangle ++(1.8,1.25);' % x if g < n else '', x))
        for j in range(k): o.append('\\node[text=sc!85!black] at (%.2f,%.2f) {\\small\\faIcon{apple-alt}};' % (x + .9 + (j % 2 - .5) * .7 if k > 1 else x + .9, .9 - (j // 2) * .55))
    return tz(o)
C30 = [(1, 4, 36), (1, 5, 45), (1, 10, 250), (3, 4, 24), (2, 5, 35), (5, 6, 42), (3, 8, 120), (7, 10, 300), (4, 9, 1800)]
CHK([de(*c) for c in C30] == [9, 9, 25, 18, 14, 35, 45, 210, 800])
H31 = [(1, 2), (1, 4), (3, 4), (2, 3), (1, 5)]
CHK([de(n, d, 60) for n, d in H31] == [30, 15, 45, 40, 12])
CHK(de(5, 8, 24) == 15 and de(3, 5, 240) == 144 and de(1, 4, 60) == 15 and [de(2, 7, 84), de(4, 7, 84)] == [24, 48] and 84 - 72 == 12)
CHK(de(2, 3, 60) == 40 and de(3, 4, 48) == 36 and de(5, 6, 900) == 750 and 750 // 10 == 75 and de(1, 4, 24) == 6 and de(2, 5, 50) == 20)
S_.append(('s4', T("Fracció d'un nombre", 'Fracción de un número'), '\\faIcon{apple-alt}', [
 (1, T('Pinta els grups que calguen i completa.', 'Pinta los grupos que hagan falta y completa.')
     + tasks(2, [grups(2, 3, 4) + '\\\\[6pt]' + F(2, 3) + ' de 12 = ' + R('1.2cm', str(de(2, 3, 12))), grups(3, 4, 2) + '\\\\[6pt]' + F(3, 4) + ' de 8 = ' + R('1.2cm', str(de(3, 4, 8)))])
     + recorda(T(r"per a calcular la fracció d'un nombre, \textbf{dividim} entre el denominador i \textbf{multipliquem} pel numerador.", r'para calcular la fracción de un número, \textbf{dividimos} entre el denominador y \textbf{multiplicamos} por el numerador.'))),
 (1, T('Calcula.', 'Calcula.')
     + tasks(3, [F(n, d) + ' de %s = ' % N(x) + R('1.5cm', N(de(n, d, x))) + '\\ifsol\\\\\\solt{\\footnotesize %s}\\fi' % op(n, d, x) for n, d, x in C30], 'after-item-skip=9pt')),
 (2, T(r'Una hora té \textbf{60 minuts}. Quants minuts són?', r'Una hora tiene \textbf{60 minutos}. ¿Cuántos minutos son?')
     + centre('\\renewcommand{\\arraystretch}{2.3}\\begin{tabular}{|l|' + 'w{c}{2cm}|' * 5 + '}\\hline\\cellcolor{sc!18}\\textbf{%s} & ' % T("Fracció d'hora", 'Fracción de hora') + ' & '.join(F(*h) for h in H31)
              + '\\\\\\hline\\cellcolor{sc!18}\\textbf{%s} & ' % T('Minuts', 'Minutos') + ' & '.join(R('1.4cm', str(de(n, d, 60))) for n, d in H31) + '\\\\\\hline\\end{tabular}')),
 (2, T(r'En una classe hi ha \textbf{24 alumnes} i ', r'En una clase hay \textbf{24 alumnos} y ') + F(5, 8) + T(' es queden al menjador.', ' se quedan en el comedor.')
     + tasks(2, [T('Es queden: ', 'Se quedan: ') + R('4.2cm', op(5, 8, 24)), T("Se'n van a casa: ", 'Se van a casa: ') + R('3cm', '24 − 15 = 9')])),
 (2, T(r'El llibre de la Marta té \textbf{240 pàgines} i ja n\textquotesingle{}ha llegit ', r'El libro de Marta tiene \textbf{240 páginas} y ya ha leído ') + F(3, 5) + '.'
     + tasks(2, [T('Ha llegit: ', 'Ha leído: ') + R('5.2cm', op(3, 5, 240)), T("Li'n falten: ", 'Le faltan: ') + R('3.2cm', '240 − 144 = 96')])),
 (2, T(r'\textbf{Rebaixes!} Una jaqueta costava \textbf{60\,€} i ara li descompten ', r'\textbf{¡Rebajas!} Una chaqueta costaba \textbf{60\,€} y ahora le descuentan ') + F(1, 4) + T(' del preu.', ' del precio.')
     + tasks(2, [T('Descompte: ', 'Descuento: ') + R('3.4cm', '60 : 4 = 15 €'), T('Preu rebaixat: ', 'Precio rebajado: ') + R('3.4cm', '60 − 15 = 45 €')])),
 (2, T(r'En un hort hi ha \textbf{84 arbres}: ', r'En un huerto hay \textbf{84 árboles}: ') + F(2, 7) + T(' són tarongers, ', ' son naranjos, ') + F(4, 7) + T(" són llimeres i la resta, oliveres. Quants arbres hi ha de cada classe?", ' son limoneros y el resto, olivos. ¿Cuántos árboles hay de cada clase?')
     + tasks(3, [T('Tarongers: ', 'Naranjos: ') + R('1.5cm', '24'), T('Llimeres: ', 'Limoneros: ') + R('1.5cm', '48'), T('Oliveres: ', 'Olivos: ') + R('1.5cm', '12')])
     + solt('84 : 7 = 12;\\quad 12 × 2 = 24;\\quad 12 × 4 = 48;\\quad 84 − 24 − 48 = 12')),
 (3, T(r'\textbf{Quin premi tries?} Has guanyat un concurs i pots quedar-te ', r'\textbf{¿Qué premio eliges?} Has ganado un concurso y puedes quedarte ') + F(2, 3) + T(r' de \textbf{60\,€} o ', r' de \textbf{60\,€} o ') + F(3, 4) + T(r' de \textbf{48\,€}. Amb quin tens més diners? ', r' de \textbf{48\,€}. ¿Con cuál tienes más dinero? ')
     + R('3cm', T('2/3 de 60 €', '2/3 de 60 €')) + solt('%s\\quad>\\quad %s' % (op(2, 3, 60), op(3, 4, 48))) + '\\ifsol\\else\\par\\vspace{.9cm}\\fi'),
 (3, T(r"El dipòsit d'aigua de l'hort escolar té \textbf{900 litres} quan està ple. Ara està ple fins a ", r'El depósito de agua del huerto escolar tiene \textbf{900 litros} cuando está lleno. Ahora está lleno hasta ') + F(5, 6) + T(r'. Quants litres hi ha? Quantes regadores de \textbf{10 litres} podem omplir?', r'. ¿Cuántos litros hay? ¿Cuántas regaderas de \textbf{10 litros} podemos llenar?')
     + tasks(2, [T('Litres: ', 'Litros: ') + R('5.4cm', op(5, 6, 900)), T('Regadores: ', 'Regaderas: ') + R('3.2cm', '750 : 10 = 75')])),
 (3, T(r"L'Anna s'ha gastat \textbf{6\,€}, que són ", r'Anna se ha gastado \textbf{6\,€}, que son ') + F(1, 4) + T(' dels diners que tenia. Quants diners tenia? ', ' del dinero que tenía. ¿Cuánto dinero tenía? ') + R('1.6cm', '24 €')
     + centre(tz([('\\fill[sc!40] (0,0) rectangle (2.2,.8);' if i == 0 else '') + '\\draw[navy,line width=1pt] (%.1f,0) rectangle ++(2.2,.8);' % (i * 2.2) + ('\\node[font=\\bfseries] at (1.1,.4) {6 €};' if i == 0 else '\\ifsol\\node[font=\\mano,text=solc] at (%.1f,.4) {6 €};\\fi' % (i * 2.2 + 1.1)) for i in range(4)]))
     + solt(T('Si una part són 6 €, les 4 parts són 6 × 4 = 24 €.', 'Si una parte son 6 €, las 4 partes son 6 × 4 = 24 €.'))),
 (3, T(r'\textbf{Inventa} un problema de la vida real que es resolga calculant ', r'\textbf{Inventa} un problema de la vida real que se resuelva calculando ') + F(2, 5) + ' de 50.'
     + T(r'\ifsol\par\solt{Resposta oberta. Per exemple: «Un autobús té 50 places i 2/5 estan ocupades. Quantes persones hi ha a l\textquotesingle{}autobús?» 50 : 5 = 10;\ 10 × 2 = 20 persones.}\else\par\vspace{1.8cm}\fi',
         r'\ifsol\par\solt{Respuesta abierta. Por ejemplo: «Un autobús tiene 50 plazas y 2/5 están ocupadas. ¿Cuántas personas hay en el autobús?» 50 : 5 = 10;\ 10 × 2 = 20 personas.}\else\par\vspace{1.8cm}\fi')),
]))

# =====================================================================
COLS_SEC = {'s1': '3B82F6', 's2': '8B5CF6', 's3': 'F97316', 's4': '16A34A'}
TIT = T("Les fraccions. Comparació", "Las fracciones. Comparación")
CURS = T("5é de Primària", r"5\textsuperscript{o} de Primaria")

def preamble(sol):
    t = T('Solucions de la fitxa', 'Soluciones de la ficha') if sol else T("Fitxa d'exercicis", 'Ficha de ejercicios')
    meta = T(r'''\usepackage[hidelinks,pdftitle={%s de la unitat 5: %s. 5é de Primària},pdfsubject={Matemàtiques 5é de Primària},pdfkeywords={fraccions, numerador, denominador, fracció pròpia, fracció impròpia, comparació de fraccions, fracció d'un nombre}]{hyperref}''',
             r'''\usepackage[hidelinks]{hyperref}
\AtBeginDocument{\hypersetup{pdftitle={%s de la unidad 5: %s. 5º de Primaria},pdfsubject={Matemáticas 5º de Primaria},pdfkeywords={fraccions, numerador, denominador, fracció pròpia, fracció impròpia, comparació de fraccions, fracció d'un nombre}}}''') % (t, TIT)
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
\fancyhead[C]{\small\color{muted}''' + t + T(' · Unitat 5 · ', ' · Unidad 5 · ') + CURS + r'''}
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
  \fancyfoot[R]{\scriptsize\color{muted}\href{https://creativecommons.org/licenses/by-nc-sa/4.0/''' + T('deed.ca', 'deed.es') + r'''}{\ccbyncsa}\ \ CC BY-NC-SA 4.0 · fentmates.org\qquad\small\thepage}}

% ---------- apartats amb el color de cada punt dels apunts ----------
\renewcommand{\seccio}[4]{\colorlet{sc}{#1}%
  \begin{tcolorbox}[colback=#1,colframe=#1,coltext=white,arc=3mm,boxrule=0pt,left=2.5mm,right=3mm,top=1.6mm,bottom=1.6mm]
  \tikz[baseline=(n.base)]\node[circle,fill=white,text=#1,font=\large\bfseries,inner sep=1.5pt,minimum size=1.7em](n){#2};\ \ {\Large\bfseries #3}\hfill{\Large #4}
  \end{tcolorbox}\par\vspace{4pt}}
% cada exercici va sencer en una caixa: no es parteix mai entre dues pàgines
\newenvironment{exbloc}{\par\medskip\noindent\vbox\bgroup\hsize\linewidth\parskip4pt\lineskiplimit3pt\lineskip5pt\relax}{\par\egroup\par}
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
% fraccions: \fr escrita, \fresp per a completar (dos quadres), \frn només el numerador i \frd només el denominador
\newcommand{\fr}[2]{\ensuremath{\dfrac{\text{\bfseries\,#1\,}}{\text{\bfseries\,#2\,}}}}
\newcommand{\buit}[1]{\tikz[baseline=(q.base)]\node[draw=sc!80,dashed,line width=.7pt,rounded corners=1.5pt,inner sep=0pt,minimum width=.78cm,minimum height=.56cm](q){\mano\color{solc}\ifsol #1\else\phantom{0}\fi};}
\newcommand{\pfr}[2]{\ensuremath{\dfrac{\raisebox{2pt}{#1}}{\rule{0pt}{.5cm}#2}}}
\newcommand{\fresp}[2]{\pfr{\buit{#1}}{\buit{#2}}}
\newcommand{\frn}[2]{\ensuremath{\dfrac{\raisebox{2pt}{\buit{#1}}}{\text{\bfseries #2}}}}
\newcommand{\frd}[2]{\ensuremath{\dfrac{\text{\bfseries #1}}{\rule{0pt}{.5cm}\buit{#2}}}}
\newcommand{\signe}[1]{\tikz[baseline=-3.5pt]{\draw[navy,line width=.8pt] (0,0) circle (.29);\ifsol\node[text=solc,font=\boldmath] at (0,0) {#1};\fi}}
\newcommand{\caixa}[1]{\tikz[baseline=-3.5pt]{\draw[navy,line width=.8pt,rounded corners=2pt] (0,-0.25) rectangle (0.5,0.25);\ifsol\node[font=\mano,text=solc] at (0.25,0) {#1};\fi}}
\newcommand{\vf}[1]{\caixa{#1}}
\newcommand{\marca}[1]{\tikz[baseline=-3.5pt]{\draw[navy,line width=.8pt,rounded corners=2pt] (0,-0.25) rectangle (0.5,0.25);\ifsol\ifnum#1=1 \draw[solc,line width=1.6pt] (0.1,-0.15)--(0.4,0.15) (0.1,0.15)--(0.4,-0.15);\fi\fi}}
\newcommand{\sino}[1]{\tikz[baseline=-3.5pt]{\node[font=\small\bfseries,inner sep=2pt] (s) at (0,0) {Sí}; \node[font=\small\bfseries,inner sep=2pt] (n) at (1.1,0) {No};
  \ifsol\ifnum#1=1 \draw[solc,line width=1.2pt] (s) ellipse (0.36 and 0.26);\else\draw[solc,line width=1.2pt] (n) ellipse (0.4 and 0.26);\fi\fi}}
\newcommand{\cerc}[1]{\ifsol\tikz[baseline=(c.base)]\node[draw=solc,circle,inner sep=1pt,line width=.9pt](c){#1};\else#1\fi}
\newcommand{\enc}[2]{\tikz[baseline=(t.base)]{\node[font=\large\bfseries,inner sep=3pt,minimum width=0.9cm] (t) at (0,0) {#1};\ifsol\ifnum#2=1 \draw[solc,line width=1.3pt] (t.center) ellipse (0.45 and 0.32);\fi\fi}}
'''

def build(sol):
    out = [preamble(sol), '\\sol%s\n' % ('true' if sol else 'false')]
    out.append(r'''
\begin{document}
\thispagestyle{primera}

\capcalera{''' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + (T('Solucions de la fitxa · Unitat 5', 'Soluciones de la ficha · Unidad 5') if sol else T("Fitxa d'exercicis · Unitat 5", 'Ficha de ejercicios · Unidad 5')) + r'''}{''' + TIT + r'''}
\makeatletter\gdef\fm@cursnom{''' + T('5é Primària', r'5\textsuperscript{o} Primaria') + r'''}\makeatother
''')
    if not sol:
        out.append('\\vspace{8pt}\n\\noindent %s: \\rule{%s}{0.4pt}\\hfill %s: \\rule{1.8cm}{0.4pt}\\hfill %s: \\rule{2.4cm}{0.4pt}\n' % T(('Nom', '9.2cm', 'Curs', 'Data'), ('Nombre', '8.4cm', 'Curso', 'Fecha')))
    out.append(r'''\vspace{8pt}

\begin{tcolorbox}[colback=soft,colframe=soft,arc=2.5mm,left=3mm,right=3mm,top=1.5mm,bottom=1.5mm]
\small ''' + (T(r"Les respostes estan escrites en \solt{blau}. Als exercicis de crear fraccions o inventar problemes hi ha més d'una resposta bona.",
                    r"Las respuestas están escritas en \solt{azul}. En los ejercicios de crear fracciones o inventar problemas hay más de una respuesta buena.")
             if sol else T(r"Exercicis de tres nivells:\quad \estrelles{1}\ fàcil \qquad \estrelles{2}\ mitjà \qquad \estrelles{3}\ repte.\\[2pt] Escriu cada nombre de la fracció en el seu quadre. Si dubtes, \textbf{fes un dibuix}: parteix la unitat en parts iguals i pinta. En els problemes, escriu la resposta amb les unitats.",
                           r"Ejercicios de tres niveles:\quad \estrelles{1}\ fácil \qquad \estrelles{2}\ medio \qquad \estrelles{3}\ reto.\\[2pt] Escribe cada número de la fracción en su cuadro. Si dudas, \textbf{haz un dibujo}: parte la unidad en partes iguales y pinta. En los problemas, escribe la respuesta con las unidades.")) + r'''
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
    name = ('t5-fitxa-solucions' if sol else 't5-fitxa-exercicis') + T('', '-es') + '.tex'
    open(os.path.join(HERE, name), 'w', encoding='utf-8').write(''.join(out))

build(False); build(True)
print(sum(len(s[3]) for s in S_), 'exercicis,', NCHK[0], 'comprovacions')
