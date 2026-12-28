---
name: theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators
desc: |
  Retaining the maximum odd excess still permits comparison
  of every small odd residue class with the whole interval.
  Each extra cycle would force many starts in its basin to
  give simultaneous full denominators at a long list of
  periods. The existence of an extra cycle remains open.
tags: []
sources: []
id: L15885
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and on positive
  rationals of odd denominator, parity by numerator in lowest
  terms. Write log=log_2, theta=log 3, gamma=1-theta/2,
  J_t the odd count in t steps, S_t=2J_t-t and
  M_t=max_(0<=j<=t) S_j. For every A,c>0 some epsilon>0
  gives the following uniformly as Y tends to infinity.
  For x uniform on any Y consecutive positive integers and
  t>=c log Y, conditioning on any class modulo any odd
  q<=Y^epsilon changes the law of (M_t,J_t,T^t x) by
  O_(A,c)((log Y)^(-A)) in summed absolute mass differences.
  Fix a positive integer cycle C other than {1,2}, of least
  period P and odd count K. Let lambda=P-theta K,
  a_*=lambda/(gamma (2K-P)). A record w is an odd site with
  every block of departures ending immediately before it of
  nonnegative excess in the periodic extension. For fixed a>0,
  odd n tending to infinity, p=n-1, k=(n+1)/2,
  log X=gamma(p-a sqrt(p))+O(1), let B_w consist of integers
  X/2<x<=X with M_p=S_p=0 and T^p x=w. Set z=Tw,
  n_i=n+iP, k_i=k+iK, D_i=2^n_i-3^k_i,
  r_i=z-3^k_i(x-z)/D_i, L=floor(2^(n/(ln n)^2)).
  For every record, |B_w|>>_(C,a) X/n. For every A>0 the
  fraction of B_w giving r_0 of reduced denominator D_0
  equals phi(D_0)/D_0+O_(A,C,a)(n^(-A)). At a=a_* at least
  an absolute constant times P X phi(D_0)/(n D_0) starts in
  the union give this denominator, and at least an absolute
  constant times P X (ln n)^2/n^2 give r_i of reduced denominator
  D_i simultaneously for 0<=i<=L and for all indices in
  infinitely many common translates of this block. At each
  such index the latter starts yield distinct positive rational
  cycles of least period n_i even up to rotation. The same
  distinction holds for the first set at i=0. The point r_i
  has the first n_i parities of x, with k_i odd departures,
  and is congruent to z modulo 3^k_i. Uniformly,
  z-r_i is comparable to 2^(-gamma a sqrt(p)-i lambda)
  for bounded log offset. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13856, L13889, L13897, L14207]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/_proof|_proof]]: Retain the reversed minimum in the entropy and character
tests. Stop a walk with a barrier in a strip giving a
lower bound in one octave. Sieve the difference between
start and destination and rule out coincident rotations.

[[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence/_index|evidence/]]: Test signed arrivals to each walk cell, the padded
mixed orders, and arcs between record successors.
Close paths to one after appending laps and check
cancellation and the exact periods of the full cases.

***

**Each extra integer cycle would give many starts that
realize every full denominator in the same long block of
rational periods.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and on
positive rationals of odd denominator, with parity given by
the numerator in lowest terms. Put $\log=\log_2$,
$\theta=\log 3$, and $\gamma=1-\theta/2$. Let $J_t$ count
odd departures in $t$ steps and set
$$
 S_t=2J_t-t,\qquad M_t=\max_{0\le j\le t} S_j,\qquad
 Z_t(x)=(M_t(x),J_t(x),T^t x).
$$

For any $A,c>0$ there exists $\varepsilon\in(0,1)$ with
the following property. Take $x$ uniform on any $Y$
consecutive positive integers. Uniformly for integer
$t\ge c\log Y$, odd $1\le q\le Y^\varepsilon$, and every
residue $R\bmod q$, as $Y\to\infty$,
$$
 \|\mathcal L(Z_t(x)\mid x\equiv R\bmod q)
            -\mathcal L(Z_t(x))\|_1\ll_{A,c}(\log Y)^{-A}.     \tag{1}
$$
The norm sums absolute mass differences.

Fix a positive integer cycle $C$ other than $\{1,2\}$.
Use its least period $P$ and odd count $K$. Put
$$
 \lambda=P-\theta K,\qquad a_*=\frac{\lambda}{\gamma(2K-P)}.
$$
A record is an odd site $w$ of $C$ such that every block
of departures ending immediately before $w$ in the periodic
extension has nonnegative excess. There are $2K-P>0$
records. Write $z=Tw$ when considering such a $w$.

For fixed $a>0$ and odd $n\to\infty$ put
$$
 p=n-1,\qquad k=(n+1)/2,\qquad \log X=\gamma(p-a\sqrt p)+O(1).
$$
Define
$$
 \begin{aligned}
 B_w&=\{X/2<x\le X:x\in\mathbb Z,\ M_p(x)=S_p(x)=0,\
                                         T^p x=w\},\\
 n_i&=n+iP,\qquad k_i=k+iK,\qquad D_i=2^{n_i}-3^{k_i},\\
 r_i&=z-\frac{3^{k_i}}{D_i}(x-z) \qquad(x\in B_w,\ i\ge0).
 \end{aligned}
$$
The sets $B_w$ lie in the basin of $C$. For every record,
$|B_w|\gg_{C,a}X/n$. With $\varphi$ Euler's totient and
$\operatorname{den}$ the reduced denominator, for each $A>0$
$$
 \frac{\#\{x\in B_w:\operatorname{den}(r_0)=D_0\}}{|B_w|}
      =\frac{\varphi(D_0)}{D_0}+O_{A,C,a}(n^{-A}).             \tag{2}
$$

At $a=a_*$ sum over all records. For every sufficiently large
odd $n$ at least
$$
                  \gg \frac{PX}{n}\frac{\varphi(D_0)}{D_0}      \tag{3}
$$
starts give the full denominator $D_0$. Further, with
$L=\lfloor 2^{n/(\ln n)^2}\rfloor$, at least
$$
                         \gg \frac{PX(\ln n)^2}{n^2}           \tag{4}
$$
starts satisfy $\operatorname{den}(r_i)=D_i$ simultaneously
for every $0\le i\le L$. These same starts work on infinitely
many common translates of this block of indices. The constants
in (3) and (4) are absolute. The threshold may depend on
$C$ and the bound on the log offset.

At each specified index these starts give distinct positive
rational cycles up to rotation, of least period $n_i$. For
(3) the index is zero. The point $r_i$ has the first $n_i$
departure parities of $x$, including $k_i$ odd departures.
Uniformly at these indices,
$$
 r_i\equiv z\pmod{3^{k_i}},\qquad
 z-r_i\asymp 2^{-\gamma a\sqrt p-i\lambda},                    \tag{5}
$$
with comparison constants for bounded log offset.

## What it says

The retained maximum permits a first passage condition
within each residue class. The starts first reach positive
excess at date $n$. Each extra lap at their common destination
changes both powers in the denominator. The block in (4)
has more indices than any fixed power of $n$ for large $n$.

## What it does not give

Only (1) is independent of the choice of an extra cycle.
The construction does not establish that any such integer
cycle exists. The starts can be outside the cycle. There is
no assertion of a positive proportion working for all
indices or of uniform thresholds over cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] compares individual residue classes with
endpoint and count retained.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] retains the maximum for one trit
at a particular date. Here (1) keeps all three data for
odd moduli on arbitrary intervals. The application fixes
the same integer starts throughout a sequence of full
denominators. [[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]] counts reciprocal mass over
balanced endpoints without this simultaneous requirement.

**The search behind "new".** On 2026-12-27 the comparison
used the ledger, the power rate theory and research pages,
the research frontiers, library cards, and related working
arguments. Terms included odd residues, maximum, strict
returns, and simultaneous denominators. No comparison with
outside literature is claimed.

## Standing

Proved, tier 0. A working argument supplied the comparison,
the sieve, and the rational construction. The GPT-6 card
author read these arguments in full and rederived them,
including the signed walk estimate. For the count in one
octave the author derived a lower bound directly by stopping
the walk and retaining a subinterval of starts. No verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] gives the reversed minimum argument and
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] the entropy, character, and progression
arguments extended in (1). [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] bounds the product
over one lap. [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] supplies the limiting law of the
first tilted minimum and its mass on the basin.
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]] gives the density lower bound in its
proof, Section 3, equation (7). The author checked the
cited arguments for the comparison and the density bound
and used the other inputs at statement level.

## How to verify

Check the cost of disclosing the minimum, the cancellation
of the last sign, the interval at the stopping date, and the
two truncations in the [proof](_proof.md). The
[[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence/_index|finite checks]] test reflection, cancellation,
and exact denominators.

## Roadmap

The comparison and the conditional counts are proved.
The existence of an extra cycle remains open.
