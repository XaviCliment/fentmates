# Fitxa de repàs de CÀLCUL DE LÍMITS (unitat 4, 2n Batxillerat CCSS), amb solucions pas a pas.
# Genera t4-fitxa-repas(-es).tex i t4-fitxa-repas-solucions(-es).tex (valencià i castellà) amb el preamble de genera.py.
# Decisions del professor (2026-12-11):
#  - límits gràfics (a l'infinit i en un nombre), límits a l'infinit (polinomis, quocients, exponencials, comparació
#    d'infinits, inf/inf, inf-inf amb fraccions i amb arrels, 1^inf) i en un nombre (directe, k/0 amb laterals,
#    funció a trossos, 0/0 factoritzant i pel conjugat, inf-inf amb fraccions, 1^inf);
#  - inf/inf es resol quedant-se amb els termes de major grau (no dividint per la potència més gran);
#  - els enunciats analítics diuen només «Calcula els límits següents» (sense pistes del tipus de límit), i els
#    apartats estan mesclats, amb algun que no és indeterminació.
# CHK comprova numèricament tots els resultats.
#   python3 genera-repas.py && for f in t4-fitxa-repas t4-fitxa-repas-solucions t4-fitxa-repas-es t4-fitxa-repas-solucions-es; do pdflatex $f.tex; pdflatex $f.tex; done
import os, re, math, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'comu'))
from castella import preambul, assignatura


def tasks(n, items, star=()):
    return '\\begin{tasks}(%d)\n' % n + ''.join('  \\task%s %s\n' % ('*' if i in star else '', it) for i, it in enumerate(items)) + '\\end{tasks}'


def L(a): return r'\lim_{x\to %s}' % a
def M(s): return r'$\displaystyle ' + s + '$'
PI, MI = r'+\infty', r'-\infty'

# ---------- gràfiques ----------
def tzg(x0, x1, y0, y1, body, sc=0.42):
    g = r'\draw[muted!30,very thin] (%s,%s) grid (%s,%s);' % (x0, y0, x1, y1)
    g += r'\draw[-latex,thick] (%s,0)--(%s,0);\draw[-latex,thick] (0,%s)--(0,%s);' % (x0, x1 + 0.4, y0, y1 + 0.4)
    return (r'\begin{tikzpicture}[scale=%s,baseline=(current bounding box.center)]\begin{scope}%s\clip (%s,%s) rectangle (%s,%s);%s\end{scope}\end{tikzpicture}'
            % (sc, g, x0, y0, x1, y1, body))
CV = r'\draw[accent,line width=1.5pt,smooth,samples=120,domain=%s] plot (\x,{%s});'
SEG = r'\draw[accent,line width=1.5pt] (%s,%s)--(%s,%s);'
def dot(x, y, o=False): return (r'\filldraw[fill=white,draw=accent,line width=1.1pt] (%s,%s) circle (0.17);' if o else r'\fill[accent] (%s,%s) circle (0.17);') % (x, y)
def tk(x, y, t, pos='below'): return r'\node[%s,font=\scriptsize,inner sep=1.5pt] at (%s,%s) {$%s$};' % (pos, x, y, t)
def asv(x, y0, y1): return r'\draw[teal,dashed,thick] (%s,%s)--(%s,%s);' % (x, y0, x, y1)
def ash(y, x0, x1): return r'\draw[teal,dashed,thick] (%s,%s)--(%s,%s);' % (x0, y, x1, y)
def nums(xs, ys): return ''.join(tk(v, 0, v) for v in xs) + ''.join(tk(0, v, v, 'left') for v in ys)

# f: x<-1: 1-1/(x+1);  -1<=x<2: x+1;  x>=2: 4-x
G_F = tzg(-6, 6, -3, 5, asv(-1, -3, 5) + ash(1, -6, 6) + CV % ('-6:-1.17', '1-1/(\\x+1)') + SEG % (-1, 0, 2, 3) + SEG % (2, 2, 8, -4)
          + dot(-1, 0) + dot(2, 3, True) + dot(2, 2) + nums([-4, -2, 2, 4], [-2, 2, 4]), sc=0.45)
# g: x<=1: 2^x;  x>1: 1+4/(x-3)^2, amb g(5)=4
G_G = tzg(-5, 8, -1, 6, asv(3, -1, 6) + ash(1, -5, 8) + CV % ('-5:1', 'pow(2,\\x)') + CV % ('1:2.08', '1+4/((\\x-3)^2)') + CV % ('3.92:8', '1+4/((\\x-3)^2)')
          + dot(5, 2, True) + dot(5, 4) + nums([-4, -2, 1, 3, 5, 7], [2, 4]), sc=0.45)


def content(i):
    T = lambda va, es: (va, es)[i]
    IND = r'\ \ \text{IND.}'
    NE = r'\nexists'
    S = []

    def ex(enun, items, sols, cols=3, scols=1, star=(), extra='', spre=''):
        S.append((enun + extra + (tasks(cols, items) if items else ''), spre + (tasks(scols, sols, star) if isinstance(sols, list) else sols)))

    # ================================================================== 1. gràfics
    def graf(nom, G, items, sols, nota):
        enun = (T(r"Observa la gràfica de la funció $%s$ i calcula els límits següents. ", r"Observa la gráfica de la función $%s$ y calcula los límites siguientes. ") % nom
                + T(r"Les línies discontínues són asímptotes.", r"Las líneas discontinuas son asíntotas.")
                + r'\par\smallskip\noindent\begin{minipage}[c]{0.46\linewidth}\centering ' + G + r'\end{minipage}\hfill\begin{minipage}[c]{0.5\linewidth}'
                + tasks(2, [M(L(a) + nom + '(x)') for a in items]) + r'\end{minipage}')
        S.append((enun, nota + tasks(2, sols, ())))
        return

    graf('f', G_F, [MI, PI, '-1', '0', '2', '4'], [
        M(L(MI) + r'f(x)=\res{1}') + T(r' (asímptota $y=1$)', r' (asíntota $y=1$)'),
        M(L(PI) + r'f(x)=\res{-\infty}'),
        M(L('-1^-') + r'f(x)=+\infty') + ', ' + M(L('-1^+') + r'f(x)=0') + r'\par ' + T(r'Són diferents: ', r'Son distintos: ') + M(r'\res{' + NE + r'}' + L('-1') + 'f(x)'),
        M(L('0') + r'f(x)=\res{1}'),
        M(L('2^-') + r'f(x)=3') + ', ' + M(L('2^+') + r'f(x)=2') + r'\par ' + T(r'Són diferents: ', r'Son distintos: ') + M(r'\res{' + NE + r'}' + L('2') + 'f(x)'),
        M(L('4') + r'f(x)=\res{0}'),
    ], T(r"Per a $x\to\pm\infty$ mirem els extrems de la gràfica; en un nombre, els dos límits laterals.\par",
         r"Para $x\to\pm\infty$ miramos los extremos de la gráfica; en un número, los dos límites laterales.\par"))
    graf('g', G_G, [MI, PI, '3', '1', '5', '0'], [
        M(L(MI) + r'g(x)=\res{0}') + T(r' (asímptota $y=0$)', r' (asíntota $y=0$)'),
        M(L(PI) + r'g(x)=\res{1}') + T(r' (asímptota $y=1$)', r' (asíntota $y=1$)'),
        M(L('3^-') + r'g(x)=+\infty') + ', ' + M(L('3^+') + r'g(x)=+\infty') + r'\par ' + T('Coincideixen: ', 'Coinciden: ') + M(L('3') + r'g(x)=\res{+\infty}'),
        M(L('1^-') + r'g(x)=2') + ', ' + M(L('1^+') + r'g(x)=2') + r'\par ' + T('Coincideixen: ', 'Coinciden: ') + M(L('1') + r'g(x)=\res{2}'),
        M(L('5') + r'g(x)=\res{2}') + r'\par ' + T(r'(encara que $g(5)=4$: el límit no depén del valor en el punt)', r'(aunque $g(5)=4$: el límite no depende del valor en el punto)'),
        M(L('0') + r'g(x)=\res{1}'),
    ], '')

    # ================================================================== 2. a l'infinit
    CALC = T("Calcula els límits següents:", "Calcula los límites siguientes:")
    GR = T('termes de major grau', 'términos de mayor grado')
    CONJ = T('Multipliquem i dividim pel conjugat:', 'Multiplicamos y dividimos por el conjugado:')
    RESTA = T('Fem la resta de fraccions:', 'Hacemos la resta de fracciones:')
    F1 = T(r'Fórmula del $1^\infty$:', r'Fórmula del $1^\infty$:')
    ex(CALC, [
        M(L(PI) + r'\left(-2x^3+5x^2-1\right)'),
        M(L(PI) + r'\dfrac{3x^2-x+1}{6x^2+5}'),
        M(L(PI) + r'\dfrac{x^4}{2^x}'),
        M(L(MI) + r'\left(2x^3-5x^2+1\right)'),
        M(L(PI) + r'\left(\dfrac{2x^2+3}{x+1}-2x\right)'),
        M(L(PI) + r'\left(2+3e^{-x}\right)'),
        M(L(PI) + r'\left(\sqrt{x^2+6x}-x\right)'),
        M(L(PI) + r'\left(\dfrac{x+3}{x-1}\right)^{x}'),
        M(L(MI) + r'\dfrac{x^3-2}{4x^2+x}'),
        M(L(PI) + r'\dfrac{3^x+x^2}{2\cdot3^x-5}'),
        M(L(MI) + r'\dfrac{1-4x^2}{2x^2+x}'),
        M(L(PI) + r'\left(\sqrt{x^2+4x}-\sqrt{x^2+x}\right)'),
    ], [
        T('Polinomi: ens quedem amb el terme de major grau. ', 'Polinomio: nos quedamos con el término de mayor grado. ')
        + M(L(PI) + r'(-2x^3)=-2\cdot(+\infty)=\res{-\infty}'),
        M(r'\frac{\infty}{\infty}' + IND) + T(' Ens quedem amb els ', '. Nos quedamos con los ') + GR + ':\\par '
        + M(L(PI) + r'\frac{3x^2}{6x^2}=\frac36=\res{\frac12}'),
        M(r'\frac{\infty}{\infty}' + IND) + T(r' L’exponencial $2^x$ és un infinit d’ordre superior a la potència $x^4$, així que guanya el denominador: ',
                                             r'. La exponencial $2^x$ es un infinito de orden superior a la potencia $x^4$, así que gana el denominador: ')
        + M(L(PI) + r'\frac{x^4}{2^x}=\res{0}'),
        M(L(MI) + r'2x^3=2\cdot(-\infty)^3=2\cdot(-\infty)=\res{-\infty}'),
        M(L(PI) + r'\frac{2x^2}{x}-' + L(PI) + r'2x=+\infty-\infty' + IND) + ' ' + RESTA + r'\par '
        + M(r'\frac{2x^2+3}{x+1}-\frac{2x(x+1)}{x+1}=\frac{2x^2+3-2x^2-2x}{x+1}=\frac{-2x+3}{x+1}') + r'\par '
        + M(L(PI) + r'\frac{-2x+3}{x+1}=' + L(PI) + r'\frac{-2x}{x}=\res{-2}'),
        M(L(PI) + r'\left(2+3e^{-x}\right)=2+3e^{-\infty}=2+3\cdot0=\res{2}'),
        M(r'+\infty-\infty' + IND) + ' ' + CONJ + r'\par '
        + M(r'\frac{\left(\sqrt{x^2+6x}-x\right)\left(\sqrt{x^2+6x}+x\right)}{\sqrt{x^2+6x}+x}=\frac{x^2+6x-x^2}{\sqrt{x^2+6x}+x}=\frac{6x}{\sqrt{x^2+6x}+x}') + r'\par '
        + M(L(PI) + r'\frac{6x}{\sqrt{x^2+6x}+x}=' + L(PI) + r'\frac{6x}{x+x}=\frac62=\res{3}')
        + T(r' \ (perquè $\sqrt{x^2+6x}\approx\sqrt{x^2}=x$)', r' \ (porque $\sqrt{x^2+6x}\approx\sqrt{x^2}=x$)'),
        T('La base tendeix a ', 'La base tiende a ') + M(L(PI) + r'\frac{x}{x}=1') + T(" i l'exponent a ", ' y el exponente a ') + M(r'+\infty') + ': ' + M(r'1^{\infty}' + IND) + r'\par '
        + M(r'\frac{x+3}{x-1}-1=\frac{x+3-(x-1)}{x-1}=\frac{4}{x-1}') + r'; \ \ '
        + M(L(PI) + r'\frac{4}{x-1}\cdot x=' + L(PI) + r'\frac{4x}{x-1}=4') + r'\par ' + T('El límit és ', 'El límite es ') + M(r'\res{e^4}'),
        M(r'\frac{-\infty}{+\infty}' + IND) + T(' Ens quedem amb els ', '. Nos quedamos con los ') + GR + ':\\par '
        + M(L(MI) + r'\frac{x^3}{4x^2}=' + L(MI) + r'\frac{x}{4}=\frac{-\infty}{4}=\res{-\infty}'),
        M(r'\frac{\infty}{\infty}' + IND) + T(r' $3^x$ és d’ordre superior a $x^2$; ens quedem amb els termes dominants: ',
                                             r'. $3^x$ es de orden superior a $x^2$; nos quedamos con los términos dominantes: ')
        + M(L(PI) + r'\frac{3^x}{2\cdot3^x}=\res{\frac12}'),
        M(r'\frac{-\infty}{+\infty}' + IND) + T(' Ens quedem amb els ', ' Nos quedamos con los ') + GR + r':\par '
        + M(L(MI) + r'\frac{-4x^2}{2x^2}=\frac{-4}{2}=\res{-2}'),
        M(r'+\infty-\infty' + IND) + ' ' + CONJ + r'\par '
        + M(r'\frac{\left(\sqrt{x^2+4x}-\sqrt{x^2+x}\right)\left(\sqrt{x^2+4x}+\sqrt{x^2+x}\right)}{\sqrt{x^2+4x}+\sqrt{x^2+x}}=\frac{x^2+4x-\left(x^2+x\right)}{\sqrt{x^2+4x}+\sqrt{x^2+x}}=\frac{3x}{\sqrt{x^2+4x}+\sqrt{x^2+x}}') + r'\par '
        + M(L(PI) + r'\frac{3x}{\sqrt{x^2+4x}+\sqrt{x^2+x}}=' + L(PI) + r'\frac{3x}{x+x}=\res{\frac32}'),
    ], star=(4, 6, 7))

    ex(CALC, [
        M(L(PI) + r'\dfrac{5x+2}{x^2-3}'),
        M(L(PI) + r'\left(\dfrac{2x^2+1}{2x^2-3}\right)^{x^2}'),
        M(L(MI) + r'\left(\dfrac12\right)^{x}'),
        M(L(PI) + r'\left(\dfrac{x^2+1}{x-2}-\dfrac{x^2-3}{x+1}\right)'),
        M(L(PI) + r'\dfrac{\sqrt{4x^2+1}+x}{3x-2}'),
        M(L(PI) + r'\left(e^x-x^3\right)'),
        M(L(PI) + r'\left(\dfrac{2x+1}{x+5}\right)^{x}'),
        M(L(PI) + r'\left(2x-\sqrt{4x^2-3x}\right)'),
        M(L(MI) + r'\left(\dfrac{x-3}{x}\right)^{2x+1}'),
    ], [
        M(r'\frac{\infty}{\infty}' + IND) + T(' Ens quedem amb els ', '. Nos quedamos con los ') + GR + ':\\par '
        + M(L(PI) + r'\frac{5x}{x^2}=' + L(PI) + r'\frac{5}{x}=\res{0}'),
        T('La base tendeix a ', 'La base tiende a ') + M(r'\frac{2x^2}{2x^2}=1') + T(" i l'exponent a ", ' y el exponente a ') + M(r'+\infty') + ': ' + M(r'1^{\infty}' + IND) + r'\par '
        + M(r'\frac{2x^2+1}{2x^2-3}-1=\frac{2x^2+1-(2x^2-3)}{2x^2-3}=\frac{4}{2x^2-3}') + r'\par '
        + M(L(PI) + r'\frac{4}{2x^2-3}\cdot x^2=' + L(PI) + r'\frac{4x^2}{2x^2}=2') + T(r'. \ El límit és ', r'. \ El límite es ') + M(r'\res{e^2}'),
        M(r'\left(\frac12\right)^{-\infty}=2^{+\infty}=\res{+\infty}') + T(r' \ (base entre 0 i 1 i exponent $-\infty$)', r' \ (base entre 0 y 1 y exponente $-\infty$)'),
        M(L(PI) + r'\frac{x^2}{x}-' + L(PI) + r'\frac{x^2}{x}=+\infty-\infty' + IND) + ' ' + RESTA + r'\par '
        + M(r'\frac{(x^2+1)(x+1)-(x^2-3)(x-2)}{(x-2)(x+1)}=\frac{x^3+x^2+x+1-\left(x^3-2x^2-3x+6\right)}{x^2-x-2}=\frac{3x^2+4x-5}{x^2-x-2}') + r'\par '
        + M(L(PI) + r'\frac{3x^2+4x-5}{x^2-x-2}=' + L(PI) + r'\frac{3x^2}{x^2}=\res{3}'),
        M(r'\frac{\infty}{\infty}' + IND) + T(r' Termes de major grau: $\sqrt{4x^2+1}\approx\sqrt{4x^2}=2x$.', r'. Términos de mayor grado: $\sqrt{4x^2+1}\approx\sqrt{4x^2}=2x$.') + r'\par '
        + M(L(PI) + r'\frac{2x+x}{3x}=' + L(PI) + r'\frac{3x}{3x}=\res{1}'),
        M(r'+\infty-\infty' + IND) + T(r' $e^x$ és un infinit d’ordre superior a $x^3$, així que guanya: ', r'. $e^x$ es un infinito de orden superior a $x^3$, así que gana: ')
        + M(L(PI) + r'\left(e^x-x^3\right)=\res{+\infty}'),
        T('La base tendeix a ', 'La base tiende a ') + M(L(PI) + r'\frac{2x}{x}=2\neq1') + T(": no és indeterminació. ", ": no es indeterminación. ") + r'\par '
        + M(L(PI) + r'\left(\frac{2x+1}{x+5}\right)^{x}=2^{+\infty}=\res{+\infty}'),
        M(r'+\infty-\infty' + IND) + T(r' (els termes principals $2x$ i $\sqrt{4x^2}=2x$ es cancel·len). ', r' (los términos principales $2x$ y $\sqrt{4x^2}=2x$ se cancelan). ') + CONJ + r'\par '
        + M(r'\frac{\left(2x-\sqrt{4x^2-3x}\right)\left(2x+\sqrt{4x^2-3x}\right)}{2x+\sqrt{4x^2-3x}}=\frac{4x^2-\left(4x^2-3x\right)}{2x+\sqrt{4x^2-3x}}=\frac{3x}{2x+\sqrt{4x^2-3x}}') + r'\par '
        + M(L(PI) + r'\frac{3x}{2x+\sqrt{4x^2-3x}}=' + L(PI) + r'\frac{3x}{2x+2x}=\res{\frac34}'),
        T('La base tendeix a ', 'La base tiende a ') + M(r'\frac{x}{x}=1') + T(" i l'exponent a ", ' y el exponente a ') + M(r'-\infty') + ': ' + M(r'1^{\infty}' + IND) + r'\par '
        + M(r'\frac{x-3}{x}-1=\frac{x-3-x}{x}=\frac{-3}{x}') + r'; \ \ '
        + M(L(MI) + r'\frac{-3}{x}\cdot(2x+1)=' + L(MI) + r'\frac{-6x-3}{x}=-6') + r'\par ' + T('El límit és ', 'El límite es ') + M(r'\res{e^{-6}}'),
    ], star=(1, 3, 6, 7, 8))

    # ================================================================== 3. en un nombre
    ZZ = M(r'\frac00' + IND)
    def kz(a, l, r, res, fn=''):
        return (T('Laterals: ', 'Laterales: ') + M(L(a + '^-') + fn + '=' + l) + ', \\ ' + M(L(a + '^+') + fn + '=' + r) + ' ' + M(r'\Rightarrow\ ' + res))
    ex(CALC, [
        M(L('2') + r'\left(x^3-3x+1\right)'),
        M(L('1') + r'\dfrac{\sqrt{x+3}-2}{x-1}'),
        M(L('3') + r'\dfrac{x+1}{x-3}'),
        M(L('2') + r'\dfrac{x^2-4}{x^2-5x+6}'),
        M(L('0') + r'\left(1+2x\right)^{\frac1x}'),
        M(L('-1') + r'\dfrac{x^2+3}{x+3}'),
        M(L('2') + r'\left(\dfrac{1}{x-2}-\dfrac{4}{x^2-4}\right)'),
        M(L('1') + r'\dfrac{x^3-x^2-x+1}{x^2-3x+2}'),
        M(L('-2') + r'\dfrac{x-1}{(x+2)^2}'),
        M(L('3') + r'\dfrac{x^2-9}{\sqrt{x+1}-2}'),
        M(L('-3') + r'\dfrac{x^2+x-6}{x^2+3x}'),
        M(L('-1') + r'\dfrac{x-2}{x^2+x}'),
    ], [
        T('Substituïm: ', 'Sustituimos: ') + M(L('2') + r'\left(x^3-3x+1\right)=8-6+1=\res{3}'),
        M(r'\frac{\sqrt4-2}{0}=\frac00' + IND) + ' ' + CONJ + r'\par '
        + M(L('1') + r'\frac{\left(\sqrt{x+3}-2\right)\left(\sqrt{x+3}+2\right)}{(x-1)\left(\sqrt{x+3}+2\right)}=' + L('1') + r'\frac{x+3-4}{(x-1)\left(\sqrt{x+3}+2\right)}=' + L('1') + r'\frac{1}{\sqrt{x+3}+2}=\res{\frac14}'),
        M(r'\frac{4}{0}') + T(r': estudiem els laterals ($x=2{,}9$: $\frac{+}{-}<0$; \ $x=3{,}1$: $\frac{+}{+}>0$).', r': estudiamos los laterales ($x=2{,}9$: $\frac{+}{-}<0$; \ $x=3{,}1$: $\frac{+}{+}>0$).') + r'\par '
        + kz('3', r'-\infty', r'+\infty', r'\res{' + NE + r'}', r'\frac{x+1}{x-3}'),
        ZZ + T(' Factoritzem ($x^2-5x+6=0\\Rightarrow x=2,\\ x=3$):', '. Factorizamos ($x^2-5x+6=0\\Rightarrow x=2,\\ x=3$):') + r'\par '
        + M(L('2') + r'\frac{(x-2)(x+2)}{(x-2)(x-3)}=' + L('2') + r'\frac{x+2}{x-3}=\frac{4}{-1}=\res{-4}'),
        T('Base ', 'Base ') + M(r'\to1') + T(r", exponent $\frac10\to\infty$: ", r", exponente $\frac10\to\infty$: ") + M(r'1^{\infty}' + IND) + r'\par '
        + M(r'(1+2x)-1=2x') + r'; \ \ ' + M(L('0') + r'2x\cdot\frac1x=2') + T(r'. \ El límit és ', r'. \ El límite es ') + M(r'\res{e^2}'),
        T('Substituïm: ', 'Sustituimos: ') + M(r'\frac{1+3}{-1+3}=\frac42=\res{2}'),
        M(r'\frac10-\frac40\to\infty-\infty' + IND) + ' ' + RESTA + r'\par '
        + M(r'\frac{x+2}{(x-2)(x+2)}-\frac{4}{(x-2)(x+2)}=\frac{x-2}{(x-2)(x+2)}=\frac{1}{x+2}') + r'\par '
        + M(L('2') + r'\frac{1}{x+2}=\res{\frac14}'),
        ZZ + T(' Ruffini al numerador i equació de 2n grau al denominador:', '. Ruffini en el numerador y ecuación de 2.º grado en el denominador:') + r'\par '
        + M(r'x^3-x^2-x+1=(x-1)(x^2-1)=(x-1)^2(x+1)') + r'; \ \ ' + M(r'x^2-3x+2=(x-1)(x-2)') + r'\par '
        + M(L('1') + r'\frac{(x-1)^2(x+1)}{(x-1)(x-2)}=' + L('1') + r'\frac{(x-1)(x+1)}{x-2}=\frac{0\cdot2}{-1}=\res{0}'),
        M(r'\frac{-3}{0}') + T(r'; el denominador és un quadrat, sempre positiu: $\frac{-}{+}<0$ pels dos costats.', r'; el denominador es un cuadrado, siempre positivo: $\frac{-}{+}<0$ por los dos lados.') + r'\par '
        + kz('-2', r'-\infty', r'-\infty', r'\res{-\infty}', r'\frac{x-1}{(x+2)^2}'),
        M(r'\frac{9-9}{\sqrt4-2}=\frac00' + IND) + ' ' + CONJ + r'\par '
        + M(L('3') + r'\frac{(x^2-9)\left(\sqrt{x+1}+2\right)}{\left(\sqrt{x+1}-2\right)\left(\sqrt{x+1}+2\right)}=' + L('3') + r'\frac{(x-3)(x+3)\left(\sqrt{x+1}+2\right)}{x+1-4}=$\par$\displaystyle =' + L('3') + r'(x+3)\left(\sqrt{x+1}+2\right)=6\cdot4=\res{24}'),
        M(r'\frac{9-3-6}{9-9}=\frac00' + IND) + T(' Factoritzem ($x^2+x-6=0\\Rightarrow x=2,\\ x=-3$):', ' Factorizamos ($x^2+x-6=0\\Rightarrow x=2,\\ x=-3$):') + r'\par '
        + M(L('-3') + r'\frac{(x+3)(x-2)}{x(x+3)}=' + L('-3') + r'\frac{x-2}{x}=\frac{-5}{-3}=\res{\frac53}'),
        M(r'\frac{-3}{0}') + T(r': estudiem els laterals ($x=-1{,}1$: $\frac{-}{(-)(-)}<0$; \ $x=-0{,}9$: $\frac{-}{(-)(+)}>0$).', r': estudiamos los laterales ($x=-1{,}1$: $\frac{-}{(-)(-)}<0$; \ $x=-0{,}9$: $\frac{-}{(-)(+)}>0$).') + r'\par '
        + kz('-1', r'-\infty', r'+\infty', r'\res{' + NE + r'}', r'\frac{x-2}{x^2+x}'),
    ], star=(1, 2, 6, 7, 8, 9))

    ex(CALC, [
        M(L('5') + r'\sqrt{x+4}'),
        M(L('2') + r'\dfrac{x^2-x-2}{x^2-4x+4}'),
        M(L('1') + r'\left(\dfrac{x+1}{2x}\right)^{\frac{1}{x-1}}'),
        M(L('0') + r'\dfrac{x^2+1}{x^2}'),
        M(L('-1') + r'\dfrac{x^3+2x^2-x-2}{x^2+3x+2}'),
        M(L('1') + r'\left(\dfrac{x}{x-1}-\dfrac{1}{x^2-x}\right)'),
        M(L('4') + r'\dfrac{\sqrt{2x+1}-3}{x^2-16}'),
        M(L('0') + r'\left(2+x\right)^{\frac1x}'),
        M(L('2') + r'\left(\dfrac{3x-5}{x-1}\right)^{\frac{2}{x-2}}'),
    ], [
        T('Substituïm: ', 'Sustituimos: ') + M(r'\sqrt{5+4}=\sqrt9=\res{3}'),
        ZZ + T(' Factoritzem:', '. Factorizamos:') + ' ' + M(r'\frac{(x-2)(x+1)}{(x-2)^2}=\frac{x+1}{x-2}\to\frac30') + r'\par '
        + T(r'Laterals ($x=1{,}9$: $\frac{+}{-}$; \ $x=2{,}1$: $\frac{+}{+}$): ', r'Laterales ($x=1{,}9$: $\frac{+}{-}$; \ $x=2{,}1$: $\frac{+}{+}$): ') + M(r'-\infty') + T(' i ', ' y ') + M(r'+\infty') + r'$\ \Rightarrow\ \res{' + NE + r'}$',
        T('Base ', 'Base ') + M(r'\frac22=1') + T(r", exponent $\frac10\to\infty$: ", r", exponente $\frac10\to\infty$: ") + M(r'1^{\infty}' + IND) + r'\par '
        + M(r'\frac{x+1}{2x}-1=\frac{x+1-2x}{2x}=\frac{-(x-1)}{2x}') + r'; \ \ ' + M(L('1') + r'\frac{-(x-1)}{2x}\cdot\frac{1}{x-1}=' + L('1') + r'\frac{-1}{2x}=-\frac12') + r'\par '
        + T('El límit és ', 'El límite es ') + M(r'\res{e^{-1/2}}=\frac{1}{\sqrt e}'),
        M(r'\frac10') + T(r'; el denominador $x^2$ és positiu pels dos costats.', r'; el denominador $x^2$ es positivo por los dos lados.') + r'\par ' + kz('0', r'+\infty', r'+\infty', r'\res{+\infty}', r'\frac{x^2+1}{x^2}'),
        ZZ + T(' Ruffini amb $-1$ al numerador:', '. Ruffini con $-1$ en el numerador:') + r'\par '
        + M(r'x^3+2x^2-x-2=(x+1)(x^2+x-2)=(x+1)(x-1)(x+2)') + r'; \ \ ' + M(r'x^2+3x+2=(x+1)(x+2)') + r'\par '
        + M(L('-1') + r'\frac{(x+1)(x-1)(x+2)}{(x+1)(x+2)}=' + L('-1') + r'(x-1)=\res{-2}'),
        M(r'\frac10-\frac10\to\infty-\infty' + IND) + ' ' + RESTA + r'\par '
        + M(r'\frac{x\cdot x}{x(x-1)}-\frac{1}{x(x-1)}=\frac{x^2-1}{x(x-1)}=\frac{(x-1)(x+1)}{x(x-1)}=\frac{x+1}{x}') + r'\par '
        + M(L('1') + r'\frac{x+1}{x}=\res{2}'),
        M(r'\frac{\sqrt9-3}{16-16}=\frac00' + IND) + ' ' + CONJ + r'\par '
        + M(L('4') + r'\frac{2x+1-9}{(x^2-16)\left(\sqrt{2x+1}+3\right)}=$\par$\displaystyle =' + L('4') + r'\frac{2(x-4)}{(x-4)(x+4)\left(\sqrt{2x+1}+3\right)}=' + L('4') + r'\frac{2}{(x+4)\left(\sqrt{2x+1}+3\right)}=\frac{2}{8\cdot6}=\res{\frac1{24}}'),
        T('La base tendeix a 2 (no a 1): no és indeterminació. Com que ', 'La base tiende a 2 (no a 1): no es indeterminación. Como ') + M(r'\frac1x\to\frac10') + T(', mirem els laterals:', ', miramos los laterales:') + r'\par '
        + M(L('0^-') + r'(2+x)^{\frac1x}=2^{-\infty}=0') + ', \\ ' + M(L('0^+') + r'(2+x)^{\frac1x}=2^{+\infty}=+\infty') + r'$\ \Rightarrow\ \res{' + NE + r'}$',
        T('Base ', 'Base ') + M(r'\frac{6-5}{2-1}=1') + T(r", exponent $\frac20\to\infty$: ", r", exponente $\frac20\to\infty$: ") + M(r'1^{\infty}' + IND) + r'\par '
        + M(r'\frac{3x-5}{x-1}-1=\frac{3x-5-(x-1)}{x-1}=\frac{2x-4}{x-1}=\frac{2(x-2)}{x-1}') + r'\par '
        + M(L('2') + r'\frac{2(x-2)}{x-1}\cdot\frac{2}{x-2}=' + L('2') + r'\frac{4}{x-1}=4') + T(r'. \ El límit és ', r'. \ El límite es ') + M(r'\res{e^4}'),
    ], star=(1, 2, 4, 5, 6, 7, 8))

    pw = (r'\[f(x)=\begin{cases}x^2+1&\text{%s }x<-1\\[3pt]2x+5&\text{%s }-1\leq x\leq2\\[3pt]\dfrac{x^2+5}{x-1}&\text{%s }x>2\end{cases}\]' % ((T('si', 'si'),) * 3))
    ex(T('Donada la funció', 'Dada la función') + pw + T('calcula els límits següents:', 'calcula los límites siguientes:'), [M(L('-1') + 'f(x)'), M(L('1') + 'f(x)'), M(L('2') + 'f(x)'), M(L(PI) + 'f(x)'), M(L(MI) + 'f(x)')], [
        T('Canvia de tros: laterals. ', 'Cambia de trozo: laterales. ') + M(L('-1^-') + r'(x^2+1)=2') + ', \\ ' + M(L('-1^+') + r'(2x+5)=3') + r'\par '
        + T('Són diferents: ', 'Son distintos: ') + M(r'\res{' + NE + r'}' + L('-1') + 'f(x)'),
        T(r'$x=1$ és a l’interior del segon tros: ', r'$x=1$ está en el interior del segundo trozo: ') + M(L('1') + r'(2x+5)=\res{7}'),
        T('Canvia de tros: laterals. ', 'Cambia de trozo: laterales. ') + M(L('2^-') + r'(2x+5)=9') + ', \\ ' + M(L('2^+') + r'\frac{x^2+5}{x-1}=\frac91=9') + r'\par '
        + T('Coincideixen: ', 'Coinciden: ') + M(L('2') + r'f(x)=\res{9}'),
        T('Tercer tros: ', 'Tercer trozo: ') + M(L(PI) + r'\frac{x^2+5}{x-1}=' + L(PI) + r'\frac{x^2}{x}=' + L(PI) + r'x=\res{+\infty}'),
        T('Primer tros: ', 'Primer trozo: ') + M(L(MI) + r'(x^2+1)=(-\infty)^2=\res{+\infty}'),
    ], cols=3, spre=pw)
    return S


# ======================================================================
# comprovacions numèriques
# ======================================================================
def lim(f, a, side=1):
    if math.isinf(a): xs = [math.copysign(10 ** k, a) for k in (3, 4, 5, 6)]
    else: xs = [a + side * 10 ** -k for k in (4, 5, 6, 7)]
    v = []
    for x in xs:
        try: v.append(f(x))
        except (OverflowError, ZeroDivisionError, ValueError): pass
    return v[-1] if abs(v[-1]) > 1e7 or abs(v[-1] - v[-2]) < 1e-3 * (1 + abs(v[-1])) else v[-2]
def ok(f, a, exp, side=1, tol=2e-3):
    r = lim(f, a, side)
    if math.isinf(exp): return (r > 1e4) if exp > 0 else (r < -1e4)
    return abs(r - exp) <= tol * (1 + abs(exp))
I, E, sq, e = math.inf, math.e, math.sqrt, math.exp
def fF(x): return 1 - 1 / (x + 1) if x < -1 else (x + 1 if x < 2 else 4 - x)
def gG(x): return 4 if x == 5 else (2 ** x if x <= 1 else 1 + 4 / (x - 3) ** 2)
def pwf(x): return x * x + 1 if x < -1 else (2 * x + 5 if x <= 2 else (x * x + 5) / (x - 1))
CHK = [
    (fF, -I, 1), (fF, -1, I, -1), (fF, -1, 0), (fF, 0, 1), (fF, 2, 3, -1), (fF, 2, 2), (fF, 4, 0),
    (gG, -I, 0), (gG, I, 1), (gG, 3, I, -1), (gG, 3, I), (gG, 1, 2, -1), (gG, 1, 2), (gG, 5, 2, -1), (gG, 5, 2), (gG, 0, 1),
    # ex 3
    (lambda x: -2*x**3+5*x*x-1, I, -I), (lambda x: (3*x*x-x+1)/(6*x*x+5), I, .5), (lambda x: x**4/2**x, 700, 0), (lambda x: 2*x**3-5*x*x+1, -I, -I),
    (lambda x: (2*x*x+3)/(x+1)-2*x, I, -2), (lambda x: 2+3*e(-x), 700, 2), (lambda x: sq(x*x+6*x)-x, I, 3), (lambda x: ((x+3)/(x-1))**x, I, E**4),
    (lambda x: (x**3-2)/(4*x*x+x), -I, -I), (lambda x: (3**x+x*x)/(2*3**x-5), 600, .5),
    (lambda x: sq(x*x+4*x)-sq(x*x+x), I, 1.5), (lambda x: (1-4*x*x)/(2*x*x+x), -I, -2),
    # ex 4
    (lambda x: (5*x+2)/(x*x-3), I, 0), (lambda x: ((2*x*x+1)/(2*x*x-3))**(x*x), 1e3, E**2), (lambda x: .5**x, -700, I),
    (lambda x: (x*x+1)/(x-2)-(x*x-3)/(x+1), I, 3), (lambda x: (sq(4*x*x+1)+x)/(3*x-2), I, 1), (lambda x: e(x)-x**3, 700, I),
    (lambda x: ((2*x+1)/(x+5))**x, 900, I), (lambda x: 2*x-sq(4*x*x-3*x), I, .75), (lambda x: ((x-3)/x)**(2*x+1), -I, E**-6),
    # ex 5
    (lambda x: x**3-3*x+1, 2, 3), (lambda x: (sq(x+3)-2)/(x-1), 1, .25), (lambda x: (x+1)/(x-3), 3, -I, -1), (lambda x: (x+1)/(x-3), 3, I),
    (lambda x: (x*x-4)/(x*x-5*x+6), 2, -4), (lambda x: (1+2*x)**(1/x), 0, E**2), (lambda x: (1+2*x)**(1/x), 0, E**2, -1), (lambda x: (x*x+3)/(x+3), -1, 2),
    (lambda x: 1/(x-2)-4/(x*x-4), 2, .25), (lambda x: (x**3-x*x-x+1)/(x*x-3*x+2), 1, 0), (lambda x: (x-1)/(x+2)**2, -2, -I), (lambda x: (x-1)/(x+2)**2, -2, -I, -1),
    (lambda x: (x*x-9)/(sq(x+1)-2), 3, 24),
    (lambda x: (x*x+x-6)/(x*x+3*x), -3, 5/3), (lambda x: (x-2)/(x*x+x), -1, -I, -1), (lambda x: (x-2)/(x*x+x), -1, I),
    # ex 6
    (lambda x: sq(x+4), 5, 3), (lambda x: (x*x-x-2)/(x*x-4*x+4), 2, -I, -1), (lambda x: (x*x-x-2)/(x*x-4*x+4), 2, I),
    (lambda x: ((x+1)/(2*x))**(1/(x-1)), 1, E**-.5), (lambda x: ((x+1)/(2*x))**(1/(x-1)), 1, E**-.5, -1), (lambda x: (x*x+1)/x**2, 0, I), (lambda x: (x*x+1)/x**2, 0, I, -1),
    (lambda x: (x**3+2*x*x-x-2)/(x*x+3*x+2), -1, -2), (lambda x: x/(x-1)-1/(x*x-x), 1, 2), (lambda x: (sq(2*x+1)-3)/(x*x-16), 4, 1/24),
    (lambda x: (2+x)**(1/x), 0, 0, -1), (lambda x: ((3*x-5)/(x-1))**(2/(x-2)), 2, E**4), (lambda x: ((3*x-5)/(x-1))**(2/(x-2)), 2, E**4, -1),
    # ex 7
    (pwf, -1, 2, -1), (pwf, -1, 3), (pwf, 1, 7), (pwf, 2, 9, -1), (pwf, 2, 9), (pwf, I, I), (pwf, -I, I),
]
for c in CHK:
    f, a, exp = c[:3]; side = c[3] if len(c) > 3 else 1
    assert ok(f, a, exp, side), (a, exp, lim(f, a, side))
# factoritzacions i restes escrites a les solucions
for x in (-3.5, -0.3, 0.7, 2.5, 6):
    assert abs((x*x+1)*(x+1)-(x*x-3)*(x-2) - (3*x*x+4*x-5)) < 1e-9 and abs((x-2)*(x+1) - (x*x-x-2)) < 1e-9
    assert abs(x**3-x*x-x+1 - (x-1)**2*(x+1)) < 1e-9 and abs(x**3+2*x*x-x-2 - (x+1)*(x-1)*(x+2)) < 1e-9
    assert abs((2*x*x+3)-2*x*(x+1) - (-2*x+3)) < 1e-9
assert fF(1e9) < -1e8 and fF(1e10) < fF(1e9)  # 4-x -> -inf (creix lentament per a lim())
assert (2 + 0.01) ** 100 > 1e30  # (2+x)^(1/x) -> +inf per la dreta
assert pwf(-1) == 3 and pwf(2) == 9 and fF(2) == 2 and gG(5) == 4

# ======================================================================
# documents
# ======================================================================
pre = open(os.path.join(HERE, 'preamble.tex'), encoding='utf-8').read()
pre = pre.split('% ---------- recta real ----------')[0]
KW = "pdfkeywords={límits, límits a l'infinit, comparació d'infinits, indeterminacions, límits laterals, funcions a trossos, repàs}"
pre = re.sub(r'pdfkeywords=\{[^}]*\}', lambda mm: KW, pre)
pre = pre.replace('pdfsubject={Matemàtiques 3r ESO}', 'pdfsubject={Matemàtiques Aplicades a les Ciències Socials II}')
pre = pre.replace('after-item-skip=2pt', 'after-item-skip=7pt')
pre = pre.replace(r'{\color{navy}\bfseries\theexer.}\ \ {\small\estrelles{#1}}\ \ }', r'{\color{navy}\bfseries\theexer.}\ \ }')
assert 'estrelles{#1}}' not in pre


def build(sol, es):
    i = 1 if es else 0
    T = lambda va, s: (va, s)[i]
    tipus = T('Solucions de la fitxa de repàs', 'Soluciones de la ficha de repaso') if sol else T('Fitxa de repàs', 'Ficha de repaso')
    titol = T('Càlcul de límits', 'Cálculo de límites')
    p = pre.replace("pdftitle={Fitxa d'exercicis de la unitat 3: Proporcionalitat i percentatges. 3r d'ESO}",
                    "pdftitle={%s de la unitat 4: Càlcul de límits. 2n de Batxillerat CCSS}" % tipus)
    p = p.replace("Fitxa d'exercicis · Unitat 3: Proporcionalitat i percentatges · 3r d'ESO", "%s · Unitat 4: Càlcul de límits · 2n Batxillerat CCSS" % tipus)
    if es:
        p = p.replace("Unitat 4: Càlcul de límits · 2n Batxillerat CCSS", "Unitat 4: Càlcul de límits")
        p = preambul(p, pdftitle="%s de la unidad 4: Cálculo de límites" % tipus, capcalera="%s · Unidad 4: Cálculo de límites" % tipus,
                     pdfkeywords="límites, límites en el infinito, comparación de infinitos, indeterminaciones, límites laterales, funciones a trozos, repaso", curs='2batx-ccss')
    out = [p, '\\newcommand{\\res}[1]{\\boxed{#1}}\n' if sol else '\\newcommand{\\res}[1]{#1}\n']
    cap = (assignatura('2batx-ccss') if es else r'\capcalera{Matemàtiques CCSS}{2n Batx}') + '{%s · %s}{%s}' % (tipus, T('Unitat 4', 'Unidad 4'), titol)
    out.append('\n\\input{../comu/fentmates.tex}\n\\fmcurs{2batx-ccss}\n\n\\begin{document}\n\\thispagestyle{primera}\n\n' + cap + '\n')
    if not sol:
        out.append('\\vspace{10pt}\n' + T('Nom i cognoms', 'Nombre y apellidos') + ': \\rule{8.4cm}{0.4pt}\\hfill ' + T('Grup', 'Grupo')
                   + ': \\rule{1.6cm}{0.4pt}\\hfill ' + T('Data', 'Fecha') + ': \\rule{2.2cm}{0.4pt}\n')
    intro = (T(r"Solucions pas a pas. Abans de calcular cada límit, \textbf{substituïm}: si ix un nombre o $\frac{k}{0}$, $k\neq0$, no hi ha indeterminació; si ix $\frac{\infty}{\infty}$, $\infty-\infty$, $\frac00$ o $1^\infty$, l'hem de resoldre.",
               r"Soluciones paso a paso. Antes de calcular cada límite, \textbf{sustituimos}: si sale un número o $\frac{k}{0}$, $k\neq0$, no hay indeterminación; si sale $\frac{\infty}{\infty}$, $\infty-\infty$, $\frac00$ o $1^\infty$, hay que resolverla.")
             if sol else
             T(r"Fitxa per a repassar el càlcul de límits abans de l'examen. Comença sempre \textbf{substituint} per a saber si el límit és directe, si ix $\frac{k}{0}$ o si hi ha una indeterminació. Resol-la al quadern escrivint tots els passos i, després, corregeix-te amb les solucions pas a pas.",
               r"Ficha para repasar el cálculo de límites antes del examen. Empieza siempre \textbf{sustituyendo} para saber si el límite es directo, si sale $\frac{k}{0}$ o si hay una indeterminación. Resuélvela en el cuaderno escribiendo todos los pasos y, después, corrígete con las soluciones paso a paso."))
    out.append('\\vspace{8pt}\n\n\\begin{tcolorbox}[colback=soft,colframe=soft,arc=2mm,left=3mm,right=3mm,top=1.5mm,bottom=1.5mm]\n\\small ' + intro + '\n\\end{tcolorbox}\n')
    S = content(i)
    secs = [(T('Límits a partir de la gràfica', 'Límites a partir de la gráfica'), S[0:2]),
            (T("Límits a l'infinit", 'Límites en el infinito'), S[2:4]),
            (T('Límits en un nombre', 'Límites en un número'), S[4:7])]
    for k, (tt, exs) in enumerate(secs, 1):
        out.append('\n%% =====================================================\n\\seccio{%d}{%s}\n\n' % (k, tt))
        for q, s in exs:
            if sol:
                # a les solucions repetim l'enunciat curt (sense els apartats) només si no és el genèric
                out.append('\\ex{0} ' + s + '\n\n')
            else:
                out.append('\\ex{0} ' + q + '\n\n')
    out.append('\n\\end{document}\n')
    name = 't4-fitxa-repas' + ('-solucions' if sol else '') + ('-es' if es else '') + '.tex'
    open(os.path.join(HERE, name), 'w', encoding='utf-8').write(''.join(out))
    return sum(len(x) for _, x in secs)


for es in (False, True):
    n = build(False, es); build(True, es)
print(n, 'exercicis;', len(CHK), 'límits comprovats')
