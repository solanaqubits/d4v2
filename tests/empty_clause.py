"""Run with python3 tests/empty_clause.py path/to/competition/d4."""
from pathlib import Path
import subprocess
import sys
import tempfile

cases = [
    ("no clauses", "p cnf 4 0\n", 16),
    ("projected no clauses", "p cnf 4 0\nc p show 1 2 0\n", 4),
    ("ordinary", "p cnf 4 1\n1 2 0\n", 12),
    ("tautology", "p cnf 4 1\n4 -4 0\n", 16),
    ("empty", "p cnf 4 1\n0\n", 0),
    ("no variables", "p cnf 0 1\n0\n", 0),
    ("first", "p cnf 4 2\n0\n1 2 0\n", 0),
    ("last", "p cnf 4 2\n1 2 0\n0\n", 0),
    ("middle", "p cnf 4 3\n1 2 0\n0\n3 0\n", 0),
    ("two empty", "p cnf 4 3\n1 2 0\n0\n0\n", 0),
    ("after tautology", "p cnf 4 2\n4 -4 0\n0\n", 0),
    ("before tautology", "p cnf 4 2\n0\n4 -4 0\n", 0),
    ("projected", "p cnf 4 2\nc p show 1 3 0\n1 2 0\n0\n", 0),
]

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "input.cnf"
    for name, text, expected in cases:
        path.write_text(text)
        proc = subprocess.run([sys.argv[1], str(path)], capture_output=True,
                              text=True, timeout=10)
        lines = proc.stdout.splitlines()
        status = [s for s in lines if s.startswith("s ")]
        counts = [s.split()[-1] for s in lines if s.startswith("c s exact ")]
        want = "s SATISFIABLE" if expected else "s UNSATISFIABLE"
        if proc.returncode or status != [want] or counts != [str(expected)]:
            raise SystemExit(f"{name}: {proc.returncode} {status} {counts} {proc.stderr}")
print(f"Passed {len(cases)} DIMACS cases")
