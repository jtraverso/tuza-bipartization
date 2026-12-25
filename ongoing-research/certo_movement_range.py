"""Signs used by the integer movement bound, for every order n >= 37 and every tangent mu >= 2/5.

With x = 1/(mu n) the coefficients are P=3-6x, Q=2-3x, R=0.85395-0.886x. The bound needs
R>0, P>=2, 2Q>=2, Q+R>=2, 3R>=2, P>3R, Q>2R, P>Q+R and 2Q>P+R. Each difference is affine in x,
hence so is each member of the list below; x <= 1/(0.4*37) = 5/74.
The spec multiplies a selector: the polynomial is the convex combination of the nine
differences, nonnegative for all weights exactly when every difference is."""
from fractions import Fraction as F
from certo import NonnegSpec
from certo.polynomials import Poly

def spec():
    names = ("x",) + tuple(f"w{i}" for i in range(9))
    x, *w = [Poly.var(names, v) for v in names]
    P, Q, R = 3 - 6*x, 2 - 3*x, F(85395, 100000) - F(886, 1000)*x
    parts = [R, P-2, 2*Q-2, Q+R-2, 3*R-2, P-3*R, Q-2*R, P-Q-R, 2*Q-P-R]
    total = 0*x
    for a, b in zip(w, parts):
        total = total + a*(b - F(1, 1000))      # a margin of 1/1000 makes every sign strict
    return NonnegSpec(poly=total, box={"x": (F(0), F(5, 74)), **{f"w{i}": (F(0), F(1)) for i in range(9)}},
                      subdivide=0, title="Movement coefficient signs for every order at least 37")
