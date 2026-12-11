# Fitxa de repàs per a l'examen de la unitat 4 (Àlgebra. Polinomis) de 3r ESO, amb solucions pas a pas.
# Genera t4-fitxa-repas(.tex|-es.tex) i t4-fitxa-repas-solucions(.tex|-es.tex) amb la capçalera de les fitxes
# de repàs de la unitat 2 (../3eso-t2), com la de la unitat 3.
# Decisions del professor: NO inclou identitats notables, i l'extracció de factor comú va al final (darrere de Ruffini).
# sympy calcula els passos de les operacions (agrupa, distrib, ldiv, ruf) i chk()/val() comproven els escrits a mà.
#   python3 genera-repas.py && for f in t4-fitxa-repas t4-fitxa-repas-es t4-fitxa-repas-solucions t4-fitxa-repas-solucions-es; do pdflatex $f.tex; pdflatex $f.tex; done
import os, re
from fractions import Fraction as Fr
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor

HERE = os.path.dirname(os.path.abspath(__file__))
T2 = os.path.join(HERE, "..", "3eso-t2")

# ======================================================================
# àlgebra
# ======================================================================
x, y, z, a, b = sp.symbols('x y z a b')
TR = standard_transformations + (implicit_multiplication_application, convert_xor)


def S(s):
    if not isinstance(s, str): return sp.sympify(s)
    return parse_expr(s.replace(':', '/'), transformations=TR, local_dict={'x': x, 'y': y, 'z': z, 'a': a, 'b': b})


def chk(l, r): assert sp.expand(S(l) - S(r)) == 0, (l, r, sp.expand(S(l)))
def val(e, **v): return S(e).subs({sp.Symbol(k): sp.Rational(w) for k, w in v.items()})


def ntex(c):
    c = sp.Rational(c)
    return str(c.p) if c.q == 1 else ('-' if c < 0 else '') + r'\tfrac{%d}{%d}' % (abs(c.p), c.q)


def pt(e):
    """polinomi en TeX, de grau més alt a més baix"""
    e = sp.expand(S(e))
    if e == 0: return '0'
    gens = sorted(e.free_symbols, key=str)
    if not gens: return ntex(e)
    out = ''
    for mon, c in sp.Poly(e, *gens).terms(order='grlex'):
        lit = ''.join(str(g) if k == 1 else '%s^{%d}' % (g, k) for g, k in zip(gens, mon) if k)
        q = abs(sp.Rational(c))
        out += ('-' if c < 0 else ('+' if out else '')) + (ntex(q) if q != 1 or not lit else '') + lit
    return out


def sg(t): return t if t.startswith('-') else '+' + t
def jn(ts): return ''.join(t if i == 0 else sg(t) for i, t in enumerate(ts))


def monos(e):
    """monomis d'una expressió, en l'ordre de pt()"""
    e = sp.expand(S(e))
    gens = sorted(e.free_symbols, key=str) or [x]
    return [c * sp.Mul(*[g ** k for g, k in zip(gens, mon)]) for mon, c in sp.Poly(e, *gens).terms(order='grlex')]


def agrupa(ms):
    """llista de monomis (sense reduir) -> grups de termes semblants entre parèntesis"""
    gens = sorted(set().union(*[m.free_symbols for m in ms]), key=str) or [x]
    lit = lambda m: sp.Poly(m, *gens).monoms()[0]
    grups = {}
    for m in ms: grups.setdefault(lit(m), []).append(m)
    claus = sorted(grups, key=lambda k: (sum(k), k), reverse=True)
    parts = [pt(grups[k][0]) if len(grups[k]) == 1 else '(' + jn([pt(m) for m in grups[k]]) + ')' for k in claus]
    return jn(parts), len(claus) < len(ms)


def distrib(A, B):
    """(A)(B): llista de productes terme a terme, sense reduir"""
    return [ma * mb for ma in monos(A) for mb in monos(B)]


def cadena(primer, passos):
    """\\[ primer = p1 = ... = \\res{últim} \\] en un aligned"""
    passos = passos[:-1] + [r'\res{' + passos[-1] + '}']
    ls = [primer + ' &= ' + passos[0]] + ['&= ' + p for p in passos[1:]]
    return r'\[\begin{aligned}' + r'\\ '.join(ls) + r'\end{aligned}\]'


def prod_cadena(A, B, primer):
    ms = distrib(A, B)
    passos = [jn([pt(m) for m in ms])]
    g, cal = agrupa(ms)
    if cal: passos.append(g)
    if passos[-1] != pt('(%s)*(%s)' % (A, B)): passos.append(pt('(%s)*(%s)' % (A, B)))
    return cadena(primer, passos)


def ldiv(Ds, ds):
    """divisió llarga a l'estil dels apunts (resta = sumar el producte canviat de signe); torna (array, C, R)"""
    D, d = sp.Poly(S(Ds), x), sp.Poly(S(ds), x)
    n, m = D.degree(), d.degree()

    def cells(p, zero=False):
        p = sp.Poly(p, x); out = []; first = True
        for k in range(n, -1, -1):
            c = p.coeff_monomial(x ** k)
            if c == 0:
                out.append(''); continue
            t = pt(c * x ** k)
            out.append(t if first else sg(t)); first = False
        if zero and first: out[-1] = '0'
        return out
    passos, R, C = [], D, sp.Poly(0, x)
    while not R.is_zero and R.degree() >= m:
        q = sp.Poly(sp.Rational(R.LC(), d.LC()) * x ** (R.degree() - m), x)
        assert sp.Rational(R.LC(), d.LC()).q == 1, (Ds, ds)
        passos.append((R, q)); C = C + q; R = R - q * d
    files = [' & '.join(cells(D)) + r' & \,' + pt(ds) + r' & \\ \cline{%d-%d}' % (n + 2, n + 2)]
    for i, (Rk, q) in enumerate(passos):
        nota = r'\text{\pas{$%s:%s=%s$}}' % (pt(Rk.LT()[1] * x ** Rk.LT()[0][0]), pt(d.LC() * x ** m), pt(q.as_expr()))
        k0 = Rk.degree()
        files.append(' & '.join(cells(-(q * d))) + r' & \,' + (pt(C.as_expr()) if i == 0 else '') + ' & ' + nota
                     + r'\\ \cline{%d-%d}' % (n - k0 + 1, n - (k0 - m) + 1))
        files.append(' & '.join(cells(Rk - q * d, zero=True)) + r' & & \\')
    arr = (r'{\renewcommand{\arraystretch}{1.3}\[\begin{array}{%s|l@{\qquad}l}' % ('r' * (n + 1)) + '\n'.join(files)
           + r'\end{array}\]}')
    Cs, Rs = sp.div(S(Ds), S(ds), x)
    assert sp.expand(C.as_expr() - Cs) == 0 and sp.expand(R.as_expr() - Rs) == 0
    return arr, C.as_expr(), R.as_expr()


def coeffs(D): return [int(c) for c in sp.Poly(S(D), x).all_coeffs()]


def ruf(D, r):
    """taula de Ruffini de D(x):(x-r) + quocient i residu"""
    cs = [Fr(c) for c in coeffs(D)]; r = Fr(r)
    bot = [cs[0]]; mid = ['']
    for c in cs[1:]:
        mm = bot[-1] * r; mid.append(mm); bot.append(c + mm)
    f = lambda v: '' if v == '' else str(v)
    nn = len(cs)
    tab = (r'{\renewcommand{\arraystretch}{1.3}\begin{array}{r|%s|r}' % ('r' * (nn - 1)) + ' & ' + ' & '.join(f(c) for c in cs) + r'\\ '
           + f(r) + ' & ' + ' & '.join(f(v) for v in mid) + r'\\ \hline & ' + ' & '.join(f(c) for c in bot) + r'\end{array}}')
    C, R = sp.div(S(D), x - sp.Rational(r.numerator, r.denominator), x)
    assert R == bot[-1] and coeffs(C) == [int(c) for c in bot[:-1]], (D, r)
    return tab, C, R


def pv(e, v):
    """substitució escrita: P(v) amb els valors entre parèntesis si són negatius"""
    s = '(%s)' % v if str(v).startswith('-') else str(v)
    t = pt(e)
    return t, s


# ======================================================================
# dades dels exercicis i comprovacions
# ======================================================================
# 2 valor numèric
assert val('2x^2-3x+1', x=-2) == 15 and val('-x^3+4x', x=2) == 0 and val('3a^2b-ab^2', a=-1, b=2) == 10
assert sp.Rational('1.2') * 15 + sp.Rational('3.5') == sp.Rational('21.5')
# 3 monomis
MON = [('-5x^3y', '-5', 'x^3y', 4), ('a^2b^4', '1', 'a^2b^4', 6), ('-x', '-1', 'x', 1),
       (r'\tfrac{2}{3}x^2yz^3', r'\tfrac{2}{3}', 'x^2yz^3', 6), ('7', '7', r'\text{---}', 0)]
# 4 operacions amb monomis (enunciat, resultat)
OPM = [('5x^2-8x^2+x^2', '-2x^2'), ('4xy-3x+2xy+7x', '6xy+4x'), ('(-3x^2)*(5x^4)', '-15x^6'), ('(2a^2b)*(-4ab^3)', '-8a^3b^4'),
       ('18x^5/(-6x^2)', '-3x^3'), ('12x^4y^3/(4x^2y)', '3x^2y^2'), ('(-2x^3)^3', '-8x^9'), ('3x*4x^2-10x^4/(2x)', '7x^3')]
for q_, r_ in OPM: chk(q_, r_)
# 5 polinomis
P5 = '4x-2x^3+7-x^4'
Q5 = 'x^3-x^2-4x+4'
assert val(P5, x=-1) == 4 and val(P5, x=2) == -17
assert [val(Q5, x=v) for v in (1, -1, 2, -2)] == [0, 6, 0, 0]
# 6 suma i resta
P6, Q6, R6 = '2x^3-5x^2+x-4', '-x^3+3x^2-6x+2', 'x^2-2x+3'
# 7 producte
chk('3x(x-2)-(x+1)(x-5)', '2x^2-2x+5'); chk('(x+1)(x-5)', 'x^2-4x-5')
chk('2(2x+1)+2(x-3)', '6x-4'); chk('(2x+1)(x-3)', '2x^2-5x-3')
# 8 divisió
DV_A, DV_B = ('2x^3+3x^2-5x+4', 'x^2+2x-1'), ('6x^3-5x^2-5', '2x-3')
# 9 Ruffini
RF = [('x^3-5x^2+2x+8', 2), ('2x^4-3x^2+x-5', -1), ('x^3+27', -3)]
# 10 teorema del residu
assert val('x^4-3x^3+2x-1', x=3) == 5 and val('2x^3+x^2-5', x=-2) == -17 and val('x^3+2x^2-x-2', x=-1) == 0
assert val('x^3-2x^2-5x+6', x=3) == 0
# 11 factor comú
FC = [('6x^3-9x^2', '3x^2(2x-3)'), ('10x^4+15x^3-5x^2', '5x^2(2x^2+3x-1)'), ('8a^2b^3-12ab^2', '4ab^2(2ab-3)'),
      ('14x^3y^2-7x^2y+21xy^3', '7xy(2x^2y-x+3y^2)'), ('x(x+3)-4(x+3)', '(x+3)(x-4)'), ('2x(x-1)+(x-1)', '(x-1)(2x+1)')]
for f_, g_ in FC: chk(f_, g_)


# ======================================================================
# contingut: content(i) torna la llista d'exercicis en valencià (i=0) o castellà (i=1)
# ======================================================================
def content(i):
    T = lambda va, es: (va, es)[i]
    EX = []

    def ex(**k): EX.append(k)

    def tasks(n, items): return '\\begin{tasks}(%d)\n' % n + ''.join('  \\task %s\n' % it for it in items) + '\\end{tasks}\n'

    # ------------------------------------------------------------------ 1
    ex(t=T("Llenguatge algebraic", "Lenguaje algebraico"),
       e=T("Escriu en llenguatge algebraic (fes servir $x$ per al nombre i, si n'hi ha dos, $x$ i $y$):",
           "Escribe en lenguaje algebraico (usa $x$ para el número y, si hay dos, $x$ e $y$):"),
       cos=tasks(2, [T("El triple d'un nombre menys 7.", "El triple de un número menos 7."),
                     T("El quadrat d'un nombre més el seu doble.", "El cuadrado de un número más su doble."),
                     T("La meitat de la suma de dos nombres.", "La mitad de la suma de dos números."),
                     T(r"El $20\,\%$ d'un nombre.", r"El $20\,\%$ de un número."),
                     T("La suma de tres nombres consecutius.", "La suma de tres números consecutivos."),
                     T("El producte d'un nombre pel seu anterior.", "El producto de un número por su anterior.")])
       + T(r"{\color{navy}\bfseries g)}\ \ Marta té $x$ euros i Joan en té 5 menys que el doble que Marta. Escriu els diners que té Joan i els que tenen entre els dos.",
           r"{\color{navy}\bfseries g)}\ \ Marta tiene $x$ euros y Juan tiene 5 menos que el doble que Marta. Escribe el dinero que tiene Juan y el que tienen entre los dos."),
       ts=T("Escriu en llenguatge algebraic.", "Escribe en lenguaje algebraico."),
       rec=T(r"Llig a poc a poc i tradueix per parts: «el doble» $\to 2x$, «el quadrat» $\to x^2$, «la meitat» $\to \frac{x}{2}$, «el següent» $\to x+1$, «l'anterior» $\to x-1$. Fixa't en l'ordre: «la meitat de la suma» vol dir que primer sumem i després dividim entre 2.",
             r"Lee despacio y traduce por partes: «el doble» $\to 2x$, «el cuadrado» $\to x^2$, «la mitad» $\to \frac{x}{2}$, «el siguiente» $\to x+1$, «el anterior» $\to x-1$. Fíjate en el orden: «la mitad de la suma» significa que primero sumamos y después dividimos entre 2."),
       sol=tasks(4, [r'$\res{3x-7}$', r'$\res{x^2+2x}$', r'$\res{\dfrac{x+y}{2}}$', r'$\dfrac{20}{100}x=\res{0,2x}$'])
       + T(r"\ap{e} \pas{Tres nombres consecutius són $x$, $x+1$ i $x+2$:}", r"\ap{e} \pas{Tres números consecutivos son $x$, $x+1$ y $x+2$:}")
       + r"\[x+(x+1)+(x+2)=\res{3x+3}\]"
       + T(r"\ap{f} \pas{L'anterior de $x$ és $x-1$:} \ $\res{x(x-1)}$", r"\ap{f} \pas{El anterior de $x$ es $x-1$:} \ $\res{x(x-1)}$")
       + T(r"\ap{g} \pas{El doble que Marta és $2x$, i 5 menys:} \ Joan: $\res{2x-5}$ euros.",
           r"\ap{g} \pas{El doble que Marta es $2x$, y 5 menos:} \ Juan: $\res{2x-5}$ euros.")
       + T(r"\par\pas{Entre els dos:}", r"\par\pas{Entre los dos:}") + r"\[x+(2x-5)=\res{3x-5}\ \text{euros}\]")
    chk('x+(x+1)+(x+2)', '3x+3'); chk('x+(2x-5)', '3x-5')

    # ------------------------------------------------------------------ 2
    ex(t=T("Valor numèric", "Valor numérico"),
       e=T("Calcula el valor numèric de cada expressió per als valors indicats:", "Calcula el valor numérico de cada expresión para los valores indicados:"),
       cos=tasks(3, [r'$2x^2-3x+1$, \ $x=-2$', r'$-x^3+4x$, \ $x=2$', r'$3a^2b-ab^2$, \ $a=-1,\ b=2$'])
       + T(r"{\color{navy}\bfseries d)}\ \ Un taxi cobra $3,50$~€ per la baixada de bandera i $1,20$~€ per cada quilòmetre. Escriu l'expressió del preu d'un viatge de $x$ km i calcula quant costa un viatge de $15$ km.",
           r"{\color{navy}\bfseries d)}\ \ Un taxi cobra $3,50$~€ por la bajada de bandera y $1,20$~€ por cada kilómetro. Escribe la expresión del precio de un viaje de $x$ km y calcula cuánto cuesta un viaje de $15$ km."),
       ts=T("Valor numèric.", "Valor numérico."),
       rec=T(r"Substituïm cada lletra pel seu valor \textbf{entre parèntesis} (sobretot si és negatiu) i respectem la jerarquia: primer les potències, després els productes i, al final, les sumes i restes. Compte: $(-2)^2=4$, però $-2^2=-4$.",
             r"Sustituimos cada letra por su valor \textbf{entre paréntesis} (sobre todo si es negativo) y respetamos la jerarquía: primero las potencias, después los productos y, al final, las sumas y restas. Cuidado: $(-2)^2=4$, pero $-2^2=-4$."),
       sol=r"\ap{a} \[2\cdot(-2)^2-3\cdot(-2)+1=2\cdot4+6+1=8+6+1=\res{15}\]"
       + r"\ap{b} \[-2^3+4\cdot2=-8+8=\res{0}\]"
       + T(r"\ap{c} \pas{$a=-1$, \ $b=2$:}", r"\ap{c} \pas{$a=-1$, \ $b=2$:}")
       + r"\[3\cdot(-1)^2\cdot2-(-1)\cdot2^2=3\cdot1\cdot2-(-1)\cdot4=6+4=\res{10}\]"
       + T(r"\ap{d} \pas{Pagarem $1,20$ € per cada un dels $x$ quilòmetres i, a més, els $3,50$ € fixos:}",
           r"\ap{d} \pas{Pagaremos $1,20$ € por cada uno de los $x$ kilómetros y, además, los $3,50$ € fijos:}")
       + T(r"\[\text{Preu}=\res{1,20x+3,50}\qquad\text{Per a }x=15:\ \ 1,20\cdot15+3,50=18+3,50=\res{21,50\text{ €}}\]",
           r"\[\text{Precio}=\res{1,20x+3,50}\qquad\text{Para }x=15:\ \ 1,20\cdot15+3,50=18+3,50=\res{21,50\text{ €}}\]"))

    # ------------------------------------------------------------------ 3
    hdr = T(r"\textbf{Monomi} & \textbf{Coeficient} & \textbf{Part literal} & \textbf{Grau}", r"\textbf{Monomio} & \textbf{Coeficiente} & \textbf{Parte literal} & \textbf{Grado}")
    tab = lambda st, rows: (r"{\renewcommand{\arraystretch}{%s}\centering\begin{tabular}{|C{3cm}|C{3cm}|C{3cm}|C{2cm}|}\hline\rowcolor{soft}" % st
                            + hdr + r"\\\hline " + rows + r"\end{tabular}\par}")
    ex(t=T("Monomis", "Monomios"),
       e=T("Completa la taula (pots fer-ho en aquest full) i contesta l'apartat b).", "Completa la tabla (puedes hacerlo en esta hoja) y contesta el apartado b)."),
       cos=r"{\color{navy}\bfseries a)}\par\smallskip" + tab('1.7', ''.join(r'$%s$ & & & \\\hline ' % mm[0] for mm in MON))
       + r"\smallskip{\color{navy}\bfseries b)}\ \ "
       + T(r"Quins d'aquests monomis són semblants a $3x^2y$? \quad $-x^2y,\ \ 3xy^2,\ \ \tfrac12yx^2,\ \ 3x^2,\ \ 8x^2y^2$",
           r"¿Cuáles de estos monomios son semejantes a $3x^2y$? \quad $-x^2y,\ \ 3xy^2,\ \ \tfrac12yx^2,\ \ 3x^2,\ \ 8x^2y^2$") + "\n",
       ts=T("Coeficient, part literal i grau. Monomis semblants.", "Coeficiente, parte literal y grado. Monomios semejantes."),
       rec=T(r"El \textbf{coeficient} és el nombre; la \textbf{part literal}, les lletres amb els exponents. El \textbf{grau} és la \textbf{suma dels exponents} de les lletres ($x=x^1$; un nombre sol té grau 0). Si no s'escriu el coeficient, val $1$ (o $-1$ si hi ha un signe menys). Dos monomis són \textbf{semblants} si tenen \textbf{la mateixa part literal} (l'ordre de les lletres no importa).",
             r"El \textbf{coeficiente} es el número; la \textbf{parte literal}, las letras con los exponentes. El \textbf{grado} es la \textbf{suma de los exponentes} de las letras ($x=x^1$; un número solo tiene grado 0). Si no se escribe el coeficiente, vale $1$ (o $-1$ si hay un signo menos). Dos monomios son \textbf{semejantes} si tienen \textbf{la misma parte literal} (el orden de las letras no importa)."),
       sol=r"\ap{a}\par\smallskip" + tab('1.6', ''.join(r'$%s$ & $\res{%s}$ & $\res{%s}$ & $\res{%d}$\\\hline ' % mm for mm in MON))
       + T(r"\pas{Graus: $3+1=4$; \ $2+4=6$; \ $x=x^1\to1$; \ $2+1+3=6$; \ el 7 no té lletres $\to0$.}",
           r"\pas{Grados: $3+1=4$; \ $2+4=6$; \ $x=x^1\to1$; \ $2+1+3=6$; \ el 7 no tiene letras $\to0$.}")
       + T(r"\ap{b} \pas{Han de tindre la part literal $x^2y$. $\tfrac12yx^2=\tfrac12x^2y$ (l'ordre no importa). En canvi, $3xy^2$, $3x^2$ i $8x^2y^2$ tenen una altra part literal.}",
           r"\ap{b} \pas{Tienen que tener la parte literal $x^2y$. $\tfrac12yx^2=\tfrac12x^2y$ (el orden no importa). En cambio, $3xy^2$, $3x^2$ y $8x^2y^2$ tienen otra parte literal.}")
       + r"\[\res{-x^2y}\qquad\res{\tfrac12yx^2}\]")

    # ------------------------------------------------------------------ 4
    ex(t=T("Operacions amb monomis", "Operaciones con monomios"),
       e=T("Calcula i simplifica:", "Calcula y simplifica:"),
       cos=tasks(4, [r'$5x^2-8x^2+x^2$', r'$4xy-3x+2xy+7x$', r'$(-3x^2)\cdot5x^4$', r'$2a^2b\cdot(-4ab^3)$',
                     r'$18x^5:(-6x^2)$', r'$12x^4y^3:(4x^2y)$', r'$(-2x^3)^3$', r'$3x\cdot4x^2-10x^4:(2x)$']),
       ts=T("Operacions amb monomis.", "Operaciones con monomios."),
       rec=T(r"\textbf{Suma i resta:} només de monomis \textbf{semblants}; sumem els coeficients i deixem igual la part literal. \textbf{Producte:} multipliquem els coeficients i \textbf{sumem} els exponents ($x^m\cdot x^n=x^{m+n}$). \textbf{Divisió:} dividim els coeficients i \textbf{restem} els exponents ($x^m:x^n=x^{m-n}$). \textbf{Potència:} $(a\,x^m)^n=a^n\,x^{m\cdot n}$.",
             r"\textbf{Suma y resta:} solo de monomios \textbf{semejantes}; sumamos los coeficientes y dejamos igual la parte literal. \textbf{Producto:} multiplicamos los coeficientes y \textbf{sumamos} los exponentes ($x^m\cdot x^n=x^{m+n}$). \textbf{División:} dividimos los coeficientes y \textbf{restamos} los exponentes ($x^m:x^n=x^{m-n}$). \textbf{Potencia:} $(a\,x^m)^n=a^n\,x^{m\cdot n}$."),
       sol=r"\ap{a} \[5x^2-8x^2+x^2=(5-8+1)\,x^2=\res{-2x^2}\]"
       + T(r"\ap{b} \pas{Agrupem els semblants: d'una banda els termes en $xy$ i, de l'altra, els termes en $x$.}",
           r"\ap{b} \pas{Agrupamos los semejantes: por un lado los términos en $xy$ y, por otro, los términos en $x$.}")
       + r"\[4xy+2xy-3x+7x=(4+2)\,xy+(-3+7)\,x=\res{6xy+4x}\]"
       + T(r"\pas{No es pot reduir més: $xy$ i $x$ no són semblants.}", r"\pas{No se puede reducir más: $xy$ y $x$ no son semejantes.}")
       + r"\ap{c} \[(-3x^2)\cdot5x^4=(-3\cdot5)\,x^{2+4}=\res{-15x^6}\]"
       + r"\ap{d} \[2a^2b\cdot(-4ab^3)=\big(2\cdot(-4)\big)\,a^{2+1}\,b^{1+3}=\res{-8a^3b^4}\]"
       + r"\ap{e} \[18x^5:(-6x^2)=\big(18:(-6)\big)\,x^{5-2}=\res{-3x^3}\]"
       + r"\ap{f} \[12x^4y^3:(4x^2y)=(12:4)\,x^{4-2}\,y^{3-1}=\res{3x^2y^2}\]"
       + r"\ap{g} \[(-2x^3)^3=(-2)^3\,x^{3\cdot3}=\res{-8x^9}\]"
       + T(r"\ap{h} \pas{Primer el producte i la divisió; després, la resta.}", r"\ap{h} \pas{Primero el producto y la división; después, la resta.}")
       + r"\[3x\cdot4x^2-10x^4:(2x)=12x^3-5x^3=\res{7x^3}\]")

    # ------------------------------------------------------------------ 5
    pord = pt(P5)
    ex(t=T("Polinomis: grau, valor numèric i arrels", "Polinomios: grado, valor numérico y raíces"),
       e=T(r"Considera el polinomi $P(x)=%s$." % P5, r"Considera el polinomio $P(x)=%s$." % P5),
       cos=tasks(1, [T("Ordena'l de major a menor grau i indica'n el grau, el nombre de termes, el coeficient principal i el terme independent. És complet?",
                       "Ordénalo de mayor a menor grado e indica su grado, el número de términos, el coeficiente principal y el término independiente. ¿Es completo?"),
                     T(r"Calcula $P(-1)$ i $P(2)$.", r"Calcula $P(-1)$ y $P(2)$."),
                     T(r"Comprova quins dels nombres $1$, $-1$, $2$ i $-2$ són arrels del polinomi $Q(x)=%s$." % pt(Q5),
                       r"Comprueba cuáles de los números $1$, $-1$, $2$ y $-2$ son raíces del polinomio $Q(x)=%s$." % pt(Q5))]),
       ts=T("Grau, valor numèric i arrels.", "Grado, valor numérico y raíces."),
       rec=T(r"El \textbf{grau} d'un polinomi és el del terme de grau més alt; el \textbf{coeficient principal}, el del terme de grau més alt; el \textbf{terme independent}, el que no té $x$. És \textbf{complet} si té tots els graus, des del més alt fins al 0. Un nombre $a$ és una \textbf{arrel} de $P(x)$ si $P(a)=0$.",
             r"El \textbf{grado} de un polinomio es el del término de grado más alto; el \textbf{coeficiente principal}, el del término de grado más alto; el \textbf{término independiente}, el que no tiene $x$. Es \textbf{completo} si tiene todos los grados, desde el más alto hasta el 0. Un número $a$ es una \textbf{raíz} de $P(x)$ si $P(a)=0$."),
       sol=r"\ap{a} \[P(x)=%s\]" % pord
       + T(r"Grau $\res{4}$; \ $\res{4}$ termes; \ coeficient principal $\res{-1}$ \pas{(el de $-x^4$)}; \ terme independent $\res{7}$.\par\res{\text{No és complet}}: \pas{falta el terme de grau 2 ($x^2$).}",
           r"Grado $\res{4}$; \ $\res{4}$ términos; \ coeficiente principal $\res{-1}$ \pas{(el de $-x^4$)}; \ término independiente $\res{7}$.\par\res{\text{No es completo}}: \pas{falta el término de grado 2 ($x^2$).}")
       + r"\ap{b} \[P(-1)=-(-1)^4-2\cdot(-1)^3+4\cdot(-1)+7=-1+2-4+7=\res{4}\]"
       + r"\[P(2)=-2^4-2\cdot2^3+4\cdot2+7=-16-16+8+7=\res{-17}\]"
       + T(r"\ap{c} \pas{Calculem el valor numèric de $Q$ en cada nombre: és arrel si dona 0.}", r"\ap{c} \pas{Calculamos el valor numérico de $Q$ en cada número: es raíz si da 0.}")
       + r"\[\begin{aligned}Q(1)&=1-1-4+4=0 & Q(-1)&=-1-1+4+4=6\\ Q(2)&=8-4-8+4=0 & Q(-2)&=-8-4+8+4=0\end{aligned}\]"
       + T(r"Són arrels: $\res{1,\ 2\ \text{i}\ -2}$. \ \pas{El $-1$ no ho és, perquè $Q(-1)=6\ne0$.}",
           r"Son raíces: $\res{1,\ 2\ \text{y}\ -2}$. \ \pas{El $-1$ no lo es, porque $Q(-1)=6\ne0$.}"))
    assert pord == '-x^{4}-2x^{3}+4x+7'

    # ------------------------------------------------------------------ 6
    mP, mQ, mR = monos(P6), monos(Q6), monos(R6)
    neg = lambda ms: [-m for m in ms]
    sQR = '(%s)+(%s)' % (Q6, R6)
    ex(t=T("Suma i resta de polinomis", "Suma y resta de polinomios"),
       e=T(r"Siguen els polinomis $P(x)=%s$, \ $Q(x)=%s$ \ i \ $R(x)=%s$. Calcula:" % (pt(P6), pt(Q6), pt(R6)),
           r"Sean los polinomios $P(x)=%s$, \ $Q(x)=%s$ \ y \ $R(x)=%s$. Calcula:" % (pt(P6), pt(Q6), pt(R6))),
       cos=tasks(3, [r'$P(x)+Q(x)$', r'$P(x)-Q(x)$', r'$P(x)-\big(Q(x)+R(x)\big)$']),
       ts=T("Suma i resta de polinomis.", "Suma y resta de polinomios."),
       rec=T(r"Sumem els termes \textbf{semblants} (del mateix grau). Per a \textbf{restar}, llevem el parèntesi canviant el signe de \textbf{tots} els termes del polinomi que restem: $-(a-b+c)=-a+b-c$.",
             r"Sumamos los términos \textbf{semejantes} (del mismo grado). Para \textbf{restar}, quitamos el paréntesis cambiando el signo de \textbf{todos} los términos del polinomio que restamos: $-(a-b+c)=-a+b-c$."),
       sol=r"\ap{a} " + cadena(r'P+Q', ['(%s)+(%s)' % (pt(P6), pt(Q6)), jn([pt(m) for m in mP + mQ]), agrupa(mP + mQ)[0], pt('(%s)+(%s)' % (P6, Q6))])
       + T(r"\ap{b} \pas{Canviem el signe de tots els termes de $Q$:}", r"\ap{b} \pas{Cambiamos el signo de todos los términos de $Q$:}")
       + cadena(r'P-Q', ['(%s)-(%s)' % (pt(P6), pt(Q6)), jn([pt(m) for m in mP + neg(mQ)]), agrupa(mP + neg(mQ))[0], pt('(%s)-(%s)' % (P6, Q6))])
       + T(r"\ap{c} \pas{Primer el parèntesi:}", r"\ap{c} \pas{Primero el paréntesis:}")
       + cadena(r'Q+R', [jn([pt(m) for m in mQ + mR]), agrupa(mQ + mR)[0], pt(sQR)])
       + T(r"\pas{I ara restem aquest resultat a $P$ (canviant-ne tots els signes):}", r"\pas{Y ahora restamos este resultado a $P$ (cambiando todos sus signos):}")
       + cadena(r'P-(Q+R)', ['(%s)-(%s)' % (pt(P6), pt(sQR)), jn([pt(m) for m in mP + neg(monos(sQR))]), agrupa(mP + neg(monos(sQR)))[0], pt('(%s)-(%s)' % (P6, sQR))]))

    # ------------------------------------------------------------------ 7
    ex(t=T("Producte de polinomis", "Producto de polinomios"),
       e=T("Multiplica i redueix:", "Multiplica y reduce:"),
       cos=tasks(2, [r'$-3x^2\,(2x^3-x+5)$', r'$(x-4)(2x+3)$', r'$(2x^2-x+3)(x-2)$', r'$3x(x-2)-(x+1)(x-5)$'])
       + T(r"{\color{navy}\bfseries e)}\ \ Un rectangle té una base de $(2x+1)$ cm i una altura de $(x-3)$ cm. Escriu com a polinomis el seu perímetre i la seua àrea.",
           r"{\color{navy}\bfseries e)}\ \ Un rectángulo tiene una base de $(2x+1)$ cm y una altura de $(x-3)$ cm. Escribe como polinomios su perímetro y su área."),
       ts=T("Producte de polinomis.", "Producto de polinomios."),
       rec=T(r"Multipliquem \textbf{cada terme} del primer polinomi per \textbf{cada terme} del segon (propietat distributiva), vigilant els signes: $(+)\cdot(-)=-$, \ $(-)\cdot(-)=+$. Al final, \textbf{reduïm} els termes semblants.",
             r"Multiplicamos \textbf{cada término} del primer polinomio por \textbf{cada término} del segundo (propiedad distributiva), vigilando los signos: $(+)\cdot(-)=-$, \ $(-)\cdot(-)=+$. Al final, \textbf{reducimos} los términos semejantes."),
       sol=r"\ap{a} " + prod_cadena('-3x^2', '2x^3-x+5', r'-3x^2\,(2x^3-x+5)')
       + r"\ap{b} " + prod_cadena('x-4', '2x+3', r'(x-4)(2x+3)')
       + T(r"\ap{c} \pas{Multipliquem cada terme de $2x^2-x+3$ per $x$ i per $-2$:}", r"\ap{c} \pas{Multiplicamos cada término de $2x^2-x+3$ por $x$ y por $-2$:}")
       + prod_cadena('2x^2-x+3', 'x-2', r'(2x^2-x+3)(x-2)')
       + T(r"\ap{d} \pas{Fem cada producte. El segon el deixem \textbf{entre parèntesis}, perquè davant hi ha un signe menys:}",
           r"\ap{d} \pas{Hacemos cada producto. El segundo lo dejamos \textbf{entre paréntesis}, porque delante hay un signo menos:}")
       + cadena(r'3x(x-2)-(x+1)(x-5)', [r'3x^2-6x-(x^2-5x+x-5)', r'3x^2-6x-(x^2-4x-5)', r'3x^2-6x-x^2+4x+5', r'(3x^2-x^2)+(-6x+4x)+5', r'2x^2-2x+5'])
       + T(r"\ap{e} \pas{Perímetre: dues bases i dues altures. Àrea: base per altura.}", r"\ap{e} \pas{Perímetro: dos bases y dos alturas. Área: base por altura.}")
       + cadena(r'P', [r'2(2x+1)+2(x-3)', r'4x+2+2x-6', r'6x-4\ \text{cm}'])
       + cadena(r'A', [r'(2x+1)(x-3)', jn([pt(m) for m in distrib('2x+1', 'x-3')]), r'2x^2-5x-3\ \text{cm}^2']))
    chk('3x^2-6x-(x^2-5x+x-5)', '3x(x-2)-(x+1)(x-5)'); chk('(3x^2-x^2)+(-6x+4x)+5', '2x^2-2x+5'); chk('4x+2+2x-6', '6x-4')

    # ------------------------------------------------------------------ 8
    arrA, CA, RA = ldiv(*DV_A)
    arrB, CB, RB = ldiv(*DV_B)
    ex(t=T("Divisió de polinomis", "División de polinomios"),
       e=T("Fes aquestes divisions i indica el quocient i el residu:", "Haz estas divisiones e indica el cociente y el resto:"),
       cos=tasks(2, [r'$(%s):(%s)$' % (pt(DV_A[0]), pt(DV_A[1])), r'$(%s):(%s)$' % (pt(DV_B[0]), pt(DV_B[1]))])
       + T(r"{\color{navy}\bfseries c)}\ \ Comprova el resultat de l'apartat a) amb la prova de la divisió.",
           r"{\color{navy}\bfseries c)}\ \ Comprueba el resultado del apartado a) con la prueba de la división."),
       ts=T("Divisió de polinomis.", "División de polinomios."),
       rec=T(r"\textbf{Ordenem} el dividend i deixem un \textbf{buit} on falte un grau. Dividim el primer terme del dividend entre el primer del divisor, multipliquem el resultat per \textbf{tot} el divisor i ho escrivim davall \textbf{canviat de signe}; sumem i repetim. Acabem quan el grau del residu és \textbf{menor} que el del divisor. Prova: $D(x)=d(x)\cdot C(x)+R(x)$.",
             r"\textbf{Ordenamos} el dividendo y dejamos un \textbf{hueco} donde falte un grado. Dividimos el primer término del dividendo entre el primero del divisor, multiplicamos el resultado por \textbf{todo} el divisor y lo escribimos debajo \textbf{cambiado de signo}; sumamos y repetimos. Acabamos cuando el grado del resto es \textbf{menor} que el del divisor. Prueba: $D(x)=d(x)\cdot C(x)+R(x)$."),
       sol=r"\ap{a}" + arrA
       + T(r"\pas{El residu té grau 1, menor que el del divisor (grau 2): ja hem acabat.}", r"\pas{El resto tiene grado 1, menor que el del divisor (grado 2): ya hemos terminado.}")
       + r"\[C(x)=\res{%s}\qquad R(x)=\res{%s}\]" % (pt(CA), pt(RA))
       + T(r"\ap{b} \pas{Falta el terme en $x$: deixem el buit.}", r"\ap{b} \pas{Falta el término en $x$: dejamos el hueco.}") + arrB
       + r"\[C(x)=\res{%s}\qquad R=\res{%s}\]" % (pt(CB), pt(RB))
       + T(r"\ap{c} \pas{Multipliquem el divisor pel quocient i hi sumem el residu; ha d'eixir el dividend:}",
           r"\ap{c} \pas{Multiplicamos el divisor por el cociente y le sumamos el resto; tiene que salir el dividendo:}")
       + cadena(r'd\cdot C+R', [r'(%s)(%s)+(%s)' % (pt(DV_A[1]), pt(CA), pt(RA)),
                                jn([pt(m) for m in distrib(DV_A[1], CA)]) + sg(pt(RA)),
                                agrupa(distrib(DV_A[1], CA) + monos(RA))[0], pt(DV_A[0])])
       + T(r"\pas{És el dividend: la divisió està ben feta.}", r"\pas{Es el dividendo: la división está bien hecha.}"))
    assert sp.expand(S(DV_A[1]) * CA + RA - S(DV_A[0])) == 0

    # ------------------------------------------------------------------ 9
    def rq(D, r): return r'$(%s):(x%s)$' % (pt(D), '-%d' % r if r > 0 else '+%d' % -r)
    rsol = []
    for D, r in RF:
        tab, C, R = ruf(D, r)
        rsol.append((tab, C, R))
    ex(t=T("Regla de Ruffini", "Regla de Ruffini"),
       e=T("Divideix aplicant la regla de Ruffini i indica el quocient i el residu:", "Divide aplicando la regla de Ruffini e indica el cociente y el resto:"),
       cos=tasks(3, [rq(D, r) for D, r in RF]),
       ts=T("Regla de Ruffini.", "Regla de Ruffini."),
       rec=T(r"Escrivim els \textbf{coeficients} del dividend ordenat, amb un \textbf{0} on falte un terme. Si el divisor és $x-a$, a l'esquerra posem $a$ (per a $x+1$ posem $-1$). Baixem el primer coeficient, el multipliquem per $a$, el sumem al següent i repetim. L'últim nombre és el \textbf{residu}; els altres són els coeficients del \textbf{quocient}, que té \textbf{un grau menys} que el dividend.",
             r"Escribimos los \textbf{coeficientes} del dividendo ordenado, con un \textbf{0} donde falte un término. Si el divisor es $x-a$, a la izquierda ponemos $a$ (para $x+1$ ponemos $-1$). Bajamos el primer coeficiente, lo multiplicamos por $a$, lo sumamos al siguiente y repetimos. El último número es el \textbf{resto}; los demás son los coeficientes del \textbf{cociente}, que tiene \textbf{un grado menos} que el dividendo."),
       sol=T(r"\ap{a} \pas{Coeficients: $1,\ -5,\ 2,\ 8$. Divisor $x-2\ \to\ a=2$.}", r"\ap{a} \pas{Coeficientes: $1,\ -5,\ 2,\ 8$. Divisor $x-2\ \to\ a=2$.}")
       + r"\[%s\qquad C(x)=\res{%s}\qquad R=\res{%s}\]" % (rsol[0][0], pt(rsol[0][1]), rsol[0][2])
       + T(r"\pas{El residu és 0: la divisió és \textbf{exacta}.}", r"\pas{El resto es 0: la división es \textbf{exacta}.}")
       + T(r"\ap{b} \pas{Falta el terme en $x^3$: coeficients $2,\ 0,\ -3,\ 1,\ -5$. Divisor $x+1=x-(-1)\ \to\ a=-1$.}",
           r"\ap{b} \pas{Falta el término en $x^3$: coeficientes $2,\ 0,\ -3,\ 1,\ -5$. Divisor $x+1=x-(-1)\ \to\ a=-1$.}")
       + r"\[%s\qquad C(x)=\res{%s}\qquad R=\res{%s}\]" % (rsol[1][0], pt(rsol[1][1]), rsol[1][2])
       + T(r"\ap{c} \pas{Falten els termes en $x^2$ i en $x$: coeficients $1,\ 0,\ 0,\ 27$. Divisor $x+3\ \to\ a=-3$.}",
           r"\ap{c} \pas{Faltan los términos en $x^2$ y en $x$: coeficientes $1,\ 0,\ 0,\ 27$. Divisor $x+3\ \to\ a=-3$.}")
       + r"\[%s\qquad C(x)=\res{%s}\qquad R=\res{%s}\]" % (rsol[2][0], pt(rsol[2][1]), rsol[2][2]))
    assert rsol[0][2] == 0 and rsol[1][2] == -7 and rsol[2][2] == 0

    # ------------------------------------------------------------------ 10
    ex(t=T("Teorema del residu", "Teorema del resto"),
       e=T("Resol sense fer la divisió, aplicant el teorema del residu:", "Resuelve sin hacer la división, aplicando el teorema del resto:"),
       cos=tasks(1, [T(r"Calcula el residu de $(x^4-3x^3+2x-1):(x-3)$.", r"Calcula el resto de $(x^4-3x^3+2x-1):(x-3)$."),
                     T(r"Calcula el residu de $(2x^3+x^2-5):(x+2)$.", r"Calcula el resto de $(2x^3+x^2-5):(x+2)$."),
                     T(r"És exacta la divisió $(x^3+2x^2-x-2):(x+1)$? És $-1$ una arrel de $x^3+2x^2-x-2$?",
                       r"¿Es exacta la división $(x^3+2x^2-x-2):(x+1)$? ¿Es $-1$ una raíz de $x^3+2x^2-x-2$?"),
                     T(r"Troba el valor de $k$ perquè la divisió $(x^3-2x^2+kx+6):(x-3)$ siga exacta.",
                       r"Halla el valor de $k$ para que la división $(x^3-2x^2+kx+6):(x-3)$ sea exacta.")]),
       ts=T("Teorema del residu.", "Teorema del resto."),
       rec=T(r"El residu de la divisió $P(x):(x-a)$ és $P(a)$. Per tant, la divisió és \textbf{exacta} quan $P(a)=0$, és a dir, quan $a$ és una \textbf{arrel} de $P(x)$. Compte amb el signe: si el divisor és $x+2$, calculem $P(-2)$.",
             r"El resto de la división $P(x):(x-a)$ es $P(a)$. Por tanto, la división es \textbf{exacta} cuando $P(a)=0$, es decir, cuando $a$ es una \textbf{raíz} de $P(x)$. Cuidado con el signo: si el divisor es $x+2$, calculamos $P(-2)$."),
       sol=T(r"\ap{a} \pas{El divisor és $x-3$: calculem $P(3)$.}", r"\ap{a} \pas{El divisor es $x-3$: calculamos $P(3)$.}")
       + r"\[P(3)=3^4-3\cdot3^3+2\cdot3-1=81-81+6-1=\res{5}\]"
       + T(r"\ap{b} \pas{El divisor és $x+2=x-(-2)$: calculem $P(-2)$.}", r"\ap{b} \pas{El divisor es $x+2=x-(-2)$: calculamos $P(-2)$.}")
       + r"\[P(-2)=2\cdot(-2)^3+(-2)^2-5=-16+4-5=\res{-17}\]"
       + T(r"\ap{c} \pas{El divisor és $x+1$: calculem $P(-1)$.}", r"\ap{c} \pas{El divisor es $x+1$: calculamos $P(-1)$.}")
       + r"\[P(-1)=(-1)^3+2\cdot(-1)^2-(-1)-2=-1+2+1-2=0\]"
       + T(r"El residu és 0: \res{\text{la divisió és exacta}} \ i \ \res{-1\ \text{és una arrel}}.",
           r"El resto es 0: \res{\text{la división es exacta}} \ y \ \res{-1\ \text{es una raíz}}.")
       + T(r"\ap{d} \pas{Perquè siga exacta, el residu $P(3)$ ha de ser 0:}", r"\ap{d} \pas{Para que sea exacta, el resto $P(3)$ tiene que ser 0:}")
       + r"\[P(3)=3^3-2\cdot3^2+3k+6=27-18+3k+6=15+3k\]"
       + r"\[15+3k=0\ \Longrightarrow\ 3k=-15\ \Longrightarrow\ \res{k=-5}\]")
    assert val('x^3-2x^2+k*x+6'.replace('k', '(-5)'), x=3) == 0

    # ------------------------------------------------------------------ 11
    ex(t=T("Extracció de factor comú", "Extracción de factor común"),
       e=T("Trau factor comú:", "Saca factor común:"),
       cos=tasks(3, [r'$6x^3-9x^2$', r'$10x^4+15x^3-5x^2$', r'$8a^2b^3-12ab^2$', r'$14x^3y^2-7x^2y+21xy^3$', r'$x(x+3)-4(x+3)$', r'$2x(x-1)+(x-1)$']),
       ts=T("Extracció de factor comú.", "Extracción de factor común."),
       rec=T(r"El \textbf{factor comú} és el \textbf{m.c.d.}\ dels coeficients multiplicat per les lletres que apareixen en \textbf{tots} els termes, amb el \textbf{menor exponent}. Dins del parèntesi posem el resultat de \textbf{dividir} cada terme entre el factor comú. Comprova-ho multiplicant: has de tornar a obtindre l'expressió inicial.",
             r"El \textbf{factor común} es el \textbf{m.c.d.}\ de los coeficientes multiplicado por las letras que aparecen en \textbf{todos} los términos, con el \textbf{menor exponente}. Dentro del paréntesis ponemos el resultado de \textbf{dividir} cada término entre el factor común. Compruébalo multiplicando: tienes que volver a obtener la expresión inicial."),
       sol=T(r"\ap{a} \pas{m.c.d.$(6,9)=3$; \ la $x$ està en els dos termes, amb exponent menor 2 $\to$ factor comú $3x^2$. Dividim: $6x^3:3x^2=2x$, \ $-9x^2:3x^2=-3$.}",
             r"\ap{a} \pas{m.c.d.$(6,9)=3$; \ la $x$ está en los dos términos, con exponente menor 2 $\to$ factor común $3x^2$. Dividimos: $6x^3:3x^2=2x$, \ $-9x^2:3x^2=-3$.}")
       + r"\[6x^3-9x^2=\res{3x^2(2x-3)}\]"
       + T(r"\pas{Comprovació (multipliquem): $3x^2\cdot2x-3x^2\cdot3=6x^3-9x^2$ \checkmark}", r"\pas{Comprobación (multiplicamos): $3x^2\cdot2x-3x^2\cdot3=6x^3-9x^2$ \checkmark}")
       + T(r"\ap{b} \pas{m.c.d.$(10,15,5)=5$; \ menor exponent de $x$: 2 $\to$ factor comú $5x^2$. Dividim: $10x^4:5x^2=2x^2$, \ $15x^3:5x^2=3x$, \ $-5x^2:5x^2=-1$.}",
             r"\ap{b} \pas{m.c.d.$(10,15,5)=5$; \ menor exponente de $x$: 2 $\to$ factor común $5x^2$. Dividimos: $10x^4:5x^2=2x^2$, \ $15x^3:5x^2=3x$, \ $-5x^2:5x^2=-1$.}")
       + r"\[10x^4+15x^3-5x^2=\res{5x^2(2x^2+3x-1)}\]"
       + T(r"\pas{Compte: quan un terme és igual al factor comú, dins del parèntesi queda un $1$ (ací, $-1$), no un 0.}",
           r"\pas{Cuidado: cuando un término es igual al factor común, dentro del paréntesis queda un $1$ (aquí, $-1$), no un 0.}")
       + T(r"\ap{c} \pas{m.c.d.$(8,12)=4$; \ $a$ amb exponent menor 1 i $b$ amb exponent menor 2 $\to$ factor comú $4ab^2$.}",
           r"\ap{c} \pas{m.c.d.$(8,12)=4$; \ $a$ con exponente menor 1 y $b$ con exponente menor 2 $\to$ factor común $4ab^2$.}")
       + r"\[8a^2b^3-12ab^2=\res{4ab^2(2ab-3)}\]"
       + T(r"\ap{d} \pas{m.c.d.$(14,7,21)=7$; \ $x$ i $y$ estan en tots els termes, totes dues amb exponent menor 1 $\to$ factor comú $7xy$.}",
           r"\ap{d} \pas{m.c.d.$(14,7,21)=7$; \ $x$ e $y$ están en todos los términos, las dos con exponente menor 1 $\to$ factor común $7xy$.}")
       + r"\[14x^3y^2-7x^2y+21xy^3=\res{7xy(2x^2y-x+3y^2)}\]"
       + T(r"\ap{e} \pas{El factor comú és el binomi $(x+3)$. Dins del parèntesi queda el que el multiplica en cada terme: $x$ i $-4$.}",
           r"\ap{e} \pas{El factor común es el binomio $(x+3)$. Dentro del paréntesis queda lo que lo multiplica en cada término: $x$ y $-4$.}")
       + r"\[x(x+3)-4(x+3)=\res{(x+3)(x-4)}\]"
       + T(r"\ap{f} \pas{El factor comú és $(x-1)$. El segon terme és $(x-1)=1\cdot(x-1)$: dins del parèntesi queda $2x$ i $+1$.}",
           r"\ap{f} \pas{El factor común es $(x-1)$. El segundo término es $(x-1)=1\cdot(x-1)$: dentro del paréntesis queda $2x$ y $+1$.}")
       + r"\[2x(x-1)+(x-1)=\res{(x-1)(2x+1)}\]")
    return EX


# ======================================================================
# capçaleres (preses de les fitxes de repàs de la unitat 2)
# ======================================================================
def head(src, sol, es):
    s = open(os.path.join(T2, src), encoding="utf-8").read()
    s = s[:s.index(r"\begin{document}")]
    if es:
        s = s.replace("unidad 2: Números reales", "unidad 4: Álgebra. Polinomios")
        s = s.replace("Unidad 2 · Números reales", "Unidad 4 · Álgebra").replace("Unidad 2}", "Unidad 4}")
        s = s.replace("pdfkeywords={números reales, potencias, radicales, notación científica, intervalos}",
                      "pdfkeywords={lenguaje algebraico, monomios, polinomios, suma, resta, producto, división, regla de Ruffini, teorema del resto, factor común}")
    else:
        s = s.replace("unitat 2: Nombres reals", "unitat 4: Àlgebra. Polinomis")
        s = s.replace("Unitat 2 · Nombres reals", "Unitat 4 · Àlgebra").replace("Unitat 2}", "Unitat 4}")
        s = s.replace("pdfkeywords={nombres reals, potències, radicals, notació científica, intervals}",
                      "pdfkeywords={llenguatge algebraic, monomis, polinomis, suma, resta, producte, divisió, regla de Ruffini, teorema del residu, factor comú}")
    assert "2:" not in s.split("pdftitle")[1][:120] and "Nombres reals" not in s and "Números reales" not in s and "Unitat 2" not in s and "Unidad 2" not in s, src
    if not sol:  # \pas (usat dins de les taules de divisió) només existeix a les solucions
        s += "\\newcommand{\\pas}[1]{{\\color{muted}\\small #1}}\n"
    return s


INTRO_EX = (r"Aquesta fitxa repassa els continguts de l'examen: hi ha un exercici de cada tipus. Fes-la \textbf{sense calculadora} i escrivint tots els passos al quadern (l'exercici 3 el pots completar en aquest full). Dona els polinomis ordenats de major a menor grau. Després, corregeix-te amb les solucions pas a pas.",
            r"Esta ficha repasa los contenidos del examen: hay un ejercicio de cada tipo. Hazla \textbf{sin calculadora} y escribiendo todos los pasos en el cuaderno (el ejercicio 3 lo puedes completar en esta hoja). Da los polinomios ordenados de mayor a menor grado. Después, corrígete con las soluciones paso a paso.")
INTRO_SOL = (r"Abans de cada exercici tens un requadre \textbf{Recorda} amb la regla que cal aplicar. Compara els teus passos amb els d'ací, no només el resultat: el resultat final està dins d'un requadre. Si t'has equivocat, torna a fer l'apartat sense mirar la solució.",
             r"Antes de cada ejercicio tienes un recuadro \textbf{Recuerda} con la regla que hay que aplicar. Compara tus pasos con los de aquí, no solo el resultado: el resultado final está dentro de un recuadro. Si te has equivocado, vuelve a hacer el apartado sin mirar la solución.")
CAP = {(0, 0): r"\capcalera{Matemàtiques}{3r ESO}{Fitxa de repàs · Unitat 4}{Àlgebra. Polinomis}",
       (0, 1): r"\capcalera{Matemáticas}{3\textsuperscript{o} ESO}{Ficha de repaso · Unidad 4}{Álgebra. Polinomios}",
       (1, 0): r"\capcalera{Matemàtiques}{3r ESO}{Solucions de la fitxa de repàs · Unitat 4}{Àlgebra. Polinomis}",
       (1, 1): r"\capcalera{Matemáticas}{3\textsuperscript{o} ESO}{Soluciones de la ficha de repaso · Unidad 4}{Álgebra. Polinomios}"}


def build(sol, es):
    i = 1 if es else 0
    EX = content(i)
    src = ("t2-fitxa-repas-solucions" if sol else "t2-fitxa-repas") + ("-es" if es else "") + ".tex"
    out = [head(src, sol, es), r"\begin{document}", r"\thispagestyle{primera}", "", CAP[(sol, i)], r"\vspace{8pt}", "",
           r"\begin{tcolorbox}[colback=soft,colframe=soft,arc=2mm,left=3mm,right=3mm,top=1.5mm,bottom=1.5mm]",
           r"\small " + (INTRO_SOL if sol else INTRO_EX)[i], r"\end{tcolorbox}", ""]
    for k in EX:
        out.append("% " + "-" * 53)
        if sol:
            out.append(r"\ex{%s}{%s}" % (k["t"], k["ts"]))
            out.append(r"\recorda{%s}" % k["rec"])
            out.append("")
            out.append(k["sol"])
        else:
            out.append(r"\ex{%s}{%s}" % (k["t"], k["e"]))
            out.append(k["cos"])
    out.append(r"\end{document}")
    name = "t4-fitxa-repas" + ("-solucions" if sol else "") + ("-es" if es else "") + ".tex"
    open(os.path.join(HERE, name), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(name, len(EX), "exercicis")


for sol in (0, 1):
    for es in (False, True):
        build(sol, es)
