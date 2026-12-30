"""Lemma 4 of ONE-ROUND.md: the witnesses plus theta times the number of pieces without a triple witness.

N = r-u-(A+R+M) and the witnesses are 3(A+R+M)+2B+S. The parameter f is the proportion phi of Lemma 3.
The products of the hypotheses are written out, so that the certificate is a linear combination."""
from certo import Spec
from z3 import Reals


def spec():
    A, B, R, M, S, W, r, u, f = Reals("A B R M S W r u f")
    s = Spec()
    s.assume("bound", 3*A+2*(B+R)+S <= W)
    s.assume("splitting", (1-f)*M <= f*R)
    s.assume("intact", A >= 0)
    s.assume("proportion", f*A >= 0)
    s.claim(3*(A+R+M)+2*B+S+(1+2*f)*(r-u-A-R-M) <= W+(1+2*f)*(r-u))
    return s
