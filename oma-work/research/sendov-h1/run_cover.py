"""Can a mixture of interval contractions pay each star its original weight?"""
from functools import lru_cache
from fractions import Fraction
import sys

import numpy as np
from scipy.optimize import linprog

from weighted_run import gaps, reduced_patterns


@lru_cache(None)
def capacity(k,mask):
    if not mask:
        return 1<<(k//2)
    return 1<<sum(max(0,g//2-1) for g in gaps([i for i in range(k) if mask>>i&1],k))


def payoff(pattern):
    k = sum(pattern)
    marks = [sum(pattern[:i]) for i in range(len(pattern))]
    A = set(marks)
    # Rotate the first removed class to zero, drop 2b consecutive ticks and
    # pair them in that order. A vacant outside neighbor guards the seam.
    cuts = [(s,b) for s in range(k) for b in range(1,(k-5)//2+1)
            if (s-1)%k not in A or (s+2*b)%k not in A]
    sets = [sum(1<<marks[i] for i in range(len(marks)) if a>>i&1) for a in range(1,1<<len(marks))]
    table = np.empty((len(sets),len(cuts)))
    whole = (1<<k)-1
    for j,(s,b) in enumerate(cuts):
        deleted = (1<<(2*b))-1
        even = deleted//3
        for i,star in enumerate(sets):
            r = (star >> s) | ((star << (k-s)) & whole)
            active = ((r|(r>>1)) & even).bit_count()
            table[i,j] = (2**(b-active))*capacity(k-2*b,r>>(2*b))/capacity(k,star)
    return sets,cuts,table


def test(pattern):
    stars,cuts,table = payoff(pattern)
    nr,nc = table.shape
    res = linprog([0]*nc+[-1], A_ub=np.column_stack((-table,np.ones(nr))), b_ub=np.zeros(nr),
                  A_eq=[[1]*nc+[0]],b_eq=[1],bounds=[(0,None)]*nc+[(None,None)],method="highs")
    assert res.success
    # Certify both sides over Q. All entries of the table are small dyadic
    # rationals, represented exactly as double-precision numbers here.
    primal = [(j,Fraction(float(x)).limit_denominator(10000)) for j,x in enumerate(res.x[:-1]) if x>1e-8]
    dual = [(i,Fraction(float(-x)).limit_denominator(10000)) for i,x in enumerate(res.ineqlin.marginals) if x< -1e-8]
    assert sum(x for _,x in primal)==sum(x for _,x in dual)==1
    low = min(sum(x*Fraction(float(table[i,j])) for j,x in primal) for i in range(nr))
    high = max(sum(x*Fraction(float(table[i,j])) for i,x in dual) for j in range(nc))
    assert low==high
    return low,[(cut,v) for cut,v in zip(cuts,res.x) if v>1e-8], [
        (star,-v) for star,v in zip(stars,res.ineqlin.marginals) if v < -1e-8]


if __name__=="__main__":
    for k in map(int,sys.argv[1:]):
        for p in reduced_patterns(k,9):
            v,cuts,dual = test(p)
            print("".join(map(str,p)),v,"active cuts",len(cuts),"dual stars",len(dual),flush=True)
