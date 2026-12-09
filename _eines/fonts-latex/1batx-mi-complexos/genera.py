# Genera la fitxa d'exercicis i la de solucions de la unitat «Nombres complexos» (1r Batxillerat MI), en valencià i en castellà:
#   complexos-fitxa-exercicis.tex, complexos-fitxa-solucions.tex, complexos-fitxa-exercicis-es.tex, complexos-fitxa-solucions-es.tex
# La unitat encara no té número (no està publicada): quan es publique, cal posar-li'l a la capçalera i al títol del PDF.
# Cada exercici és (estrelles, enunciat, solució); a Batxillerat no es mostren les estrelles. Els textos van en parelles T(va, es).
# Els resultats en forma binòmica i polar els escriu cz()/pz() a partir del càlcul exacte amb sympy (no s'escriuen a mà);
# els que s'escriuen a mà es comproven amb ck().
# Ús: python3 genera.py && pdflatex (dues vegades) cadascun dels quatre .tex
import os, re, math
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
I, pi, sqrt = sp.I, sp.pi, sp.sqrt
ES = False
def T(va, es): return es if ES else va

# ---------- format ----------
def L(x):
    s = sp.latex(x)
    s = re.sub(r'\\sqrt\{(\d)\}', r'\\sqrt\1', s)
    s = re.sub(r'\{-(\d+) \+ (\\sqrt\d)\}', r'{\2-\1}', s)  # \frac{\sqrt3-1}{2}, no \frac{-1+\sqrt3}{2}
    return s
def simp(x):
    x = sp.nsimplify(sp.radsimp(sp.simplify(x)))
    return sp.factor_terms(x) if x.is_Add else x  # (√3−1)/2 i no √3/2 − 1/2
def cz(z):
    """complex exacte en forma binòmica a + bi"""
    z = sp.expand(sp.simplify(z))
    a, b = simp(sp.re(z)), simp(sp.im(z))
    def term(c):
        if c == 1: return 'i'
        if c.is_Rational: return L(c) + 'i'
        if c.is_Add: return '(' + L(c) + r')\,i'
        return L(c) + r'\,i'
    if b == 0: return L(a)
    im = ('-' + term(-b)) if b.could_extract_minus_sign() else term(b)
    if a == 0: return im
    return L(a) + ('' if im.startswith('-') else '+') + im
def dms(x):
    t = round(x * 3600); d, m, q = t // 3600, (t % 3600) // 60, t % 60
    return '%d^\\circ' % d + ("%d'" % m if m or q else '') + ("%d''" % q if q else '')
def ang(z):
    d = sp.simplify(sp.arg(z) * 180 / pi)
    if d.is_Rational and d.q == 1: return '%d^\\circ' % (int(d) % 360)
    return dms(float(d) % 360)
def mod(z): return simp(sp.Abs(z))
def rr(r):
    s = L(r)
    return r'\left(%s\right)' % s.replace('\\frac', '\\tfrac') if '\\frac' in s else s
def pz(z): return '%s_{%s}' % (rr(mod(z)), ang(z))
def P(r, d): return sp.nsimplify(r) * (sp.cos(pi * sp.Rational(d) / 180) + I * sp.sin(pi * sp.Rational(d) / 180))
def Ps(r, d): return '%s_{%s^\\circ}' % (rr(sp.nsimplify(r)), d)
def tasks(n, items): return '\\begin{tasks}(%d)\n' % n + ''.join('  \\task %s\n' % i for i in items) + '\\end{tasks}'
def recorda(t): return '\\recorda{%s}' % t
def R(t): return r'$\res{' + t + '}$'
def sist(*rows): return r'\left\{\begin{array}{l}' + r'\\'.join(rows) + r'\end{array}\right.'
CHK = []
def ck(a, b, msg=''):
    ok = sp.simplify(sp.expand(a - b)) == 0 or abs(complex(sp.N(a - b))) < 1e-12
    CHK.append(ok); assert ok, (msg, a, b)
def ckroots(poly, x, sols):
    got = sp.Poly(poly, x).nroots(n=30)
    assert len(got) == len(sols), (poly, got)
    for s in sols: assert min(abs(complex(sp.N(s)) - complex(g)) for g in got) < 1e-9, (poly, s)
    CHK.append(True)
x = sp.Symbol('x')

def make():
    S = []
    # =====================================================================
    # 1. La unitat imaginària
    r1 = [(-25, None), (-7, None), (-12, None), (-49, '-'), (sp.Rational(-4, 9), None), (-50, None)]
    e1, s1 = [], []
    for v, sg in r1:
        val = (-1 if sg else 1) * sp.sqrt(v)
        e1.append('$%s\\sqrt{%s}$' % ('-' if sg else '', L(v)))
        s1.append(R(cz(val)))
    pw = [6, 13, 35, 100, -1, -3, 2027, 50]
    e2 = ['$i^{%d}$' % k for k in pw] ; s2 = []
    for k in pw:
        m = k % 4
        s2.append('$%d=4\\cdot%d+%d$: %s' % (k, (k - m) // 4, m, R(cz(I ** k))) if k > 0 else R(cz(I ** k)))
    e3 = [r'$i^{10}+i^{11}+i^{12}+i^{13}$', r'$i^{21}-i^{15}$', r'$\dfrac{i^{7}}{i^{3}}$', r'$1+i+i^2+\dots+i^{22}$']
    v3 = [I**10 + I**11 + I**12 + I**13, I**21 - I**15, I**7 / I**3, sum(I**k for k in range(23))]
    s3 = [R(cz(v)) for v in v3]
    s3[3] = T(r'cada 4 sumands consecutius sumen 0: queden $i^{20}+i^{21}+i^{22}=$\,', r'cada 4 sumandos consecutivos suman 0: quedan $i^{20}+i^{21}+i^{22}=$\,') + s3[3]
    eq4 = [(x**2 + 16, [4*I, -4*I]), (x**2 + 5, [sqrt(5)*I, -sqrt(5)*I]), (4*x**2 + 9, [sp.Rational(3, 2)*I, -sp.Rational(3, 2)*I]), (x**3 + x, [0, I, -I])]
    for p, so in eq4: ckroots(p, x, so)
    S.append((T('La unitat imaginària', 'La unidad imaginaria'), [
     (1, T("Calcula les arrels quadrades següents en funció de la unitat imaginària $i$.", "Calcula las siguientes raíces cuadradas en función de la unidad imaginaria $i$.") + tasks(6, e1), tasks(6, s1)),
     (1, T("Calcula les potències de $i$:", "Calcula las potencias de $i$:") + tasks(4, e2)
      + recorda(T(r"les potències de $i$ es repeteixen cada quatre: $i^0=1$, $i^1=i$, $i^2=-1$, $i^3=-i$. Si $n=4q+r$, aleshores $i^n=i^r$.",
                  r"las potencias de $i$ se repiten cada cuatro: $i^0=1$, $i^1=i$, $i^2=-1$, $i^3=-i$. Si $n=4q+r$, entonces $i^n=i^r$.")),
      tasks(4, [R(cz(I ** k)) for k in pw]) + r'$2027=4\cdot506+3\Rightarrow i^{2027}=i^3=-i$; \quad $i^{-1}=\dfrac1i=\dfrac{i}{i^2}=-i$, \quad $i^{-3}=\dfrac{1}{-i}=i$'),
     (2, T("Simplifica:", "Simplifica:") + tasks(4, e3), tasks(3, s3[:3]) + 'd) ' + s3[3]),
     (1, T("Resol en $\\mathbb C$ les equacions:", "Resuelve en $\\mathbb C$ las ecuaciones:") + tasks(4, ['$x^2+16=0$', '$x^2+5=0$', '$4x^2+9=0$', '$x^3+x=0$']),
      tasks(4, [R(r'x=\pm4i'), R(r'x=\pm\sqrt5\,i'), R(r'x=\pm\tfrac32i'), R(r'x=0,\ \pm i')])),
    ]))

    # =====================================================================
    # 2. Forma binòmica i representació gràfica
    z5 = [3 - 5*I, -2*I, 7 + 0*I, -1 + sqrt(2)*I]
    k5 = [T('imaginari', 'imaginario'), T('imaginari pur', 'imaginario puro'), T('real', 'real'), T('imaginari', 'imaginario')]
    s5 = []
    for z, k in zip(z5, k5):
        s5.append(r'$\text{Re}=%s$, $\text{Im}=%s$, $-z=\res{%s}$, $\bar z=\res{%s}$; %s' % (L(sp.re(z)), L(sp.im(z)), cz(-z), cz(sp.conjugate(z)), k))
    S.append((T('Forma binòmica i representació gràfica', 'Forma binómica y representación gráfica'), [
     (1, T("Indica la part real i la part imaginària de cada complex, escriu-ne l'oposat i el conjugat i digues si és real, imaginari pur o imaginari.",
           "Indica la parte real y la parte imaginaria de cada complejo, escribe su opuesto y su conjugado y di si es real, imaginario puro o imaginario.")
      + tasks(4, ['$%s$' % cz(z) for z in z5]), tasks(1, s5)),
     (1, T("Representa en el pla complex els nombres $z_1=2+3i$, $z_2=-4$, $z_3=-3i$ i $z_4=-1-2i$, i també el conjugat i l'oposat de $z_1$. En quin quadrant està cadascun?",
           "Representa en el plano complejo los números $z_1=2+3i$, $z_2=-4$, $z_3=-3i$ y $z_4=-1-2i$, y también el conjugado y el opuesto de $z_1$. ¿En qué cuadrante está cada uno?"),
      tasks(2, [r'$z_1=(2,3)$: \rest{%s}' % T('1r quadrant', '1.\\textsuperscript{er} cuadrante'), r'$z_2=(-4,0)$: \rest{%s}' % T('semieix real negatiu', 'semieje real negativo'),
                r'$z_3=(0,-3)$: \rest{%s}' % T('semieix imaginari negatiu', 'semieje imaginario negativo'), r'$z_4=(-1,-2)$: \rest{%s}' % T('3r quadrant', '3.\\textsuperscript{er} cuadrante'),
                r'$\bar z_1=2-3i=(2,-3)$: \rest{%s}' % T('4t quadrant', '4.\\textsuperscript{o} cuadrante'), r'$-z_1=-2-3i=(-2,-3)$: \rest{%s}' % T('3r quadrant', '3.\\textsuperscript{er} cuadrante')])),
     (1, T("Troba els nombres reals $x$ i $y$ que compleixen:", "Halla los números reales $x$ e $y$ que cumplen:")
      + tasks(3, ['$(x+2)+(3-y)\\,i=5+i$', '$(2x-y)+(x+y)\\,i=4+5i$', '$(x+yi)+(2-i)=5+3i$']),
      tasks(3, [R('x=3,\\ y=2'), '$' + sist('2x-y=4', 'x+y=5') + '$ ' + R('x=3,\\ y=2'), R('x=3,\\ y=4')])),
     (2, T("Per a quins valors de $k$ el complex $z=(k-1)+(k^2-9)\\,i$ és un nombre real? I un imaginari pur? Escriu $z$ en cada cas.",
           "¿Para qué valores de $k$ el complejo $z=(k-1)+(k^2-9)\\,i$ es un número real? ¿Y un imaginario puro? Escribe $z$ en cada caso."),
      T(r"Real si $k^2-9=0$: $\res{k=3}$, $z=2$, o $\res{k=-3}$, $z=-4$. \ Imaginari pur si $k-1=0$ (i $k^2-9\ne0$): $\res{k=1}$, $z=-8i$.",
        r"Real si $k^2-9=0$: $\res{k=3}$, $z=2$, o $\res{k=-3}$, $z=-4$. \ Imaginario puro si $k-1=0$ (y $k^2-9\ne0$): $\res{k=1}$, $z=-8i$.")),
    ]))
    ck(sp.Integer(2), (3 - 1) + (3**2 - 9) * I); ck(sp.Integer(-4), (-3 - 1) + (9 - 9) * I); ck(-8 * I, (1 - 1) + (1 - 9) * I)

    # =====================================================================
    # 3. Operacions en forma binòmica
    z1, z2, z3 = 2 - 3*I, -1 + 4*I, 3*I
    e9 = [r'z_1+z_2', r'z_1-z_2', r'2z_1-3z_2+z_3', r'z_1\cdot z_2', r'z_1\cdot\bar z_1', r'z_2\cdot z_3', r'z_1^{\,2}', r'\dfrac{z_1}{z_2}', r'\dfrac{z_2}{z_3}']
    v9 = [z1 + z2, z1 - z2, 2*z1 - 3*z2 + z3, z1 * z2, z1 * sp.conjugate(z1), z2 * z3, z1**2, z1 / z2, z2 / z3]
    e10 = [r'(1+i)^2', r'(1+i)^4', r'(2-i)^3', r'(3+2i)(3-2i)', r'(1+2i)^2-(1-2i)^2', r'\dfrac{1}{1-i}']
    v10 = [(1 + I)**2, (1 + I)**4, (2 - I)**3, (3 + 2*I) * (3 - 2*I), (1 + 2*I)**2 - (1 - 2*I)**2, 1 / (1 - I)]
    e11 = [r'\dfrac{3+i}{1-i}', r'\dfrac{5}{2+i}', r'\dfrac{2-3i}{i}', r'\dfrac{1+i}{1-i}', r'\dfrac{4+3i}{3-4i}', r'\dfrac{2+i}{1-i}+\dfrac{3-i}{1+i}']
    v11 = [(3 + I) / (1 - I), 5 / (2 + I), (2 - 3*I) / I, (1 + I) / (1 - I), (4 + 3*I) / (3 - 4*I), (2 + I) / (1 - I) + (3 - I) / (1 + I)]
    eq13 = [(x**2 - 6*x + 10, '3\\pm i', [3 + I, 3 - I]), (x**2 + 2*x + 5, '-1\\pm2i', [-1 + 2*I, -1 - 2*I]),
            (2*x**2 - 2*x + 1, '\\tfrac12\\pm\\tfrac12i', [(1 + I) / 2, (1 - I) / 2]), (x**2 + x + 1, '-\\tfrac12\\pm\\tfrac{\\sqrt3}{2}i', [(-1 + sqrt(3)*I) / 2, (-1 - sqrt(3)*I) / 2]),
            (x**4 + 5*x**2 + 4, '\\pm i,\\ \\pm2i', [I, -I, 2*I, -2*I]), (x**3 - 2*x**2 + 4*x - 8, '2,\\ \\pm2i', [2, 2*I, -2*I])]
    for p, _, so in eq13: ckroots(p, x, so)
    ck(sp.expand((x - 2 - 3*I) * (x - 2 + 3*I)), x**2 - 4*x + 13); ck(sp.expand((x + 1 - I) * (x + 1 + I)), x**2 + 2*x + 2)
    ck(sp.expand((3 + 2*I) * (1 - I)), 5 - I)
    S.append((T('Operacions en forma binòmica', 'Operaciones en forma binómica'), [
     (1, T("Si $z_1=2-3i$, $z_2=-1+4i$ i $z_3=3i$, calcula:", "Si $z_1=2-3i$, $z_2=-1+4i$ y $z_3=3i$, calcula:") + tasks(3, ['$%s$' % e for e in e9]),
      tasks(3, ['$%s=$\\,' % e.replace('\\dfrac', '\\tfrac') + R(cz(v)) for e, v in zip(e9, v9)])),
     (1, T("Calcula i dona el resultat en forma binòmica:", "Calcula y da el resultado en forma binómica:") + tasks(3, ['$%s$' % e for e in e10]),
      tasks(3, [R(cz(v)) for v in v10])),
     (2, T("Calcula els quocients (multiplica pel conjugat del denominador):", "Calcula los cocientes (multiplica por el conjugado del denominador):") + tasks(3, ['$%s$' % e for e in e11]),
      tasks(3, [R(cz(v)) for v in v11])),
     (1, T("Resol en $\\mathbb C$:", "Resuelve en $\\mathbb C$:") + tasks(3, ['$%s=0$' % L(p) for p, _, _ in eq13])
      + recorda(T(r"si el discriminant és negatiu, $\sqrt{\Delta}=\sqrt{-\Delta}\,i$ i les dues solucions són complexes conjugades. En les biquadrades, fes $t=x^2$; en la de tercer grau, Ruffini.",
                  r"si el discriminante es negativo, $\sqrt{\Delta}=\sqrt{-\Delta}\,i$ y las dos soluciones son complejas conjugadas. En las bicuadradas, haz $t=x^2$; en la de tercer grado, Ruffini.")),
      tasks(3, [R('x=' + s) for _, s, _ in eq13])),
     (1, T("Escriu una equació de segon grau amb coeficients reals que tinga per solució:", "Escribe una ecuación de segundo grado con coeficientes reales que tenga por solución:")
      + tasks(3, ['$2+3i$', '$-1+i$', '$3i$']),
      T(r"L'altra solució és la conjugada; $x^2-Sx+P=0$: ", r"La otra solución es la conjugada; $x^2-Sx+P=0$: ")
      + tasks(3, [R('x^2-4x+13=0'), R('x^2+2x+2=0'), R('x^2+9=0')])),
     (2, T("Troba el valor real de $k$ perquè $(k+3i)(2-i)$ siga: a) un nombre real; b) un imaginari pur.",
           "Halla el valor real de $k$ para que $(k+3i)(2-i)$ sea: a) un número real; b) un imaginario puro."),
      r"$(k+3i)(2-i)=(2k+3)+(6-k)\,i$. \ a) $\res{k=6}$ (" + T('val', 'vale') + r" $15$); \ b) $\res{k=-\tfrac32}$ (" + T('val', 'vale') + r" $\tfrac{15}{2}i$)."),
     (2, T("Troba $k$ perquè el quocient $\\dfrac{k+i}{1+i}$ siga real. I perquè siga imaginari pur?", "Halla $k$ para que el cociente $\\dfrac{k+i}{1+i}$ sea real. ¿Y para que sea imaginario puro?"),
      r"$\dfrac{k+i}{1+i}=\dfrac{(k+1)+(1-k)\,i}{2}$. \ " + T('Real', 'Real') + r": $\res{k=1}$ (" + T('val', 'vale') + r" $1$); \ " + T('imaginari pur', 'imaginario puro') + r": $\res{k=-1}$ (" + T('val', 'vale') + r" $i$)."),
     (2, T("Troba el complex $z$ que compleix: a) $(1+i)\\,z=3-i$; \\ b) $z+2\\bar z=6-i$.", "Halla el complejo $z$ que cumple: a) $(1+i)\\,z=3-i$; \\ b) $z+2\\bar z=6-i$."),
      r"a) $z=\dfrac{3-i}{1+i}=\res{%s}$; \ b) $z=a+bi$: $3a-bi=6-i\Rightarrow\res{z=2+i}$" % cz((3 - I) / (1 + I))),
    ]))
    for k, v in ((6, 15), (sp.Rational(-3, 2), sp.Rational(15, 2) * I)): ck(sp.expand((k + 3*I) * (2 - I)), v)
    ck((1 + I) / (1 + I), 1); ck((-1 + I) / (1 + I), I)
    zz = 2 + I; ck(zz + 2 * sp.conjugate(zz), 6 - I)

    # =====================================================================
    # 4. Forma polar i trigonomètrica
    z18 = [1 + I, sp.Integer(-3), 2*I, -sqrt(3) + I, -2 - 2*I, 3 - 4*I, -1 - sqrt(3)*I, 4 + 3*I]
    p19 = [(2, 60), (4, 90), (sqrt(2), 135), (6, 210), (3, 180), (10, 330), (1, 270), (8, 315)]
    S.append((T('Forma polar i forma trigonomètrica', 'Forma polar y forma trigonométrica'), [
     (1, T("Escriu en forma polar (els angles no exactes, en graus, minuts i segons):", "Escribe en forma polar (los ángulos no exactos, en grados, minutos y segundos):")
      + tasks(4, ['$%s$' % cz(z) for z in z18])
      + recorda(T(r"$r=\sqrt{a^2+b^2}$ i $\text{tg}\,\alpha=\frac ba$, amb $\alpha$ en el quadrant on està l'afix $(a,b)$: fes-ne sempre un dibuix.",
                  r"$r=\sqrt{a^2+b^2}$ y $\text{tg}\,\alpha=\frac ba$, con $\alpha$ en el cuadrante donde está el afijo $(a,b)$: haz siempre un dibujo.")),
      tasks(4, [R(pz(z)) for z in z18])),
     (1, T("Escriu en forma binòmica:", "Escribe en forma binómica:") + tasks(4, ['$%s$' % Ps(r, d) for r, d in p19]),
      tasks(4, [R(cz(P(r, d))) for r, d in p19])),
     (1, T("Escriu en forma trigonomètrica i en forma binòmica el complex $z=2_{30^\\circ}$, el seu conjugat i el seu oposat.",
           "Escribe en forma trigonométrica y en forma binómica el complejo $z=2_{30^\\circ}$, su conjugado y su opuesto."),
      r"$z=2(\cos30^\circ+i\sin30^\circ)=\res{%s}$; \ $\bar z=2_{330^\circ}=\res{%s}$; \ $-z=2_{210^\circ}=\res{%s}$" % (cz(P(2, 30)), cz(P(2, 330)), cz(P(2, 210)))),
     (2, T("Troba els complexos de mòdul 5 que tenen la part real igual a 3. Escriu-los en forma binòmica i en forma polar.",
           "Halla los complejos de módulo 5 que tienen la parte real igual a 3. Escríbelos en forma binómica y en forma polar."),
      r"$9+b^2=25\Rightarrow b=\pm4$: \ $\res{3+4i=%s}$ \ " % pz(3 + 4*I) + T('i', 'y') + r" \ $\res{3-4i=%s}$" % pz(3 - 4*I)),
     (2, T("Troba el complex de mòdul 4 que té el mateix argument que $1-i$, i el complex de mòdul 2 que té l'argument oposat al de $\\sqrt3+i$.",
           "Halla el complejo de módulo 4 que tiene el mismo argumento que $1-i$, y el complejo de módulo 2 que tiene el argumento opuesto al de $\\sqrt3+i$."),
      r"$\arg(1-i)=315^\circ$: \ $4_{315^\circ}=\res{%s}$. \ $\arg(\sqrt3+i)=30^\circ$: \ $2_{-30^\circ}=2_{330^\circ}=\res{%s}$" % (cz(P(4, 315)), cz(P(2, 330)))),
    ]))

    # =====================================================================
    # 5. Producte, quocient i potències en forma polar
    w1, w2, w3 = (4, 50), (2, 20), (3, 120)
    e23 = [r'z_1\cdot z_2', r'\dfrac{z_1}{z_2}', r'z_1\cdot z_3', r'\dfrac{z_2\cdot z_3}{z_1}', r'z_2^{\,3}', r'z_3^{\,4}', r'\dfrac{1}{z_1}']
    s23 = [Ps(8, 70), Ps(2, 30), Ps(12, 170), Ps(sp.Rational(3, 2), 90) + '=\\tfrac32i', Ps(8, 60), Ps(81, 480) + '=' + Ps(81, 120), Ps(sp.Rational(1, 4), -50) + '=' + Ps(sp.Rational(1, 4), 310)]
    Z1, Z2, Z3 = P(*w1), P(*w2), P(*w3)
    for v, (r_, d_) in zip([Z1 * Z2, Z1 / Z2, Z1 * Z3, Z2 * Z3 / Z1, Z2**3, Z3**4, 1 / Z1], [(8, 70), (2, 30), (12, 170), (sp.Rational(3, 2), 90), (8, 60), (81, 120), (sp.Rational(1, 4), 310)]):
        ck(v, P(r_, d_))
    e24 = [r'(1+i)^8', r'(\sqrt3+i)^6', r'(1-i)^5', r'(-1+\sqrt3\,i)^4', r'\left(\dfrac{1+\sqrt3\,i}{1+i}\right)^{12}', r'(1+i)^{20}-(1-i)^{20}']
    v24 = [(1 + I)**8, (sqrt(3) + I)**6, (1 - I)**5, (-1 + sqrt(3)*I)**4, ((1 + sqrt(3)*I) / (1 + I))**12, (1 + I)**20 - (1 - I)**20]
    h24 = [r'(\sqrt2_{45^\circ})^8=16_{360^\circ}', r'(2_{30^\circ})^6=64_{180^\circ}', r'(\sqrt2_{315^\circ})^5=4\sqrt2_{135^\circ}', r'(2_{120^\circ})^4=16_{120^\circ}',
           r'(\sqrt2_{15^\circ})^{12}=64_{180^\circ}', r'1024_{180^\circ}-1024_{180^\circ}']
    ck((1 - I)**5, P(4 * sqrt(2), 135)); ck((-1 + sqrt(3)*I)**4, P(16, 120)); ck((1 + sqrt(3)*I) / (1 + I), P(sqrt(2), 15))
    ck((1 + I)**20, P(1024, 180)); ck((1 - I)**20, P(1024, 180))
    S.append((T('Producte, quocient i potències en forma polar', 'Producto, cociente y potencias en forma polar'), [
     (1, T("Si $z_1=4_{50^\\circ}$, $z_2=2_{20^\\circ}$ i $z_3=3_{120^\\circ}$, calcula en forma polar:", "Si $z_1=4_{50^\\circ}$, $z_2=2_{20^\\circ}$ y $z_3=3_{120^\\circ}$, calcula en forma polar:")
      + tasks(4, ['$%s$' % e for e in e23])
      + recorda(T(r"$r_\alpha\cdot s_\beta=(rs)_{\alpha+\beta}$, \ $\dfrac{r_\alpha}{s_\beta}=\left(\dfrac rs\right)_{\alpha-\beta}$, \ $(r_\alpha)^n=(r^n)_{n\alpha}$.",
                  r"$r_\alpha\cdot s_\beta=(rs)_{\alpha+\beta}$, \ $\dfrac{r_\alpha}{s_\beta}=\left(\dfrac rs\right)_{\alpha-\beta}$, \ $(r_\alpha)^n=(r^n)_{n\alpha}$.")),
      tasks(3, [R(s) for s in s23])),
     (2, T("Calcula passant a forma polar i dona el resultat en forma binòmica:", "Calcula pasando a forma polar y da el resultado en forma binómica:") + tasks(3, ['$%s$' % e for e in e24]),
      tasks(2, ['$%s=$\\,' % h + R(cz(v)) for h, v in zip(h24, v24)])),
     (1, T("Calcula $(1+\\sqrt3\\,i)(\\sqrt3+i)$ en forma binòmica i en forma polar, i comprova que obtens el mateix resultat.",
           "Calcula $(1+\\sqrt3\\,i)(\\sqrt3+i)$ en forma binómica y en forma polar, y comprueba que obtienes el mismo resultado."),
      r"$\sqrt3+i+3i+\sqrt3\,i^2=\res{4i}$; \ $2_{60^\circ}\cdot2_{30^\circ}=\res{4_{90^\circ}}=4i$"),
     (2, T("Quin és el menor nombre natural $n$ per al qual $(1+i)^n$ és un nombre real positiu? I el menor $n$ per al qual $(\\sqrt3+i)^n$ és imaginari pur?",
           "¿Cuál es el menor número natural $n$ para el que $(1+i)^n$ es un número real positivo? ¿Y el menor $n$ para el que $(\\sqrt3+i)^n$ es imaginario puro?"),
      T(r"$(\sqrt2_{45^\circ})^n$: $45n$ ha de ser múltiple de $360^\circ$: $\res{n=8}$ ($16$). \ $(2_{30^\circ})^n$: $30n=90^\circ$ o $270^\circ$, \dots: $\res{n=3}$ ($8i$).",
        r"$(\sqrt2_{45^\circ})^n$: $45n$ debe ser múltiplo de $360^\circ$: $\res{n=8}$ ($16$). \ $(2_{30^\circ})^n$: $30n=90^\circ$ o $270^\circ$, \dots: $\res{n=3}$ ($8i$).")),
     (2, T("Un quadrat té el centre en l'origen i un vèrtex en $2+i$. Troba els altres tres vèrtexs. (Multiplicar per $i$ és girar $90^\\circ$.)",
           "Un cuadrado tiene el centro en el origen y un vértice en $2+i$. Halla los otros tres vértices. (Multiplicar por $i$ es girar $90^\\circ$.)"),
      r"$(2+i)\,i=\res{%s}$, \ $(-1+2i)\,i=\res{%s}$, \ $(-2-i)\,i=\res{%s}$" % (cz((2 + I) * I), cz((2 + I) * I**2), cz((2 + I) * I**3))),
     (3, T("Fes servir la fórmula de De Moivre per a expressar $\\cos3\\alpha$ i $\\sin3\\alpha$ en funció de $\\sin\\alpha$ i $\\cos\\alpha$.",
           "Usa la fórmula de De Moivre para expresar $\\cos3\\alpha$ y $\\sin3\\alpha$ en función de $\\sin\\alpha$ y $\\cos\\alpha$."),
      r"$(\cos\alpha+i\sin\alpha)^3=\cos^3\alpha+3i\cos^2\alpha\sin\alpha-3\cos\alpha\sin^2\alpha-i\sin^3\alpha$: \ $\res{\cos3\alpha=\cos^3\alpha-3\cos\alpha\sin^2\alpha}$, \ $\res{\sin3\alpha=3\cos^2\alpha\sin\alpha-\sin^3\alpha}$"),
    ]))
    for a in (0.3, 1.1, 2.5):
        assert abs(math.cos(3*a) - (math.cos(a)**3 - 3*math.cos(a)*math.sin(a)**2)) < 1e-12 and abs(math.sin(3*a) - (3*math.cos(a)**2*math.sin(a) - math.sin(a)**3)) < 1e-12
    ck((1 + sqrt(3)*I) * (sqrt(3) + I), 4*I)

    # =====================================================================
    # 6. Arrels de nombres complexos
    def roots(z, n):
        r, a = mod(z), sp.arg(z) * 180 / pi
        a = a % 360
        return [P(sp.root(r, n), sp.nsimplify((a + 360 * k) / n)) for k in range(n)]
    def rootline(z, n):
        rs = roots(z, n)
        for w in rs: ck(sp.expand(w**n), z)
        a = int(sp.simplify(sp.arg(z) * 180 / pi)) % 360
        angs = [sp.nsimplify(sp.Rational(a + 360 * k, n)) for k in range(n)]
        pol = ',\\ '.join('%s_{%s^\\circ}' % (rr(simp(sp.root(mod(z), n))), L(g)) for g in angs)
        return pol, ',\\ '.join(cz(w) for w in rs)
    c29 = [(I, 2, r'\sqrt{i}'), (sp.Integer(-27), 3, r'\sqrt[3]{-27}'), (sp.Integer(16), 4, r'\sqrt[4]{16}'), (8*I, 3, r'\sqrt[3]{8i}'), (-4 + 4*sqrt(3)*I, 2, r'\sqrt{-4+4\sqrt3\,i}')]
    s29 = []
    for z, n, e in c29:
        pol, bi = rootline(z, n)
        s29.append('$%s=%s$; \\ $%s$: \\ $%s$' % (cz(z), pz(z), e, pol) + ' \\ ' + R(bi))
    rs30 = roots(sp.Integer(1), 3); rs31 = roots(sp.Integer(-81), 4); rs32 = roots(sp.Integer(64), 6)
    ckroots(x**3 - 1, x, rs30); ckroots(x**4 + 81, x, rs31); ckroots(x**6 - 64, x, rs32)
    hexv = [P(2, 30 + 60 * k) for k in range(6)]
    for w in hexv: ck(w**6, P(2, 30)**6)
    r34 = [P(sqrt(2), d) for d in (45, 165, 285)]
    for w in r34: ck(sp.expand(w**3), -2 + 2*I)
    tri = [P(4, d) for d in (90, 210, 330)]
    S.append((T('Arrels de nombres complexos', 'Raíces de números complejos'), [
     (2, T("Calcula les arrels i dona-les en forma polar i en forma binòmica:", "Calcula las raíces y dalas en forma polar y en forma binómica:") + tasks(3, ['$%s$' % e for _, _, e in c29])
      + recorda(T(r"$\sqrt[n]{r_\alpha}=\left(\sqrt[n]{r}\right)_{\frac{\alpha+360^\circ k}{n}}$, amb $k=0,1,\dots,n-1$: hi ha $n$ arrels, que formen un polígon regular de $n$ costats.",
                  r"$\sqrt[n]{r_\alpha}=\left(\sqrt[n]{r}\right)_{\frac{\alpha+360^\circ k}{n}}$, con $k=0,1,\dots,n-1$: hay $n$ raíces, que forman un polígono regular de $n$ lados.")),
      '\n\n'.join('%s) %s' % (chr(97 + i), s) for i, s in enumerate(s29))),
     (2, T("Resol en $\\mathbb C$ les equacions: \\ a) $x^3-1=0$; \\ b) $x^4+81=0$; \\ c) $x^6-64=0$.", "Resuelve en $\\mathbb C$ las ecuaciones: \\ a) $x^3-1=0$; \\ b) $x^4+81=0$; \\ c) $x^6-64=0$."),
      r"a) $\sqrt[3]{1_{0^\circ}}=1_{0^\circ},\ 1_{120^\circ},\ 1_{240^\circ}$: \ " + R(', \\ '.join(cz(w) for w in rs30))
      + r"\\[3pt] b) $\sqrt[4]{81_{180^\circ}}=3_{45^\circ},\ 3_{135^\circ},\ 3_{225^\circ},\ 3_{315^\circ}$: \ " + R(', \\ '.join(cz(w) for w in rs31))
      + r"\\[3pt] c) $\sqrt[6]{64_{0^\circ}}=2_{0^\circ},\ 2_{60^\circ},\ \dots,\ 2_{300^\circ}$: \ " + R(', \\ '.join(cz(w) for w in rs32))),
     (2, T("Calcula en forma binòmica les arrels quadrades de $3-4i$ i de $-15+8i$. (Busca $x+yi$ tal que $(x+yi)^2$ siga el complex donat.)",
           "Calcula en forma binómica las raíces cuadradas de $3-4i$ y de $-15+8i$. (Busca $x+yi$ tal que $(x+yi)^2$ sea el complejo dado.)"),
      r"$%s$: \ %s; \qquad $%s$: \ %s" % (sist('x^2-y^2=3', '2xy=-4'), R(r'\pm(2-i)'), sist('x^2-y^2=-15', '2xy=8'), R(r'\pm(1+4i)'))),
     (2, T("Un hexàgon regular té el centre en l'origen i un vèrtex en $\\sqrt3+i$. Troba els altres vèrtexs. De quin complex són arrels sisenes?",
           "Un hexágono regular tiene el centro en el origen y un vértice en $\\sqrt3+i$. Halla los otros vértices. ¿De qué complejo son raíces sextas?"),
      r"$\sqrt3+i=2_{30^\circ}$; \ " + T('vèrtexs', 'vértices') + r" $2_{30^\circ+60^\circ k}$: \ " + R(', \\ '.join(cz(w) for w in hexv)) + r". \ " + T('Són les arrels sisenes de', 'Son las raíces sextas de') + r" $(2_{30^\circ})^6=64_{180^\circ}=\res{-64}$."),
     (3, T("Una arrel cúbica d'un complex $z$ és $1+i$. Troba $z$ i les altres dues arrels cúbiques, en forma polar i en forma binòmica.",
           "Una raíz cúbica de un complejo $z$ es $1+i$. Halla $z$ y las otras dos raíces cúbicas, en forma polar y en forma binómica."),
      r"$z=(1+i)^3=\res{%s}$. \ $1+i=\sqrt2_{45^\circ}$; " % cz((1 + I)**3) + T("les altres, girant $120^\\circ$:", "las otras, girando $120^\\circ$:")
      + r" $\sqrt2_{165^\circ}=\res{%s}$, \ $\sqrt2_{285^\circ}=\res{%s}$" % (cz(r34[1]), cz(r34[2]))),
    ]))
    ck(sp.expand((2 - I)**2), 3 - 4*I); ck(sp.expand((1 + 4*I)**2), -15 + 8*I); ck(P(2, 30)**6, sp.Integer(-64))

    # =====================================================================
    # 7. Problemes i ampliació
    ck(sp.expand((2 + 3*I) + (3 - 2*I)), 5 + I); ck((2 + 3*I) / (3 - 2*I), I)
    ck(sp.expand((x - 2) * (x**2 - 2*x + 2)), x**3 - 4*x**2 + 6*x - 4)
    ck(sp.expand((3 + 4*I) * (5 - 12*I)), 63 - 16*I); ck(sp.Abs(63 - 16*I), 65)
    for a in (4, -4): ck(sp.Abs((a + 2*I) / (1 - I)), sqrt(10))
    S.append((T('Problemes i ampliació', 'Problemas y ampliación'), [
     (2, T("Troba dos nombres complexos la suma dels quals és $5+i$ i el quocient és $i$.", "Halla dos números complejos cuya suma es $5+i$ y cuyo cociente es $i$."),
      r"$z_1=i\,z_2\Rightarrow z_2(1+i)=5+i\Rightarrow\res{z_2=3-2i}$, \ $\res{z_1=2+3i}$"),
     (2, T("Calcula els valors reals de $a$ perquè el mòdul de $\\dfrac{a+2i}{1-i}$ siga $\\sqrt{10}$.", "Calcula los valores reales de $a$ para que el módulo de $\\dfrac{a+2i}{1-i}$ sea $\\sqrt{10}$."),
      r"$\dfrac{\sqrt{a^2+4}}{\sqrt2}=\sqrt{10}\Rightarrow a^2+4=20\Rightarrow\res{a=\pm4}$"),
     (2, T("Escriu un polinomi de tercer grau amb coeficients reals que tinga les arrels $2$ i $1-i$.", "Escribe un polinomio de tercer grado con coeficientes reales que tenga las raíces $2$ y $1-i$."),
      T(r"També és arrel $1+i$: $(x-2)(x^2-2x+2)=\res{x^3-4x^2+6x-4}$", r"También es raíz $1+i$: $(x-2)(x^2-2x+2)=\res{x^3-4x^2+6x-4}$")),
     (2, T("Comprova amb $z_1=3+4i$ i $z_2=5-12i$ que el mòdul del producte és el producte dels mòduls.", "Comprueba con $z_1=3+4i$ y $z_2=5-12i$ que el módulo del producto es el producto de los módulos."),
      r"$z_1z_2=63-16i$, \ $|z_1z_2|=\sqrt{63^2+16^2}=\sqrt{4225}=65$ \ " + T('i', 'y') + r" \ $|z_1|\cdot|z_2|=5\cdot13=\res{65}$"),
     (2, T("Descriu i dibuixa el conjunt dels afixos dels complexos $z$ que compleixen:", "Describe y dibuja el conjunto de los afijos de los complejos $z$ que cumplen:")
      + tasks(4, ['$|z|=3$', '$\\text{Re}(z)=2$', '$|z-(1+i)|=2$', '$\\arg z=45^\\circ$']),
      tasks(2, [T('circumferència de centre $O$ i radi 3', 'circunferencia de centro $O$ y radio 3'), T('la recta vertical $x=2$', 'la recta vertical $x=2$'),
                T('circumferència de centre $(1,1)$ i radi 2', 'circunferencia de centro $(1,1)$ y radio 2'), T("semirecta bisectriu del 1r quadrant (sense $O$)", 'semirrecta bisectriz del 1.\\textsuperscript{er} cuadrante (sin $O$)')])),
     (3, T("Un triangle equilàter té el centre en l'origen i un vèrtex en $4i$. Troba els altres dos vèrtexs i el perímetre del triangle.",
           "Un triángulo equilátero tiene el centro en el origen y un vértice en $4i$. Halla los otros dos vértices y el perímetro del triángulo."),
      r"$4_{90^\circ}$, \ $4_{210^\circ}=\res{%s}$, \ $4_{330^\circ}=\res{%s}$. \ " % (cz(tri[1]), cz(tri[2])) + T('Costat', 'Lado') + r" $=|4\sqrt3|=4\sqrt3$; " + T('perímetre', 'perímetro') + r" $\res{12\sqrt3}$"),
    ]))
    ck(sp.Abs(tri[2] - tri[1]), 4 * sqrt(3))
    return S

# =====================================================================
pre0 = open(os.path.join(HERE, 'preamble.tex'), encoding='utf-8').read()
pre0 = pre0.split('% ---------- recta real ----------')[0]
pre0 = pre0.replace('after-item-skip=2pt', 'after-item-skip=5pt')
pre0 = pre0.replace(r'{\color{navy}\bfseries\theexer.}\ \ {\small\estrelles{#1}}\ \ }', r'{\color{navy}\bfseries\theexer.}\ \ }')
assert 'estrelles{#1}}' not in pre0
pre0 = pre0.replace(r'\stepcounter{exer}', r'\refstepcounter{exer}')
pre0 += r'\newcommand{\exf}[1]{\par\medskip\refstepcounter{exer}\noindent{\color{navy}\bfseries\theexer.}\ \ }' + '\n'
pre0 = pre0.replace(r'\needspace{10\baselineskip}\bigskip', r'\needspace{16\baselineskip}\bigskip')

def build(sol):
    global pre0
    pre = pre0
    TIT = T('Nombres complexos', 'Números complejos')
    if not ES:
        KW = "pdfkeywords={nombres complexos, unitat imaginària, forma binòmica, conjugat, pla complex, mòdul, argument, forma polar, forma trigonomètrica, fórmula de De Moivre, arrels}"
        pre = re.sub(r'pdfkeywords=\{[^}]*\}', lambda mm: KW, pre)
        pre = pre.replace('pdfsubject={Matemàtiques 3r ESO}', 'pdfsubject={Matemàtiques I}')
        t = 'Solucions de la fitxa' if sol else "Fitxa d'exercicis"
        pre = pre.replace("pdftitle={Fitxa d'exercicis de la unitat 3: Proporcionalitat i percentatges. 3r d'ESO}", "pdftitle={%s: %s. 1r de Batxillerat MI}" % (t, TIT))
        pre = pre.replace("Fitxa d'exercicis · Unitat 3: Proporcionalitat i percentatges · 3r d'ESO", "%s · %s · 1r Batxillerat MI" % (t, TIT))
        assert 'Nombres complexos · 1r' in pre and 'pdftitle={%s: Nombres' % t in pre
        cap = r'\capcalera{Matemàtiques I}{1r Batx}'
    else:
        import sys; sys.path.insert(0, os.path.join(HERE, '..', 'comu'))
        from castella import preambul, assignatura
        KW = "números complejos, unidad imaginaria, forma binómica, conjugado, plano complejo, módulo, argumento, forma polar, forma trigonométrica, fórmula de De Moivre, raíces"
        t = 'Soluciones de la ficha' if sol else 'Ficha de ejercicios'
        pre = preambul(pre, pdftitle='%s: %s' % (t, TIT), capcalera='%s · %s' % (t, TIT), pdfkeywords=KW, curs='1batx-mi')
        cap = assignatura('1batx-mi')
    pre += r'''\usetikzlibrary{calc}
\newcolumntype{C}[1]{>{\centering\arraybackslash}p{#1}}
% quadre de recordatori (només a la fitxa d'exercicis)
\newcommand{\recorda}[1]{\par\smallskip\begin{tcolorbox}[colback=accent!7,colframe=accent!55,arc=2mm,boxrule=0.5pt,left=2.5mm,right=2.5mm,top=1mm,bottom=1mm]\small{\color{accent}\faLightbulb[regular]}\ \textbf{''' + T('Recorda', 'Recuerda') + r''':}\ #1\end{tcolorbox}}
'''
    out = [pre, '\\newcommand{\\res}[1]{\\boxed{#1}}\\newcommand{\\rest}[1]{\\fbox{#1}}\n' if sol else '\\newcommand{\\res}[1]{#1}\\newcommand{\\rest}[1]{#1}\n']
    out.append(r'''
\def\fmneed{11}% que el títol d'una secció no quede sol al final del full
\input{../comu/fentmates.tex}
\fmcurs{1batx-mi}

\begin{document}
\thispagestyle{primera}

''' + cap + '{' + t + r'''}{\raggedright ''' + TIT + r'''}
''')
    if not sol:
        out.append(T('\\vspace{10pt}\nNom i cognoms: \\rule{8.4cm}{0.4pt}\\hfill Grup: \\rule{1.6cm}{0.4pt}\\hfill Data: \\rule{2.2cm}{0.4pt}\n',
                     '\\vspace{10pt}\nNombre y apellidos: \\rule{6.9cm}{0.4pt}\\hfill Grupo: \\rule{1.6cm}{0.4pt}\\hfill Fecha: \\rule{2.2cm}{0.4pt}\n'))
    out.append(r'''\vspace{8pt}

\begin{tcolorbox}[colback=soft,colframe=soft,arc=2mm,left=3mm,right=3mm,top=1.5mm,bottom=1.5mm]
\small ''' + (T(r"Intenta resoldre cada exercici abans de mirar-ne la solució. Els resultats es donen de manera exacta i, en forma polar, amb els angles en $[0^\circ,360^\circ)$ (en graus, minuts i segons quan no són exactes). Pots comprovar les operacions, la forma polar, les potències i les arrels amb els ginys dels apunts interactius de la unitat.",
                  r"Intenta resolver cada ejercicio antes de mirar su solución. Los resultados se dan de manera exacta y, en forma polar, con los ángulos en $[0^\circ,360^\circ)$ (en grados, minutos y segundos cuando no son exactos). Puedes comprobar las operaciones, la forma polar, las potencias y las raíces con las herramientas de los apuntes interactivos de la unidad.") if sol else
                  T(r"Resol els exercicis al quadern mostrant tots els passos. Recorda que $i^2=-1$, dona els resultats en forma binòmica $a+bi$ simplificada (o en forma polar $r_\alpha$ quan es demane) i fes un dibuix del pla complex sempre que t'ajude a situar els afixos. L'última secció té problemes per a ampliar i aplicar el que has aprés.",
                    r"Resuelve los ejercicios en el cuaderno mostrando todos los pasos. Recuerda que $i^2=-1$, da los resultados en forma binómica $a+bi$ simplificada (o en forma polar $r_\alpha$ cuando se pida) y haz un dibujo del plano complejo siempre que te ayude a situar los afijos. La última sección tiene problemas para ampliar y aplicar lo que has aprendido.")) + r'''
\end{tcolorbox}
''')
    for i, (title, exs) in enumerate(S, 1):
        out.append('\n%% =====================================================\n\\seccio{%d}{%s}\n\n' % (i, title))
        for j, (st_, q, s) in enumerate(exs):
            out.append('\\%s{%d} %s\n\n' % ('exf' if j == 0 else 'ex', st_, s if sol else q))
    if not sol:
        out.append('\\vfill\n\\begin{center}\\color{muted}\\small\\faCheckCircle[regular]\\ \\ ' + T('Ànim! Comprova els teus resultats amb les eines interactives dels apunts de la unitat.',
                   '¡Ánimo! Comprueba tus resultados con las herramientas interactivas de los apuntes de la unidad.') + '\\end{center}\n')
    out.append('\n\\end{document}\n')
    name = 'complexos-fitxa-%s%s.tex' % ('solucions' if sol else 'exercicis', '-es' if ES else '')
    open(os.path.join(HERE, name), 'w', encoding='utf-8', newline='\n').write(''.join(out))

for ES in (False, True):
    CHK.clear()
    S = make()
    assert all(CHK)
    build(False); build(True)
    print(T('valencià', 'castellà') + ':', sum(len(s_[1]) for s_ in S), 'exercicis;', len(CHK), 'comprovacions')
