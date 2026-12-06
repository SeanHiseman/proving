"""Compare lazy_inner with cegar.inner. python bench_lazy.py"""
import sys, time
from cegar import inner
from lazy_inner import lazy_inner
from verify_graded import realizable

# 1. stored K=13 cores: both inners must call them unrealizable, cores must be unrealizable.
for f in ("graded_13_3.txt", "graded_13_5.txt"):
    for line in open(f):
        core = list(map(int, line.split()))
        t = time.time(); a = lazy_inner(13, core); ta = time.time()-t
        b = inner(13, core)
        assert a is not None and b is not None
        assert not realizable([core[i] for i in a], 13)
        print(f, len(core), "lazy core", len(a), "old core", len(b), "lazy %.2fs" % ta, flush=True)
