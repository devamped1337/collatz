---
name: theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima
desc: |
  A bound on the odd count moment over initial intervals
  forces a small least element in every invariant set for
  positive odd offsets prime to three. For 3x+5 the basins
  of two cycles violate the bound at tilt 17/16, horizon
  6h and allowance 1/256.
tags: []
sources: []
id: L16141
statement: |
  For positive odd d use T_d on nonnegative integers, with
  even step x/2 and odd step (3x+d)/2. Let J_q(x) count odd
  departures before time q. For real L>1, z>1 and integers
  h>=1 put q=floor(Lh), lambda=(1+z)/2, and
  R_d(h)=sum_(0<=x<2^h) z^J_q(x) / (2^h lambda^q).
  (a) Let B be a nonempty set of positive integers closed
  under T_d, with b=min B and beta=log2(3+d/b). Put
  Delta=(L-1)log2(z)/beta-L log2(lambda). If B has positive
  upper natural density, R_d(h)>=a 2^(Delta h) for some a>0
  and infinitely many h. Positive lower natural density gives
  this for all large h. The latter conclusion holds for every
  such B with x in B iff T_d(x) in B for all positive x, when
  d is prime to three, by L14710(c).
  (b) If R_d(h)<=C h^C 2^(eps h) for some C>0, eps>=0 and
  all large h, then eps>=Delta for every B of (a) with positive
  upper natural density. If F=(L-1)log2(z)/(eps+L log2(lambda))
  exceeds log2(3), then b<=d/(2^F-3). At z=17/16, L=6,
  eps=1/256 this implies b<72d/5.
  (c) For d=5 the cycles with least sites 187 and 347 have
  least positive starts reaching them 123 and 171 respectively.
  At z=17/16, L=6, R_5(h)>=a 2^(h/144) for some a>0 and all
  large h. The proposed upper bound with eps=1/256 fails.
  [map: shortcut T_d]
status: proved
tier: 0
depends_on: [L14710]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/_proof|_proof]]: Multiply the one-step bounds above a given floor and
count starts there by density. Find the least positive
starts in two basins by checking through 171.

[[theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence/_index|evidence/]]: Exact first repeats through start 171 and integer power
comparisons give the finite proof at offset five. Check
the product inequality on paths staying above each floor.

***

**For $3x+5$ the odd count moment over the first $2^h$
starts grows faster than the allowance $2^{h/256}$ at
tilt $17/16$ and time $6h$. The least positive start in
a single cycle basin gives the obstruction.**

## Statement

For a positive odd integer $d$ let $T_d$ halve even integers
and send odd $x$ to $(3x+d)/2$. On nonnegative integers let
$J_q(x)$ count odd terms among $T_d^j x$ for $0\le j<q$.
Fix real $L>1$ and $z>1$. For integers $h\ge1$ put
$$
 q=\lfloor Lh\rfloor,\qquad \lambda=(1+z)/2,\qquad
 R_d(h)=\frac{1}{2^h\lambda^q}\sum_{0\le x<2^h} z^{J_q(x)}.
$$

**(a) Lower bound.** Let $B$ be a nonempty set of positive
integers with $T_d(B)\subseteq B$. Write
$$
 b=\min B,\qquad \beta=\log_2(3+d/b),\qquad
 \Delta=\frac{L-1}{\beta}\log_2 z-L\log_2\lambda .
$$
If $B$ has positive upper natural density, some $a>0$ gives
$$
 R_d(h)\ge a\,2^{\Delta h}
$$
for infinitely many $h$. Positive lower natural density gives
this for all sufficiently large $h$. This latter conclusion
holds whenever $3\nmid d$ and $B$ is invariant, meaning
$x\in B\iff T_dx\in B$ for every positive $x$.

**(b) Necessary condition.** Suppose some $C>0$ and
$\varepsilon\ge0$ satisfy
$$
 R_d(h)\le C h^C 2^{\varepsilon h}
 \qquad\text{for all sufficiently large }h.
$$
Then $\varepsilon\ge\Delta$ for every $B$ of (a) with
positive upper natural density. In particular
$$
 F=\frac{(L-1)\log_2 z}{\varepsilon+L\log_2\lambda}
 >\log_2 3
 \quad\Longrightarrow\quad b\le\frac{d}{2^F-3}.
$$
For $(z,L,\varepsilon)=(17/16,6,1/256)$ this forces
$b<72d/5$.

**(c) Offset five.** For $T_5$ the cycles with least sites
$187$ and $347$ have least positive starts reaching them
$123$ and $171$, respectively. At $z=17/16$ and $L=6$,
some $a>0$ gives
$$
 R_5(h)\ge a\,2^{h/144}
 \qquad\text{for all sufficiently large }h.
$$
In particular the bound in (b) with $\varepsilon=1/256$ fails.

## What it says

The normalizing factor is the mass for independent fair
parities. If a positive fraction of the starts stay above
a common floor $b$, then they need many odd steps to do so.
A larger floor gives a stronger lower bound for the moment.
For $d=5$ both basins give floors exceeding $72$.

## What it does not give

This gives no upper bound on the moment and no decision at
$d=1$. Knowing the least site on a cycle alone does not
supply the floor for every start reaching it. The assertion
about the two basins allows other cycles and divergent starts.

## What was on file and what is new

[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538(b)]]
uses the same parameters as a sufficient condition at $d=1$.
Its part (c) obstructs bounds uniform over translated windows.
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710(c)]]
already gives positive densities for both $T_5$ basins. Here
the bound depends on the least element of a forward closed
set at arbitrary positive odd offset. At offset five this
disproves the estimate on the initial interval itself.

## Standing

Proved at tier 0 on the input below. A working argument and
a separate reader's report concerned the least element bound
and its application assuming positivity of the basin densities.
The GPT-6 card author read both, derived the lower bound,
applied L14710(c), and recomputed the basin minima. The source
reader's model and independence from the source author are
unspecified. The source reading does not verify this card.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710(c)]]
supplies positive density for invariant sets at positive odd
offsets prime to three. The estimates for sets of given
density and the finite basin computations use no input claims.

## How to verify

Check the floor at every step in Section 1 of the
[proof](_proof.md) and the extension to signed starts.
The [[theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence/_index|integer checks]]
reproduce the basin table and compare powers for both
numerical bounds.

## Roadmap

For other positive odd offsets prime to three the same test
applies as soon as a basin with sufficiently large least
positive element is known.
