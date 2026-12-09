"""Separate the interval-cover dual by allowing simultaneous disjoint pair deletions."""
from fractions import Fraction
import sys

import numpy as np
from scipy.optimize import linprog

from run_cover import capacity, payoff
from weighted_run import reduced_patterns


def matchings(k,A):
    whole=(1<<k)-1
    def nexts(mask):
        return ((mask<<1)&whole) | (mask>>(k-1))
    for first in range(1,1<<k):
        second=nexts(first)
        b=first.bit_count()
        if first&second or k-2*b<5:
            continue
        deleted=first|second
        retained=[t for t in range(k) if not (deleted>>t&1)]
        pos={t:j for j,t in enumerate(retained)}
        if any(t in A and u in A and (u-t)%k!=1
               for t,u in zip(retained,retained[1:]+retained[:1])):
            continue
        yield first,b,pos


def test(pattern):
    stars,_,base=payoff(pattern)
    k=sum(pattern)
    marks=[sum(pattern[:i]) for i in range(len(pattern))]
    steps=list(matchings(k,set(marks)))
    def value(star,first,b,pos):
        act=(star|(star>>1)|((star&1)<<(k-1)))&first
        reduced=sum(1<<pos[t] for t in marks if star>>t&1 and t in pos)
        return (2**(b-act.bit_count()))*capacity(k-2*b,reduced)/capacity(k,star)
    table=base
    while True:
        nr,nc=table.shape
        res=linprog([0]*nc+[-1],A_ub=np.column_stack((-table,np.ones(nr))),b_ub=np.zeros(nr),
                    A_eq=[[1]*nc+[0]],b_eq=[1],bounds=[(0,None)]*nc+[(None,None)],method="highs")
        assert res.success
        primal=[(j,Fraction(float(x)).limit_denominator(10000)) for j,x in enumerate(res.x[:-1]) if x>1e-8]
        dual=[(stars[i],Fraction(float(-x)).limit_denominator(10000)) for i,x in enumerate(res.ineqlin.marginals) if x< -1e-8]
        val=Fraction(float(-res.fun)).limit_denominator(10000)
        assert sum(x for _,x in primal)==sum(x for _,x in dual)==1
        assert min(sum(w*Fraction(float(table[i,j])) for j,w in primal) for i in range(nr))==val
        if val>=1:
            return val,len(steps)
        def score(step):
            return sum(w*Fraction(value(a,*step)) for a,w in dual)
        scores=[score(st) for st in steps]
        if max(scores)<=val:
            return val,len(steps)
        best=sorted((i for i,v in enumerate(scores) if v>val),key=scores.__getitem__,reverse=True)[:8]
        table=np.column_stack([table,*[[value(a,*steps[i]) for a in stars] for i in best]])


if __name__=="__main__":
    for k in map(int,sys.argv[1:]):
        for p in reduced_patterns(k,9):
            print("".join(map(str,p)),*test(p),flush=True)
