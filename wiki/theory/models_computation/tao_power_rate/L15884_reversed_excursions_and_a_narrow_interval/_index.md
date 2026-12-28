---
name: theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval
desc: |
  A strict excursion read backwards tests a real interval
  and a congruence to growing ternary precision. The normalized
  probability stays bounded away from zero exactly when there
  is an extra positive cycle. Escape is unrestricted.
tags: []
sources: []
id: L15884
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, binary log
  and theta=log 3. For integers m tending to infinity and
  even p>=m^2 draw a uniform binary word of length p whose
  excess of ones over zeros is zero at p and strictly negative
  at all intermediate dates. In reverse order let H_j be the
  position of the jth one, starting at one. Put H=H_m,
  r=floor(m/8), omega=2^(-floor(m/4096)) and
  Y=sum_(H_j<=H+r) 3^(j-1) 2^(-H_j). Test
  (log m)^2<=H-theta m<=m/16384, Y=floor(Y) mod 3^m
  and 0<Y-floor(Y)<=omega, rejecting before computing Y
  if H fails the first test. Invert two in the congruence.
  For A=3^m times the probability of passing all three tests
  divided by m omega, uniformly in p, A=O(2^(-(log m)^2))
  if the cycle through one is unique. Otherwise A is bounded
  above and bounded away from zero for all large m. The lower
  bound may depend on a fixed extra cycle. In the latter case
  the same conclusion holds with floor(Y) fixed at the
  successor of any odd site of that cycle with all backwards
  suffixes immediately before the site of nonnegative excess
  (one for an odd departure, minus one for an even departure).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13889, L14485]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/_proof|_proof]]: Reverse the walk, count completions, and use the first m
trits to recover an odd start. Compare a short fair offset
with the infinite law one duration at a time. A bounded
start in the resulting sum detects a repeated lap.

[[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence/_index|evidence/]]: Count completions of strictly positive prefixes. Compare
a direct real and ternary test with the reconstructed odd
starts, using short words and wider real intervals.

***

**A test on the last $2m$ bits of a strict excursion
distinguishes one positive cycle from more than one.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Put
$\log=\log_2$, $\theta=\log 3$. Call any cycle other than
$\{1,2\}$ extra.

Take integers $m\to\infty$ and even $p\ge m^2$. Draw a
uniform binary word of length $p$ in which the excess of
ones over zeros is zero at the end and strictly negative
at every interior date. Read it backwards and number the
bits from one. Write $H_j$ for the position of the $j$th one.
Set
$$
 H=H_m,\qquad r=\lfloor m/8\rfloor,\qquad
 \omega=2^{-\lfloor m/4096\rfloor}.
$$
Require
$$
               (\log m)^2\le H-\theta m\le m/16384.            \tag{1}
$$
Reject if the $m$th one has not appeared by this upper
cutoff. On passing (1), form
$$
               Y=\sum_{j:H_j\le H+r}3^{j-1}2^{-H_j}.
$$
The event $\mathcal E_m$ requires (1) and both tests
$$
     Y\equiv\lfloor Y\rfloor\pmod{3^m},\qquad
                0<Y-\lfloor Y\rfloor\le\omega .               \tag{2}
$$
The congruence uses the inverse of two. For all sufficiently
large $m$, $H+r<2m$ on (1).

Write $A_{m,p}=3^m\Pr(\mathcal E_m)/(m\omega)$. Uniformly
in the indicated $p$,
$$
 \begin{aligned}
 A_{m,p}&\ll 2^{-(\log m)^2} &&\text{if there is no extra cycle},\\
 A_{m,p}&\asymp 1 &&\text{if there is an extra cycle}.
 \end{aligned}                                                 \tag{3}
$$
The lower constant may depend on a fixed extra cycle $C$.
On $C$ count odd departures as $+1$ and even ones as $-1$.
Call $w$ a record if it is odd and every block of departures
ending immediately before $w$ in the periodic extension has
nonnegative sum. There is such a $w$. For each one the
second bound in (3) still holds if the event also requires
$\lfloor Y\rfloor=Tw$.

## What it says

Even a bound on a larger event would suffice to exclude
extra cycles. Omit any $d_m$ of the $m$ trit comparisons
in (2), with $3^{d_m}=o(m)$. If the resulting probability
is $O(3^{-(m-d_m)}\omega)$ along any sequence of allowed
lengths with $m\to\infty$, then $A_{m,p}=o(1)$ there.
This would contradict the lower bound in (3) for an extra
cycle. By the fixed integer part version one could even
establish the bound separately at each positive integer
part, on sequences depending on that integer.

## What it does not give

No such upper bound is proved. Neither alternative requires
a hypothesis on escape, and the test does not detect escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]] weights integer starts by their reciprocals at
strict returns. [[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_index|L15667]] samples independent biased bits
and tests time frequencies at fixed ternary precision.
Here an unweighted excursion supplies the bits. The test
keeps a shrinking real interval and all $m$ trits together.

**The search behind "new".** On 2026-12-27 the comparison
used the ledger, the power rate theory and research pages,
the research frontiers, and library cards. Terms included
strict returns, excursions, trits, and real offsets. This
was a local comparison only.

## Standing

Proved, tier 0. A working argument supplied the statement
and proof. The GPT-6 card author read the relevant argument
in full and rederived the prefix count, the integer
correspondence, the uniform comparison of intervals, and
the two cycle alternatives. No verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] gives the two-sided real density
estimate for the infinite fair offset.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] bounds the product on a path of distinct
odd departures above one. [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]] gives descent below
$2^{40}$, used to fit each extra cycle inside (1). All
three inputs were read at statement level and taken at
tier 0. The finite descent computation was not repeated.

## How to verify

In the [proof](_proof.md) check the open left endpoint
in (2), the direction of the odd departure at the mark,
and the cost of the exceptional set once per duration.
The [[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence/_index|finite checks]] compare completions and
the integer correspondence on short words.

## Roadmap

The alternatives are proved. The upper bound for the enlarged
event remains open.
