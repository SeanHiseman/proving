"""Check the cube partitions and the thirteen-region counterexamples independently."""
from ast import literal_eval
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from face_obstruction import order_obstruction
from verify_region_grades import orderable


def cube_partitions():
    boxes = []
    for s in product((0,1,None),repeat=3):
        p,n = (sum(1<<i for i,x in enumerate(s) if x==v) for v in (1,0))
        cells = {x for x in range(8) if x&p==p and not x&n}
        boxes.append(((p,n),cells))
    counts = Counter()

    def fill(free,words):
        if not free:
            bad = len(words)>1 and not any(all((p|n)>>i&1 for p,n in words) for i in range(3))
            if bad:
                sizes = [1<<(3-(p|n).bit_count()) for p,n in words]
                corners = [p for (p,n),s in zip(words,sizes) if s==1]
                assert sorted(sizes)==[1,1,2,2,2] and corners[0]^corners[1]==7
                assert not orderable(words,3)
                assert all(orderable(words[:i]+words[i+1:],3) for i in range(len(words)))
            counts[bad] += 1
            return
        pivot = min(free)
        for w,cells in boxes:
            if pivot in cells and cells<=free:
                fill(free-cells,words+[w])

    fill(set(range(8)),[])
    assert counts == {False:146,True:8}
    return sum(counts.values())


def allowed_words(q,k):
    # Enumerate words by change positions and initial sign, in a different
    # representation from the discovery program's sign-vector enumeration.
    allowed = set()
    for positions in combinations(range(q),k):
        if any((i+1)%q in positions for i in positions):
            continue
        for sign in (0,1):
            masks = [0,0]
            for i in range(q):
                if i in positions:
                    sign ^= 1
                else:
                    masks[sign] |= 1<<i
            allowed.add(tuple(masks))
    return allowed


def check_witness(k,size):
    q = 13
    path = Path(__file__).with_name(f'face_free_13_{k}.txt')
    words = literal_eval(path.read_text())
    assert len(words)==size and all(a&d or b&c for (a,b),(c,d) in combinations(words,2))
    assert set(words)<=allowed_words(q,k)
    # A face with the obstruction contains two templates fixing complementary
    # corners in its three free bits. Outside those bits they must be compatible.
    tested = 0
    for (a,b),(c,d) in combinations(words,2):
        free = (a&d)|(b&c)
        if free.bit_count()!=3:
            continue
        compatible = [(p,n) for p,n in words if ((p|n)&free).bit_count()==2
                      and not ((p&(b|d))|(n&(a|c))) & ~free]
        for edges in combinations(compatible,3):
            positive = a|c
            negative = b|d
            for p,n in edges:
                positive |= p
                negative |= n
            tested += 1
            # If their outside requirements coexist, the three restrictions
            # are disjoint edges avoiding both corners and cover the six cells.
            assert positive & negative & ~free, (k,free,edges)
    return tested


if __name__=='__main__':
    print('three-cube partitions',cube_partitions())
    for k,size in ((3,51),(4,41),(5,18)):
        print('verified face-free family',k,size,'candidate edge triples',check_witness(k,size))
        path = Path(__file__).with_name(f'face_free_13_{k}.txt')
        words = literal_eval(path.read_text())
        if k==3:
            assert order_obstruction(words,13,4)[0] is None
        d = 5 if k==3 else 4
        coord,background,indices,_ = order_obstruction(words,13,d)
        assert coord is not None
        print('minimum inconsistent face dimension',d,'coordinates',coord,'background',background,'words',indices)
    family = literal_eval(Path(__file__).with_name('face_free_13_total4.txt').read_text())
    hist = {k:len(set(family)&allowed_words(13,k)) for k in (1,3,5)}
    assert hist=={1:13,3:51,5:17} and len(family)==81
    assert all(a&d or b&c for (a,b),(c,d) in combinations(family,2))
    coord,_,_,tested = order_obstruction(family,13,4)
    assert coord is None
    coord,background,indices,_ = order_obstruction(family,13,5)
    assert coord is not None
    print('total 81, four-face restrictions passed',tested,'failing five-face',coord,background,indices)
