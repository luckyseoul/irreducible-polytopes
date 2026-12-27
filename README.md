# Irreducible symmetry and almost perfect polytopes

Nicholas Perry · 26 December 2026 · Research draft for independent review

[Paper (PDF)](irreducible-polytopes.pdf) · [LaTeX source](irreducible-polytopes.tex) · [Verification script](check_polytopes.py)

The paper constructs an infinite family of counterexamples to Question 2 of Berestovskii and Nikonorov. Every vertex-transitive subgroup acts irreducibly, yet a centered nonspherical ellipsoid passes through all the vertices. The first member has 210 vertices in dimension 35. Section 3 proves irreducibility directly. As a separate consequence, Jordan’s prime-cycle theorem identifies the only vertex-transitive subgroups as the alternating and symmetric groups on the underlying labels. No classification of finite simple groups is needed.

The [unified manuscript](https://github.com/luckyseoul/finite-orbits/blob/main/finite-orbits.pdf#page=18) collects all four papers. This result appears in §5.

## Verify the examples

[The original check](check_polytopes.py) verifies the dimension, all 44,100 Gram entries and the quadratic form for the first example.

[The extended check](check_polytopes_extended.py) tests every projected vertex for three sizes. It verifies the row constraints, centroid, vanishing quadric and a witness that the quadratic form is nonzero. It also checks the Gram values against a fixed vertex for each intersection size. Rank modulo 1009 gives a lower bound matching the dimension of the row kernel.

| Labels | Vertices | Rank | Lower bound on exposing gap |
|---|---|---|---|
| 10 | 210 | 35 | 1/4 |
| 14 | 1,001 | 77 | 3/4 |
| 16 | 1,820 | 104 | 9/14 |

The positive gap shows that the sum of the two endpoint vectors exposes their edge. See §5.2 of [*Finite orbits and the arithmetic of angles*](https://github.com/luckyseoul/finite-orbits/blob/main/finite-orbits.pdf#page=19) for the general proof. Section 3 of the standalone paper proves the subgroup claims independently of the computations.

Run from the repository root with Python 3.9 or later. Only the standard library is needed.

```sh
python3 -I -B -O check_polytopes.py
python3 -I -B -O check_polytopes_extended.py
```

## Build the paper

Use TeX Live with pdfLaTeX and the packages listed in the source. Run twice to resolve cross-references.

```sh
pdflatex -interaction=nonstopmode -halt-on-error irreducible-polytopes.tex
pdflatex -interaction=nonstopmode -halt-on-error irreducible-polytopes.tex
```

The paper discloses AI assistance in mathematical development, drafting and verification.
