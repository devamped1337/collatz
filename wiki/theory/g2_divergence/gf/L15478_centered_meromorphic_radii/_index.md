---
name: theory/g2_divergence/gf/L15478_centered_meromorphic_radii
desc: |
  On a nonrepeating integer orbit, each nonzero fixed window of
  states has centered meromorphic radius one at every finite prime.
  This holds on both full clocks and at odd returns. The centered
  radius products for the states and two prefix series are at most
  one. This gives no exclusion of escape.
tags: []
sources: []
id: L15478
statement: |
  For a power series over C or C_p let M be the supremal radius
  of a centered open disc on which the germ is meromorphic. Over
  C_p this means a quotient of two convergent power series, with
  |p|_p=1/p. Let a>=3 and k be odd integers. On even integers
  divide by two, on odd v take (av+k)/2^e, e=0 or 1. Suppose the
  integer orbit never repeats. From its first odd m=y_0 put
  g_n=v_2(a y_n+k), y_(n+1)=(a y_n+k)/2^g_n, H_n=sum_(i<n)g_i,
  l=liminf H_n/n, u=limsup H_n/n. Then 1<=l<=u<=log_2 a.
  (a) Let v_n be the states on either full clock or the odd y_n.
  For any nonzero polynomial P in the forward shift S with fixed
  C_p coefficients, |(P(S)v)_n|_p >= c n^(-A) infinitely often
  for some c>0, A=2 for odd returns at odd p and A=1 otherwise.
  The series with these window coefficients has convergence
  radius and M equal to 1 at p. Over C, every nonzero fixed
  complex window has convergence radius and M equal to
  (2^l/a)^(1/(l+1-e)) on the full clock and 2^l/a at odd returns,
  with the circle a natural boundary.
  (b) For integer q>=2 and nondecreasing nonnegative integers
  J_n=O(n) whose increments are not eventually periodic, put
  L=liminf J_n/n, U=limsup J_n/n. The series sum q^(J_n) z^n has
  convergence radius and M equal to q^(-U) over C, with natural
  boundary, and |q|_p^(-L) at p.
  (c) For A(z)=sum 2^H_n z^n, C(z)=sum 2^H_n y_n z^n, both M
  equal 2^(-u) over C, 2^l at 2, and 1 at odd primes. These are
  the convergence radii too except that C has complex convergence
  radius 1/a. In Q_2, m+k A(1/a)/a=0. For a=3,k=1,m>0 this
  expression is finite and positive in R. All series start at
  n=0. [map: odd affine integer maps, both clocks and odd returns]
status: proved
tier: 0
depends_on: [L13865]
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15478_centered_meromorphic_radii

[[theory/g2_divergence/gf/_index|..]]

[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_proof|_proof]]: Small windows force an analytic branch prescription on
progressions. Two departures from the prescription on one
class are too far apart for the permitted lengths of runs.

[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence/_index|evidence/]]: Exact checks of affine periods on all three clocks, prescribed
runs from integer starts, and valuations of powers over six primes.

[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/interpolation|interpolation]]: A small finite window gives a recurrence up to an error of
the same size. Its dominant terms interpolate on progressions.
A polynomial clears the poles of a larger centered disc.

[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/prefixes|prefixes]]: Powers with increasing exponents of bounded average increment
have exact centered meromorphic radii when the increments
fail to be eventually periodic. Zero increments are allowed.

***

**A fixed nonzero linear combination of successive states on
a nonrepeating orbit cannot have a centered meromorphic disc beyond
radius one at any finite prime.**

## Statement

Fix odd integers $a\ge3$ and $k$ and $\epsilon\in\{0,1\}$. Consider
the full map $v\mapsto v/2$ on even integers and
$v\mapsto(av+k)/2^\epsilon$ on odd integers. Suppose an integer orbit
never repeats. From the first odd state $y_0=m$, write
$$
 g_n=v_2(ay_n+k),\qquad y_{n+1}=(ay_n+k)/2^{g_n},\qquad
 H_n=\sum_{i<n}g_i,\qquad l=\liminf H_n/n,\qquad u=\limsup H_n/n .
$$
Then $1\le l\le u\le\log_2 a$.

Use $M$ for the supremum of the radii of centered open discs on which
a series extends meromorphically. At a prime $p$ this means an extension
as a quotient of power series converging on that disc over $\mathbb C_p$,
with $|p|_p=p^{-1}$.

**(a) States.** Let $v_n$ denote the full orbit on either clock or
the odd returns $y_n$. For fixed coefficients in the field at hand,
not all zero, put $b_n=\sum_{j=0}^d c_jv_{n+j}$. At each finite prime
there is $c>0$ with
$$
 |b_n|_p\ge c n^{-A}\quad\text{infinitely often},\qquad
 A=\begin{cases}
 2&\text{on the odd clock for odd }p,\\
 1&\text{otherwise}.
 \end{cases}
$$
The constant can depend on the map, orbit, clock, prime, and window.
The series $\sum b_n z^n$ has convergence radius and $M$ both one
at $p$. Over $\mathbb C$ its circle of convergence is a natural
boundary. Its radius and $M$ are both $(2^l/a)^{1/(l+1-\epsilon)}$
for the full map and $2^l/a$ on the odd clock.

**(b) Prefixes.** Let $q\ge2$ be an integer and $J_n$ nondecreasing
nonnegative integers with $J_n=O(n)$ and increments that are not
eventually periodic. Let $L,U$ be the lower and upper limits of
$J_n/n$. For $\sum q^{J_n}z^n$ the convergence radius and $M$ are
both $q^{-U}$ over $\mathbb C$, with a natural boundary, and both
$|q|_p^{-L}$ at $p$.

**(c) Odd sites and accumulated halvings.** Put
$$
 A(z)=\sum_{n\ge0}2^{H_n}z^n,\qquad
 C(z)=\sum_{n\ge0}2^{H_n}y_n z^n .
$$
Their common $M$ is $2^{-u}$ over $\mathbb C$, $2^l$ at 2, and
one at every odd prime. These also give the convergence radii with
one exception. The complex convergence radius of $C$ is $1/a$.
In $\mathbb Q_2$ we have $m+kA(1/a)/a=0$. When $a=3$, $k=1$, and
$m>0$, this same expression is finite and positive in $\mathbb R$.

## What it says

For a fixed rational window the product of the centered meromorphic
radii across all places is at most one. For $A$ and $C$ this product
is exactly $2^{l-u}$. Consequently the strict product inequality in
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|the proposed use of the Borel–Dwork criterion]]
fails on these series. In particular a fixed nonzero integer window
cannot have strictly positive lower asymptotic valuation per step
at any odd prime. This also holds when $a=5$ and $k=1$.

## What it does not give

These obstructions exclude neither escape nor additional cycles.
They concern centered discs. They give no conclusion about extending
to individual residue discs, other analytic domains, or arbitrary
transforms preserving rationality.

## What was on file and what is new

[[theory/g2_divergence/gf/L180_pinning_package/_index|L180]]
gives convergence radii at 2 for integer windows and at odd primes
away from $k$ for the canonical window $2v_{n+1}-v_n$ on full
clocks. Its recurring-unit assertion about states has a restriction
$p\nmid k$. Bounded valuation infinitely often suffices here, even
for $p\mid k$.
[[theory/models_computation/fixed_source_rigidity/L11324_finite_alphabet_overconvergence/_index|L11324's polynomial clearing criterion]]
assumes a finite alphabet. The present coefficients can have unbounded
height. The finite-prime conclusion covers all fixed windows and
allows poles.

[[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_index|L14153]]
treats the complex boundary on the positive shortcut clock. The
paper treats all three clocks. Its closing remark in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`
describes Theorems 1 and 3 of rStation preprint 369 on complex
continuation. That comparison is secondhand.

**The search behind “new”.** The search on 2026-12-26 covered
the ledger, theory, research, and library pages for meromorphic
continuation, Borel–Dwork, polynomial clearing, finite alphabets,
valuation growth, natural boundaries, and the windows in L180.
It found the comparisons above. No outside literature search or
priority claim is made.

## Standing

Proved, tier 0. An Astra writer supplied the positive $3x+1$
argument using interpolation of polar terms. A second Astra reader
read the whole argument and supplied the quantitative shift
argument and the comparison of two discrepancies. The card's
Astra author read the original argument and the reader's extension,
derived the proof here for signed integer orbits, and generalized
the prefix argument to arbitrary integer bases and zero increments.
The reader and card author both obtained the extension in $a,k$.
No independence of the reader from either author is claimed.
These readings confer no verification tier.

**Dependency roles.** The complex arguments use the statements
`thm_natural_boundary` and `lem_boundary_transfer` in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`.
The first gives the three state boundaries with the parameters
above. The second applies in (b) with $k_0=q$, $\alpha=q^U$,
$\tau=1$, and $m_n=J_{n+1}-J_n$. Both statements were read and
used without rederiving the paper's proofs.
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|L13865]]
supplies the summability argument in (7) of its proof for the real
value in (c). The counting argument is also derived in §6 here.
The prime-by-prime argument uses none of these inputs.

## How to verify

Check [the growth and run bounds](_proof.md) and the two kinds
of small errors in [the interpolation proof](interpolation.md).
At a discrepancy check separately the loss at odd primes on the
odd clock. Choose the multiplicative interval only after the
period is fixed. For [prefixes](prefixes.md) check that
monotonicity transfers a lower norm bound to earlier indices.

Run the [finite checks](evidence/_index.md) from the repository root.

```sh
uv run --no-sync python wiki/theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence/main.py
```

## Roadmap

The centered-disc and fixed-window assertions are proved at author
scope. The
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|discussion of the interval of ratios]]
also gives a counterexample for that separate test.
