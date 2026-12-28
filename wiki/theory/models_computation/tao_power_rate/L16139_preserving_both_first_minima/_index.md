---
name: theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima
desc: |
  For surviving neighbors, many changes of the high bits
  keep both first global minima, including their dates and
  odd counts. A loss of a factor of the binary length
  suffices even for a prefix chosen while reading the bits.
tags: []
sources: []
id: L16139
statement: |
  Let T(2u)=u, T(2u+1)=3u+2 and J_s count odd departures
  before date s. Choose x uniformly among integers in
  [2^b,2^(b+1)), b an integer tending to infinity, given
  distinct records (T^r,J_r) for x,x+1 at r=floor(b/8).
  Call these eligible starts. For each start let H be the
  ordered pair of triples for x,x+1 giving the least site
  ever attained, its first date and the odd count there.
  Let N_t be the number of eligible starts z equal to x
  modulo 2^t in the octave and K_+,K_- count those with
  H(z)=H(x) and respectively z>x or z<x.
  For each epsilon>0 some delta>0 works for all large b.
  With probability above 1-epsilon both first dates are
  <=5b and simultaneously at all 0<=t<=b,
  1+K_+(t)+K_-(t)>=delta N_t/b.
  On the same event one may require at any one stopping
  time t for H(x) and the low bits read successively that
  1+min(K_+(t),K_-(t))>=delta N_t/b. For t>=r,
  N_t=2^(b-t). At any one prescribed t<r one may also
  require 1+min(K_+(t),K_-(t))>=
  delta 2^(b-t) sqrt((1+t)/b)/b.
  For a stopping time t>=r with 2^(b-t)/b tending to
  infinity in conditional probability, disjoint pairs
  with equal H, same t, equal low t bits and both first
  dates <=5b cover a fraction tending to one of eligible
  starts. Each partner preserves both entire records from
  their respective first minimum dates onward.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L16116]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/_proof|_proof]]: A bounded product correction leaves only constantly many
dates per minimum and odd count. For each record count
the extreme ranks on disjoint classes of low bits.

[[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence/_index|evidence/]]: Enumerate both minimum records, check stopped classes
against direct searches, and test the pairs at date 5b.

***

**Many replacements of the high bits preserve the two
ordered paths from their first global minima onward.**

## Statement

For positive integers take $T(2u)=u$, $T(2u+1)=3u+2$.
Let $J_s(y)$ count odd sites before date $s$ from $y$,
and set $Z_s(y)=(T^s y,J_s(y))$. Take integral $b\to\infty$,
$r=\lfloor b/8\rfloor$. Use the uniform distribution on
integers $x$ in $[2^b,2^{b+1})$ satisfying
$Z_r(x)\ne Z_r(x+1)$. Call these starts eligible.

Write $v(y)$ for the least site ever attained by $y$,
$s(y)$ for its first date, and $j(y)=J_{s(y)}(y)$.
The minimum exists even on an escaping path. Keep the
ordered pair
$$
 H(x)=\big((v(x),s(x),j(x)),(v(x+1),s(x+1),j(x+1))\big).
$$
For $0\le t\le b$ let $N_t$ count all eligible $z$ in
the octave with $z\equiv x\bmod 2^t$, including $x$.
Of those with $H(z)=H(x)$, let $K_+(t)$ count larger
$z$ and $K_-(t)$ smaller ones. Each such partner satisfies
$$
 Z_m(z+i)=Z_m(x+i)
 \quad(i=0,1,\quad m\ge s(x+i)).
$$

Read $H(x)$ and then the bits of $x$ starting at the
low end. Fix any rule stopping at a length $\tau\le b$,
with stopping at $t$ decided by $H(x)$ and the low $t$
bits. Also fix any deterministic $0\le u<r$. For each
$\epsilon>0$ there is $\delta>0$ independent of both
choices such that for all sufficiently large $b$, with
probability above $1-\epsilon$, both first dates are at
most $5b$ and
$$
 \begin{aligned}
 1+K_+(t)+K_-(t)&\ge\delta N_t/b &&(0\le t\le b),\\
 1+\min(K_+(\tau),K_-(\tau))&\ge\delta N_\tau/b,\\
 1+\min(K_+(u),K_-(u))&\ge
     \delta\,\frac{2^{b-u}}b\sqrt{\frac{1+u}b}.
 \end{aligned}                                                   \tag{1}
$$

For $t\ge r$ we have $N_t=2^{b-t}$. In particular for
any prescribed $t\ge r$ with $2^{b-t}/b\to\infty$,
on an event of probability above $1-\epsilon$ both first
dates are at most $5b$ and at least $\delta 2^{b-t}/(2b)$
partners in **each** direction keep both records at every
date from $5b$ onward.

For any rule as above with $\tau\ge r$ and
$2^{b-\tau}/b\to\infty$ in probability, a fraction tending
to one of all eligible starts can be covered by disjoint
pairs with the same $H$, the same $\tau$, equal low $\tau$
bits and both first dates at most $5b$.

## What it says

For example, leaving $\lceil\log_2 b\rceil$ plus a slowly
growing number of bits free suffices for many partners on
both sides. The two minima, dates and counts are kept in
the original order.

## What it does not give

The event in (1) can depend on the stopping rule. Only
the total class size is bounded there at all lengths at
once. The theorem gives no matching upper bound and no
algorithm for recognizing a global minimum.

## What was on file and what is new

The ordinary-order estimate in L16046 allows polynomial
losses depending on the requested error power and deadline.
Here a fixed confidence costs one factor of $b$ and the
records include both first global minima. L15412 uses a
different survival event for arrivals to a fixed bounded
set. L14407 counts clock-phase partners on a multiplicative
list. The manuscript's `paper/parts/front_matter/related_work.tex`
discusses Leen's single-row minimum law and Freund's
leading-bit recovery. The count here concerns two rows,
with exact minimum records and shared low bits. These
comparisons concern the indicated texts.

## Standing

The card author (GPT-6) reconstructed the fixed-length
argument from a working proof on ordinary and reversed
partners. The author derived the bounds for stopped
lengths, the simultaneous total and the disjoint pairs.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_index|L16116 (2)]]
gives tightness of both minima and their centered odd
counts on precisely the eligibility event here. Only
that assertion is used. It relies on the bounded-visit
and restart estimates of L16115.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds survival on shorter prefixes. The proof includes
the distinct-site estimate from the manuscript's
`lemma_reciprocal_bound_distinct_sites`. No permanence of
the disagreement or assumption on individual paths is
used.

## How to verify

In the [proof](_proof.md), check the bounded width for
the date at a fixed count, then the separate counts on
disjoint low-bit classes for each retained record. The
[[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence/_index|finite checks]]
compare the partner counts with direct iteration and
enumerate the stopped classes.

## Roadmap

The estimate leaves open how many free bits are necessary
for two-sided replacements of typical surviving starts.
