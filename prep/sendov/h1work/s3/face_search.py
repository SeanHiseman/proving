"""Find a threshold family avoiding every five-piece three-dimensional face."""
from itertools import combinations
from pathlib import Path
import sys

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

from cliques import color_bound
from face_obstruction import windmill
from region_families import templates
from region_orders import orbit


def run(q,k,target,filename):
    words = templates(q,k)
    n = len(words)
    ids = {w:i+1 for i,w in enumerate(words)}
    neighbors = [sum(1<<i for i,(c,d) in enumerate(words) if a&d or b&c) for a,b in words]
    seen = set()
    blocked = set()
    for root in words:
        if root in seen:
            continue
        i = ids[root]-1
        pool = neighbors[i] & ~sum(1<<(ids[w]-1) for w in seen)
        order,colors = color_bound(pool,neighbors)
        seen.update(next(iter(x)) for x in orbit([root],q,k%2))
        if not colors or max(colors)<target-1:
            continue
        groups = [[] for _ in range(max(colors))]
        for j,c in zip(order,colors):
            groups[c-1].append(j+1)
        flags = [n+j+1 for j in range(len(groups))]
        cnf = [[-a-1,-b-1] for a,b in combinations(order,2) if not (neighbors[a]>>b&1)]
        cnf += [[-f,*g] for f,g in zip(flags,groups)]
        cnf += CardEnc.atleast(flags,bound=target-1,top_id=n+len(groups),encoding=EncType.totalizer).clauses
        local = {words[j] for j in order} | {root}
        with Solver(name='cadical195',bootstrap_with=cnf) as solver:
            def ban(row):
                if row<=local:
                    solver.add_clause([-ids[w] for w in row if w!=root])
            for row in blocked:
                ban(row)
            while solver.solve():
                model = set(solver.get_model())
                chosen = [root]+[words[j] for j in order if j+1 in model][:target-1]
                assert len(chosen)==target
                face = windmill(chosen,q)
                if face is None:
                    path = Path(filename)
                    assert not path.exists() or path.read_text()==repr(chosen)+'\n'
                    path.write_text(repr(chosen)+'\n')
                    print('face-free witness',q,k,len(chosen),path,flush=True)
                    return
                core = [chosen[j] for j in sorted(set(face[2]))]
                for img in orbit(core,q,k%2):
                    row = frozenset(img)
                    if row not in blocked:
                        blocked.add(row)
                        ban(row)
        print('closed root',i,'forbidden images',len(blocked),flush=True)
    print('no face-free threshold family',q,k,target,flush=True)


if __name__=='__main__':
    run(*map(int,sys.argv[1:4]),sys.argv[4])
