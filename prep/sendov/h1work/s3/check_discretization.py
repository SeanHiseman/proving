"""Kernel-check the merged geometric implication using an existing pinned Mathlib build.

Arguments: path to open-math-agents containing PR 174901's head,
path to the built formal-conjectures checkout, and the Lean 4.33.1 executable.
"""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


HEAD = "5572518a18fa8e629e44cead2dafc21a162f064b"
FORMAL = "9097e2f90e66d2f6244209cb1c07f7120d17ec53"
BASE = "Erdos504.erdos_504.variants.sendov.R1"


def source(repo, revision, path):
    return subprocess.check_output(["git", "-C", repo, "show", revision + ":" + path])


def check(repo, formal, lean):
    with TemporaryDirectory(prefix="sendov-discretization-") as tmp:
        work = Path(tmp)
        libraries = [work, formal / ".lake/build/lib/lean"]
        libraries.extend(pkg / ".lake/build/lib/lean" for pkg in (formal / ".lake/packages").iterdir())
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libraries)))

        def compile_module(name, data, strict=True):
            path = work / (name + ".lean")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            opts = ["-DautoImplicit=false", "-DrelaxedAutoImplicit=false"] if strict else []
            subprocess.run([lean, *opts, "-o", name + ".olean", name + ".lean"],
                           cwd=work, env=env, check=True)

        mod = "FormalConjectures/ErdosProblems/504"
        compile_module(mod, source(formal, FORMAL, mod + ".lean"))
        for step in (BASE, BASE + ".H1.R1"):
            compile_module("OMAReductions/R_" + step.replace(".", "_"),
                           source(repo, HEAD, "reductions/" + step + ".lean"))
        compile_module("Geometric", source(repo, HEAD, "proofs/" + BASE + ".H1.R1.H1.lean"), False)
        ns = "OMA.R_" + BASE.replace(".", "_")
        audit = (f"import Geometric\ntheorem checked_reduction : {ns}_H1_R1.H2 → {ns}.H1 := "
                 f"{ns}_H1_R1.main OMA.solution\n#print axioms OMA.solution\n"
                 "#print axioms checked_reduction\n")
        compile_module("Audit", audit.encode())


if __name__ == "__main__":
    check(*(Path(arg).resolve() for arg in sys.argv[1:]))
