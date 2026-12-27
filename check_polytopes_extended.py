"""Exact checks for n = 10, 14 and 16. Requires only Python 3.9+.

The rank and quadric checks use Sections 1, 2 and 4 of the standalone paper.
The exposed-edge bound is in §5.2 of Finite orbits and the arithmetic of angles.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

PRIME = 1009


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def insert(row, basis):
    """Incrementally row-reduce over the prime field, preserving the input."""
    for j in range(len(row)):
        c = row[j] % PRIME
        if not c:
            continue
        if j not in basis:
            inv = pow(c, -1, PRIME)
            basis[j] = [v*inv % PRIME for v in row]
            return
        row = [(v-c*w) % PRIME for v, w in zip(row, basis[j])]


def check(n, expected_rank, expected_gap):
    indices = list(combinations(range(n), 2))
    loc = {e: i for i, e in enumerate(indices)}
    scale = (n-1)*(n-2)

    def contrast(x, a, b):
        return (x[loc[a, b]] - x[loc[a+1, b]]
                - x[loc[a, b+1]] + x[loc[a+1, b+1]])

    def quadratic(x):
        return (contrast(x, 0, 2)*contrast(x, 4, 6)
                - contrast(x, 0, 4)*contrast(x, 2, 6))

    def row_sums(x):
        sums = [0]*n
        for value, (i, j) in zip(x, indices):
            sums[i] += value
            sums[j] += value
        return sums

    # Evaluate Q at h_AB + h_CD to ensure its restriction to W is nonzero.
    witness = [0]*len(indices)
    for i, j in [(0, 2), (4, 6)]:
        for x, y in [(i, j), (i+1, j+1), (i+1, j), (i, j+1)]:
            witness[loc[x, y]] = 1 if x-i == y-j else -1
    require(not any(row_sums(witness)) and quadratic(witness) == 16,
            (n, "nonzero restriction"))

    # Symmetry reduces all Gram entries to intersections with one fixed label.
    q = Fraction(9, n-2)
    g = [comb(t, 2) - q*t + Fraction(72, scale) for t in range(5)]
    basis = {}
    first = None
    counts = [0]*5
    centroid = [0]*len(indices)
    for s in combinations(range(n), 4):
        row = [scale*int(i in s and j in s)
               - 3*(n-1)*((i in s)+(j in s)) + 12 for i, j in indices]
        require(not any(row_sums(row)), (n, s, "row sums"))
        require(quadratic(row) == 0, (n, s, "quadric"))
        if first is None:
            first = row
        t = sum(i < 4 for i in s)
        counts[t] += 1
        require(sum(v*w for v, w in zip(row, first)) == scale**2*g[t],
                (n, s, "Gram entry"))
        centroid = [v+w for v, w in zip(centroid, row)]
        insert(row, basis)

    require(counts == [comb(4, t)*comb(n-4, 4-t) for t in range(5)],
            (n, "intersection counts"))
    require(not any(centroid), (n, "centroid"))
    # Reduction supplies a real rank lower bound. The row constraints give
    # the matching upper bound since M M^t = (n-2)I + J is nonsingular.
    require(len(basis) == len(indices)-n == expected_rank, (n, "rank"))
    # For v_S + v_T the endpoint score is at least g(4)+min(g[:4]).
    # Every other score is at most 2*max(g[:4]).
    gap = g[4] + min(g[:4]) - 2*max(g[:4])
    require(gap == expected_gap and gap > 0, (n, "exposing gap"))
    print(f"PASS n={n}, vertices={sum(counts)}, rank={len(basis)}, "
          f"quadric and Gram values verified, exposing gap={gap}")


if __name__ == "__main__":
    require(all(PRIME % i for i in range(2, isqrt(PRIME)+1)), "prime modulus")
    check(10, 35, Fraction(1, 4))
    check(14, 77, Fraction(3, 4))
    check(16, 104, Fraction(9, 14))
