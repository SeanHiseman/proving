"""Complete the 51-word grade-three family at 13 regions using grades one and five."""
from ast import literal_eval
from itertools import combinations
from pathlib import Path
import sys

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

from face_obstruction import order_obstruction
from region_families import templates, threshold
from verify_region_grades import orderable


def complete(d, output):
    q = 13
    three = literal_eval(Path('face_free_13_3.txt').read_text())
    five = templates(q,5)
    ids = {w:i+1 for i,w in enumerate(five)}
    cnf = [[-ids[x],-ids[y]] for x,y in combinations(five,2) if not (x[0]&y[1] or x[1]&y[0])]
    cnf += CardEnc.atleast(list(ids.values()),bound=17,encoding=EncType.totalizer).clauses
    for one in threshold(q,1,13):
        fixed = three + list(one)
        if order_obstruction(fixed,q,d)[0] is not None:
            continue
        with Solver(name='cadical195',bootstrap_with=cnf) as solver:
            rounds = 0
            while solver.solve():
                model = set(solver.get_model())
                family = fixed + [w for w in five if ids[w] in model][:17]
                coord,_,indices,_ = order_obstruction(family,q,d)
                if coord is None:
                    Path(output).write_text(repr(family)+'\n')
                    print('admissible on every',d,'face',len(family),'rounds',rounds,flush=True)
                    return
                core = indices[:]
                for idx in indices:
                    if idx<len(fixed):
                        continue
                    rest = [i for i in core if i!=idx]
                    local = [tuple(sum(1<<j for j,r in enumerate(coord) if mask>>r&1)
                                   for mask in family[i]) for i in rest]
                    if not orderable(local,d):
                        core = rest
                clause = [-ids[family[i]] for i in core if i>=len(fixed)]
                assert clause
                solver.add_clause(clause)
                rounds += 1
                if rounds%100==0:
                    print('blocked',rounds,flush=True)
    print('no such completion')


if __name__=='__main__':
    complete(int(sys.argv[1]),sys.argv[2])
