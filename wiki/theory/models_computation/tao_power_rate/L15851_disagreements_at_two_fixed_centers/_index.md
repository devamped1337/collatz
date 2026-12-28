---
name: theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers
desc: |
  A single pair of fixed centers with opposite labels would
  force many disagreements at every large power of four. On
  shorter lists one center would disagree throughout a window
  for almost every exponent. The center can vary with the date.
tags: []
sources: []
id: L15851
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2, f the indicator of
  visiting one, V its basin, A the set of eventually periodic
  starts, d_U the natural density of U=V or A, gamma=1-(log_2 3)/2.
  Fix 0<alpha<2 gamma. As S,j tend to infinity with j integral,
  S<=2^(alpha j), take any nonnegative integer L=o(sqrt(log log S)).
  Uniformly in positive odd n, for U=V,A the number of s in
  U through S with f(4^j 3^b n+s) constant over integers
  0<=b<=L is (d_U+o(1))S. Write D_U(j,n,S) for the sum
  over s in U through S of abs(f(4^j n+s)-f(n)) divided
  by S. If f(n)!=f(3n), D_U(j,n,S)+D_U(j,3n,S)=d_U+o(1)
  uniformly. For each fixed positive odd n, D_V(j,n,S)
  tends to zero throughout the stated range iff the supremum
  over integers N>=0 of the fraction of N<k<=N+H with
  f(3^k n)!=f(n) tends to zero as integer H tends to infinity.
  Separately let L>=1 integral be o(sqrt(log H)). Uniformly
  in positive odd n and intervals of H consecutive positive
  exponents, outside o(H) dates j one has j>5L+3 and the
  following list meets synchronously in floor(log_2 H) steps
  after the indicated preliminary steps. Use all integer
  abs(h)<=L, 0<=b<=L, abs(a)<=2^L and all positive s
  visiting one by time L. Take 3^j n, 3^(j+h)n+a,
  4^(j+h)3^b n+s after 2(j+h) steps and 2^(j+h)3^b n-1
  after j+h steps, with no preliminary steps on the first
  two. For opposite labels exactly one of n,3n disagrees
  with all corresponding starts of the last two forms at
  b=0,1 respectively, and the other agrees throughout.
  A least miss m gives one fixed odd n in [m/3,2m+1]
  with f(n)=1, f(3n)=0 for every conclusion.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L15456, L15660, L15850]
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_proof|_proof]]: Sum over fixed cycles. Match the Gaussian width to a dense
block for the converse. Translate the short list to nonnegative
intercepts before using the fair-bit estimate.

[[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence/_index|evidence/]]: Compare translated families with direct iteration, test
a common endpoint, and check the dense block bound.

***

**If any start misses one, a fixed pair $n,3n$ forces a
positive fraction of disagreements at one of the two powers
$4^j n,4^j3n$ for every large $j$.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers, continuing
through one. Let $V$ be the set visiting one, including
time zero, $f=\mathbf1_V$, and $A$ the set of eventually
periodic starts. For $U=V,A$ denote its natural density by
$d_U$. Put $\gamma=1-(\log_2 3)/2$ and
$$
 D_U(j,n,S)=\frac1S\sum_{\substack{1\le s\le S\\s\in U}}
                         |f(4^j n+s)-f(n)|.
$$

**Every exponent.** Fix $0<\alpha<2\gamma$. Let $j,S\to\infty$
with $j$ integral and $S\le2^{\alpha j}$. For nonnegative
integers $L=o(\sqrt{\log\log S})$, uniformly in positive
odd $n$, for either $U$,
$$
 \frac1S\#\{1\le s\le S:s\in U,\
   f(4^j3^b n+s)\text{ constant over integers }0\le b\le L\}
       =d_U+o(1).                                             \tag{1}
$$
If $f(n)\ne f(3n)$, uniformly for these $n$,
$$
 D_U(j,n,S)+D_U(j,3n,S)=d_U+o(1).                             \tag{2}
$$
For each fixed positive odd $n$, one has
$$
 \begin{aligned}
 &D_V(j,n,S)\to0 \qquad(j,S\to\infty,\ S\le2^{\alpha j})\\
 &\quad\Longleftrightarrow\quad
 \lim_{H\to\infty}\sup_{N\ge0}\frac1H
   \#\{N<k\le N+H:f(3^k n)\ne f(n)\}=0                       \tag{3}
 \end{aligned}
$$
using integer $N,H,k$.

**Short lists over exponent intervals.** Separately let
$H\to\infty$ through integers and let $L\ge1$ be integral,
$L=o(\sqrt{\log H})$. Use $B=\lfloor\log_2 H\rfloor$.
In any interval of $H$ consecutive positive integers all but
$o(H)$ dates $j$ have $j>5L+3$ and the following property,
uniformly in the interval and positive odd $n$. The list
$$
 \begin{aligned}
 &3^j n,\qquad 3^{j+h}n+a,\\
 &4^{j+h}3^b n+s,\qquad 2^{j+h}3^b n-1                       \tag{4}
 \end{aligned}
$$
meets at one site after $B$ steps, with $2(j+h)$ and
$j+h$ preliminary steps respectively for the two forms
on the second line only. Take all integers $|h|\le L$,
$0\le b\le L$, $|a|\le 2^L$, and all positive $s$
visiting one by date $L$, simultaneously.

Thus at every such date, if $f(n)\ne f(3n)$, exactly one
of $m'=n,3n$ satisfies
$$
 f(4^{j+h}m'+s)=f(2^{j+h}m'-1)\ne f(m')
$$
throughout the indicated window. The other agrees throughout.

**One fixed pair.** A least positive integer $m$ missing one
gives one odd $n$ with $m/3\le n\le2m+1$, $f(n)=1$,
$f(3n)=0$ for all these conclusions.

## What it says

With $S=2^{\alpha j}$ and opposite labels, at least one of
the two centers has $(d_U/2-o(1))S$ or more disagreements
to its right among offsets in $U$, by (2). For $A$ the
density is one minus the density of escape. For $V$ it is
the density of visits to one. The criterion (3) compares
all growing windows with a uniform density along powers of
three.

## What it does not give

The pair stays fixed. The center attaining the lower bound
can depend on the date, the offset range, and $U$. Formula
(4) allows exceptional dates. The result supplies neither
a miss nor a proof that all starts visit one.

## What was on file and what is new

L15660 gives exact identities at staggered powers.
[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_index|L15662]]
gives a positive fraction of exponents with long simultaneous
discrepancies. Formula (2) uses the same power of four
on both sides at every large exponent. The list in (4)
adds negative offsets and all the indicated integer
translates to the small intercepts in
[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_index|L15661]].

**The search behind "new".** On 2026-12-27 the ledger,
relevant theory pages, research, library cards, and related
pending results were searched for fixed rays, $3^j n$,
$4^j n$, and related exponent comparisons. No outside
literature search or priority claim is made.

## Standing

Proved at tier 0. The two comparisons come from working
arguments on neighbor labels and fixed exponent rays.
The card's author (GPT-6) read both arguments, derived
the density and window deductions, and checked the simultaneous
family including negative offsets. The input results are
used at tier 0 without rederiving them. No independent
verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_index|L15850]]
gives agreement at each exponent, the visit cutoff, and
the Gaussian test on offsets visiting one.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives countable additivity for densities of disjoint invariant
sets. [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456 (1)]]
bounds the number of classes for the translated list on
fair bits.
[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index|L15660]]
supplies the fixed pair from a least miss.

## How to verify

In the [proof](_proof.md), check the order of the cycle
truncation and the choice of midpoint in the converse of (3).
The [[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence/_index|finite checks]]
test the full lists after the preliminary steps and the
block selection for the converse.

## Roadmap

The two comparisons and criterion are proved.
