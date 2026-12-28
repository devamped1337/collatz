---
name: theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths
desc: |
  Six absolute products locate the gap between odd arrivals
  and recover the later row in its interior. A count between
  common ones bounds cancellation with sharp limiting
  coefficients on paths without repeats before arrival.
tags: []
sources: []
id: L16111
statement: |
  For R(y)=3y+2^v_2(y) on positive integers let L_i(y)=floor(log R^i(y)),
  b_i(y)=2+L_i(y)-L_(i+1)(y), logs binary. For starts y,z use rows
  a_i=b_i(y), b_i=b_i(z), V_i=a_i-b_i and p_i=V_i V_(i+2). Let s<=t
  be the first indices with odd part one on the two rows, allowing infinity.
  (1) Let W_j mark six successive abs(p_i) from j avoiding 11 and 00000.
  On nonnegative dates [s-2,t-8) is contained in the marks, which are
  contained in [s-8,t-5), infinity unchanged by subtraction. In the inner
  interval the six values determine all eight bits of the later row.
  Five signed products need not distinguish one arrived row and one
  row at least nine dates from arrival from two rows that far away.
  (2) On any finite interval of nonnegative dates count only terms
  wholly inside. Let S=sum p_i, U=sum abs(p_i), D=sum V_i,
  G=number of dates in [s,t), P1=count of 101 against 010 in either
  order, and C=count of length-five blocks in which the two supports
  of ones are disjoint with nonempty union. Then
  (G-8)/5+P1/2-1<=S<=G+2+P1. With absolute O(1) errors,
  .245 C-O(1)<=S<=U<=C+O(1) and
  S>=beta U+(1-beta)kappa abs(D)-O(1), where
  r=2-log(3+1/32768), beta=(8r-3)/(4r-1)>.485, kappa=3-1/r.
  If each row has distinct odd parts in the interval before its first
  arrival, take r=2-log 3. Then the individual coefficients beta in
  S>=beta U-O(1) and kappa in S>=kappa abs(D)-O(1) are sharp.
  (3) Marks eventually occur at every date iff exactly one start
  reaches odd part one. Then the limiting mean of abs(p_i) is
  5-3 log 3 for an escaping other row and 5-3n/K if it enters
  a shortcut cycle of period n with K odd sites. For an escaping other
  start v the tail of abs(p_i) determines the fractional part of
  lim_i log(R^i(v)/3^i).
  [map: shortcut T and odd-part lift R]
status: proved
tier: 0
depends_on: [L14150]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/_proof|_proof]]: Locate zero tails by a crossing argument. Between common
ones count both signs exactly and charge negative products
to the phase drift. Use distinct-site occupation to remove
the drift allowance on paths without repeats.

[[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence/_index|evidence/]]: Exhaust every odd part below the cutoff, the crossing
calculation, and the eight-bit test. Check contact gaps and
clipped intervals on finite samples.

***

**Six absolute lag-two products detect the interval between
the two odd arrivals, with at most eight dates of error in
its length. In the interior they recover the later row.**

## Statement

Use binary logarithms. Let $T(2u)=u$, $T(2u+1)=3u+2$ and
$$
 R(y)=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log R^i(y)\rfloor,
 \quad b_i(y)=2+L_i(y)-L_{i+1}(y).
$$
An arrival is the first index with $R^i(y)$ a power of two,
possibly infinity. For any two positive starts $y,z$ let
$s\le t$ be their arrival indices in increasing order.
Use rows $a_i=b_i(y)$, $b_i=b_i(z)$ and put $V_i=a_i-b_i$,
$p_i=V_iV_{i+2}$.

**Six observations.** Mark $j$ when
$|p_j|,\ldots,|p_{j+5}|$ contains neither $11$ nor $00000$.
On nonnegative dates,
$$
 [s-2,t-8)\ \subseteq\ \{j\text{ marked}\}\
 \subseteq\ [s-8,t-5).                                          \tag{1}
$$
Infinity is unchanged by finite subtraction and reversed
intervals are empty. On any finite interval the number of
marks differs by at most eight from its overlap with $[s,t)$.
In the inner interval these six observations determine the eight
bits from $j$ on the later row. Five successive signed products
need not distinguish one arrived row and one row at least
nine dates from arrival from two rows that far from arrival.

**Cancellation.** On a finite interval of nonnegative dates use
only terms wholly inside. Write $S=\sum p_i$, $U=\sum|p_i|$,
$D=\sum V_i$, and let $G$ be the number of dates in $[s,t)$
inside the interval. Count $101$ against $010$ in either order
by $P_1$. Count length-five windows with disjoint supports of
ones and nonempty union by $C$. Then
$$
 \frac{G-8}5+\frac{P_1}2-1\le S\le G+2+P_1,\qquad
 \frac{245}{1000} C-O(1)\le S\le U\le C+O(1).                    \tag{2}
$$
Put $r=2-\log(3+1/32768)$,
$\beta=(8r-3)/(4r-1)>485/1000$, and $\kappa=3-1/r$.
With absolute errors,
$$
 S\ge\beta U+(1-\beta)\kappa |D|-O(1).                           \tag{3}
$$
If each row has distinct odd parts on the interval up to but
excluding its own arrival, (3) holds with $r=2-\log 3$.
In this case the separate coefficients $\beta$ in
$S\ge\beta U-O(1)$ and $\kappa$ in $S\ge\kappa|D|-O(1)$
are sharp, the latter inequality following since $S\le U$.

**Infinite rows.** Every sufficiently late date is marked if
and only if exactly one start arrives. In that case the limiting
mean of $|p_i|$ is $5-3\log 3$ when the other row escapes,
and $5-3n/K$ if it enters a shortcut cycle of period $n$
with $K$ odd sites. For an escaping other start $v$, the tail
of the absolute products determines the fractional part of
$\lim_{i\to\infty}\log(R^i(v)/3^i)$.

## What it says

The signed sum controls both the arrival gap and coincidences
of the two different triples before the rows become zero.
Cancellation has a uniform bound even when there are many
negative products. The two possible limiting frequencies in
the last part distinguish escape from a cycle.

## What it does not give

These are statements about fixed pairs. They do not control
the mean gap on neighboring starts. The five-product ambiguity
uses arbitrary pairs. The sharp coefficients concern the
indicated class with no repeated odd site before arrival.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
uses the six-product test at late dates on neighbors and gives
sharp additive bounds for other coefficients on general intervals.
Here (1) locates its support for individual pairs and recovers
the unknown bits there. Equations (2) and (3) separate the
types of positive products and improve the multiplicative
bounds at an absolute additive cost.

**The search behind "new".** The comparison covers the ledger
on neighboring lengths and lagged products, the ordered
neighbor statistic of
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]],
and the six-product comparison. No outside priority is claimed.

## Standing

Proved, tier 0. The card author (GPT-6) read working arguments
on the six observations, signed counts, and rotations, and
rederived the crossing test, local reconstruction, contact
counts, drift bounds, and limiting examples. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The elementary distinct-segment occupation
bound of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the accumulated logarithmic error on distinct odd sites
in (3) and on an escaping row. No estimate for a distribution
of pairs is used.

## How to verify

In the [proof](_proof.md) check the crossing list, the full
and clipped active intervals, the endpoint deductions for a
contact gap, and both sharpness examples. The
[[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence/_index|finite checks]]
include all small odd parts needed for the uniform cut and the
finite word tests.

## Roadmap

The path estimates are complete. Bounds on how often the
windows occur among neighboring starts are separate.
