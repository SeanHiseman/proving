"""Check all reduced six-center counterexample candidates using only integer arithmetic."""


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def templates(k):
    mod = 2*k
    words = set()
    for a in range(mod):
        words.add(sum(1 << ((a+i) % mod) for i in range(4)))
        # The line gaps from a+1 to the isolated mark and then back to
        # a must both be even and at least two.
        for offset in range(3, k-1, 2):
            for lift in (0, k):
                words.add(sum(1 << ((a+i) % mod) for i in (0, 1, offset+lift)))
    return sorted(words)


def check(k):
    mod = 2*k
    words = templates(k)
    opp = [((w << k) | (w >> k)) & ((1 << mod)-1) for w in words]
    adj = [sum(1 << j for j, v in enumerate(words) if anti & v) for anti in opp]
    forbidden = [sum(1 << ((d+k+offset) % mod) for offset in (-1,0,1))
                 for d in range(mod)]
    cliques = 0

    def admits_sixth(chosen, unavailable=0):
        # Choose one ray from each star towards the sixth point. Their
        # antipodes at the sixth point must form a sparse set. A global
        # half-turn preserves sparsity, so check the chosen rays directly.
        if not chosen:
            return True
        return any(admits_sixth(chosen[1:], unavailable | forbidden[d])
                   for d in bits(words[chosen[0]] & ~unavailable))

    def extend(chosen, candidates):
        nonlocal cliques
        needed = 5-len(chosen)
        if not needed:
            cliques += 1
            if admits_sixth(chosen):
                raise ValueError(("sparse sixth star", k, chosen))
            return
        while candidates.bit_count() >= needed:
            bit = candidates & -candidates
            v = bit.bit_length()-1
            candidates ^= bit
            extend(chosen + [v], candidates & adj[v])

    # Rotate the first star's adjacent pair to ticks 0,1. The other four
    # can be enumerated in increasing index order irrespective of the root.
    for i, w in enumerate(words):
        if w & 3 == 3:
            extend([i], adj[i])
    return cliques


if __name__ == "__main__":
    total = 0
    for k in range(5, 46, 2):
        c = check(k)
        total += c
        print(k, c, flush=True)
    print("rooted candidates", total, "with a sparse sixth star", 0)
