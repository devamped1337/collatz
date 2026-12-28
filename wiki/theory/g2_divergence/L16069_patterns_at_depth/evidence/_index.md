---
name: theory/g2_divergence/L16069_patterns_at_depth/evidence
desc: |
  Fill the squares from two edges and test the diagonal
  bijection. Check the margin and residue at actual odd
  sites, and telescope columns and diagonals down to the
  iterates on short paths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16069_patterns_at_depth/evidence

[[theory/g2_divergence/L16069_patterns_at_depth/_index|..]]

[[theory/g2_divergence/L16069_patterns_at_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16069_patterns_at_depth/evidence/main.py
~~~

Both modes take a few seconds or less using exact integers, the
standard library, and the repository evidence helpers.

For every side from one to four, or through three with `--quick`,
enumerate all pairs of input edges and check that the diagonal
codes cover the full range exactly once. On the first $30$ odd
sites from $27$ and the first $N$ odd sites from $2^{N+2}-1$,
check distinctness. Use $N=512$ or $128$ in quick mode.
For $R=1$ and $D=3(L+1)$, inspect the enlarged rectangle.
Test the sufficient width criterion at excluded positions and
compare each retained square with the edge construction at the
code predicted from the leading bits of the following odd site.
Require every pattern through side two on the longer segment.

For starts from one through $64$, or $16$ in quick mode,
compute the first $17$ odd sites directly. Test the first $16$
row updates and their binary readings. Test all columns with
$q_0<i\le q_{16}$ and constant-sum diagonals with
$q_0\le n<q_{16}$ against the iterates as in Section 4 of the
[proof](../_proof.md). Require both diagonal endpoint cases.

These checks make no assertion about a limit, the linear form
in logarithms, or any unbounded orbit.
