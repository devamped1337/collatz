---
name: theory/g2_divergence/L16189_sum_over_initial_rays
desc: |
  Positive variation bounds sums on escaping components before
  selecting a path. A descent check through three times 2^33
  suffices for a joint first-power bound with cycles and a
  signed bound on finite segments with fractional weights.
tags: []
sources: []
id: L16189
statement: |
  Let T(2v)=v, T(2v+1)=3v+2 on positive integers, x_i=T^i x,
  y_j the successive odd sites from x. Escape means x_i tends
  to infinity. Group escaping starts by intersecting futures
  into components B. Count each primitive cycle C other than
  {1,2} once, with length S_C, odd count p_C and sites in the
  union Z of these cycles. Put lg=log_2, c(x)=lg(1+1/(3x)),
  alpha=0.94045 and gamma=0.9405.
  (a) For real s>alpha, Y>=1 put a(x)=x^(-s) min(1,(x/Y)^(s-1/2)),
  Q(x)=sum_(i>=0) a(x_i)/(i+1)^2. Then sum over all x>=1 of
  [a(x)+Q(x)-Q(Tx)]_+ is O_s(Y^(alpha-s)). The same bound holds
  for sum_B sup_(x in B) sum_(i:x_i>=Y) x_i^(-s) plus
  sum_(z in Z,z>=Y) z^(-s). For X>=1, sum_B sup_(x in B)
  #{i:x_i<=X} plus #{z in Z:z<=X} is O(X^alpha). The gamma
  powers of the component suprema of total odd c and of the
  cycle totals are summable. In each escaping component odd
  units (3 does not divide x) have positive lower density, so
  their raw c^s sum for s>0 converges exactly for s>1.
  (b) Set M=3*2^33, n=floor(lg(x/3)), h=(20,n-9,n,
  max(n,min(n+9,155))), w=(3000,3000,6100,14500), f(x)=1/(3x ln 2),
  P(x)=(3/193599) sum_j w_j (f(x)+sum_(0<=i<h_j) f(x_i)) for x>=M,
  V(x)=[x odd] f(x)+P(x)-P(Tx). Over units x with x_i>=M
  through i=1+max h, sum [V(x)]_+ < 0.275038819861.
  This bounds the weighted sum of positive parts of segment
  totals of V on such departures with nonnegative weights
  totaling at most one per departure label including repeats.
  (c) Every start through M reaches one. The sum of [V(x)]_+
  on all escaping units plus sum of f over odd sites of Z is
  < 0.275038819861. Also sum_B sup_(x in B) sum_j c(y_j)
  plus sum_C (S_C-p_C lg 3) is < 0.275038819861, with starts
  unrestricted within B. Each S_C=ceil(p_C lg 3).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16188]
created: 2026-12-27T11:50:16Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16189_sum_over_initial_rays

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16189_sum_over_initial_rays/_proof|_proof]]: Positive parts of differences pay for each shared future once. A
delayed residue estimate gives positive density for the whole
component. Four moving sums and a finite descent certificate bound the
first power, including the entry and terminal terms.

[[theory/g2_divergence/L16189_sum_over_initial_rays/evidence/_index|evidence/]]: Check descent, period floors and the first power budget.

***

**The positive variation on every escaping branch can be
summed before selecting a path in each component. The resulting
bound also pays for one lap of every extra cycle.**

## Statement

On positive integers take $T(2v)=v$, $T(2v+1)=3v+2$ and
$x_i=T^i x$. Let $y_j$ be the odd sites in order, indexed from
zero. A unit is prime to three. Escape means $x_i\to\infty$.
Group escaping starts into components $B$ by intersection of
their futures, allowing different dates. Count each primitive
cycle $C$ other than $\{1,2\}$ once up to rotation. Write
$S_C,p_C$ for its shortcut length and odd count and $Z$ for
the union of all these cycles. Put
$$
 \lg=\log_2,\quad c(x)=\lg(1+1/(3x)),\quad
 \alpha=0.94045,\quad\gamma=0.9405,\quad [v]_+=\max(v,0).
$$

**(a) Power sums.** For real $s>\alpha$, $Y\ge1$ let
$$
 a(x)=x^{-s}\min(1,(x/Y)^{s-1/2}),\qquad
 Q(x)=\sum_{i\ge0}\frac{a(x_i)}{(i+1)^2}.
$$
Then
$$
 \sum_{x\ge1}[a(x)+Q(x)-Q(Tx)]_+\ll_s Y^{\alpha-s},
$$
$$
 \sum_B\sup_{x\in B}\sum_{i:x_i\ge Y}x_i^{-s}
 +\sum_{z\in Z,\ z\ge Y}z^{-s}\ll_s Y^{\alpha-s}.
$$
For $X\ge1$,
$$
 \sum_B\sup_{x\in B}\#\{i:x_i\le X\}
 +\#(Z\cap[1,X])\ll X^\alpha.
$$
Writing $A_B=\sup_{x\in B}\sum_{j\ge0}c(y_j)$ and
$A_C=\sum_{z\in C,\ z\text{ odd}}c(z)=S_C-p_C\lg3$, we have
$\sum_B A_B^\gamma+\sum_C A_C^\gamma<\infty$.
In each escaping component the odd units have positive lower
natural density among positive integers. For $s>0$ the sum of
$c(x)^s$ over those units converges exactly for $s>1$.

**(b) Finite segments.** Let $M=3\cdot2^{33}$. At $x\ge M$ put
$$
 \begin{aligned}
 n&=\lfloor\lg(x/3)\rfloor,\quad f(x)=1/(3x\ln 2),\\
 h&=(20,n-9,n,\max(n,\min(n+9,155))),\\
 w&=(3000,3000,6100,14500),\\
 P(x)&=\frac3{193599}\sum_{j=0}^3 w_j
 \left(f(x)+\sum_{0\le i<h_j} f(x_i)\right).
 \end{aligned}
$$
Let $\mathcal U$ consist of units $x$ with $x_i\ge M$ for
$0\le i\le1+\max_j h_j$, using $h$ at $x$. Put
$V(x)={\bf1}_{x\text{ odd}}f(x)+P(x)-P(Tx)$. Then
$$
 \sum_{x\in\mathcal U}[V(x)]_+<0.275038819861.
$$
For finite trajectory segments $e$ of lengths $l_e\ge1$ with all
departures $x_{e,i}$ in $\mathcal U$, let $\lambda_e\ge0$ and
require $\sum_e\lambda_e\#\{0\le i<l_e:x_{e,i}=x\}\le1$ for
every label $x$. Then
$$
 \sum_e\lambda_e\left[
 \sum_{0\le i<l_e,\ x_{e,i}\text{ odd}}f(x_{e,i})
 +P(x_{e,0})-P(x_{e,l_e})\right]_+
 <0.275038819861.
$$

**(c) Infinite paths and cycles.** All starts through $M$
reach one. The joint estimates are
$$
 \sum_B\sum_{x\in B,\ 3\nmid x}[V(x)]_+
 +\sum_{z\in Z,\ z\text{ odd}}f(z)<0.275038819861,
$$
$$
 \sum_B A_B+\sum_C A_C<0.275038819861.
$$
Here $A_B$ allows every start in $B$, including multiples of
three. Each $S_C=\lceil p_C\lg3\rceil$.

## What it says

A shared future contributes once to the positive variation.
A finite segment keeps both endpoint terms. On escape the
terminal term tends to zero. After initial halvings there can
be one odd nonunit, and the potential at the next odd unit
covers its contribution.

## What it does not give

The numerical bound applies at the first power. The smaller
power $\gamma$ has a qualitative summability result only.
A raw sum over every odd unit of an escaping component would
already diverge at the first power.

## What was on file and what is new

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
gives the stronger combined bound $B(h)/\ln2<0.136923$ with
descent below $2^{40}$. Part (b) gives an independent route at
a lower verification floor and bounds positive parts on finite
segments, including fractional use. A supremum over one path
alone need not bound the sum of positive variations.
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
also permits stronger qualitative exponents with its additional
inputs. Positive variation forces a polynomial lower bound on
the multiplier through any fixed multiple of the bit length.
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327(a)]]
and [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
already supply visitors. The proof includes a direct count to
explain the divergence assertion.

## Standing

Proved, tier 0. The working notes on open sums and merging
branches give the potential estimates, inverse counts and
finite descent calculation. A GPT-6.3 Astra reader independent
of the source and card writers examined the source argument
and the sieve and window algorithms, taking their finite totals
as supplied. This reading covers the source only.

**Dependency roles.**
[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_index|L16188]]
supplies the affine identities, parity bijection and local
multiplier count before injectivity. The [proof](_proof.md)
uses the count on all branches at once.

## How to verify

Check the signs at both ends of the segment, the unit condition
and the contribution of the first odd nonunit. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16189_sum_over_initial_rays/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover the descent
sieve, period floor, 1,460 window pairs and five contributions
to the numerical bound. Allow several minutes for the full
calculation. The infinite tail requires the proof.

## Roadmap

[[theory/g2_divergence/L16190_carry_words_and_one_window/_index|L16190]]
uses (c) to force bits on an escaping path. The bound permits
positive contributions from extra cycles or escaping components.
