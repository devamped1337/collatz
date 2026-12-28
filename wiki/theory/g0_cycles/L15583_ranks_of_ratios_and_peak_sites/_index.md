---
name: theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites
desc: |
  Every nonzero lag has multiplicative rank at least a
  constant times the square root of the peak bit length.
  On a short window ending at the peak, the sites themselves
  have nearly full rank over every prime field when the
  denominator is small.
tags: []
sources: []
id: L15583
statement: |
  Logs are binary. Use odd sites x_i=X_i/Q of one sign in
  lowest terms with common positive odd Q, odd X_i and
  2^g_i X_(i+1)=3X_i+Q for positive integer gaps g_i.
  On a lap require primitive gaps of length p>1 and sum
  p<S<=2p. Put H=floor(log max abs(X_i)).
  (a) Fix 0<l<p. Let r_l be the rational rank of the prime
  valuations of z_i=x_(i+l)/x_i. For k=floor(sqrt(H/256))>=8
  some k consecutive dates have ratio rank >=k/64 even
  restricted to any set containing both ends of at least
  (k-1)/2 of the k-1 internal edges. For log Q<H/2 take
  the block ending at any peak of abs(X_i).
  (b) Fix 0<delta<=1. For large H, r_l >>_delta H/log H
  if log Q>=delta H/2 or two distinct dates congruent
  modulo gcd(l,p) have abs(X_i)>=2^(delta H). In particular
  this holds with absolute constants for gcd(l,p)<=H/2.
  (c) Also allow a finite path ending at a peak, taking H
  on that path. Put n=floor(sqrt(H/128))>=8 and Q<=2^n.
  Use the n+1 dates ending at the peak, requiring that
  many dates on a path. Let V have rows indexed by backward
  distance j=0,...,n giving the valuations of abs(X_(-j))
  at primes above three. Write B_j for the gap sum from
  -j to 0. Appending columns 1, B_j, j+v_3(abs(X_(-j)))
  gives full row rank over every prime field of order <=2^n.
  Any m rows of V have rank >=m-3 in those fields and
  >=m-3-log(H+1) in every prime field. On a lap the rank
  of the z_i at primes above three over the same fields is
  respectively >=n-2-gcd(l,p) and >=n-2-log(H+1)-gcd(l,p).
  [map: odd returns of shortcut T on signed rationals]
status: proved
tier: 0
depends_on: [L15375]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_proof|_proof]]: Compress weighted valuation columns to a square matrix
with large trace. For the field estimates use a power
series for a product of shifted roots and a binary test
that forces a nonzero coefficient beyond its polynomial
part.

[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/_index|evidence/]]: Test ratio recovery and the trace on signed laps.
Check the power series on three paths, including a
square start with a zero row modulo two.

***

**At every nonzero lag, the rank of the ratios is at least
a constant times the square root of the peak bit length.
For integer cycles, the sites near the peak have nearly full
rank even after reducing the valuations modulo any prime.**

## Statement

Logs are binary. Use odd sites $x_i=X_i/Q$ of one sign in
lowest terms, with odd numerators and a common odd denominator
$Q>0$. They obey
$$
        2^{g_i} X_{i+1}=3X_i+Q,\qquad g_i\in\mathbb Z_{>0}.
$$
Write $M=\max_i|X_i|$, $H=\lfloor\log M\rfloor$, $Y=\log Q$.
A peak is any date attaining $M$.

On a lap take $p>1$ cyclic gaps of sum $p<S\le2p$. Require
primitivity, meaning that no smaller positive shift preserves
the list. For $0<l<p$ put
$$
        z_i=x_{i+l}/x_i,\qquad g=\gcd(l,p).
$$
A ratio has one coordinate $v_q(z_i)$ per prime $q$.
Write $r_l$ for the rank of these vectors over $\mathbb Q$.

**(a) A short block for each lag.** Put
$k=\lfloor\sqrt{H/256}\rfloor$ and suppose $k\ge8$.
There are $k$ consecutive dates on which the ratios have
rank at least $k/64$. The same bound holds for any subset
of these dates containing both ends of at least $(k-1)/2$
of their $k-1$ internal edges. When $Y<H/2$ one can always
use the block ending at any peak. Otherwise the choice can
depend on $l$.

**(b) Two large sites.** Fix $0<\delta\le1$. Uniformly for
large $H$ we have
$$
                   r_l\gg_\delta H/\log H
$$
if either $Y\ge\delta H/2$ or two distinct dates in the
same class modulo $g$ have $|X_i|\ge2^{\delta H}$.
In particular $g\le H/2$ suffices with absolute constants.

**(c) Prime fields at a peak.** Here one may also use any
finite path ending at a peak. Put
$$
 n=\lfloor\sqrt{H/128}\rfloor,\qquad n\ge8,\qquad Q\le2^n.
$$
Use the $n+1$ dates ending at the peak, requiring at least
that many dates on a finite path. Number the peak zero and
write $B_j$ for the sum of the gaps from $-j$ to zero.
Use the matrix
$$
          V_{jq}=v_q(|X_{-j}|),\qquad 0\le j\le n,\quad
          q>3\ \text{prime}.
$$
Over each prime field $\mathbb F_\ell$ with $\ell\le2^n$
the rows are independent after adjoining the three columns
$$
            1,\qquad B_j,\qquad j+v_3(|X_{-j}|).                 \tag{1}
$$
On a lap the last column is just $j$. For any $m$ rows of
$V$ alone their rank over $\mathbb F_\ell$ is at least
$$
 \begin{cases}
    m-3 & \ell\le 2^n,\\
    m-3-\log(H+1) & \ell>2^n .
 \end{cases}                                                     \tag{2}
$$
On a lap the ratios at lag $l$, restricted to primes above
three, have rank at least $n-2-g$ over the small prime fields
and at least $n-2-\log(H+1)-g$ over every prime field.

## What it says

The peak and the block in (c) are common to all characteristics.
In particular any subspace of dimension $t$ over a small
prime field contains at most $t+3$ of these site vectors.
At characteristic two the rows encode square classes away
from two and three. For an integer lap the whole block
generates a multiquadratic extension of degree at least
$2^{n-2}$ by taking square roots of the absolute sites.

Every nontrivial positive integer cycle satisfies the lap
conditions at its least odd period. Neither the prime field
argument nor the trace estimate in (a) needs positivity
of the signed labels.

## What it does not give

The field bounds apply to the sites before cancellation in
the ratios. The transfer to ratios can lose the whole bound
when $g$ is large. One cannot simply drop the added columns
in the independence claim for paths. A large square start
can have a zero row modulo two, as in the finite checks.
No upper bound on the rank of a hypothetical extra cycle
follows here.

For a rule with a different nonzero odd offset, first
divide the sites by that offset. This preserves ratios
but can introduce a denominator. For example the cycles
starting at 19 with offset five and at 5 with offset seven
become laps starting at $19/5$ and $5/7$, below both
window cutoffs. Offset minus one gives negative sites.
The lap starting at $1/17$ has $S=7>2p$. Changing the
multiplier also changes the recovery and node formulas.
The offset must stay fixed on every edge. At 445 the
choices $(g,y)=(3,167),(4,83),(5,41)$ give
$2^g y-3\cdot445=1,-7,-23$ respectively.

## What was on file and what is new

[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_index|L15375(b) bounds the rank at every lag]]
in terms of the period, denominator and $\sqrt H/\log(H+2)$.
The trace argument here removes the logarithm from the last
term. The other two terms can still be stronger.
[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_index|L15582(b) bounds the least common multiple of reduced ratio denominators]]
on a short interval of a positive lap. Applied to that estimate,
the trace inequality below also gives the order $\sqrt H$
for the whole set of ratios. Here we specify the window at
small denominator, allow a subset and handle both signs.

[[theory/g0_cycles/L15374_prime_support_at_a_peak/_index|L15374 gives rational rank on a longer peak window]].
[[theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_index|L14110 bounds rank over prime fields for shifted corrections]]
using selected rises. The argument here tests the sites
themselves at consecutive dates. It allows a small common
denominator by including it in the size of every offset.
[[theory/g0_cycles/unit_support/L14446_rise_twists_at_peaks_and_low_sites/_index|L14446 counts distinct square classes attached to rises]]
using a different polynomial of the site.

**The search behind "new".** On 2026-12-26 the comparison
covered the lemma register and related theory and research
pages for lag ratios, valuation rank, shifted corrections,
prime fields, support at a peak and square classes. No
external literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. A supplied proof and
its reader report treated positive laps and a power test at
an integer peak. That report does not identify the reader's
model or establish independence. A separate reader using
the GPT-6.3 Astra model compared the proof here with both
texts independently of the source writers and the card
author. The card author reconstructed the estimates,
extended the trace test to both signs and the power test to
finite paths and small denominators, and used a block bound
for the high sites. No independent verification record is
filed.

**Dependency roles.** Part (b) uses
[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof|the block lemma and (13) in Sections 3 and 4 of the proof of L15375]].
The remaining links serve for comparison. Parts (a) and (c)
are self-contained.

## How to verify

Read the [[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_proof|proof]].
Check the two signs in the recovery identity, the cost of
discarding prime powers and the first minimizing index for
the omitted series coefficient. Run the
[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/main.py
~~~

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of extra positive cycles]],
one possible next step is a reason that a long integer lap
must have a low-rank lag. For (c) the remaining issue is
how much rank cancellation at a large common divisor of
lag and period can actually cost.
