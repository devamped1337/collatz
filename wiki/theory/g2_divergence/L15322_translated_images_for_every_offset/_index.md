---
name: theory/g2_divergence/L15322_translated_images_for_every_offset
desc: |
  On each class modulo |q| the state of the odd rule (3x+q)/2
  at a fixed date relabels the state of the shortcut map. So
  the image count of L15072 holds for every odd q prime to 3,
  with the same exponent, and so does the residue sum of T1.
  Nothing transfers beyond the date of the relabeling.
tags: []
sources: []
id: L15322
statement: |
  Let q be an odd integer prime to 3, of either sign, T_q(x)=x/2
  for even x and (3x+q)/2 for odd x on the integers, T=T_1, and
  J_p the number of odd departures in p steps. (a) Fix p>=0, a
  residue r mod |q| and integers c,h with qc=r+2^p h. For x=r+qn
  put X=n+c. Then T_q^i x=q T^i X-3^(J_i(X)) 2^(p-i) h for
  0<=i<=p, with equal parities for i<p, so (T_q^p x,J_p(x)) is
  (qY-3^j h,j) for (Y,j)=(T^p X,J_p(X)). For r=0 take c=h=0;
  then T_q^i(qX)=q T^i X for all i. (b) Let I_q(k,m) be the
  largest number of pairs (T_q^(km)x,J_(km)(x)) over
  b<x<=b+2^m. Then I_q(k,m)<=|q| I_1(k,m), and with
  e=ceil(log_2|q|), I_1(k,m)<=I_q(k-1,m+e) for k>=2,
  m>=(k-1)e. So inf_k limsup_m m^(-1) log_2 I_q(k,m) is the
  same for all q. By L15072, which uses the finite-place
  rational Subspace Theorem and the integer checks of L14098,
  it is below 0.906311: one k and one s<0.906311 give
  I_q(k,m)<=2^(sm) for every q and m>=m_0(q). (c) For D
  consecutive integers x, t>=1, a class a mod 3, B>0 and G of
  l1 norm at most one, the sum of (3[x=a mod 3]-1)G(T_q^t x,J_t(x))
  has norm <<_B D t^(-B)+|q| 2^t, using T1.
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L15072]
created: 2026-12-25T23:18:13Z
updated: 2026-12-26T10:13:31Z
---

# theory/g2_divergence/L15322_translated_images_for_every_offset

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15322_translated_images_for_every_offset/_proof|_proof]]: Induct on the date to move a class of T_q onto consecutive
integers under T. Count images class by class, and compare
back through the multiples of q, which follow T forever.

[[theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/_index|evidence/]]: Exact integer tests of the class translation on random and
exhaustive cases, the case of multiples of q, and the finite
comparisons behind the two image inequalities.

***

**On one class modulo $|q|$ the odd rule $(3x+q)/2$ is the
shortcut map in other coordinates up to any fixed date. Counts
of states over intervals of consecutive integers therefore hold
for every such rule with the same exponent.**

## Statement

Let $q$ be an odd integer prime to $3$, of either sign. On the
integers put $T_q(x)=x/2$ for even $x$ and $T_q(x)=(3x+q)/2$ for
odd $x$, and write $T=T_1$. For a start $x$ and $p\ge0$ let
$J_p(x)$ be the number of odd sites among the first $p$ sites
of its orbit under the map in question. The map fixes $0$ and
sends no other integer to $0$.

**(a) Class translation.** Fix $p\ge0$, a residue $r$ modulo
$|q|$, and integers $c,h$ with $qc=r+2^ph$. For $x=r+qn$ put
$X=n+c$, so that $x=qX-2^ph$. Then for $0\le i\le p$
$$
 T_q^ix=q\,T^iX-3^{J_i(X)}2^{p-i}h ,
$$
and $T_q^ix\equiv T^iX\pmod 2$ for $i<p$. Hence $J_p(x)=J_p(X)$
and
$$
 (T_q^px,J_p(x))=\Phi(T^pX,J_p(X)),\qquad
 \Phi(Y,j)=(qY-3^jh,\,j),
$$
where $\Phi$ is one-to-one. For $r=0$ one may take $c=h=0$, and
then $T_q^i(qX)=q\,T^iX$ for every $i\ge0$.

**(b) Images.** For $k,m\ge1$ put
$$
 I_q(k,m)=\max_{b\in\mathbb Z}
 \#\{(T_q^{km}x,J_{km}(x)):b<x\le b+2^m\}.
$$
Then $I_q(k,m)\le|q|\,I_1(k,m)$. With $e=\lceil\log_2|q|\rceil$,
also $I_1(k,m)\le I_q(k-1,m+e)$ whenever $k\ge2$ and
$m\ge(k-1)e$. Consequently
$$
 \alpha_q=\inf_{k\ge1}\limsup_{m\to\infty}\frac{\log_2I_q(k,m)}m
$$
does not depend on $q$. Relative to
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]],
which uses the finite-place rational Subspace Theorem and the
three integer vector inequalities of L14098, $\alpha_q<0.906311$.
More precisely, there are $k\ge1$ and $s<0.906311$, the same for
all $q$, with $I_q(k,m)\le2^{sm}$ for all $m\ge m_0(q)$.

**(c) Residue sums.** Let $\mathcal I$ consist of $D$ consecutive
integers, let $t\ge1$, $B>0$, let $a$ be a class modulo $3$, and
let $G$ take values of $\ell^1$ norm at most one on a countable
set. Then
$$
 \Bigl\|\sum_{x\in\mathcal I}
 (3\mathbf 1_{\{x\equiv a\bmod3\}}-1)\,G(T_q^tx,J_t(x))\Bigr\|_1
 \ll_B Dt^{-B}+|q|2^t ,
$$
with the implied constant of the sum form of the residue estimate
T1 (`ternary_digits_interval_sum` in
`paper/parts/p07_machinery/ternary_digits.tex`), which does not
depend on $q$.

## What it says

Up to date $p$ the members of one class modulo $|q|$ in an
interval behave like consecutive integers under $T$, and their
states are those of $T$ after a fixed one-to-one relabeling. So
any bound on the number of states at one date, or on a sum over
an interval of a function of the state, holds for $T_q$ at the
cost of a factor $|q|$. Clause (b) shows more for the image
count: its exponent is exactly the same for every $q$. The
image count cannot tell $3x+1$ from $3x-1$ or $3x+5$, whose
positive orbits fall into several cycles. The case $q=-1$ is
negation, $T_{-1}(x)=-T(-x)$, so the content lies in $|q|\ge5$.

## What it does not give

The translation stops at date $p$: for $h$ odd the parities of
$T_q^px$ and $T^pX$ differ. Quantities that depend on a whole
orbit, such as its least site, do not transfer by (a) alone;
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
redoes the proof of L15073 for that reason. Clause (b) equates
exponents, not counts, and $m_0(q)$ grows with $\log|q|$. The
constants are ineffective through L15072. Nothing here concerns
cycles or single orbits.

For a fixed target there is a different count over all integer
starts, valid for every odd $q$ including multiples of three.
Fix $p,j,y$ and require $J_p=j$, $T_q^p x=y$ and a strict record
at $p$ of $255i/256-J_i\log_2 3$. By
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof|L15379, equation (11)]]
the count equals the sum of the $T_1$ record counts at the
same $p,j$ over $0\le z<3^j$ with $qz\equiv y\bmod 3^j$.
There are $\gcd(|q|,3^j)$ such targets when this divisor
divides $y$, and none otherwise. This identity uses both signs
and zero without an interval restriction.

## What was on file and what is new

The [[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_proof|proof of L14183]]
writes $x=cu+2^mb$ on a class modulo $|c|$, uses
$T_c^mx=cT^mu+3^{J_m(u)}b$, and applies the residue lemma of the
paper to the state of $u$, for $c\ge-1$ on the positive integers;
the proof of `entrance_level_mass` in
`paper/parts/p01_one_random_start/entrance_rates.tex` does the
same. Clause (a) is that identity, for either sign of $q$ and on
all integers, and (c) is the same use of T1 in its sum form.
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708 (a)(ii)]]
transfers interval counts that depend only on the first parity
bits from $T_1$ to $T_d$, $d\in\{-1,1,5\}$, with factor $|d|$.
The pairs in (b) depend on the endpoint as well. The relation of
[[../library/wegner_2021_collatz_problem_generalized_3x_k/_index|Wegner (2021)]]
relabels the laws modulo $3^n$ of Syracuse iterates of $3x+k$
for $k$ prime to $6$ and concerns distributions only. New here
are the image count of L15072 for every $T_q$, the equality of
its exponent across $q$, and the residue sum for $T_q$ on
intervals of integers of either sign.

**The search behind "new".** On 2026-12-25 the ledger, the
research and theory pages, the library Markdown and the paper
sources under `paper/parts` were searched for $T_q$, $T_c$,
$T_d$, 3x+q, 3x+c, 3x+d, 3x-1, 3x+5, every offset, all offsets,
all moduli, every odd c, every odd d, every odd q, signed offset,
class translation, translation identity, twin transport, cannot
distinguish, 0.093689, 0.0917, 906311, 0.0781 and B^(-781, and
for the claim numbers L15072, L15073, L14183, L14213, L13708,
L13770, L13744, L14043 and L15031. No search of the external
literature was made.

## Standing

Proved at tier 0 relative to its inputs. The card and the proof
were written by Claude Opus. No independent review is filed, and
no Lean declaration covers the claim. Clause (a) and the two
inequalities of (b) are elementary and proved in full. The bound
below $0.906311$ holds relative to L15072, which is itself at
tier 0 without review and rests on the finite-place rational
Subspace Theorem. Clause (c) holds relative to T1 of the paper.

**Dependency roles.**
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
supplies $k$, $s$ and the image bound for $T$ on every interval
of $2^m$ consecutive integers, used in (b). Its separation uses
the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
(library status: claims checked) and the three integer vector
inequalities of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
The sum form of T1 in the paper is applied in (c) to each class
modulo $|q|$ at date $t$.

## How to verify

Read the [[theory/g2_divergence/L15322_translated_images_for_every_offset/_proof|proof]].
In (b) check that a class of an interval of $2^m$ integers gives
at most $2^m$ consecutive values of $X$, and that the second
inequality compares a later date with an earlier one. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/main.py
~~~

The [[theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/_index|finite tests]]
check (a) on random and exhaustive cases and the finite steps of
(b) and (c). They do not test L15072 or T1.

## Roadmap

Proved relative to L15072 and T1; nothing further is open here.
