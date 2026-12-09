"""Check alternating-section multiplicities and the unrestricted scalar estimate."""
from fractions import Fraction
from itertools import product
from math import comb


def sections(q):
    full = (1<<q)-1
    alternating = [sum(1<<((start+2*i)%q) for i in range(q//2)) for start in range(q)]
    tested = 0
    for s in product((0,1),repeat=q):
        for twist in (0,1):
            extended = s + tuple(b^twist for b in s)
            blanks = [i for i in range(q) if extended[i] != extended[i+1]]
            if any((i+1)%q in blanks for i in blanks):
                continue
            transitions = []
            for choices in product((0,1),repeat=len(blanks)):
                bits = list(s)
                for i,b in zip(blanks,choices):
                    bits[i] = b
                bits.append(bits[0]^twist)
                mask = sum(1<<i for i in range(q) if bits[i] != bits[i+1])
                assert mask.bit_count() == len(blanks)
                transitions.append(mask)
            hits = [sum(not (mask & (full^a)) for mask in transitions) for a in alternating]
            assert max(hits) == 1 and sum(hits) == q-len(blanks)
            tested += 1
    return tested


def rational_bounds(e):
    q = 2*e+1
    values = []
    for k in range(e+1):
        bound = Fraction(2*q*comb(e,k),q-k)
        target = 2*comb(e,k) + (comb(e-1,k-1) if k else 0)
        excess = Fraction((e-1)*comb(e-2,k-2),q-k) if k>=2 else 0
        assert bound == target + excess
        values.append(bound)
    ratio = sum(values[1::2])/2**e
    assert ratio < Fraction(4,3)
    if e >= 3:
        assert ratio <= Fraction(4,3) - Fraction(7*e+4,3*(3*e+2)**2*(e+1))
    return values


if __name__ == '__main__':
    for q in (5,7,9,11,13):
        print('q',q,'templates with section multiplicities verified',sections(q))
    for e in range(2,101):
        rational_bounds(e)
    print('exact arithmetic verified for m=2..100')
