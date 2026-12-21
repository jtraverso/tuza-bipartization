"""Bound the integer witness count from the paired movement inequality."""
from fractions import Fraction
from math import lcm
from hybrid import demand


def witness_factory(n):
    tangents = []
    for rate in range(400, 461, 5):
        mu = Fraction(rate, 1000)
        x = 1/(mu*n)
        single = Fraction(85395, 100000)-Fraction(886, 1000)*x
        triple, double = 3-6*x, 2-3*x
        demand(min(single,triple-3*single,double-2*single,
                   2*double-triple-single,triple-double-single)>0)
        demand(min(triple,2*double,double+single,3*single)>=2)
        d = lcm(mu.denominator,(1/(4*mu)).denominator,
                (mu*n*n/4).denominator,triple.denominator,
                double.denominator,single.denominator)
        t,b,s = (int(d*z) for z in (triple,double,single))
        tangents.append((mu,d,t,b,s))

    def upper_bound(r,m):
        data = [(d,t,b,s,int(d*((m-r-1)/(4*mu)+mu*n*n/4-m+2*r)))
                for mu,d,t,b,s in tangents]

        def witness_count(u):
            k = r-u
            upper = 3*k
            for d,t,b,s,pressure in data:
                budget = pressure-2*d*u
                if budget <= k*s:
                    upper = min(upper,max(0,budget//s))
                    continue
                # The interpolation from k singles to k triples gives
                # an upper bound. An odd surplus requires one double.
                pairs = min(2*k, 2*(budget-k*s)//(t-s))
                if pairs%2 and (pairs//2)*(t-s)+b-s>budget-k*s:
                    pairs -= 1
                upper = min(upper,k+pairs)
            return upper

        return witness_count

    return upper_bound
