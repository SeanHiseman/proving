# Discrete pseudo-configuration model D(K):
# points 0..N-1, delta(p,q) in Z/2K for p<q, delta(q,p)=delta(p,q)+K.
# every triangle: discrete angles (cyclic distances) each <= K-2, summing to K.
import sys, itertools
from ortools.sat.python import cp_model

def cyc(a,b,K2):
    d=(a-b)%K2
    return min(d,K2-d)

def tri_table(K):
    K2=2*K
    T=[]
    for a in range(K2):      # delta(x,y)
        for b in range(K2):  # delta(y,z)
            for c in range(K2):  # delta(x,z)
                ax=cyc(a,c,K2)               # at x: rays to y (a) and z (c)
                ay=cyc((a+K)%K2,b,K2)        # at y: rays to x (a+K) and z (b)
                az=cyc((c+K)%K2,(b+K)%K2,K2) # at z: rays to x (c+K), y (b+K)
                if ax<=K-2 and ay<=K-2 and az<=K-2 and ax+ay+az==K:
                    T.append((a,b,c))
    return T

def build(K,N,extra=None):
    m=cp_model.CpModel()
    K2=2*K
    D={}
    for p,q in itertools.combinations(range(N),2):
        D[p,q]=m.NewIntVar(0,K2-1,f"d{p}_{q}")
    T=tri_table(K)
    for x,y,z in itertools.combinations(range(N),3):
        m.AddAllowedAssignments([D[x,y],D[y,z],D[x,z]],T)
    m.Add(D[0,1]==0)
    if extra: extra(m,D)
    return m,D

if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2])
    m,D=build(K,N)
    s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=float(sys.argv[3]) if len(sys.argv)>3 else 600
    r=s.Solve(m)
    print(K,N,s.StatusName(r), s.WallTime())
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        for (p,q),v in sorted(D.items()): print(p,q,s.Value(v))
