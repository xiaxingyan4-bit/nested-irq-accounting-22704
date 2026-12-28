"""Additional, non-scoring checks for this offline CPU accounting exercise."""
from copy import deepcopy
from itertools import combinations_with_replacement
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parent
solvers = [run_path(str(ROOT / path / "engine.py"))["solve"]
           for path in ("trial/output", "solution")]


def check(case, expected):
    """Check exact labels, conservation at reads and the absence of read effects."""
    cpus, end, stream = case
    times = [t for t, _, op, _ in stream if op == "Q"] + [end]
    assert len(expected) == len(times)
    for solve in solvers:
        arg = deepcopy(case)
        got = solve(arg)
        assert got == expected and arg == case
        for time, snapshot in zip(times, got):
            assert len(snapshot) == cpus
            assert all(sum(row) == time and min(row) >= 0 for row in snapshot)
        no_reads = [cpus, end, [row for row in stream if row[2] != "Q"]]
        assert solve(deepcopy(no_reads)) == [expected[-1]]


def nested():
    count = 0
    for a, b, c, d in combinations_with_replacement(range(11), 4):
        # Analytic interval lengths, including zero-duration interrupts.
        seq = [[0, 0, "S", 1], [a, 0, "I", 3], [b, 0, "I", 4],
               [c, 0, "Q", 0], [c, 0, "E", 0], [c, 0, "Q", 0],
               [d, 0, "E", 0]]
        at_c = [[0, a, 0, b-a, c-b]]
        final = [[0, a+10-d, 0, b-a+d-c, c-b]]
        check([1, 10, seq], [at_c, at_c, final])
        count += 1
    return count


def migration():
    count = 0
    for t in range(11):
        for u in range(t, 11):
            seq = [[0, 0, "S", 1], [t, 0, "S", 0], [t, 1, "S", 1],
                   [t, 1, "Q", 0], [u, 1, "S", 0], [u, 0, "S", 1]]
            first = [[0, t, 0, 0, 0], [t, 0, 0, 0, 0]]
            final = [[u-t, t+10-u, 0, 0, 0], [10-u+t, u-t, 0, 0, 0]]
            check([2, 10, seq], [first, final])
            count += 1
    return count


def deep():
    # 2048 frames, a terminal read before the obligatory final snapshot.
    n = 2048
    end = 10**12
    seq = [[0, 0, "S", 2]] + [[j, 0, "I", 3+j%2] for j in range(n)]
    seq.append([end, 1, "Q", 0])
    final = [[0, 0, 0, n//2, end-n//2], [end, 0, 0, 0, 0]]
    check([2, end, seq], [final, final])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print("Nested intervals:", nested())
    print("Round-trip migrations:", migration())
    deep()
    print("Open interrupt stack: 2048 frames, terminal tick 1000000000000")
    print("Both implementations passed exact totals and read-invariance checks.")
