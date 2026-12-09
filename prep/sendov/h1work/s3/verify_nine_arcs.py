"""Standalone, solver-free check of the finite step of the nine-odd-arc theorem."""
from itertools import combinations, product


def exceptional(twist,grade,size):
    # Each word is a pair of masks for allowed positive and negative labels.
    words=[]
    for bits in product((0,1),repeat=9):
        s=bits+tuple(x^twist for x in bits)
        if any(s[i]==s[(i+2)%18]!=s[i+1] for i in range(9)):
            continue
        changes=sum(s[i]!=s[i+1] for i in range(9))
        if grade is not None and changes!=grade:
            continue
        words.append(tuple(sum(1<<i for i in range(9) if s[i]==s[i+1]==x) for x in (1,0)))
    adj=[{j for j,(a,b) in enumerate(words) if (p&b)|(m&a)} for p,m in words]
    found=[]
    def maximal(r,p,x):
        if len(r)+len(p)<size:
            return
        # Cover the candidates with independent sets; a clique uses at most
        # one member from each. Stop coloring once this bound cannot prune.
        unused=set(p)
        colors=0
        while unused and colors<size-len(r):
            layer=set(unused)
            while layer:
                v=layer.pop()
                unused.remove(v)
                layer.difference_update(adj[v])
            colors+=1
        if len(r)+colors<size:
            return
        if not p and not x:
            assert len(r)==size, ("larger clique",len(r))
            found.append([words[i] for i in sorted(r)])
            return
        pivot=max(p|x,key=lambda j:len(p&adj[j]))
        for v in sorted(p-adj[pivot]):
            maximal(r+[v],p&adj[v],x&adj[v])
            p.remove(v)
            x.add(v)
    maximal([],set(range(len(words))),set())
    return found


def patterns(k):
    # A gap >=2 must be followed by at least two unit gaps. There are d
    # nonunit gaps, each 2 or 3, and exactly nine odd gaps altogether.
    d=(k-9)//2
    result=set()
    for long in product((2,3),repeat=d):
        units=9-long.count(3)
        for split in combinations(range(1,units),d-1):
            parts=[b-a for a,b in zip((0,)+split,split+(units,))]
            if min(parts)<2:
                continue
            g=tuple(x for a,n in zip(long,parts) for x in (a,)+(1,)*n)
            result.add(min(t[i:]+t[:i] for t in (g,g[::-1]) for i in range(len(g))))
    return sorted(result)


def inconsistent(words,g,choice):
    # Intervals end at an odd wrap gap after the rotation below.
    end=next(i for i,a in enumerate(g) if a%2)+1
    g=g[end:]+g[:end]
    k=sum(g)
    lifted=[set() for w in words]
    loc=region=sign=0
    for a in g:
        for rays,w in zip(lifted,words):
            for direction in (0,1):
                if w[direction^sign]>>region&1:
                    rays.add(loc+direction*k)
        if a>1:
            sign ^= choice&1
            choice >>= 1
        loc+=a
        region+=a%2
    assert (region,sign,choice)==(9,0,0)
    n=len(words)
    edges={(i,j):lifted[i]&{(v+k)%(2*k) for v in lifted[j]} for i,j in combinations(range(n),2)}
    if not all(edges.values()):
        return True
    cuts=[set(range(t,t+k)) for t in range(k)]
    while True:
        changed=False
        for cut in cuts:
            forced=[set() for _ in words]
            for (i,j),values in edges.items():
                if values<=cut:
                    forced[i].add(j)
                elif values.isdisjoint(cut):
                    forced[j].add(i)
            for i in range(n):
                todo=list(forced[i])
                reached=set(todo)
                while todo:
                    new=forced[todo.pop()]-reached
                    reached.update(new)
                    todo.extend(new)
                if i in reached:
                    return True
                for j in reached:
                    edge=(min(i,j),max(i,j))
                    old=edges[edge]
                    new=old&cut if i<j else old-cut
                    if not new:
                        return True
                    if old!=new:
                        edges[edge]=new
                        changed=True
        if not changed:
            return False


if __name__=="__main__":
    periodic=exceptional(0,None,21)
    odd=exceptional(1,None,21)
    three=exceptional(1,3,12)
    assert (len(periodic),len(odd),len(three))==(0,4,2)
    print("oversized periodic families 0; antiperiodic 21-cliques 4, grade-three 12-cliques 2",flush=True)
    for k in (15,17):
        count=0
        pats=patterns(k)
        for g in pats:
            for choice in range(1<<((k-9)//2)):
                if choice.bit_count()%2:
                    continue
                for w in odd+three:
                    assert inconsistent(w,g,choice),(g,choice,w)
                    count+=1
        print("K",k,"supports",len(pats),"inconsistent lifts",count,flush=True)
