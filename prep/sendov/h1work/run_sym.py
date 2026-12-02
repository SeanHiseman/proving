import sys, itertools
from ortools.sat.python import cp_model
from dmodel import build
K=int(sys.argv[1]); N=int(sys.argv[2]); T=float(sys.argv[3])
def extra(m,D):
    for p in range(1,N-1):
        m.Add(D[0,p]<=D[0,p+1])
m,D=build(K,N,extra)
s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=T
r=s.Solve(m)
print(K,N,s.StatusName(r), s.WallTime(), flush=True)
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    for (p,q),v in sorted(D.items()): print(p,q,s.Value(v))
