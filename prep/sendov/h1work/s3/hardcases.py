# Generate configurations on which the LEVEL RULE fails at every c (from levelsat's SAT encoding), blocking each.
import sys, itertools, pickle
K=int(sys.argv[1]); N=int(sys.argv[2]); cnt=int(sys.argv[3])
src=open('levelsat.py').read().replace("with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()","S=Solver(name='cadical195',bootstrap_with=cl); r=S.solve()")
src=src.replace("print('K',K,'N',N,'LEVEL","pass #print('K',K,'N',N,'LEVEL")
sys.argv=['levelsat.py',str(K),str(N)]; g={}; exec(compile(src,'levelsat','exec'),g)
S=g['S']; T=g['T']; out=[]
while len(out)<cnt and S.solve():
    ms=set(l for l in S.get_model() if l>0); conf={}; lits=[]
    for i,j in itertools.combinations(range(N),2):
        for a in range(K):
            if T(i,j,a) in ms: conf[i,j]=a; lits.append(T(i,j,a))
    out.append(conf); S.add_clause([-l for l in lits])
pickle.dump(out,open('hard_%d_%d.pkl'%(K,N),'wb')); print('K',K,'N',N,'hard cases',len(out))
