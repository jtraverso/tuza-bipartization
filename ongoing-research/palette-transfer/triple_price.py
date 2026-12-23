"""Recover the unused triple-witness charge and keep its monotonicity."""
from fractions import Fraction
from math import ceil


def deficiency_factory(n):
    tangents=[]
    for rate in range(400,461,5):
        mu=Fraction(rate,1000)
        P=3-6/(mu*n)
        if P<=2:
            raise ValueError("triangle charge is below two")
        tangents.append((mu,P))

    def per_profile(r,m):
        estimates=[]
        for mu,P in tangents:
            F=(m-r-1)/(4*mu)+mu*n*n/4-m+2*r
            offset=r-F/P
            slope=1-2/P
            den=offset.denominator*slope.denominator
            estimates.append((int(offset*den),int(slope*den),den))
        return lambda u:max(0,max(-(-(b-s*u)//d) for b,s,d in estimates))
    return per_profile
