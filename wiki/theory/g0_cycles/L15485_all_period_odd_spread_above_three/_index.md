---
name: theory/g0_cycles/L15485_all_period_odd_spread_above_three
desc: |
  Every nontrivial positive integer cycle has odd spread
  above 3.11212. At or below this ratio every positive
  rational cycle of least odd period K at least two has
  reduced denominator above K^(1/65536).
tags: []
sources: []
id: L15485
statement: |
  Use S(y)=(3y+1)/2^(v_2(3y+1)) on positive rationals with odd
  numerator and denominator, with v_2 the exponent of two.
  Let K be the least period of a cycle, M its minimum, X its
  maximum and q its common reduced denominator. For every K>=2,
  if X<=3.11212 M then q>K^(1/65536). In particular, for every
  nontrivial positive integer cycle of T(2z)=z, T(2z+1)=3z+2,
  its largest odd site exceeds 3.11212 times its least site.
  This uses the finite exclusion L13714(c1) and the explicit
  logarithm bound L14700(a), with the published prime and
  continued fraction estimates used there. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13714, L14700, L15438]
created: 2026-12-26T08:30:21Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15485_all_period_odd_spread_above_three

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_proof|_proof]]: Group starts by their logarithms to control the full period.
Keep every index at each reduced rank. The normalized sites
have unique sums of three, even with repetitions. A finite
signed estimate then rules out a small denominator.

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence/_index|evidence/]]: Interval checks for the complete period range, an exact
enumeration of the three local cases, rotation counts and
a rational cycle with two indices at each reduced rank.

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/finite_sums|finite_sums]]: An explicit version of the three-term bound for binary
words with marked pairs. The signed test uses a fixed
window of 128 layers once 13 million single bits remain.

***

**Every nontrivial positive integer cycle has an odd site
strictly above $3.11212$ times its least site.** This holds
at every period. The same exclusion applies to rational
cycles with a sufficiently small reduced denominator.

## Statement

Use $S(y)=(3y+1)/2^{v_2(3y+1)}$ for positive rationals with
odd numerator and denominator. On a cycle let $K$ be its
least period, $M$ its minimum, $X$ its maximum and $q$ the
common reduced denominator of its sites. If $K\ge2$, then
$$
                   X\le3.11212M\quad\Longrightarrow\quad
                         q>K^{1/65536}.
$$

Consequently every positive integer cycle of
$T(2z)=z$, $T(2z+1)=3z+2$, other than $\{1,2\}$, has
$X>3.11212M$ for its **odd** sites. Indeed these sites
form a least lap under $S$ and the smallest site is odd.
One odd site would give $(2^A-3)M=1$ with $A$ the shortcut
period, forcing $\{1,2\}$.

## What it says

Write $a/u$ for the reduced mean of $v_2(3y+1)$. The
bound on $q$ uses the full odd period $K$ even when $u<K$.
On such a lap each of the $u$ ranks in the rotation by
$a/u$ has $K/u$ indices. The proof keeps all these indices
and shows that sums of three normalized sites determine
their three offsets, including repetitions.

The finite exclusion in L13714 covers the range through
$u=2^{2^{24}}$. Beyond it a count of binary words applies
with explicit constants from that very cutoff. There is
no gap between the ranges.

## What it does not give

The implication allows wider cycles. It gives neither a
bound on their periods nor a constraint on every trajectory
escaping to infinity. It gives no fixed positive fraction
of sites above a specified height.

## What was on file and what is new

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713(d2)]]
gives the all-period implication at $2.68179$ for the same
denominator threshold. Its (d3) specifies a twelfth-moment
estimate that would suffice to reach $2.70$. The present
argument obtains the spread conclusion without supplying
that moment estimate.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
gives the stronger $3.83525$ in its finite range.

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
gives eventual spread above $3.12704$ for positive integer
cycles under a logarithm estimate of Wu and Wang. Here we
use the explicit bound in L14700(a) and a finite version of
the signed weight. The proof of the present result does
not use Wu and Wang's theorem.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library were searched for odd spread,
odd-site spread, odd-site ratio, cycle spread, sums of three
distinct members, triple sums, rank intervals, $2.68179$,
$3.03$, $3.109$, $3.112$, $3.11212$, and $3.83525$. This
is an internal comparison. There was no outside literature
search or assessment of priority.

## Standing

Recorded at tier 0 by Plasma AI. Astra mathematical writers
developed the rank normalization and induction for sums of
three, including a treatment of repeated offsets. Separate
Astra writers developed the signed weights. The Astra card
author read and derived these arguments, made the signed
bound finite, and proved the rational extension by a preliminary
count and by treating all indices of each rank together.
A separate Astra mathematical reader, independent of the card
author and the writers, checked the arguments including the
finite inequality, the rational extension and its numerical
margins. No independent verification record is filed.

**Dependency roles.**

- [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
  supplies the exclusion for $2\le u\le 2^{2^{24}}$ with
  $q\le K^{1/65536}$, allowing all valuation alphabets and
  arbitrary common divisors of the two period counts.
- [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
  gives $|a\ln2-u\ln3|>2^{-53}u^{-79/19}$. It implies the
  height ceiling $3M<2^{53}u^{98/19}$ here. Its proof through
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
  uses the published prime bounds of Schoenfeld and Dusart
  and Khinchin's Theorems 13 and 19 as stated there.
- [[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
  supplies the [[theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums|slice identities, fourth moment and entropy argument]].
  The [finite bound](finite_sums.md) specifies a fixed range
  of layers and accounts for all losses explicitly.

The input statements and their applicability were checked.
The finite certificates in the earlier cards were taken at
their existing standing. They were not rerun here.

## How to verify

In the [cycle proof](_proof.md), check the preliminary count
before using the small error in (5). At the parity induction
keep all indices at each rank. In (7) account for a possible
unpaired last position. In the [signed estimate](finite_sums.md)
check the two ends of the sine window and the cancellation of
$\log U$. The [finite checks](evidence/_index.md) cover the
parameter inequalities and small examples.

## Roadmap

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|L15499]]
uses the same rank argument with a restriction to pairs
at a fixed distance. It raises the all-period bound.

The spread conclusion above three holds at every period
under the stated inputs. Controlling cycles of unrestricted
spread requires further information.
