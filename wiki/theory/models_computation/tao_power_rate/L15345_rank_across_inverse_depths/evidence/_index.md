---
name: theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence
desc: |
  Rational margins for the volume and divisibility estimates,
  exact choices at target 127, finite boundaries for the height
  and for removing the label constraint.
tags: []
sources: []
created: 2026-12-26T03:30:33Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence

[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_index|..]]

[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/main.py
```
The full run takes a few seconds or less using integers,
rational numbers and the repository environment. The quick
option shortens the all-ones family to six steps. The
full run has 131 checks and the quick run 113.

The constants in the [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_proof|proof]] use $1.584<\theta<1.585$,
$\log(5/3)<.737$, $\log(5/2)<1.322$ and the derivative bounds
of Section 6. For a logarithm reduce the argument to $x$ in
$[1,2]$ by powers of two. With $z=(x-1)/(x+1)$ take
$2\sum_{i=1,3,\ldots,23} z^i/i$ as a lower bound for $\ln x$
and add $2z^{25}/(25(1-z^2))$ for an upper bound, by summing
a geometric tail. Divide the appropriate endpoints by those
for $\ln 2$. All these comparisons and the margins in the
proof use exact fractions.

Three additional controls run in both modes.

* The 225 projection examples compare the minimum from the
  bordered Gram matrix with the ratio of squared volumes in
  Section 4 and test the upper bound. The list of five
  polynomials includes a constant and two with zero constant.
* The 144 derivative matrices take degrees and numbers of
  shifts from one through six and four radii. Their squared
  volumes agree with the complementary shift volumes and,
  at radius one, the binomial product.
* The sharp outgoing family takes even $R$ from four through
  22. The program constructs the dyadic past, checks every
  relation row and computes the determinant of order $R$.

At target $127$, found in a small search for a mixed rank
drop, the cost winners and their durations are
$$
 (127,0),(169,2),(901,6),(1201,8),(1601,10),(1067,11),
 (2845,14),(3793,16).
$$
For shortest arrivals with the specified tie rule replace
depths two, three, six and seven respectively by
$(451,5),(601,7),(1423,13),(1897,15)$. The program recomputes
both lists by enumerating the last gaps at every stage.
A shortest path has duration at most $4d$. The inverse
offset $y-3^d2^{-H_d(x)}x$ is at most $(3/2)^d-1$, by
summing the reversed affine identity. A last gap $g$ gives
$2^{-g}(1+3M)$ from the parent offset $M$. For $g>d+4$ this
is less than $1/16$, beaten by a unit gap at most four. The
larger of $3d+1$ and $d+4$ thus suffices for both comparisons.

The mixed list gives $512F=(256,-64,80,8,8,2,1)$ with kernel
vector $(0,-1,-2,12)$ and nonzero leading three-square minor.
The program checks all splits of the all-ones example through
length 24 and lifts the free first gap through depth eight
at each of three terminals. These are examples. The uniform
claims, limits and recurrence implications require the proof.
