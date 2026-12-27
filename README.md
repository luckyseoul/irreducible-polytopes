# Irreducible symmetry and almost perfect polytopes

Nicholas Perry · 26 December 2026 · Research draft for independent review

[Paper (PDF)](irreducible-polytopes.pdf) · [LaTeX source](irreducible-polytopes.tex) · [Verification script](check_polytopes.py)

The paper constructs an infinite family of counterexamples to Question 2 of Berestovskii and Nikonorov. Every vertex-transitive subgroup acts irreducibly, yet a centered nonspherical ellipsoid passes through all the vertices. The first member has 210 vertices in dimension 35.

## Verify the examples

The script checks the first example, including the dimension, all 44,100 entries of the Gram matrix and the quadratic form on the vertices. The general argument is in the paper.

Run from the repository root with Python 3.9 or later. Only the standard library is needed.

```sh
python3 -I -B -O check_polytopes.py
```

## Build the paper

Use TeX Live with pdfLaTeX and the packages listed in the source. Run twice to resolve cross-references.

```sh
pdflatex -interaction=nonstopmode -halt-on-error irreducible-polytopes.tex
pdflatex -interaction=nonstopmode -halt-on-error irreducible-polytopes.tex
```

The paper discloses AI assistance in mathematical development, drafting and verification.
