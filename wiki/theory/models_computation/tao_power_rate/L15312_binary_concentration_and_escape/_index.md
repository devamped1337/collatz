---
name: theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape
desc: |
  A fixed odd start escapes exactly when finite sets with
  small relative boundary can keep positive weight in its
  shrinking binary classes. The sets may consist entirely
  of starts whose whole neighborhoods reach one together.
tags: []
sources: []
id: L15312
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, and on positive odds use
  g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x),
  s=8/7, w(x)=x^(-s). For nonempty finite E put m=min E,
  W=sum_E w, mu_E=w on E divided by W, and
  B=sum_x w(x)|1_E(x)-1_E(Sx)| over all positive odds.
  Fix a positive odd b. Write b_i=S^i b, H_i=sum_{j<i} g(b_j),
  a_i=(3^i/2^H_i)^s and C_h(b)=b mod 2^h. For integers
  t>=0 and h>H_t, mu_E(C_h(b)) <= a_t mu_E(C_{h-H_t}(b_t))
  +(B/W+s/(3m))sum_{i<t} a_i. For b eventually periodic
  with p odd steps and D halvings per lap this mass is
  O_b(2^(-s(1-p log_2(3)/D)h)+B/W+1/m) for h>=1.
  S^i b tends to infinity iff some such E_n with m tending to infinity
  and B/W tending to zero have limsup mu_{E_n}(C_n(b))>0,
  equivalently lim_{h to infinity} liminf_n mu_{E_n}(b mod 6^h)>0
  for some such sequence. On escape one may take B/W=O_b(n^(-s))
  and all bit lengths comparable to n. For each fixed positive odd
  x with S^d x=S^j b for some d,j>=0, eventually a single member
  congruent to x mod 6^n has mass tending to q(x)/sum_y q(y)
  over that component, q(y)=(y product_{i>=0}(1+1/(3S^i y)))^(-s).
  For all large n and every z in E_n all integer starts within
  2^n of z are positive, agree in site and odd count at some
  common shortcut date before first hitting one, and first hit one in
  O(n) steps together, per z. For every odd y in [z-2^n,z) outside E_n
  its entire orbit avoids S^i z for 0<=i<n. On the product of odd
  2-adics and 3-adics use the inverse kernel K with branches
  y to (2^g y-1)/3 of weight (3/2^g)^s for g>=1, 2^g y=1 mod 3.
  Any probability fixed by K* restricts on positive odd integers
  to componentwise multiples of q on escapes and zero elsewhere.
  Each normalized component law above is fixed.
  [map: odd return S and shortcut T]
status: proved
tier: 0
depends_on: [L6000, L13804]
created: 2026-12-25T05:53:34Z
updated: 2026-12-25T05:53:40Z
---

# theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_proof|_proof]]: Follow one binary class along its odd orbit. On escape
cut the inverse tree at two light layers, then replace
the root by an affine function of one integer chosen
to make all the neighboring paths meet.

[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/evidence/_index|evidence/]]: Replay two common root replacements and all their
neighboring starts, including a pair with equal clocks
and another pair whose two-unit spacing is lost.

***

**A fixed odd start escapes exactly when it can retain positive
weight at growing binary precision in finite sets of large
integers with small relative boundary.**

## Statement

Write $T(2u)=u$, $T(2u+1)=3u+2$, and let $J_h$ count odd
departures in $h$ shortcut steps. On the positive odds use
$g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$, $s=8/7$, and
$w(x)=x^{-s}$. For a nonempty finite set $E$ of positive odds put
$$
 m=\min E,\quad W=\sum_{x\in E}w(x),\quad
 \mu_E(x)=1_E(x)w(x)/W,\quad
 B=\sum_{x\ {\rm positive\ odd}}w(x)|1_E(x)-1_E(Sx)|.
$$
In particular $B$ counts arrivals from outside as well as exits.

Fix a positive odd $b$, write $C_h(b)$ for its binary class
modulo $2^h$, and put
$$
 b_i=S^i b,\qquad H_i=\sum_{j<i}g(b_j),\qquad
 a_i=(3^i/2^{H_i})^s.
$$
For integers $t\ge0$ and $h>H_t$,
$$
 \mu_E(C_h(b))\le a_t\mu_E(C_{h-H_t}(b_t))
       +\left(\frac BW+\frac{s}{3m}\right)\sum_{i<t}a_i.       \tag{1}
$$
If $b$ has a periodic tail with $p$ odd steps and $D$ halvings
per lap, then for $h\ge1$,
$$
 \mu_E(C_h(b))\ll_b 2^{-c_b h}+B/W+1/m,\qquad
 c_b=s(1-p\log_2(3)/D)>0.                                   \tag{2}
$$

The following are equivalent.

- $S^i b\to\infty$.
- For some sequence $E_n$ with $m\to\infty$ and $B/W\to0$,
  $\limsup_n\mu_{E_n}(C_n(b))>0$.
- For some such sequence,
  $\lim_{h\to\infty}\liminf_n\mu_{E_n}(b\bmod 6^h)>0$.

On escape write $C$ for all positive odds whose orbits meet
that of $b$, allowing different dates. Set
$$
 Q(x)=x\prod_{j\ge0}(1+1/(3S^j x)),\qquad
 q(x)=Q(x)^{-s},\qquad q(A)=\sum_{x\in A}q(x)\quad(A\subseteq C).
$$
One sequence works for both tests with $B/W=O_b(n^{-s})$ and
all bit lengths comparable to $n$. For each fixed $x\in C$,
eventually one member congruent to $x\bmod 6^n$ carries mass
tending to $q(x)/q(C)>0$.

For every $z\in E_n$, all integer starts in $[z-2^n,z+2^n]$
are positive and agree in site and odd count at a common
shortcut date before their simultaneous first visit to one
in $O(n)$ steps. These dates can depend on $z$. For every
odd $y\in[z-2^n,z)$ outside $E_n$, no iterate of $y$ visits
any of $z,Sz,\ldots,S^{n-1}z$. These assertions hold for
all sufficiently large $n$.

On the product of the odd $2$-adics and the $3$-adics, let
$$
 Kf(y)=\sum_{\substack{g\ge1\\2^gy\equiv1\bmod3}}
            (3/2^g)^s f((2^gy-1)/3).
$$
A probability fixed by $K^*$ has zero mass at every eventually
periodic positive odd integer. On each escaping component its
positive integer masses are a common nonnegative multiple of
$q(x)$. Each normalized law $q/q(C)$ is itself fixed.

## What it says

The test needs only one binary class at each size. The construction
gives sets that reproduce the weights of an entire escaping
component, even though every constructed start reaches one.

## What it does not give

The bounds do not force decay of the class mass for an arbitrary
fixed $b$. Periodic tails include any additional cycles, so the
test would still allow those cycles if it excluded all escape.
The description of atoms concerns ordinary positive odd integers.

## What was on file and what is new

**The search behind "new".** The ledger, theory, research, and
library pages were searched on 2026-12-25 for weighted boundary,
two-sided boundary, shrinking binary, positive odd atom, component
weights, and $Q(x)^{-s}$. No external literature search was made.
L14414 copies finite paths from an escaping component into the
basin of one by replacing their common target. L13804 gives
simultaneous first visits for affine families. Here two cuts
in the odd depths control the mass crossing in each direction
while the replacement preserves a specific growing residue class.
L15026 concerns stationary laws of finite random inverse rules
on ternary units. The weights of $K$ need not sum to one.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the finite
estimate and the construction directly. The construction uses
one choice of the free integer for the whole finite set.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum on distinct shortcut paths]],
giving finiteness of $Q$. [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (1) and (3) supply a simultaneous merger with adjusted counts and a first visit to one]]
for the affine family left after the prescribed initial steps.

## How to verify

Check the factors on both sides of a single odd step and the
indices of the two depth cuts. Compare the adjusted count with
the actual odd count separately for each interval. The
[finite replay](evidence/_index.md) tests the lift and this
count conversion on short paths.

## Roadmap

To exclude escape it would suffice to prove that the binary
class mass tends to zero for every fixed $b$ even with the
additional size, boundary, and neighbor conditions above.
