# Genera t3-fitxa-exercicis.tex i t3-fitxa-solucions.tex
# (5é de Primària, Unitat 3: La divisió. Múltiples i divisors)
# Ús (des d'aquesta carpeta):  python3 genera.py && pdflatex t3-fitxa-exercicis.tex && pdflatex t3-fitxa-solucions.tex
# Versió en castellà: python3 genera-es.py (executa aquest fitxer amb FM_LANG=es; cada text és T(valencià, castellà))
# i compila t3-fitxa-exercicis-es.tex i t3-fitxa-solucions-es.tex.
#
# Cada exercici és (estrelles, TeX). El mateix TeX serveix per a les dues fitxes: les respostes van dins de
# \resp{amplada}{resposta}, \vf{V/M}, \marca{0/1}, \sino{0/1}, \enc{text}{0/1} o \ifsol ... \else ... \fi, i a la fitxa
# d'exercicis es veuen buides. Els apartats segueixen els 5 punts dels apunts interactius (materials/5prim/divisio.html),
# amb el color de cada punt. Molts exercicis són situacions de la vida real.
# Les divisions es dibuixen amb galera() com a l'escola (dividend | divisor, quocient davall del divisor, amb les restes
# escrites a les solucions). Tots els resultats es calculen o es comproven amb CHK().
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

# ---------------------------------------------------------------- divisió llarga
def longdiv(D, d):
    ds = [int(c) for c in str(D)]; n = len(ds); k = 0; cur = 0
    while k < n and cur < d: cur = cur * 10 + ds[k]; k += 1
    assert cur >= d, (D, d)
    steps = []; i = k - 1; cs = str(cur); qs = ''
    while True:
        q = cur // d; prod = q * d; rem = cur - prod
        steps.append(dict(end=i, cur=cur, cs=cs, q=q, prod=prod, rem=rem, down=ds[i + 1] if i + 1 < n else None))
        qs += str(q)
        if i + 1 >= n: break
        i += 1; cs = str(rem) + str(ds[i]); cur = rem * 10 + ds[i]
    q, r = int(qs), steps[-1]['rem']
    CHK(q == D // d and r == D % d, D, d)
    return q, r, steps

CW, RH = 0.42, 0.58
def galera(D, d, prova=True):
    """divisió amb la disposició de l'escola. A la fitxa d'exercicis només hi ha el dividend i el divisor (i l'espai
    per a fer-la, de la mateixa mida que a les solucions); a les solucions, tots els passos amb les restes escrites."""
    q, r, steps = longdiv(D, d)
    ds, dd, qq = str(D), str(d), str(q)
    n = len(ds); x0 = n * CW + 0.3; bw = max(len(dd), len(qq)) * CW + 0.18
    rows = 2 * len(steps) + 1
    cx = lambda c: c * CW + CW / 2
    o = ['\\path (-0.3,0.5) rectangle (%.2f,%.2f);' % (x0 + bw + 0.05, -(rows - 1) * RH - 0.3)]
    for c, ch in enumerate(ds): o.append('\\node[anchor=base,font=\\large\\bfseries] at (%.3f,0) {%s};' % (cx(c), ch))
    for j, ch in enumerate(dd): o.append('\\node[anchor=base,font=\\large\\bfseries,text=sc!85!black] at (%.3f,0) {%s};' % (x0 + j * CW + CW / 2, ch))
    o.append('\\draw[navy,line width=1.1pt] (%.3f,0.46) -- (%.3f,-0.2) -- (%.3f,-0.2);' % (x0 - 0.12, x0 - 0.12, x0 - 0.12 + bw))
    so = []
    for j, ch in enumerate(qq): so.append('\\node[anchor=base,font=\\large\\mano,text=solc] at (%.3f,%.3f) {%s};' % (x0 + j * CW + CW / 2, -RH, ch))
    for s_, st in enumerate(steps):
        e = st['end']; c0 = e - len(st['cs']) + 1
        ps, rs = str(st['prod']), str(st['rem'])
        pr, rr = 2 * s_ + 1, 2 * s_ + 2
        for j, ch in enumerate(ps): so.append('\\node[anchor=base,font=\\large\\mano,text=solc!55] at (%.3f,%.3f) {%s};' % (cx(e - len(ps) + 1 + j), -pr * RH, ch))
        so.append('\\node[anchor=base,font=\\mano,text=solc!55] at (%.3f,%.3f) {$-$};' % (cx(e - len(ps) + 1) - 0.32, -pr * RH))
        so.append('\\draw[solc!45,line width=.7pt] (%.3f,%.3f) -- (%.3f,%.3f);' % (min(c0, e - len(ps) + 1) * CW - 0.04, -pr * RH - 0.13, (e + 1) * CW + 0.02, -pr * RH - 0.13))
        for j, ch in enumerate(rs): so.append('\\node[anchor=base,font=\\large\\mano,text=solc] at (%.3f,%.3f) {%s};' % (cx(e - len(rs) + 1 + j), -rr * RH, ch))
        if st['down'] is not None: so.append('\\node[anchor=base,font=\\large\\mano,text=verd] at (%.3f,%.3f) {%d};' % (cx(e + 1), -rr * RH, st['down']))
    o.append('\\ifsol\n' + '\n'.join(so) + '\n\\fi')
    out = tz(o, extra=',baseline=0pt')
    if prova:
        out += '\\\\[3pt]{\\small ' + T('Prova', 'Prueba') + ':}\\\\[1pt]{\\footnotesize ' + R('3.2cm', '%s × %s + %s = %s' % (N(d), N(q), N(r), N(D))) + '}'
    return out

S_ = []  # [(color, títol, icona, [(estrelles, tex)])]

# =====================================================================
# 1. Divisions amb divisor de dues xifres
# =====================================================================
E2 = [(936, 24), (2575, 35), (4862, 57), (7409, 68)]
for D, d in E2: longdiv(D, d)
CHK([divmod(D, d) for D, d in E2] == [(39, 0), (73, 20), (85, 17), (108, 65)])
TB = [(None, 25, 14, 7), (1000, 32, None, None), (None, 48, 20, 15), (650, None, 26, 0)]
CHK(25 * 14 + 7 == 357 and divmod(1000, 32) == (31, 8) and 48 * 20 + 15 == 975 and 650 // 26 == 25 and 650 % 25 == 0)
def tcell(v, sol): return '\\resp{1.5cm}{%s}' % N(sol) if v is None else '\\textbf{%s}' % N(v)
TBS = [(357, 25, 14, 7), (1000, 32, 31, 8), (975, 48, 20, 15), (650, 25, 26, 0)]
CHK(divmod(432, 18) == (24, 0) and divmod(1250, 24) == (52, 2) and divmod(960, 48) == (20, 0))
CHK(27 * 34 + 27 == 945 and divmod(945, 27) == (35, 0))
S_.append(('s1', T('Divisions amb divisor de dues xifres', 'Divisiones con divisor de dos cifras'), '\\faDivide', [
 (1, T(r"Observa aquesta divisió i completa.", r"Observa esta división y completa.")
     + '\\par\\smallskip\\noindent\\begin{minipage}[c]{0.36\\linewidth}\\centering\\soltrue ' + galera(875, 23, False) + '\\end{minipage}\\hfill\\begin{minipage}[c]{0.6\\linewidth}'
     + tasks(2, [T('Dividend: ', 'Dividendo: ') + R('1.6cm', '875'), 'Divisor: ' + R('1.6cm', '23'), T('Quocient: ', 'Cociente: ') + R('1.6cm', '38'), T('Residu: ', 'Resto: ') + R('1.6cm', '1')])
     + '\\par\\smallskip ' + T('És exacta o entera? ', '¿Es exacta o entera? ') + R('2.6cm', T('entera', 'entera')) + '\\par\\smallskip ' + T('Prova: ', 'Prueba: ') + R('5.2cm', '23 × 38 + 1 = 875') + '\\end{minipage}\\par'),
 (1, T(r"Fes aquestes divisions i comprova-les amb la prova.", r"Haz estas divisiones y compruébalas con la prueba.")
     + tasks(4, [galera(D, d) for D, d in E2], 'after-item-skip=10pt')
     + recorda(T(r"\textbf{Prova:} divisor $\times$ quocient $+$ residu $=$ dividend. I el residu ha de ser \textbf{més menut} que el divisor.", r"\textbf{Prueba:} divisor $\times$ cociente $+$ resto $=$ dividendo. Y el resto tiene que ser \textbf{más pequeño} que el divisor."))),
 (2, T(r"Completa la taula. Pensa en la prova de la divisió!", r"Completa la tabla. ¡Piensa en la prueba de la división!")
     + centre(T(r'\renewcommand{\arraystretch}{1.5}\begin{tabular}{|c|c|c|c|}\hline\rowcolor{sc!18}\textbf{Dividend} & \textbf{Divisor} & \textbf{Quocient} & \textbf{Residu}\\\hline ',
                r'\renewcommand{\arraystretch}{1.5}\begin{tabular}{|c|c|c|c|}\hline\rowcolor{sc!18}\textbf{Dividendo} & \textbf{Divisor} & \textbf{Cociente} & \textbf{Resto}\\\hline ')
              + ''.join(' & '.join(tcell(v, s) for v, s in zip(row, sol)) + '\\\\\\hline ' for row, sol in zip(TB, TBS)) + '\\end{tabular}')),
 (2, T(r"Al teatre de l'escola hi ha \textbf{432} cadires col·locades en \textbf{18} files iguals. Quantes cadires hi ha en cada fila? ", r"En el teatro de la escuela hay \textbf{432} sillas colocadas en \textbf{18} filas iguales. ¿Cuántas sillas hay en cada fila? ")
     + R('2.2cm', T('24 cadires', '24 sillas')) + solt('432 : 18 = 24')),
 (2, T(r"Una cooperativa ha collit \textbf{1250 kg} de taronges i les envasa en caixes de \textbf{24 kg}. Quantes caixes s'omplin? ", r"Una cooperativa ha recogido \textbf{1250 kg} de naranjas y las envasa en cajas de \textbf{24 kg}. ¿Cuántas cajas se llenan? ")
     + R('2.2cm', T('52 caixes', '52 cajas')) + T(r"\ \ Quants kg en sobren? ", r"\ \ ¿Cuántos kg sobran? ") + R('1.6cm', '2 kg') + solt(T('1250 : 24 = 52, residu 2', '1250 : 24 = 52, resto 2'))),
 (2, T(r"Per a la festa de final de curs, l'AMPA ha comprat \textbf{960} gots de paper en paquets de \textbf{48}. Quants paquets ha comprat? Si cada paquet costa 3\,€, quant ha pagat? ", r"Para la fiesta de final de curso, el AMPA ha comprado \textbf{960} vasos de papel en paquetes de \textbf{48}. ¿Cuántos paquetes ha comprado? Si cada paquete cuesta 3\,€, ¿cuánto ha pagado? ")
     + R('2.4cm', T('20 paquets', '20 paquetes')) + '\\ \\ ' + R('1.6cm', '60 €') + solt('960 : 48 = 20;\\quad 20 × 3 = 60 €')),
 (3, T(r"En Pau ha fet \textbf{945 : 27} i diu que el quocient és 34 i el residu, 27. Fa la prova i li ix bé: $27\times34+27=945$. Però la divisió està malament! Per què? Quina és la divisió correcta?", r"Pau ha hecho \textbf{945 : 27} y dice que el cociente es 34 y el resto, 27. Hace la prueba y le sale bien: $27\times34+27=945$. ¡Pero la división está mal! ¿Por qué? ¿Cuál es la división correcta?")
     + r'\par\smallskip ' + T('Quocient: ', 'Cociente: ') + R('1.4cm', '35') + T('\\quad Residu: ', '\\quad Resto: ') + R('1.4cm', '0')
     + T(r"\ifsol\par\solt{El residu (27) no pot ser igual que el divisor (27): encara hi cap una vegada més. 27 × 35 = 945.}\else\par\vspace{1.4cm}\fi",
         r"\ifsol\par\solt{El resto (27) no puede ser igual que el divisor (27): todavía cabe una vez más. 27 × 35 = 945.}\else\par\vspace{1.4cm}\fi")),
]))

# =====================================================================
# 2. Divisions amb divisor de tres xifres
# =====================================================================
E8 = [(2856, 136), (7384, 312), (9450, 225), (25375, 125), (48609, 243), (61254, 507)]
CHK([divmod(D, d) for D, d in E8] == [(21, 0), (23, 208), (42, 0), (203, 0), (200, 9), (120, 414)])
E9 = [(1874, 312), (2450, 489), (3150, 625), (1596, 228)]
def est(D, d):
    """estimació: arredonim el divisor a les centenes i dividim les centenes del dividend"""
    return min(9, (D // 100) // round(d / 100))
CHK([est(D, d) for D, d in E9] == [6, 4, 5, 7] and [D // d for D, d in E9] == [6, 5, 5, 7])
E10 = [(4368, 182, 24, 0), (5000, 125, 4, 0), (8765, 403, 21, 302), (6200, 150, 41, 50), (3900, 260, 14, 260)]
OK10 = [d * q + r == D and r < d for D, d, q, r in E10]
CHK(OK10 == [True, False, True, True, False])
CHK(divmod(15840, 120) == (132, 0) and divmod(9576, 798) == (12, 0) and 215 * 36 + 148 == 7888)
S_.append(('s2', T('Divisions amb divisor de tres xifres', 'Divisiones con divisor de tres cifras'), '\\faCalculator', [
 (1, T(r"Fes aquestes divisions i comprova-les amb la prova.", r"Haz estas divisiones y compruébalas con la prueba.")
     + tasks(3, [galera(D, d) for D, d in E8], 'after-item-skip=12pt')),
 (2, T(r"\textbf{Tanteja.} Arredoneix el divisor a les centenes i estima quina és la primera xifra del quocient. Després, comprova-ho multiplicant: de vegades cal canviar-la!", r"\textbf{Tantea.} Redondea el divisor a las centenas y estima cuál es la primera cifra del cociente. Después, compruébalo multiplicando: ¡a veces hay que cambiarla!")
     + tasks(2, [r'$%s : %s$\quad %s $\approx$ %d00\\[3pt]%s %s\quad %s %s' % (N(D), N(d), N(d), round(d / 100), T('Estimació:', 'Estimación:'), R('0.9cm', str(est(D, d))), T('Xifra correcta:', 'Cifra correcta:'), R('0.9cm', str(D // d))) for D, d in E9], 'after-item-skip=8pt')
     + T(r"\ifsol\par\solt{b) 4 × 489 = 1956 i sobren 494, que és més que 489: hi cap una vegada més. 5 × 489 = 2445.\quad c) 6 × 625 = 3750, que es passa de 3150: cal posar 5.}\fi",
         r"\ifsol\par\solt{b) 4 × 489 = 1956 y sobran 494, que es más que 489: cabe una vez más. 5 × 489 = 2445.\quad c) 6 × 625 = 3750, que se pasa de 3150: hay que poner 5.}\fi")),
 (2, T(r"Fes la prova i digues si cada divisió està \textbf{bé} (B) o \textbf{malament} (M).", r"Haz la prueba y di si cada división está \textbf{bien} (B) o \textbf{mal} (M).")
     + tasks(1, [r'\vf{%s}\ \ $%s : %s$ \ $\rightarrow$\ %s %d, %s %d' % ('B' if ok else 'M', N(D), N(d), T('quocient', 'cociente'), q, T('residu', 'resto'), r) for (D, d, q, r), ok in zip(E10, OK10)])
     + T(r"\ifsol\par\solt{b) 125 × 4 = 500, no 5000 (el quocient és 40).\quad e) el residu no pot ser 260, igual que el divisor: 3900 : 260 = 15.}\fi",
         r"\ifsol\par\solt{b) 125 × 4 = 500, no 5000 (el cociente es 40).\quad e) el resto no puede ser 260, igual que el divisor: 3900 : 260 = 15.}\fi")),
 (2, T(r"Una fàbrica de galetes fa \textbf{%s} galetes cada dia i les envasa en caixes de \textbf{120}. Quantes caixes omplin cada dia? " % N(15840), r"Una fábrica de galletas hace \textbf{%s} galletas cada día y las envasa en cajas de \textbf{120}. ¿Cuántas cajas llenan cada día? " % N(15840))
     + R('2.4cm', T('132 caixes', '132 cajas')) + solt('%s : 120 = 132' % N(15840))),
 (2, T(r"Un avió ha volat de València a Buenos Aires: \textbf{9576 km}. Si ha recorregut \textbf{798 km} cada hora, quantes hores ha durat el vol? ", r"Un avión ha volado de Valencia a Buenos Aires: \textbf{9576 km}. Si ha recorrido \textbf{798 km} cada hora, ¿cuántas horas ha durado el vuelo? ")
     + R('2cm', T('12 hores', '12 horas')) + solt('9576 : 798 = 12')),
 (3, T(r"En una divisió el divisor és \textbf{215}, el quocient \textbf{36} i el residu \textbf{148}. Quin és el dividend? ", r"En una división el divisor es \textbf{215}, el cociente \textbf{36} y el resto \textbf{148}. ¿Cuál es el dividendo? ")
     + R('1.8cm', '7888') + T(r"\par\smallskip Quin és el residu més gran que pot tindre una divisió entre 215? ", r"\par\smallskip ¿Cuál es el resto más grande que puede tener una división entre 215? ") + R('1.6cm', '214')
     + solt('215 × 36 + 148 = 7740 + 148 = 7888')),
]))

# =====================================================================
# 3. Problemes amb diverses operacions
# =====================================================================
def steps_box(h='2.4cm'): return '\\ifsol\\else\\par\\vspace{%s}\\fi' % h
CHK(50 - (3 * 4 + 9) == 29)
CHK(divmod(220, 50) == (4, 20))
tot16 = 128 + 9; bus16 = -(-tot16 // 55); CHK(bus16 == 3 and bus16 * 280 == 840 and (840 - 200) % 128 == 0 and (840 - 200) // 128 == 5)
CHK(48 // 12 == 4 and (6 - 4) * 12 == 24)
CHK(1344 // 4 == 336 and 336 * 36 == 12096)
CHK((324 - 84) % 15 == 0 and (324 - 84) // 15 == 16)
CHK(13440 // 48 == 280 and 13440 % 48 == 0 and (48 + 12) * 280 == 16800)
CHK(400 * 10 * 45 == 180000 and 180000 // 1000 * 3 == 540)
S_.append(('s3', T('Problemes amb diverses operacions', 'Problemas con varias operaciones'), '\\faPuzzlePiece', [
 (1, T(r"A la papereria, el Joan compra \textbf{3 llibretes} de \textbf{4\,€} cadascuna i un \textbf{estoig} de \textbf{9\,€}. Paga amb un bitllet de \textbf{50\,€}. Quant li tornen?", r"En la papelería, Joan compra \textbf{3 libretas} de \textbf{4\,€} cada una y un \textbf{estuche} de \textbf{9\,€}. Paga con un billete de \textbf{50\,€}. ¿Cuánto le devuelven?")
     + tasks(3, [T('Llibretes: ', 'Libretas: ') + R('2cm', '3 × 4 = 12 €'), T('Total: ', 'Total: ') + R('2cm', '12 + 9 = 21 €'), T('Li tornen: ', 'Le devuelven: ') + R('2cm', '50 − 21 = 29 €')])),
 (1, T(r"\textbf{Què fem amb el residu?} En les tres situacions es fa la mateixa divisió: $220 : 50 = 4$, residu 20. Respon cada pregunta.", r"\textbf{¿Qué hacemos con el resto?} En las tres situaciones se hace la misma división: $220 : 50 = 4$, resto 20. Responde cada pregunta.")
     + tasks(1, [T(r"\faBus\ \ 220 alumnes van al Bioparc en autobusos de 50 places. Quants autobusos calen? ", r"\faBus\ \ 220 alumnos van al Bioparc en autobuses de 50 plazas. ¿Cuántos autobuses hacen falta? ") + R('1.8cm', '5'),
                 T(r"\faIcon{ticket-alt}\ \ Tens 220\,€ i cada entrada del parc aquàtic val 50\,€. Quantes entrades pots comprar? ", r"\faIcon{ticket-alt}\ \ Tienes 220\,€ y cada entrada del parque acuático vale 50\,€. ¿Cuántas entradas puedes comprar? ") + R('1.8cm', '4'),
                 T(r"\faCandyCane\ \ Repartim 220 caramels entre 50 xiquets, tots iguals. Quants caramels sobren? ", r"\faCandyCane\ \ Repartimos 220 caramelos entre 50 niños, todos iguales. ¿Cuántos caramelos sobran? ") + R('1.8cm', '20')])
     + recorda(T(r"Mira bé què et pregunten: de vegades cal \textbf{un més} que el quocient, de vegades n'hi ha prou amb el \textbf{quocient} i de vegades et pregunten el \textbf{residu}.", r"Mira bien qué te preguntan: a veces hace falta \textbf{uno más} que el cociente, a veces basta con el \textbf{cociente} y a veces te preguntan el \textbf{resto}."))),
 (2, T(r"A l'excursió a la granja escola van \textbf{128 alumnes} i \textbf{9 mestres}. Els autobusos tenen \textbf{55 places} i cada autobús costa \textbf{280\,€}.", r"A la excursión a la granja escuela van \textbf{128 alumnos} y \textbf{9 maestros}. Los autobuses tienen \textbf{55 plazas} y cada autobús cuesta \textbf{280\,€}.")
     + tasks(1, [T('Quants autobusos calen? ', '¿Cuántos autobuses hacen falta? ') + R('5.6cm', T('128 + 9 = 137;\\ 137 : 55 = 2, residu 27 → 3 autobusos', '128 + 9 = 137;\\ 137 : 55 = 2, resto 27 → 3 autobuses')),
                 T('Quant costen els autobusos? ', '¿Cuánto cuestan los autobuses? ') + R('3cm', '3 × 280 = 840 €'),
                 T("L'escola en paga 200\\,€ i la resta es reparteix entre els alumnes. Quant paga cada alumne? ", 'La escuela paga 200\\,€ y el resto se reparte entre los alumnos. ¿Cuánto paga cada alumno? ') + R('4.6cm', '840 − 200 = 640;\\ 640 : 128 = 5 €')])),
 (2, T(r"A la piscina municipal, un \textbf{abonament de 12 entrades} costa \textbf{48\,€} i una \textbf{entrada solta}, \textbf{6\,€}. Quant s'estalvia en cada entrada si compres l'abonament? I en total?", r"En la piscina municipal, un \textbf{abono de 12 entradas} cuesta \textbf{48\,€} y una \textbf{entrada suelta}, \textbf{6\,€}. ¿Cuánto se ahorra en cada entrada si compras el abono? ¿Y en total?")
     + tasks(2, [T('En cada entrada: ', 'En cada entrada: ') + R('3.6cm', '48 : 12 = 4;\\ 6 − 4 = 2 €'), T('En total: ', 'En total: ') + R('2.6cm', '2 × 12 = 24 €')])),
 (2, T(r"En les \textbf{4} primeres setmanes del curs, l'escola ha arreplegat \textbf{1344 taps} de plàstic per a una campanya solidària. Si continua arreplegant-ne els mateixos cada setmana, quants en tindrà al final del curs, que té \textbf{36 setmanes}? ", r"En las \textbf{4} primeras semanas del curso, la escuela ha recogido \textbf{1344 tapones} de plástico para una campaña solidaria. Si sigue recogiendo los mismos cada semana, ¿cuántos tendrá al final del curso, que tiene \textbf{36 semanas}? ")
     + R('2.4cm', T('%s taps' % N(12096), '%s tapones' % N(12096))) + solt(T('1344 : 4 = 336 taps cada setmana;\\quad 336 × 36 = %s' % N(12096), '1344 : 4 = 336 tapones cada semana;\\quad 336 × 36 = %s' % N(12096))) + steps_box('1.6cm')),
 (2, T(r"La Laia vol comprar una bicicleta de \textbf{324\,€}. Ja té \textbf{84\,€} estalviats i cada setmana n'estalvia \textbf{15}. Quantes setmanes ha d'estalviar encara? ", r"Laia quiere comprar una bicicleta de \textbf{324\,€}. Ya tiene \textbf{84\,€} ahorrados y cada semana ahorra \textbf{15}. ¿Cuántas semanas tiene que ahorrar todavía? ")
     + R('2.4cm', T('16 setmanes', '16 semanas')) + solt(T('324 − 84 = 240 € li falten;\\quad 240 : 15 = 16', '324 − 84 = 240 € le faltan;\\quad 240 : 15 = 16')) + steps_box('1.6cm')),
 (3, T(r"Al terrat de l'escola hi ha \textbf{48 plaques solars} iguals, que produeixen \textbf{%s kWh} d'electricitat a l'any. Quant produeix cada placa? Si en posen \textbf{12 més}, quanta electricitat produiran en total?" % N(13440), r"En la azotea de la escuela hay \textbf{48 placas solares} iguales, que producen \textbf{%s kWh} de electricidad al año. ¿Cuánto produce cada placa? Si ponen \textbf{12 más}, ¿cuánta electricidad producirán en total?" % N(13440))
     + tasks(2, [T('Cada placa: ', 'Cada placa: ') + R('3.4cm', '%s : 48 = 280 kWh' % N(13440)), T('En total: ', 'En total: ') + R('4.2cm', '60 × 280 = %s kWh' % N(16800))]) + steps_box('1.2cm')),
 (3, T(r"En una \textbf{cursa solidària}, cada volta a la pista fa \textbf{400 m}. Hi corren \textbf{45 alumnes} i cadascun fa \textbf{10 voltes}. Un patrocinador dona \textbf{3\,€} per cada quilòmetre que corren entre tots. Quants diners es recapten? (1 km = 1000 m) ", r"En una \textbf{carrera solidaria}, cada vuelta a la pista mide \textbf{400 m}. Corren \textbf{45 alumnos} y cada uno da \textbf{10 vueltas}. Un patrocinador da \textbf{3\,€} por cada kilómetro que corren entre todos. ¿Cuánto dinero se recauda? (1 km = 1000 m) ")
     + R('2cm', '540 €') + solt(T('400 × 10 = 4000 m cada alumne;\\quad 4000 × 45 = %s m;\\quad %s : 1000 = 180 km;\\quad 180 × 3 = 540 €' % (N(180000), N(180000)),
                                     '400 × 10 = 4000 m cada alumno;\\quad 4000 × 45 = %s m;\\quad %s : 1000 = 180 km;\\quad 180 × 3 = 540 €' % (N(180000), N(180000)))) + steps_box('1.8cm')),
 (3, T(r"\textbf{Inventa} un problema de la vida real que es resolga amb aquestes dues operacions: \quad $25\times12=300$ \quad i \quad $300:4=75$.", r"\textbf{Inventa} un problema de la vida real que se resuelva con estas dos operaciones: \quad $25\times12=300$ \quad y \quad $300:4=75$.")
     + T(r"\ifsol\par\solt{Resposta oberta. Per exemple: «Una classe compra 25 caixes de 12 retoladors i els reparteix entre 4 classes. Quants retoladors rep cada classe?» (75)}\else\par\vspace{2.2cm}\fi",
         r"\ifsol\par\solt{Respuesta abierta. Por ejemplo: «Una clase compra 25 cajas de 12 rotuladores y los reparte entre 4 clases. ¿Cuántos rotuladores recibe cada clase?» (75)}\else\par\vspace{2.2cm}\fi")),
]))

# =====================================================================
# 4. Múltiples d'un nombre
# =====================================================================
M23 = [6, 9, 12, 25]
L24 = [21, 36, 49, 54, 63, 70, 85, 98]
CHK([x % 7 == 0 for x in L24] == [True, False, True, False, True, True, False, True])
E25 = [(96, 8), (135, 15), (152, 12), (1000, 25)]
CHK([D % d == 0 for D, d in E25] == [True, True, False, True])
def hm(m): return '%d:%02d' % (8 + m // 60, m % 60)
BUS = [hm(m) for m in range(0, 91, 15)]
CHK(BUS == ['8:00', '8:15', '8:30', '8:45', '9:00', '9:15', '9:30'] and 80 % 15 != 0)
CHK([30 % 4 == 0, 36 % 4 == 0, 100 % 4 == 0] == [False, True, True])
LA = list(range(3, 31, 3)); PA = list(range(4, 31, 4)); CO = [x for x in LA if x in PA]
CHK(CO == [12, 24])
M4 = [x for x in range(1, 51) if x % 4 == 0]; M6 = [x for x in range(1, 51) if x % 6 == 0]; M46 = [x for x in M4 if x in M6]
CHK(M46 == [12, 24, 36, 48])
CHK([x for x in range(50, 71) if x % 9 == 0 and x % 6 == 0] == [54])
def taula50():
    o = []
    for v in range(1, 51):
        i, j = (v - 1) % 10, (v - 1) // 10
        x, y = i * 1.0, -j * 0.85
        fill = ''
        if v in M46: fill = '\\ifsol\\fill[red!55] (%.2f,%.2f) -- ++(0.92,0) -- ++(0,0.77) -- cycle;\\fill[blau!60] (%.2f,%.2f) -- ++(0,0.77) -- ++(0.92,0) -- cycle;\\fi' % (x + .04, y + .04, x + .04, y + .04)
        elif v in M4: fill = '\\ifsol\\fill[red!45] (%.2f,%.2f) rectangle ++(0.92,0.77);\\fi' % (x + .04, y + .04)
        elif v in M6: fill = '\\ifsol\\fill[blau!45] (%.2f,%.2f) rectangle ++(0.92,0.77);\\fi' % (x + .04, y + .04)
        o.append(fill + '\\draw[sc!60,line width=.6pt,rounded corners=2pt] (%.2f,%.2f) rectangle ++(0.92,0.77);\\node[font=\\small\\bfseries] at (%.2f,%.2f) {%d};' % (x + .04, y + .04, x + .5, y + .43, v))
    return tz(o, 1)
S_.append(('s4', T("Múltiples d'un nombre", 'Múltiplos de un número'), '\\faFrog', [
 (1, T(r"Escriu els \textbf{8 primers múltiples} de cada nombre (sense comptar el 0).", r"Escribe los \textbf{8 primeros múltiplos} de cada número (sin contar el 0).")
     + tasks(1, ['%d: \\ %s' % (m, R('11cm', ', '.join(N(m * k) for k in range(1, 9)))) for m in M23])),
 (1, T(r"Marca amb una creu els nombres que són \textbf{múltiples de 7}.", r"Marca con una cruz los números que son \textbf{múltiplos de 7}.")
     + tasks(8, ['%d\\\\[2pt]\\marca{%d}' % (x, int(x % 7 == 0)) for x in L24])),
 (2, T(r"Divideix per a saber si el primer nombre és \textbf{múltiple} del segon. Encercla \textbf{Sí} o \textbf{No}.", r"Divide para saber si el primer número es \textbf{múltiplo} del segundo. Rodea \textbf{Sí} o \textbf{No}.")
     + tasks(2, [T(r'%s és múltiple de %d?\ \ \sino{%d}', r'¿%s es múltiplo de %d?\ \ \sino{%d}') % (N(D), d, int(D % d == 0)) + '\\ifsol\\\\\\solt{\\small %s : %d = %d%s}\\fi' % (N(D), d, D // d, (T(', residu ', ', resto ') + str(D % d)) if D % d else '') for D, d in E25])
     + recorda(T(r"Un nombre és múltiple d'un altre si la divisió és \textbf{exacta} (residu 0).", r"Un número es múltiplo de otro si la división es \textbf{exacta} (resto 0)."))),
 (2, T(r"L'autobús de la línia 5 ix de la parada a les \textbf{8:00} i en passa un \textbf{cada 15 minuts}. Escriu les hores de pas fins a les 9:30.", r"El autobús de la línea 5 sale de la parada a las \textbf{8:00} y pasa uno \textbf{cada 15 minutos}. Escribe las horas de paso hasta las 9:30.")
     + centre(R('13cm', ',\\ \\ '.join(BUS)))
     + T(r"Si arribes a la parada a les 9:20, quant hauràs d'esperar? ", r"Si llegas a la parada a las 9:20, ¿cuánto tendrás que esperar? ") + R('2.2cm', '10 minuts' if not ES else '10 minutos')),
 (2, T(r"Les entrades d'un concert només es venen en \textbf{grups de 4}. Es poden comprar exactament\ldots", r"Las entradas de un concierto solo se venden en \textbf{grupos de 4}. Se pueden comprar exactamente\ldots")
     + tasks(3, [T('30 entrades?', '¿30 entradas?') + '\\ \\ \\sino{0}', T('36 entrades?', '¿36 entradas?') + '\\ \\ \\sino{1}', T('100 entrades?', '¿100 entradas?') + '\\ \\ \\sino{1}'])
     + solt(T('Només si el nombre és múltiple de 4: 36 = 4 × 9 i 100 = 4 × 25, però 30 : 4 = 7, residu 2.', 'Solo si el número es múltiplo de 4: 36 = 4 × 9 y 100 = 4 × 25, pero 30 : 4 = 7, resto 2.'))),
 (2, T(r"La Laia va a la piscina \textbf{cada 3 dies} i el Pau, \textbf{cada 4 dies}. Hui (dia 0) s'hi han trobat. Escriu els dies que hi va cadascú fins al dia 30 i encercla els dies que coincideixen.", r"Laia va a la piscina \textbf{cada 3 días} y Pau, \textbf{cada 4 días}. Hoy (día 0) se han encontrado. Escribe los días que va cada uno hasta el día 30 y rodea los días que coinciden.")
     + tasks(1, ['Laia: ' + R('12cm', ', '.join(('\\cerc{%d}' % x) if x in CO else str(x) for x in LA)), 'Pau: \\ ' + R('12cm', ', '.join(('\\cerc{%d}' % x) if x in CO else str(x) for x in PA))])
     + T(r"Cada quants dies coincideixen? ", r"¿Cada cuántos días coinciden? ") + R('2.2cm', T('cada 12 dies', 'cada 12 días'))),
 (3, T(r"Pinta de \textbf{roig} els múltiples de \textbf{4} i de \textbf{blau} els múltiples de \textbf{6}. Quins nombres tenen els dos colors? ", r"Pinta de \textbf{rojo} los múltiplos de \textbf{4} y de \textbf{azul} los múltiplos de \textbf{6}. ¿Qué números tienen los dos colores? ")
     + R('4cm', ', '.join(map(str, M46))) + centre(taula50())
     + T(r"\ifsol\solt{Són els \textbf{múltiples comuns} de 4 i de 6 (fins a 50).}\fi", r"\ifsol\solt{Son los \textbf{múltiplos comunes} de 4 y de 6 (hasta 50).}\fi")),
 (3, T(r"\textbf{Endevina, endevinalla.} Sóc un múltiple de 9 que està entre 50 i 70, i també sóc múltiple de 6. Qui sóc? ", r"\textbf{Adivina, adivinanza.} Soy un múltiplo de 9 que está entre 50 y 70, y también soy múltiplo de 6. ¿Quién soy? ")
     + R('1.6cm', '54') + solt(T('Múltiples de 9 entre 50 i 70: 54 i 63. Només 54 és múltiple de 6 (6 × 9 = 54).', 'Múltiplos de 9 entre 50 y 70: 54 y 63. Solo 54 es múltiplo de 6 (6 × 9 = 54).'))),
]))

# =====================================================================
# 5. Divisors d'un nombre
# =====================================================================
def divs(n): return [i for i in range(1, n + 1) if n % i == 0]
E31 = [12, 18, 20, 30]
CHK([len(divs(n)) for n in E31] == [6, 6, 6, 8])
E32 = [(7, 56), (8, 60), (15, 90), (12, 100)]
CHK([b % a == 0 for a, b in E32] == [True, False, True, False])
RECT24 = [(24, 1, 1, 10), (12, 2, 1, 6), (8, 3, 15, 5), (6, 4, 25, 4)]
CHK(all(w * h == 24 for w, h, _, _ in RECT24) and divs(24) == [1, 2, 3, 4, 6, 8, 12, 24])
def rect24():
    o = ['\\draw[gridc,line width=.35pt,step=1] (0,0) grid (34,12);', '\\draw[gridc!70!navy,line width=.6pt,rounded corners=1pt] (0,0) rectangle (34,12);', '\\ifsol']
    for w, h_, x, y in RECT24:
        o.append('\\filldraw[fill=solc!20,draw=solc,line width=1.3pt] (%d,%d) rectangle ++(%d,%d);' % (x, y, w, h_))
        o.append('\\node[font=\\small\\bfseries\\mano,text=solc,anchor=south west] at (%d,%d) {%d × %d};' % (x, y + h_, h_, w))
    o.append('\\fi')
    return tz(o, 0.5)
EQ34 = [(k, 28 // k) for k in divs(28) if 1 < k < 28]
CHK(EQ34 == [(2, 14), (4, 7), (7, 4), (14, 2)])
E35 = [120, 345, 512, 2730, 1001]
KS = [2, 3, 5, 10]
CHK([[n % k == 0 for k in KS] for n in E35] == [[True] * 4, [False, True, True, False], [True, False, False, False], [True] * 4, [False] * 4])
c36 = [k for k in divs(36) if 48 % k == 0]
CHK(c36 == [1, 2, 3, 4, 6, 12] and 36 // 12 == 3 and 48 // 12 == 4)
P37 = [2, 9, 11, 15, 17, 21, 23, 27]
CHK([len(divs(n)) == 2 for n in P37] == [True, False, True, False, True, False, True, False])
S_.append(('s5', T("Divisors d'un nombre", 'Divisores de un número'), '\\faThLarge', [
 (1, T(r"Escriu \textbf{tots} els divisors de cada nombre. Truc: busca'ls per parelles ($1\times12$, $2\times6$\ldots).", r"Escribe \textbf{todos} los divisores de cada número. Truco: búscalos por parejas ($1\times12$, $2\times6$\ldots).")
     + tasks(1, ['%d: \\ %s' % (n, R('9cm', ', '.join(map(str, divs(n))))) for n in E31])),
 (1, T(r"És divisor? Encercla \textbf{Sí} o \textbf{No}.", r"¿Es divisor? Rodea \textbf{Sí} o \textbf{No}.")
     + tasks(2, [T(r'%d és divisor de %d?\ \ \sino{%d}', r'¿%d es divisor de %d?\ \ \sino{%d}') % (a, b, int(b % a == 0)) for a, b in E32])),
 (2, T(r"Amb \textbf{24 rajoles quadrades} volem fer un terra rectangular. Dibuixa al quadriculat tots els rectangles que es poden fer (el de $4\times6$ i el de $6\times4$ compten com un de sol). Quins són els divisors de 24?", r"Con \textbf{24 baldosas cuadradas} queremos hacer un suelo rectangular. Dibuja en la cuadrícula todos los rectángulos que se pueden hacer (el de $4\times6$ y el de $6\times4$ cuentan como uno solo). ¿Cuáles son los divisores de 24?")
     + centre(rect24()) + T('Divisors de 24: ', 'Divisores de 24: ') + R('8cm', ', '.join(map(str, divs(24))))),
 (2, T(r"A la classe de 5é hi ha \textbf{28 alumnes}. La mestra vol fer equips amb el mateix nombre d'alumnes, sense que en sobre cap. Com els pot fer? (Més d'un equip i més d'un alumne per equip.)", r"En la clase de 5º hay \textbf{28 alumnos}. La maestra quiere hacer equipos con el mismo número de alumnos, sin que sobre ninguno. ¿Cómo los puede hacer? (Más de un equipo y más de un alumno por equipo.)")
     + tasks(2, [R('5.5cm', T('%d equips de %d', '%d equipos de %d') % e) for e in EQ34])),
 (2, T(r"Fes servir els \textbf{criteris de divisibilitat} i marca amb una creu per quins nombres és divisible cadascun.", r"Usa los \textbf{criterios de divisibilidad} y marca con una cruz por qué números es divisible cada uno.")
     + centre(r'\renewcommand{\arraystretch}{1.45}\begin{tabular}{|c|c|c|c|c|}\hline\rowcolor{sc!18} & \textbf{2} & \textbf{3} & \textbf{5} & \textbf{10}\\\hline '
              + ''.join('\\textbf{%s} & %s\\\\\\hline ' % (N(n), ' & '.join('\\marca{%d}' % int(n % k == 0) for k in KS)) for n in E35) + '\\end{tabular}')
     + recorda(T(r"Per \textbf{2}: acaba en 0, 2, 4, 6 o 8. \ Per \textbf{3}: la suma de les xifres és múltiple de 3. \ Per \textbf{5}: acaba en 0 o 5. \ Per \textbf{10}: acaba en 0.", r"Por \textbf{2}: acaba en 0, 2, 4, 6 u 8. \ Por \textbf{3}: la suma de las cifras es múltiplo de 3. \ Por \textbf{5}: acaba en 0 o 5. \ Por \textbf{10}: acaba en 0."))),
 (3, T(r"Per a l'esmorzar solidari tenim \textbf{36 magdalenes} i \textbf{48 galetes}. Volem fer safates iguals, totes amb les mateixes magdalenes i les mateixes galetes, sense que en sobre cap. Quantes safates podem fer, com a màxim? ", r"Para el almuerzo solidario tenemos \textbf{36 magdalenas} y \textbf{48 galletas}. Queremos hacer bandejas iguales, todas con las mismas magdalenas y las mismas galletas, sin que sobre ninguna. ¿Cuántas bandejas podemos hacer, como máximo? ")
     + R('2.2cm', T('12 safates', '12 bandejas')) + T(r"\par\smallskip Què hi haurà en cada safata? ", r"\par\smallskip ¿Qué habrá en cada bandeja? ") + R('5.6cm', T('3 magdalenes i 4 galetes', '3 magdalenas y 4 galletas'))
     + solt(T('Divisors de 36: 1, 2, 3, 4, 6, 9, 12, 18, 36. Divisors de 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48. El més gran que tenen en comú és 12.', 'Divisores de 36: 1, 2, 3, 4, 6, 9, 12, 18, 36. Divisores de 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48. El mayor que tienen en común es 12.'))),
 (3, T(r"Un \textbf{nombre primer} només té dos divisors: l'1 i ell mateix. Encercla els nombres primers.", r"Un \textbf{número primo} solo tiene dos divisores: el 1 y él mismo. Rodea los números primos.")
     + centre('\\quad'.join('\\enc{%d}{%d}' % (n, int(len(divs(n)) == 2)) for n in P37))
     + solt(T('9 = 3 × 3,\\ 15 = 3 × 5,\\ 21 = 3 × 7 i 27 = 3 × 9 tenen més divisors.', '9 = 3 × 3,\\ 15 = 3 × 5,\\ 21 = 3 × 7 y 27 = 3 × 9 tienen más divisores.'))),
]))

# =====================================================================
COLS_SEC = {'s1': '3B82F6', 's2': '8B5CF6', 's3': 'F97316', 's4': '16A34A', 's5': 'EC4899'}
TIT = T("La divisió. Múltiples i divisors", "La división. Múltiplos y divisores")
CURS = T("5é de Primària", r"5\textsuperscript{o} de Primaria")

def preamble(sol):
    t = T('Solucions de la fitxa', 'Soluciones de la ficha') if sol else T("Fitxa d'exercicis", 'Ficha de ejercicios')
    meta = T(r'''\usepackage[hidelinks,pdftitle={%s de la unitat 3: %s. 5é de Primària},pdfsubject={Matemàtiques 5é de Primària},pdfkeywords={divisió, divisor de dues xifres, divisor de tres xifres, prova de la divisió, residu, problemes, múltiples, divisors, criteris de divisibilitat}]{hyperref}''',
             r'''\usepackage[hidelinks]{hyperref}
\AtBeginDocument{\hypersetup{pdftitle={%s de la unidad 3: %s. 5º de Primaria},pdfsubject={Matemáticas 5º de Primaria},pdfkeywords={división, divisor de dos cifras, divisor de tres cifras, prueba de la división, resto, problemas, múltiplos, divisores, criterios de divisibilidad}}}''') % (t, TIT)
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
\fancyhead[C]{\small\color{muted}''' + t + T(' · Unitat 3 · ', ' · Unidad 3 · ') + CURS + r'''}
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
\newcommand{\cerc}[1]{\ifsol\tikz[baseline=(c.base)]\node[draw=solc,circle,inner sep=1pt,line width=.9pt](c){#1};\else#1\fi}
\newcommand{\enc}[2]{\tikz[baseline=(t.base)]{\node[font=\large\bfseries,inner sep=3pt,minimum width=0.9cm] (t) at (0,0) {#1};\ifsol\ifnum#2=1 \draw[solc,line width=1.3pt] (t.center) ellipse (0.45 and 0.32);\fi\fi}}
'''

def build(sol):
    out = [preamble(sol), '\\sol%s\n' % ('true' if sol else 'false')]
    out.append(r'''
\begin{document}
\thispagestyle{primera}

\capcalera{''' + T('Matemàtiques', 'Matemáticas') + '}{' + T(r'5é\\Primària', r'5\textsuperscript{o}\\Primaria') + '}{' + (T('Solucions de la fitxa · Unitat 3', 'Soluciones de la ficha · Unidad 3') if sol else T("Fitxa d'exercicis · Unitat 3", 'Ficha de ejercicios · Unidad 3')) + r'''}{''' + TIT + r'''}
\makeatletter\gdef\fm@cursnom{''' + T('5é Primària', r'5\textsuperscript{o} Primaria') + r'''}\makeatother
''')
    if not sol:
        out.append('\\vspace{8pt}\n\\noindent %s: \\rule{%s}{0.4pt}\\hfill %s: \\rule{1.8cm}{0.4pt}\\hfill %s: \\rule{2.4cm}{0.4pt}\n' % T(('Nom', '9.2cm', 'Curs', 'Data'), ('Nombre', '8.4cm', 'Curso', 'Fecha')))
    out.append(r'''\vspace{8pt}

\begin{tcolorbox}[colback=soft,colframe=soft,arc=2.5mm,left=3mm,right=3mm,top=1.5mm,bottom=1.5mm]
\small ''' + (T(r"Les respostes estan escrites en \solt{blau}. A les divisions, les xifres que es multipliquen i es resten són en \solt{\color{solc!55}blau clar} i les que es baixen, en \solt{\color{verd}verd}. Si fas les restes de cap, no cal que escrigues les clares.",
                    r"Las respuestas están escritas en \solt{azul}. En las divisiones, las cifras que se multiplican y se restan están en \solt{\color{solc!55}azul claro} y las que se bajan, en \solt{\color{verd}verde}. Si haces las restas de cabeza, no hace falta que escribas las claras.")
             if sol else T(r"Exercicis de tres nivells:\quad \estrelles{1}\ fàcil \qquad \estrelles{2}\ mitjà \qquad \estrelles{3}\ repte.\\[2pt] Fes les divisions en l'espai de cada exercici i comprova-les sempre amb la \textbf{prova}. En els problemes, llig bé què et pregunten, pensa quines operacions has de fer i escriu la resposta amb les unitats.",
                           r"Ejercicios de tres niveles:\quad \estrelles{1}\ fácil \qquad \estrelles{2}\ medio \qquad \estrelles{3}\ reto.\\[2pt] Haz las divisiones en el espacio de cada ejercicio y compruébalas siempre con la \textbf{prueba}. En los problemas, lee bien qué te preguntan, piensa qué operaciones tienes que hacer y escribe la respuesta con las unidades.")) + r'''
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
    name = ('t3-fitxa-solucions' if sol else 't3-fitxa-exercicis') + T('', '-es') + '.tex'
    open(os.path.join(HERE, name), 'w', encoding='utf-8').write(''.join(out))

build(False); build(True)
print(sum(len(s[3]) for s in S_), 'exercicis,', NCHK[0], 'comprovacions')
