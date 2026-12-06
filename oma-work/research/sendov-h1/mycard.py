# Pure-Python replacement for pysat.card (its pycard DLL is blocked by Application Control on this machine).
# Sinz sequential counter. API mimics CardEnc.atleast and CardEnc.atmost, returning an object with .clauses
import itertools
class EncType:
    seqcounter=totalizer=kmtotalizer=sortnetwrk=cardnetwrk=mtotalizer=pairwise=0
class _R:
    def __init__(self,cl): self.clauses=cl
_cnt=itertools.count()
def _atmost(lits,k,new):
    n=len(lits); cl=[]
    if k>=n: return cl
    if k<=0: return [[-x] for x in lits]
    s=[[new() for j in range(k)] for i in range(n-1)]
    cl.append([-lits[0],s[0][0]])
    for j in range(1,k): cl.append([-s[0][j]])
    for i in range(1,n-1):
        cl.append([-lits[i],s[i][0]]); cl.append([-s[i-1][0],s[i][0]])
        for j in range(1,k):
            cl.append([-lits[i],-s[i-1][j-1],s[i][j]]); cl.append([-s[i-1][j],s[i][j]])
        cl.append([-lits[i],-s[i-1][k-1]])
    cl.append([-lits[n-1],-s[n-2][k-1]])
    return cl
class CardEnc:
    @staticmethod
    def atmost(lits,bound=1,vpool=None,top_id=None,encoding=None):
        tag=next(_cnt); c=itertools.count()
        new=(lambda: vpool.id(('_card',tag,next(c))))
        return _R(_atmost(list(lits),bound,new))
    @staticmethod
    def atleast(lits,bound=1,vpool=None,top_id=None,encoding=None):
        lits=list(lits)
        if bound<=0: return _R([])
        if bound>len(lits): return _R([[]])
        tag=next(_cnt); c=itertools.count()
        new=(lambda: vpool.id(('_card',tag,next(c))))
        return _R(_atmost([-x for x in lits],len(lits)-bound,new))
def max_ones(N,hard,solver='cadical195'):
    """max number of true vars among 1..N subject to hard clauses (linear search upward)."""
    from pysat.solvers import Solver
    from pysat.formula import IDPool
    pool=IDPool(start_from=N+1)
    with Solver(name=solver,bootstrap_with=hard) as s:
        assert s.solve()
        best=sum(1 for l in s.get_model()[:N] if l>0)
        while best<N:
            act=pool.id(('act',best+1))
            for c in CardEnc.atleast(list(range(1,N+1)),best+1,vpool=pool).clauses: s.add_clause(c+[-act])
            if not s.solve(assumptions=[act]): break
            best=sum(1 for l in s.get_model()[:N] if l>0)
    return best
class WCNF:
    """minimal stand-in for pysat.formula.WCNF: hard clauses + unit soft clauses of equal weight"""
    def __init__(self): self.hard=[]; self.soft=[]
    def append(self,cl,weight=None):
        if weight is None: self.hard.append(list(cl))
        else:
            assert len(cl)==1, 'only unit soft clauses supported'
            self.soft.append(cl[0])
class RC2:
    """stand-in for pysat.examples.rc2.RC2 for unweighted unit soft clauses: maximise #true soft literals"""
    def __init__(self,w): self.w=w
    def __enter__(self): return self
    def __exit__(self,*a): pass
    def compute(self):
        from pysat.solvers import Solver
        from pysat.formula import IDPool
        soft=self.w.soft; top=max([abs(l) for c in self.w.hard for l in c]+[abs(l) for l in soft]+[0])
        pool=IDPool(start_from=top+1)
        with Solver(name='cadical195',bootstrap_with=self.w.hard) as s:
            if not s.solve(): return None
            model=s.get_model(); val=lambda m: sum(1 for l in soft if (l>0 and abs(l)<=len(m) and m[abs(l)-1]>0) or (l<0 and (abs(l)>len(m) or m[abs(l)-1]<0)))
            best=val(model)
            while best<len(soft):
                act=pool.id(('act',best+1))
                for c in CardEnc.atleast(soft,best+1,vpool=pool).clauses: s.add_clause(c+[-act])
                if not s.solve(assumptions=[act]): break
                model=s.get_model(); best=val(model)
            return [l if abs(l)<=len(model) and model[abs(l)-1]==l else l for l in model]
