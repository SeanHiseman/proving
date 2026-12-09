"""Exact rational certificates for cut-order or triangle marginal feasibility."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import lcm
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack, csr_matrix

from cut_closure import directions
from cliques import rot
from trisat import tri_ok


def equations(words,k,level):
    # Every row is an equality. Nonnegative slacks encode cut inequalities.
    rows, rhs, columns = [], [], {}
    def var(key):
        return columns.setdefault(key,len(columns))
    def add(terms,value):
        rows.append(terms)
        rhs.append(value)
    domains = {(i,j): list(directions(words[i] & rot(words[j],k,2*k)))
               for i,j in combinations(range(len(words)),2)}
    for edge,values in domains.items():
        add([(var((edge,d)),1) for d in values],1)
    for i,j,h in combinations(range(len(words)),3):
        edges = [(i,j),(j,h),(i,h)]
        if level == "cut":
            for t in range(k):
                parts = [(var((edge,d)),sign) for edge,sign in zip(edges,(1,1,-1))
                         for d in domains[edge] if (d-t) % (2*k) < k]
                add(parts+[(var(("lower",i,j,h,t)),-1)],0)
                add(parts+[(var(("upper",i,j,h,t)),1)],1)
        elif level in ("triangle","orders"):
            supports = [(abc,var(((i,j,h),abc))) for abc in product(*(domains[e] for e in edges))
                        if tri_ok(abc[0],abc[1],(abc[2]+k)%(2*k),k)]
            for index,e in enumerate(edges):
                for d in domains[e]:
                    add([(var((e,d)),-1)]+[(v,1) for abc,v in supports if abc[index]==d],0)
        else:
            raise ValueError(level)
    if level == "orders":
        n = len(words)
        for t in range(k):
            front = {e:[d for d in dom if (d-t)%(2*k)<k] for e,dom in domains.items()}
            masses = []
            for rank in permutations(range(n)):
                if any((rank[i]<rank[j] and not front[i,j]) or
                       (rank[i]>rank[j] and front[i,j]==domains[i,j]) for i,j in domains):
                    continue
                masses.append((rank,var(("order",t,rank))))
            add([(v,1) for _,v in masses],1)
            for (i,j),ds in front.items():
                add([(v,1) for rank,v in masses if rank[i]<rank[j]]+
                    [(var(((i,j),d)),-1) for d in ds],0)
    i,j,v = zip(*[(r,c,a) for r,row in enumerate(rows) for c,a in row])
    A = coo_matrix((v,(i,j)),shape=(len(rows),len(columns)),dtype=np.int64).tocsr()
    return A,np.array(rhs,dtype=np.int64)


def integer_ray(values):
    fs = [Fraction(float(v)).limit_denominator(10**6) for v in values]
    scale = lcm(*(f.denominator for f in fs))
    nums = [int(scale*f) for f in fs]
    return nums,scale


def exact_check(words,k,level):
    A,b = equations(words,k,level)
    solve = linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=b,bounds=(0,None),method="highs")
    if solve.success:
        x,scale = integer_ray(solve.x)
        assert min(x)>=0 and all(sum(int(v)*x[j] for j,v in zip(row.indices,row.data))==scale*int(t)
                                  for row,t in zip(A,b))
        return "feasible",scale
    if solve.status != 2:
        raise RuntimeError(solve.message)
    # Farkas witness: A^T y >= 0 while b^T y < 0.
    dual = linprog(np.zeros(A.shape[0]),A_ub=vstack([-A.T,csr_matrix(b[None,:])]),
                   b_ub=np.r_[np.zeros(A.shape[1]),-1],bounds=(None,None),method="highs")
    assert dual.success
    y,_ = integer_ray(dual.x)
    assert sum(int(t)*v for t,v in zip(b,y))<0
    assert all(sum(int(a)*y[r] for r,a in zip(row.indices,row.data))>=0 for row in A.T.tocsr())
    return "infeasible",sum(bool(v) for v in y)


if __name__ == "__main__":
    filename,level,*indices = sys.argv[1:]
    k = int(Path(filename).stem.split("_")[1])
    rows = Path(filename).read_text().splitlines()
    for i in map(int,indices):
        print(i, *exact_check(list(map(int,rows[i-1].split())),k,level), flush=True)
