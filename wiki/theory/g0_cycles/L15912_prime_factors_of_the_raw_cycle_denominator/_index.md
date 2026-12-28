---
name: theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator
desc: |
  For a further positive integer cycle the largest prime in its raw
  denominator exceeds the square root of the odd count divided
  by 47. For a prime power the prime grows exponentially and
  its exponent is at most 9085. Cancellation remains open.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre
  puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
- P. Dusart, Estimates of some functions over primes without R.H. (2010), Proposition 5.1.
id: L15912
statement: |
  For integers k>=2, k<S<2k and D=2^S-3^k>0 put P=max prime
  dividing D, R=rad(D), w=omega(D), g_p=lcm(ord_p 2,ord_p 3)
  for primes p dividing D. Logs are natural unless subscripted.
  (a) On Bugeaud-Laurent (1996) Theorem 3, if D=p^e with p
  prime then ln p>=k ln(3)/7200 and e is odd, at most 9085.
  (b) Use also Dusart (2010) Proposition 5.1 and L14700(a)
  with its published and finite inputs. For k>=1028 put c=1.030,
  increasing to 1.088 at 10946 and 1.095 at 10^7.
  Then c k < min(2402.4 P^2,2400 R ln R,2400 w P ln P).
  If every g_p<=C p^b with C>0 and 0<=b<1, then
  c k < 3003 C P^(1+b).
  (c) Every positive integer shortcut cycle other than {1,2}, with
  least period S and k odd departures, qualifies with c=1.095
  using L14485. Thus P>sqrt(k)/47 and min(R ln R,w P ln P)>k/2195.
  If its minimum exceeds 2^68, L80(iii) gives the floor
  used to infer P>5700 and R>2000000.
  Separately k>=4640282259296926456 implies P>45000000 and
  R>64000000000000.
  (d) Conditional on the following open height hypothesis, use
  L14700(a) and L14485. For every primitive ordered list of k>=k0
  positive integer gaps a_i with S=sum a_i and 2^S>3^k, assume
  log2 max(u,q)>=13 ceil(log2(4k)), where u/q in lowest terms
  is sum_(0<=i<k) 3^(k-1-i) 2^(sum_(j<i) a_j) divided by D.
  Here k0>=2 and S has no upper cutoff. Then q>2^(-27) k^(149/19)
  for each such word. This gives finiteness of positive rational
  cycles of bounded odd denominator and of positive integer cycles
  for each fixed positive odd offset instead of one. For offset
  one it excludes extra integer cycles if k0<=10781274.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L80, L14485, L14700]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/_proof|_proof]]: At three a single prime power gives two independent bases.
At primes of the difference the crossed heights cancel
a logarithm. Separate the small primes before summing.

[[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/_index|evidence/]]: Enclose the logarithms at the range boundaries, check both
numerical examples, and compare the formal return with actual
odd-denominator trajectories for short words.

***

**A raw denominator that is a prime power must have an exponentially
large base. Even with unrestricted support, one prime exceeds
$\sqrt{k}/47$ on every further positive integer cycle.**

## Statement

For integers $k\ge2$, $k<S<2k$, let $D=2^S-3^k>0$. Write $P$ for
its largest prime factor, $R$ for the product of its distinct prime
factors, and $w$ for their number. For $p\mid D$ prime let
$g_p=\operatorname{lcm}(\operatorname{ord}_p 2,\operatorname{ord}_p 3)$.
All inputs are specified in Standing.

**(a)** If $D=p^e$ with $p$ prime, then
$$
 \ln p\ge\frac{k\ln 3}{7200},\qquad e\le9085,\qquad e\ \text{odd}.
$$

**(b)** For $k\ge1028$ set $c=1.030$ for $k<10946$, $c=1.088$
for $10946\le k<10^7$, and $c=1.095$ thereafter. Then
$$
 ck<\min\{2402.4P^2,\ 2400 R\ln R,\ 2400wP\ln P\}.
$$
If $g_p\le C p^b$ at every prime factor for $C>0$ and $0\le b<1$,
then $ck<3003 C P^{1+b}$ with no extra threshold.

**(c)** On a positive integer shortcut cycle other than $\{1,2\}$, take
$S$ the least period and $k$ the odd count. Parts (a) and (b)
apply with $c=1.095$. In particular
$$
 P>\sqrt{k}/47,\qquad \min(R\ln R,wP\ln P)>k/2195.
$$
A minimum above $2^{68}$ implies $P>5700$ and $R>2\,000\,000$.
A separate assumption $k\ge4\,640\,282\,259\,296\,926\,456$
implies $P>45\,000\,000$ and $R>64\,000\,000\,000\,000$.

**(d) Open height hypothesis and its implication.** Allow any
$S=\sum_i a_i$ with $D>0$. For an ordered list of positive integer
gaps $a_0,\ldots,a_{k-1}$ define
$$
 N=\sum_{i=0}^{k-1}3^{k-1-i}2^{\sum_{j<i}a_j},\qquad
 \frac ND=\frac uq\quad\text{in lowest terms}.
$$
Assume for some integer $k_0\ge2$ and every such list of length
$k\ge k_0$ that is not a proper power, at every rotation,
$$
 \log_2\max(u,q)\ge13\lceil\log_2(4k)\rceil. \tag{H}
$$
Then $q>2^{-27}k^{149/19}$. For each fixed positive bound on
the odd denominator there are only finitely many positive rational
cycles within that bound. This also gives finitely many positive
integer cycles for each fixed positive odd offset in place of one.
For offset one, if $k_0\le10\,781\,274$, the only positive
integer cycle is $\{1,2\}$. This part is conditional throughout.

## What it says

For small support the last term in (b) also gives
$P>k/(2195w\ln k)$ in (c), by splitting at $P=k$.
The same argument gives $R>k/(2195\ln k)$. Small orders improve
the exponent on $P$ from one half to $1/(1+b)$.

## What it does not give

On an integral cycle $D$ divides $N$. A large factor of $D$ may
disappear completely in $q$. The raw bounds give neither (H) nor
a prohibition on all such cancellations. No claim excludes escape.

## What was on file and what is new

The [[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|primitive ladder discussion]]
proposes summing valuation bounds. Part (b) carries this out even
at coprime totals. Part (a) instead uses the valuation at three
after moving the prime power to the other side.
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80(i,ii)]]
controls primitive parts on multiples of a direction.
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]]
bounds the reduced denominator when the circuit count is fixed.
Hypothesis (H) would allow all circuit counts.

**The search behind "new".** The internal comparison covered
claim statements, pending work, and the primitive ladder argument
for factors of differences, site support, and reduced denominators.
No external priority is claimed.

## Standing

Proved at tier 0, recorded by Plasma AI. The working text
*Diophantine Height, Sufficient Restricted abc and S-Unit Bridges*
supplied the two valuation arguments in Theorem 3 and the open
hypothesis (3.7) in Theorem 2B. The original writer and initial
referee models are unconfirmed. Two separate GPT-6 readers,
independent of the source writer, checked those arguments.
One, independent of the card author, derived the constant-branch
refinement in (a). The other wrote this card, derived the
specializations, split the small-prime range at seven, and
obtained the reduced denominator bound by rotating to a minimum.
The source readings do not verify this rewrite.

**Dependency roles.** Use
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud and Laurent, Theorem 3]]
at three on $2,p$ in (a) and at $p$ on $2,3$ in (b).
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart, Proposition 5.1]]
bounds the prime sum through $P$ in (b). The library records both
statements as checked. We take their proofs as given.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
bounds the real logarithmic difference in (b) and (d), retaining
its prime estimates, Khinchin inputs, and finite certificates.
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
supplies the odd-count floor in (c) and (d), including its finite
descent.
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80(iii)]]
gives the stronger conditional floor in (c).
All three corpus inputs are tier 0.

## How to verify

Read the [proof](_proof.md), especially the crossed height
parameters in part 1 and the small-prime losses in part 2.
Run the [[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/_index|constant checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/main.py
~~~

## Roadmap

A uniform proof of (H) with the indicated onset would settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the positive cycle question]].
It remains open even to force enough of the large prime factors
to survive reduction for unrestricted primitive words.
