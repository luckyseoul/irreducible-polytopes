"""The 35-dimensional example in irreducible-polytopes.tex (Python 3.9+).

All projected vertices are multiplied by 24 to give integer coordinates.
An explicit check of the first example, independent of subgroup theory.
"""
from itertools import combinations
from math import comb


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


points = range(10)
edges = list(combinations(points, 2))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def projected(s):
    # 8*pi(c_S) = 8*c_S - 3*M^t 1_S + (4/3)*1_E for n=10.
    # Use a further factor of 3 so every coordinate is integral.
    return [24*((i in s) and (j in s))-9*((i in s)+(j in s))+4
            for i, j in edges]


def has_zero_rows(w):
    return all(sum(t for e, t in zip(edges, w) if i in e) == 0 for i in points)


def contrast(a, b):
    return [(int(i == a)-int(i == a+1))*(int(j == b)-int(j == b+1))
            for i, j in edges]


ab, cd, ac, bd = (contrast(a, b) for a, b in [(0, 2), (4, 6), (0, 4), (2, 6)])


def quadratic(w):
    return dot(ab, w)*dot(cd, w)-dot(ac, w)*dot(bd, w)


def rank_mod(rows, p):
    basis = {}
    for v in rows:
        v = [a % p for a in v]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i in basis:
                v = [(a-v[i]*b) % p for a, b in zip(v, basis[i])]
            else:
                scale = pow(v[i], -1, p)
                basis[i] = [a*scale % p for a in v]
                break
    return len(basis)


if __name__ == "__main__":
    vertices = {s: projected(s) for s in map(frozenset, combinations(points, 4))}
    check(len(vertices) == 210, "count")
    check(rank_mod(vertices.values(), 101) == 35, "rank lower bound")
    check(all(sum(col) == 0 for col in zip(*vertices.values())), "centroid")
    for s, x in vertices.items():
        check(has_zero_rows(x) and quadratic(x) == 0, "quadric")
        for t, y in vertices.items():
            k = len(s & t)
            check(dot(x, y) == 576*(comb(k, 2)+1)-648*k, "Gram matrix")
    w = [a+b for a, b in zip(ab, cd)]
    check(has_zero_rows(w) and quadratic(w) == 16, "nonzero restriction")
    print("PASS 210 vertices, dimension 35, all 44,100 Gram entries and the quadric")
