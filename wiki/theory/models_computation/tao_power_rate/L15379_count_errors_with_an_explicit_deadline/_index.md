---
name: theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline
desc: |
  On any N consecutive starts, a record by ceil(256 log_2 N)
  steps gives a multiplier at most m/N except for a fraction
  at most 2^400 m^(-6/125) when the odd offset q is prime to
  three and 1<=m<=N, m>=|q|/7. Other odd offsets cost a power
  of their 3-part. The bound leaves individual orbits undecided.
tags: []
sources: []
id: L15379
statement: |
  For any odd integer q put Q=|q|, A=3^v_3(Q), B=max(A,Q/7),
  T_q(2u)=u and T_q(2u+1)=3u+(3+q)/2 on the integers. Put
  g=6/125. For integer N>=1 let n=ceil(256 log_2 N). Write
  J_i(x) for the odd count in the first i departures,
  R_i=2^i/3^(J_i(x)), and t=t(x) for the first maximum of
  log_2 R_i-i/256 on 0<=i<=n. Always
  |T_q^t x-x/R_t|<=512Q/3. On any N consecutive integers,
  for every real 1<=m<=N the fraction with R_t<N/m is at most
  2^400 (B/m)^g, with B replaced by A when m>=Q/7.
  Thus outside this fraction |T_q^t x|<=|x|m/N+512Q/3.
  For q>=-1 on 1<=x<=N, the fraction missing [1,F] through n
  is at most 2^401 (B/F)^g for all real F>=1, with B replaced
  by A when F>=1024Q/3. For every real 0<e<=1 at most
  2^404 B^g N^(1-g e) such x miss [1,x^e] through n.
  For each fixed q>=-1 and f(x) tending to infinity the
  minimum through ceil(256 log_2 x) is strictly below f(x)
  on a set of natural density one. The positive-start
  conclusions for q>=-1 hold with twice the deadlines if
  the odd rule inserts the unhalved output.
  [map: shortcut T_q and unhalved odd step]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T10:13:31Z
updated: 2026-12-26T10:13:31Z
---

# theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof|_proof]]: A single ternary digit controls the imbalance in the first
step of a reverse count. Bound this digit by splitting a
fair word at a variable cut. Sum the count over a strip
and test the remaining steps on a progression of targets.

[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/_index|evidence/]]: Verify the numerical saving and constants, compare signed record
cells with ordinary counts, and test odd progressions and grids.

***

**On any $N$ consecutive starts, the first maximum of a tilted
walk gives a relative drop by $\lceil256\log_2 N\rceil$ steps
with an explicit bound on the exceptional fraction.**

## Statement

Use binary logarithms and any odd integer $q$. Write
$$
 T_q(x)=\begin{cases}
 x/2 & x\text{ even},\\
 (3x+q)/2 & x\text{ odd},
 \end{cases}
 \qquad Q=|q|,\quad A=3^{v_3(Q)},\quad B=\max(A,Q/7).
$$
Let $J_i(x)$ count the odd departures in $i$ steps, including
the start when it is odd and $i>0$. Put
$$
 R_i=2^i3^{-J_i(x)},\qquad D_i=\log R_i-i/256,\qquad g=6/125.
$$
For an integer $N\ge1$ let $n=\lceil256\log N\rceil$ and take
$t=t(x)$ to be the first date maximizing $D_i$ over $0\le i\le n$.

**(a) Translated intervals.** Always
$$
 \left|T_q^t x-x/R_t\right|\le512Q/3.
$$
For $x$ uniform on any $N$ consecutive integers and $1\le m\le N$ real,
$$
 \Pr(R_t<N/m)\le 2^{400}(B/m)^g .
$$
For $m\ge Q/7$ one may replace $B$ by $A$. Except for this fraction,
$$
 |T_q^t x|\le |x|m/N+512Q/3 .
$$

**(b) Positive starts.** Suppose $q\ge-1$. Through date $n$ the
fraction of starts $1\le x\le N$ missing $[1,F]$ is at most
$2^{401}(B/F)^g$ for every real $F\ge1$. One may use $A$ in place
of $B$ for $F\ge1024Q/3$. For $0<\epsilon\le1$ the number missing
$[1,x^\epsilon]$ through that date is at most
$$
 2^{404}B^g N^{1-g\epsilon}.
$$
For each fixed such $q$ and any real function $f(x)\to\infty$,
the starts with
$$
 \min_{0\le i\le\lceil256\log x\rceil}T_q^i x<f(x)
$$
have natural density one. All these positive-start conclusions hold
with twice the deadlines if the odd rule sends $x$ first to $3x+q$
and the next step halves that output.

## What it says

For $q\in\{-1,1,5,7\}$ both $A$ and $B$ are one. In (a) the additive
allowance is then less than $2048$. More generally, above the
stated scale the exceptional fraction depends on $q$ only through
the largest power of three dividing it. The reason is that the
loss in counting possible predecessors has a corresponding gain
in the spacing of their targets.

One can also sample rational starts $x/a$ with any fixed positive
odd denominator $a$, using parity of the numerator. For the odd
rule $(3z+1)/2$ the numerators follow $T_a$. On $N$ consecutive
numerators the estimate in (a) gives a date with
$$
 |z_t|\le |z_0|m/N+512/3
$$
outside a fraction at most $2^{400}(a/m)^g$, since $B\le a$ for
$q=a$. This uses the specified grid, including unreduced fractions.

## What it does not give

The numerical bound in (a) for $q=1$ is trivial until
$m>2^{400/g}$. The date depends on the start. A translated interval
far from zero need only contract in proportion to its location.
Even on positive starts the proof does not exclude a single orbit
that misses one. For example $T_{-1}$ has the cycle $5,7,10$.

## What was on file and what is new

[[../library/freund_2026_delayed_parity/minima|Freund's argument for minima]]
uses records after subtracting a linear penalty from the logarithm
of the inverse multiplier. The same device appears in
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
for positive starts and in
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
for signed offsets prime to three. Their minimum estimates, and the
uniform version in
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324(a,d)]],
allow the larger saving $93689/10^6$ without a specified deadline.
They use a translated image estimate with ineffective constants.

For offsets prime to three,
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326(a)]]
already uses a binomial tail and removes the offset factor above a
threshold proportional to $Q$. It allows every saving below
$1-H_2(1/\log_2 3)$, where $H_2$ is binary entropy. For $q=1$,
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
and
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
give stronger asymptotic savings for fixed power scales in
logarithmic time, even allowing small corrections. Their time
constants are ineffective.

Here the residue estimate, record count and final binomial tail
have explicit constants at every width. Counting all signed
predecessors gives an exact sum of ordinary record counts even
when $3\mid q$. Compare the class translation of
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322(a)]]
and the embedding for positive targets in
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|L15324, Lemma 3.2]].
The comparison of
[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_index|L15378]]
keeps a sequence of observations. Here the total count and site
alone permit an elementary numerical residue estimate.

**The search behind "new".** On 2026-12-26 the search covered the
ledger, research pages and library cards for relative descent,
translated intervals, record cells, growing floors, the minimum of
an orbit, $6/125$ and $256\log$. The comparison included the
claims above and the paper's section on minima and first visits.
No separate literature survey was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied working
text gave the elementary residue argument and the deadline with
saving $1/22$ for the four indicated offsets. A supplied anonymous
reader checked that argument. The reader's model and independence
are unestablished. A separate Astra reader derived the tilt and
binomial comparison giving $6/125$. The Astra card author checked
both sets of constants, derived the proof throughout and supplied
the signed count identity, its application at offsets divisible
by three and the bound with each start's own deadline. Independence
from the earlier readers is not assumed. No independent verification
record or formal proof is filed.

**Dependency roles.** The proof is self-contained. The links
above describe the method's origins and compare its scope.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof|record and residue proof]].
Run the [[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/main.py
```

## Roadmap

The estimate leaves a fixed positive upper bound for each fixed
floor. To exclude a positive density of starts missing one would
require control of the orbits after they first reach a small site.
