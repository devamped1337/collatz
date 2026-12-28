---
name: theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions
desc: |
  Prescribe a residue class and an exact intermediate odd
  count. The time window shifts with that count. Among lifts
  with the same count, strict visits preserve even rare merger
  probabilities up to vanishing relative error.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L15535
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers use T(2v)=v, T(2v+1)=3v+2 and the odd departure count
  J_i before i. Write theta=log_2 3, gamma=1-theta/2.
  Fix 0<alpha,epsilon<1, real s_1<s_2, and a finite set S of
  odd primes. For large real R and any positive integer y prime
  to 3 put X=Ry, L=log_2 R, l=floor(epsilon L/32). Take any
  integer 1<=q<=R^(1-epsilon) supported on S and nonnegative
  integers j,u with j+u<=delta l for a small absolute delta>0.
  Put t=j+l, N=j+2l. Fix any integer k with |d|<=delta l,
  d=2k-N. Put L'=L-N+theta k. In any class A mod 2^j q count
  alpha X<x<=X reaching y at time H with
  s_1 sqrt(L')<H-N-L'/gamma<s_2 sqrt(L') and
  T^i x>2^((H-i)/16)y for 0<=i<H. Use all z=3^a x+b for
  integers 0<=a<=u, |b|<=2^u. For F also require J_N(x)=k,
  equal (T^t z,a+J_t(z)) and the same strict visit at H for
  all z. For G instead require only a+J_N(z)=k for all z
  in addition to the center's strict visit in the window.
  With P,D of L15534 for A mod 2^j we have uniformly
  F/P ~ G/D ~ M R/(2^j q), M comparable to 1 and independent
  of A,q. Thus 2^j q sqrt(l) F/R is at least c exp(-C E/l)
  with E=(j+u)^2+d^2. For A=0 mod 2^j or j<=u+1 the analogous
  normalized G is at most C exp(-c E/l). With |H-L/gamma|<sqrt L
  and summed over |d|<=sqrt L/16, the two bounds hold omitting
  sqrt(l) and d^2. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14134, L15534]
created: 2026-12-26T11:37:23Z
updated: 2026-12-26T11:55:17Z
---

# theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_proof|_proof]]: Removing a prescribed count changes both the scale and the
image modulus. Compare strict arrivals with the same count
across individual binary classes before summing over mergers.

[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence/_index|evidence/]]: Recover binary lifts in odd image classes. Compare strict
visits on the common suffix with direct tests on ten starts,
for even and odd targets.

***

**At fixed intermediate odd count, the proportion of strict
visitors whose whole family merges is asymptotic to the
corresponding proportion of binary continuations.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
let $J_s(z)$ count the odd $T^i z$ for $0\le i<s$. Say that
$z$ visits $y$ strictly at $H$ if
$$
 T^H z=y,\qquad T^i z>2^{(H-i)/16}y\qquad(0\le i<H).
$$
This is a first visit. Write $\log=\log_2$, $\theta=\log 3$,
and $\gamma=1-\theta/2$. Assume the finite-place rational
Subspace Theorem.

Fix $0<\alpha,\epsilon<1$, real $s_1<s_2$, and a finite set
$S$ of odd primes. Let $R$ be sufficiently large, $y$ any
positive integer prime to three, and $q\le R^{1-\epsilon}$
any positive integer with all prime factors in $S$. Put
$$
 X=Ry,\qquad L=\log R,\qquad \ell=\lfloor\epsilon L/32\rfloor.
$$
Take nonnegative integers $j,u$ and an integer $k$. Set
$$
 t=j+\ell,\quad N=j+2\ell,\quad d=2k-N,\quad
 E=(j+u)^2+d^2,\quad L'=L-N+\theta k.
$$
Require $j+u\le\delta\ell$ and $|d|\le\delta\ell$ for a
sufficiently small absolute $\delta>0$. Fix any class
$A\bmod 2^j q$. Both counts below are of centers $x$ with
$$
 \alpha X<x\le X,\qquad x\equiv A\pmod{2^j q}
$$
visiting $y$ strictly at an integer $H$ in the window
$$
 s_1\sqrt{L'}<H-\frac{L+\theta d/2}{\gamma}<s_2\sqrt{L'} .
                                                               \tag{1}
$$
Use the tracks $z=3^a x+b$ for integers $0\le a\le u$ and
$|b|\le2^u$.

* For $F$, require $J_N(x)=k$, equality of $(T^t z,a+J_t(z))$
  over the tracks, and a strict visit to $y$ at $H$ by every
  track. The adjusted counts $a+J_H(z)$ then agree.
* For $G$, impose only the extra requirement $a+J_N(z)=k$
  for every track. Only the center has to visit $y$.

Use the binary probabilities $P,D$ of
[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534]]
at $r=A\bmod 2^j$. They respectively test merger by $t$
with $J_N(x)=k$, and equality of all adjusted counts to
$k$ at $N$, among the $2^{N-j}$ binary continuations.
Uniformly in all the varying data,
$$
 \frac{F}{P}\sim\frac{G}{D}\sim M\frac{R}{2^j q},
          \qquad M\asymp1 .                                   \tag{2}
$$
The same $M$ works for every $A,q$ at given $R,y,N,k$
and fixed data. The [proof](_proof.md) gives its formula.
In particular there are positive $c,C$ such that
$$
 c\exp(-CE/\ell)
 \le\frac{2^j q\sqrt\ell}{R}F
 \le\frac{2^j q\sqrt\ell}{R}G .
$$
When $A\equiv0\bmod 2^j$ or $j\le u+1$ the last quantity
is at most $C\exp(-cE/\ell)$.

Replace (1) by $|H-L/\gamma|<\sqrt L$ and sum over $k$
with $|2k-N|\le\sqrt L/16$. For the resulting $F_*,G_*$,
$$
 c\exp(-C(j+u)^2/\ell)
 \le\frac{2^j q}{R}F_*
 \le\frac{2^j q}{R}G_* ,
$$
again with upper bound $C\exp(-c(j+u)^2/\ell)$ on the
last quantity when $A\equiv0\bmod 2^j$ or $j\le u+1$.
Constants and thresholds may depend on the fixed data.

## What it says

The intermediate count can differ from $N/2$ by a fixed
small fraction of $L$. The center of the window then moves by
order $L$. The relative estimate survives even if the binary
condition has probability exponentially small in $L$.

In particular for each $0<\eta<1$ there are $c,\rho>0$
such that for all sufficiently large real $R$ and every
positive $y$ prime to three there are at least $cR^{1-\eta}$
**disjoint** blocks of $\lfloor R^\rho\rfloor$ consecutive
starts in $(Ry/2,Ry]$ with left endpoints at most $3Ry/4$.
Within a block all starts make the same strict first visit
to $y$ in $O(\log R)$ steps with equal odd counts.

## What it does not give

The class and size conditions apply to the center. The other
tracks may be outside the interval. The date can vary with
the center. The upper bound retains the adjusted count tests
at $N$ even when the merger test is dropped. The argument
does not give an effective threshold or bound the gaps
between successive blocks.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]
gives affine families visiting odd targets together, and
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
gives long intervals with few failures at fixed clocks.
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (2), (7), and (9)]]
works also for signed offsets, with a smaller range of
moduli and a central intermediate count.
[[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_index|L15017]]
shifts the time window for a single path after removing
prescribed bits. Here (2) compares the simultaneous tests
at a prescribed, possibly linearly displaced count, up to
$q=R^{1-\epsilon}$ on fixed prime support.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for simultaneous
first visits, strict arrivals, affine families, prescribed
bits and classes, adjusted counts, $3^a x+b$, and linear
imbalance. The comparison also covers the paper's sections
on prescribed classes. No outside literature search was run.

## Standing

Recorded by Plasma AI at tier 0. An Astra writer's working
argument applied a prescribed-class visit estimate to a
single balanced progression. A separate Astra reader,
independent of that writer and the card author, read the
whole block argument and checked the extension to a fixed
intermediate count, including the upper bound without a
site test. The card author derived both bounds and the
relative comparison (2). The paper's estimates below are
used as stated. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534]]
supplies the binary tests and their estimates at tier 0.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
supplies the tier-0 lower bound at binary depth zero on
the remaining path. The upper bound and relative comparison
use *Strict arrivals in a prescribed class* in
`paper/parts/p04_backward_tree/strict_arrivals.tex` and the
bounded mass in *The offset measure* in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Both class estimates use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over the rationals with fixed dimension and places at
infinity, two, three, and the primes of $S$. The library
checked its statement. The proofs of the inputs are not
rederived here.

## How to verify

Check the margin after the image modulus acquires $3^k$,
the height test on every track through $N$, and the size of
the sum of absolute errors before selecting classes in the
[proof](_proof.md). The
[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence/_index|integer tests]]
check the lift and strict arrivals on finite examples.

## Roadmap

The estimates hold at the stated standing. They leave the
visits of any prescribed individual center undecided.
