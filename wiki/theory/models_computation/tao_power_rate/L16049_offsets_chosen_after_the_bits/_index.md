---
name: theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits
desc: |
  With all offsets through 2^u available after the low
  bits are known, the largest power of three allowing
  counted agreement has exponent near u/2. One tail
  bound covers all budgets and deadlines through n.
tags: []
sources: []
id: L16049
statement: |
  Take T(2v)=v, T(2v+1)=3v+2 on positive integers and
  J_t(x) the odd count before date t. Set D_t=t-2J_t(x).
  For integer n>=1 take x a large positive lift of a uniform
  residue mod 2^n. For integers 0<=u<=t<=n let G_t(u) contain
  exactly the integers a>=0 admitting an integer b, |b|<=2^u,
  with T^t(3^a x+b)=T^t x and a+J_t(3^a x+b)=J_t(x).
  Write M_t(u)=max G_t(u) and m_t(u) for the greatest m
  such that G_t(u) contains every integer from 0 to m.
  There are absolute c,C>0 and 0<delta<1/2. For integer h>=1
  the probability that any u,t have 2M_t(u)>=u+h or
  2m_t(u)<=u-h is at most C exp(-c h^2/n).
  For integers 1<=a<=delta n and 1<=h<=2a the probability
  that a belongs to G_n(2a-h) is at least c exp(-C h^2/n).
  Along such sequences as n tends to infinity with a=o(n)
  and h/sqrt(n) tending to finite d>=0 the lower limit
  is at least erfc(d/2). The least nonnegative b making
  3^a x+b divisible by 2^(2a-h) has success probability
  tending to erfc(d/2). For any nonnegative r_n=o(n),
  the maximum of abs(2L_t(u)-u+D_t) over both L=M,m
  and all admissible u,t with t-u<=r_n is o_P(sqrt(n)).
  In particular at t=n for deterministic n-u=o(n) the
  pair of (2L_n(u)-u)/sqrt(n) tends in law to (Z,Z)
  with Z standard normal. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13804, L14135]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/_proof|_proof]]: Reduce a search over all exponents to paths introduced
at one crossing level. Bound their maximal displacement
by counting surviving affine functions on dyadic intervals.

[[theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence/_index|evidence/]]: Compare the complete offset search with inverse
enumeration. Check every crossing level and record
simultaneous excursions over the small grid.

***

**An offset of size at most $2^u$ allows counted agreement
up to exponent $u/2$, with one error bound of order $\sqrt n$
for all budgets and deadlines through $n$.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
Write $J_t(y)$ for the number of odd sites $T^i y$ at
$0\le i<t$, and $D_t(y)=t-2J_t(y)$. For an integer
$n\ge1$ take $x$ uniform modulo $2^n$, using a representative
$x>2^n$. For integers $0\le u\le t\le n$, let $G_t(u)$ be
the set of integers $a\ge0$ for which some integer
$|b|\le2^u$ gives
$$
        (T^t y,a+J_t(y))=(T^t x,J_t(x)),\qquad y=3^a x+b .    \tag{1}
$$
This event depends only on the residue. Let $M_t(u)$ be
the largest member and $m_t(u)$ the greatest $m$ for which
every integer from $0$ through $m$ belongs to $G_t(u)$.
These exist since $0\in G_t(u)\subseteq\{0,\ldots,J_t(x)\}$.

**Simultaneous bounds.** There are absolute $c,C>0$ and
$0<\delta<1/2$ such that for every integer $h\ge1$,
$$
 \Pr\big(\exists\,0\le u\le t\le n:
        2M_t(u)\ge u+h\ \text{or}\ 2m_t(u)\le u-h\big)
             \le C\exp(-c h^2/n).                               \tag{2}
$$

**Lower bound on excursions.** For integers $1\le a\le\delta n$
and $1\le h\le2a$,
$$
                   \Pr(a\in G_n(2a-h))\ge c\exp(-C h^2/n).      \tag{3}
$$
Under these restrictions, as $n\to\infty$ with $a=o(n)$ and
$h/\sqrt n\to d\ge0$ finite, the least nonnegative $b$ making
$3^a x+b$ divisible by $2^{2a-h}$ has probability tending to
$$
         \operatorname{erfc}(d/2)
              =\frac2{\sqrt\pi}\int_{d/2}^\infty e^{-v^2}\,dv
$$
of satisfying (1) at $t=n$. This is a lower bound for
the limit inferior in (3).

**Budgets near the deadline.** For any $r_n\ge0$ with
$r_n=o(n)$,
$$
 \max_{\substack{0\le u\le t\le n,\ t-u\le r_n\\ L\in\{M,m\}}}
     |2L_t(u)-u+D_t(x)|=o_{\Pr}(\sqrt n).                       \tag{4}
$$
In particular at $t=n$, for deterministic $0\le u\le n$
with $n-u=o(n)$, the two variables $(2L_n(u)-u)/\sqrt n$
converge jointly in law to $(Z,Z)$ for one standard normal $Z$.

## What it says

The choice of $b$ can depend on all the observed bits and
on $a$. A successful search for one exponent can leave
holes. For $x=263$ direct iteration gives
$G_7(2)=\{0,1,3\}$. The upper bound controls even one
success, and the lower range supplies every exponent
up to its cutoff. For $a=o(n)$ a loss $h=o(\sqrt n)$
from budget exponent $2a$ still allows success with
probability tending to one in the range of (3).

## What it does not give

Equation (1) requires the adjusted counts as well as a common
site at the same date. The estimates do not cover meetings
at different dates or establish that the common orbit reaches
one. The error function is a limit for a particular choice
of offset. Optimality of that choice is not asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534]]
requires every member of a prescribed family to agree.
[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_index|L15390]]
compares sets of translates chosen before the start.
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_index|L15788]]
treats a first tie of counts for one affine pair.
Here one can search over the offsets separately at
each exponent. The proof strengthens the fourth moment
argument in the paper's lemma “Many paths from common bits”
to a tail bound for shifted paths starting at many dates.

**Scope of comparison.** The comparison covered the local
ledger, the paper on two starts, selected affine and
translation claims, and research and library indexes on
mergers and synchronization. No outside priority is claimed.

## Standing

Author-recorded, tier 0. A working argument supplied the
search problem and its bounds. The card author (GPT-6)
derived the common path estimate, the crossing argument,
the two lower bounds, and the short interval comparison.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
supplies the fair pair failure bound for the common paths
and the moving-gap limit for the chosen offset.
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
supplies the fair family lower bound for (3). These two
inputs are used at their recorded tier 0. Their proofs
are not repeated. The argument uses no first-visit estimate.

## How to verify

In the [proof](_proof.md) check the unread bits after a
cut, the number of surviving affine forms before a dyadic
interval, and the sign of the count gap at the crossing.
The [[theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence/_index|finite tests]]
compare the search with inverse enumeration.

## Roadmap

The bounds locate both cutoffs on the square root scale.
A full distribution for the maximum away from the
deadline would require more than the one-offset estimate.
