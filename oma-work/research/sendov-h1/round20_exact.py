"""Round 20. Enumerate failure edge labelings exactly at small sizes."""
import sys

from pysat.solvers import Solver

from bucketsat import build
from round20_profile import profile


def run(k,n):
    clauses,_,rays,pairs = build(k,n,False)
    count = 0
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        del clauses
        while solver.solve():
            model = set(solver.get_model())
            edges = [(p,q,next(d for d,lit in rays[p,q].items() if lit in model))
                     for p,q in pairs]
            stats = profile(dict(K=k,N=n,edges=edges))
            count += 1
            print(k,n,count,stats['big_taus'],stats['slack'],stats['class_misses'],
                  'exterior losses',len(stats['exterior_losses']),flush=True)
            solver.add_clause([-rays[p,q][d] for p,q,d in edges])
    print(k,n,'exhausted',count,flush=True)


if __name__ == '__main__':
    k,lo,hi = map(int,sys.argv[1:])
    for n in range(lo,hi+1):
        run(k,n)
