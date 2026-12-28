---
name: theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement
desc: |
  Conditional on a neighboring change, dyadic refinements
  have exponentially many changes in expectation under
  a stated arithmetic input. At any fixed confidence a
  finite list of polynomial growth laws suffices.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16047
statement: |
  For T(2u)=u, T(2u+1)=3u+2 let a fixed binary f satisfy
  f(Tx)=f(x) above a fixed cutoff. Take n uniform on integers
  in [2^B,2^(B+1)), B an integer tending to infinity. Put
  D={f(n)!=f(n+1)} and count adjacent changes F_d of f
  on the closed integer interval [2^d n,2^d(n+1)].
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. If f has positive natural variance then
  Pr(D) is comparable to 1/sqrt(B), and for an absolute
  integer C>=12, h tending to infinity, h=o(sqrt B),
  0<=c<=2*3^h, 1<=k<=h/C, uniformly
  Pr(D and f(3^h n+c)!=f(n) | n=-1 mod 2^k) >>_f 1/sqrt(B).
  For d tending to infinity with d=o(sqrt B), uniformly
  for 1<=k<=d/(2C), M=(2 floor(floor(d/2)/(6k)))^k,
  E(F_d | D) >>_f M/2^k and, for some delta_f>0,
  Pr(F_d>=delta_f M/k | D) >= delta_f/2^k. In particular the
  mean is >>_f lambda^d for absolute lambda>1.
  For f indicating reaching one, universal visitation
  is equivalent to sqrt(B) E(1_D F_d)<=exp(o(d)) on
  some such sequence, still assuming the theorem.
  For the following assume only Pr(D) >>_f 1/sqrt(B).
  Order n,n+1 by odd count before floor(B/2), n low on
  ties. For H=o(sqrt B), a tending to infinity, a<=H,
  conditional on D with probability tending to one,
  simultaneously for a<=j<=H the least nonnegative c
  with the low mark at 3^j n+c has binary log
  2j+O(sqrt(j ln(2j))), also for least absolute offset
  allowing either sign. With arbitrarily high fixed
  conditional probability the counts F_d and the low
  mark counts through all 0<=d<=H agree with one pair
  from a finite list of eventually quasipolynomial
  sequences of equal degree, the list independent of
  B,H. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14135, L14401, L16118]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/_proof|_proof]]: Select a prefix giving the second parent a small count lead.
Compare three marks only after controlling both reversal
and the surviving width. Count disjoint intervals forced
by odd predecessors.

[[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence/_index|evidence/]]: Test the parent reversal path, inverse offset counts,
endpoint identities and finite grid states.

***

**The number of changes on a refined edge can have an
exponential conditional mean even though a finite list
of polynomial growth laws suffices at any fixed confidence.**

## Statement

For $T(2u)=u$, $T(2u+1)=3u+2$ fix a binary mark $f$
on positive integers with $f(Tx)=f(x)$ above a fixed
cutoff. Take $n$ uniformly among integers in
$[2^B,2^{B+1})$ and put $D=\{f(n)\ne f(n+1)\}$.
The grid at depth $d$ consists of the integers from
$2^d n$ to $2^d(n+1)$, including both endpoints.
Write $F_d$ for the number of changes between adjacent
marks. All indices and offsets below are integral,
with $B\to\infty$.

**Mean and lower tails.** Assume the finite-place rational
Subspace Theorem at infinity, two and three, and positive
natural variance of $f$. Then $\Pr(D)\asymp_f B^{-1/2}$.
For an absolute integer $C\ge12$, uniformly along
$h\to\infty$, $h=o(\sqrt B)$, $1\le k\le h/C$,
$0\le c\le2\cdot3^h$,
$$
 \Pr(D,\ f(3^h n+c)\ne f(n)\mid n\equiv-1\bmod 2^k)
 \gg_f B^{-1/2}.
$$

For $d\to\infty$, $d=o(\sqrt B)$ and $1\le k\le d/(2C)$,
write $M=(2\lfloor\lfloor d/2\rfloor/(6k)\rfloor)^k$.
There is $\delta_f>0$ such that uniformly
$$
 \mathbb E(F_d\mid D)\ge \delta_f M2^{-k},
 \qquad
 \Pr(F_d\ge\delta_f M/k\mid D)\ge\delta_f 2^{-k}.
$$
In particular the conditional mean is $\gg_f\lambda^d$
for $\lambda=2^{1/(2C)}>1$. For each fixed $k\ge1$ the
conditional probability of at least $c_{f,k}d^k$ changes
has positive lower limit for some $c_{f,k}>0$.

For the indicator of visiting five these conclusions apply
under the arithmetic input. For the indicator of visiting
one, still under that input, every start visits one if and
only if along some such sequence of $B,d$,
$$
              \sqrt B\,\mathbb E[\mathbf1_D F_d]\le \exp(o(d)).
$$

**Typical refinements.** Now require only
$\Pr(D)\gg_f B^{-1/2}$ in addition to the setup.
Order $n,n+1$ by their odd counts before $\lfloor B/2\rfloor$,
$n$ low on ties. Call their marks low and high accordingly.
Let $1\le a\le H=o(\sqrt B)$. Conditional on $D$, except
with probability $O_f(1/\sqrt{a\ln(2a)}+H^2/B)$, for every
$a\le j\le H$,
$$
 \log_2\min\{c\ge0:f(3^j n+c)\text{ is low}\}
      =2j+O(\sqrt{j\ln(2j)}).
$$
The same holds at once for the least absolute offset
allowing both signs.

Let $M'_d$ count the low marks on the closed grid.
For every $\eta>0$ there is a finite list independent of
$B,H$ such that, for large $B$, with probability at least
$1-\eta$ conditional on $D$, the two counts $M'_d,F_d$
at **all** $0\le d\le H$ agree with one pair on the list.
Each listed sequence is eventually polynomial on each
residue class modulo a fixed period, with degree and
positive leading coefficient independent of the residue.
The two degrees in each pair coincide and the change
count is always odd.

## What it says

Increasing the confidence can force the degree to grow
without bound. The lower bounds come from many disjoint
intervals inside a grid on the same rare prefix. They use
a comparison with one extra row at a time.

## What it does not give

The finite list need not govern the mean. Neither an upper
bound of subexponential size in the visitation test nor a
positive density of starts missing one is obtained here.

## What was on file and what is new

L14401 compares two moving affine starts. The individual
errors at that scale could exceed the three-row lower bound
here. L14552 counts synchronized classes in growing windows.
L16118 gives a simultaneous comparison conditional on
two distinct counted states. Here the conditional mean and
the quantitative lower tails concern actual marks on the
whole grid above an edge with distinct endpoint marks.
These comparisons are limited to the indicated texts.

## Standing

The card author (GPT-6) read working arguments on
conditional grids and tripling, rederived the prefix
selection and surviving moment estimates at the scale
of the added row, and varied the inverse steps to obtain
the uniform lower tails. The inputs below are taken at
their stated scopes. No independent verification record
is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure of counted agreement on fair bits.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies the excess in the limiting fair gap and the mark
comparison for moving affine parameters. The mark law uses
the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem as stated by Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two and three for fixed
dimensions at least two, read at statement level.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives positive lower densities for the two applications.
Only the typical refinement argument uses the interval
bounds of
[[theory/models_computation/tao_power_rate/L16118_conditional_low_rows/_index|L16118]].

## How to verify

In the [proof](_proof.md), check the offset bound through
the first stop, the different roles of the two later cuts,
and the errors in the signed combination of three relative
estimates. The
[[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence/_index|finite checks]]
test the selected extension and both endpoints in the
disjoint intervals.

## Roadmap

The lower bound does not identify an optimal base for
the conditional mean.
