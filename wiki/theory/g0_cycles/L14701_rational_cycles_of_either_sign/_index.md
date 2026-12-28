---
name: theory/g0_cycles/L14701_rational_cycles_of_either_sign
desc: |
  A nonzero rational cycle of the shortcut map has one sign. With
  s = 1 for a negative cycle and 0 otherwise, its least magnitude mu
  satisfies (3 mu - s)|n ln 2 - K ln 3| < K and mu < 2^53 K^(31/6).
  For nonzero integer cycles of 3x + c with odd c the latter bound
  applies to the least magnitude divided by |c|.
tags: []
sources: []
id: L14701
statement: |
  T(x) = x/2 for x of even numerator and (3x + 1)/2 for x of odd
  numerator, on the rationals of odd denominator. Let a cycle of T
  other than {0} have n points, K odd points (points of odd
  numerator) and least absolute value mu, and let Lambda =
  n ln 2 - K ln 3 and alpha = log2 3.
  (a) All points have one sign, K >= 1, mu is attained at an odd
  point, and 2^n = prod (3 + 1/x) over the odd points x. Put s = 0
  if the points are positive and s = 1 if they are negative. On a
  negative cycle every odd point is below -1/3.
  (b) Lambda has the sign of the points, and
  (3 mu - s)|Lambda| < K.
  (c) Hence 3 mu - s < 2^53 K^(31/6); 3 mu - s < 8230 K^2/ln 2 if
  K <= 2^8192; and 3 mu - s < 57 K^2/ln 2 if K <= 2^48.
  (d) Let c be odd and let a cycle of y -> y/2 (y even),
  (3y + c)/2 (y odd) on the nonzero integers have K odd elements
  and least absolute value z. If y and c have the same sign,
  3z < 2^53 |c| K^(31/6); if they have opposite signs,
  3z - |c| < 2^53 |c| K^(31/6). The forms of (c) with 8230 K^2/ln 2
  and 57 K^2/ln 2 hold with the same factor |c|.
  (e) If 2 K^2 <= (3 mu - s) ln 2, then n/K in lowest terms is a
  convergent of alpha, below alpha on a negative cycle and above it
  on a positive one.
  The proof uses L14700, Corollary 6.2 of the proof of L13505, and,
  for (e), Khinchin's Theorem 19 (Legendre's criterion) as stated.
  [map: shortcut T on rationals of odd denominator, and shortcut 3x+c]
status: proved
tier: 0
depends_on: [L13505, L14700]
created: 2026-12-24T10:50:53Z
updated: 2026-12-27T03:20:49Z
---

# theory/g0_cycles/L14701_rational_cycles_of_either_sign

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_proof|_proof]]: The map cannot cross zero inside a cycle. The product of the
odd steps gives the identity, and the logarithm is bounded
above at each sign. The lower bounds of L14700 and of
Corollary 6.2 of L13505 then give the ceilings.

[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence/_index|evidence/]]: Exact tests of every clause on the cycles of all primitive
parity words of length at most 16 and on the integer cycles of
3y + c for odd |c| at most 199, with the sign rule, the product
identity, both ceilings and the convergent clause.

***

**On rationals of odd denominator, a cycle of the shortcut map
keeps one sign, and at either sign its least absolute value is at
most a power of its odd count.**

## Statement

On the rationals of odd denominator let $T(x)=x/2$ when the
numerator of $x$ is even and $T(x)=(3x+1)/2$ when it is odd. Take a
cycle of $T$ other than $\{0\}$ with $n$ points, $K$ odd points
(points of odd numerator) and least absolute value $\mu$. Put
$\alpha=\log_2 3$ and $\Lambda=n\ln2-K\ln3$.

* **(a)** All points have one sign, $K\ge1$, $\mu$ is attained at an
  odd point, and
  $$
   2^n=\prod_{x\ \text{odd point}}\Bigl(3+\frac1x\Bigr).
  $$
  Put $s=0$ for a cycle of positive points and $s=1$ for a cycle of
  negative points. On a negative cycle every odd point is below
  $-1/3$.
* **(b)** $\Lambda$ has the sign of the points, and
  $(3\mu-s)|\Lambda|<K$.
* **(c)** Hence $3\mu-s<2^{53}K^{31/6}$. If $K\le2^{8192}$ then
  $3\mu-s<8230K^2/\ln2$, and if $K\le2^{48}$ then
  $3\mu-s<57K^2/\ln2$.
* **(d)** Let $c$ be odd and take a cycle of $y\mapsto y/2$ ($y$
  even), $(3y+c)/2$ ($y$ odd) on the nonzero integers, with $K$ odd
  elements and least absolute value $z$. If its elements have the
  sign of $c$, then $3z<2^{53}|c|K^{31/6}$. If they have the
  opposite sign, then $3z-|c|<2^{53}|c|K^{31/6}$. The forms of (c)
  with $8230K^2/\ln2$ and $57K^2/\ln2$ hold with the same factor
  $|c|$.
* **(e)** If $2K^2\le(3\mu-s)\ln2$, then $n/K$ in lowest terms is a
  convergent of $\alpha$, below $\alpha$ on a negative cycle and
  above it on a positive one.

The proof uses
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]],
Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
and, for (e), Khinchin's Theorem 19 (Legendre's criterion) as
stated.

## What it says

The integer cycle facts of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] hold at
either sign once the logarithm is bounded from the correct side. On
a negative cycle every factor $3+1/x$ lies in $(0,3)$, and
$-\ln(1-u)<u/(1-u)$ with $u=1/(3|x|)$ gives
$-\Lambda<\sum1/(3|x|-1)\le K/(3\mu-1)$. The two-sided lower bounds
for $|\Lambda|$ then give the ceilings of (c). For the maps $3x+c$
the substitution $x=y/c$ turns an integer cycle into a cycle of $T$
whose sign is the product of the signs of $y$ and $c$. The case
$c=-1$ is the map $3x-1$, which
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]]
takes further. By L14700 (a) the exponent $31/6$ can be replaced by
$98/19$ throughout.

## What it does not give

No cycle is excluded. The ceilings bound the least point by a power
of the odd count; they do not bound the odd count. For
$K\le2^{8192}$ they are quadratic in $K$, which still allows
cycles of every length. On positive integer cycles of $3x+1$ the
ceiling $3z<2^{53}K^{31/6}$ is that of L13505 (b) and nothing new.

## What was on file and what is new

L3 (i) to (iv) give the product identity, the bound
$\Lambda<K/(3x_{\min})$ and the convergent window for positive
integer cycles of $3x+1$, and L3 (v) notes that these positive
forms fail on negative cycles.
[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6]] (ii) and
(iii) write each point of a rational cycle as $\rho(s)/(2^n-3^K)$ for
a rotation $s$ of its parity word, with $\rho(s)>0$; this gives the
sign rule of (a) and the sign of $\Lambda$ in (b). The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|route's page on minimum pinning]]
bounds the least point of a positive rational cycle by
$1/(2^{n/K}-3)$, which gives (b) on positive cycles.
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573]]
(a) bounds the least element of an integer cycle of $3x-1$, the
negative of a negative integer cycle of $T$, by
$\lfloor1/(3-2^{n/K})\rfloor$, and
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011]]
(a) by a smaller number $Q$. Since $3-2^{n/K}=3(1-e^{\Lambda/K})$,
the first bound gives (b) on negative integer cycles.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b) gives $z<(2^{53}/3)K^{31/6}$ for positive integer cycles. The
proof of
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]
bounds the negative logarithm in a similar way for its cycles of
toll $-1$ and multiplier $3^d$, in its display (6). In the proof of
Theorem 3.14 of
[[../library/belaga_mignotte_1998_embedding_3x1_in_3xd/_index|Belaga and Mignotte]],
as the library's card reports it, the least element of a cycle of
$k$ odd steps of their map $3n+d$ is at most $dk^C(3/2)^{k-1}$, with
an effective constant $C$ that is not printed. New here are (b) on
negative cycles of rationals that are not integers, the convergent
window (e) for rational cycles and below $\alpha$, and the ceilings
of (c) and (d) on negative cycles, which need the two-sided bound of
L14700; on positive cycles those ceilings join the route's bound with
L13505 (b).

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for negative cycles, the maps $3x-1$, $3x+c$
and $3x+d$, rational cycles of either sign, the bounds $K/(3z-1)$ and
$1/|2^{A/K}-3|$, the least absolute value of a cycle, lower
convergents and the sign of a rational cycle found L3, L6,
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]],
[[theory/g0_cycles/L905_coarse_negative_cycle_burden/_index|L905]]
(conditional on an unproved estimate), L13573, L15011, L13693
(conditional, and on positive cycles only), the route's page on
minimum pinning, the rational cycle constructions of the area and the
library's card on Belaga and Mignotte, and no bound on the least
point of a negative cycle of rationals that are not integers and no
ceiling polynomial in $K$ on negative cycles. No search of the
literature outside the repository was made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. The statement and its argument, the
negative forms and the maps $3x+c$, come from a working text by
Claude Opus (versions 5.5 and 5.6). A second reader, a separate
fresh-context session of Claude Opus (versions 5.5 and 5.6) charged
to refute that text, found them to hold. The card's author, a
separate session of Claude Opus (versions 5.5 and 5.6) that took no
part in the working text or its check, derived each step of the
proof on this card and tested the statement on all primitive parity
words of length at most 16 and on the integer cycles of $3y+c$ for
odd $|c|\le199$. L14700, Corollary 6.2 of the proof of L13505 and
Khinchin's Theorem 19 are used as stated. Before the card was filed,
a further separate fresh-context session of Claude Opus (versions
5.5 and 5.6) rederived each step of the proof and ran the evidence;
that reading is not a review under the verification rules and
confers no tier. Every reader is a language model in its own context
and none is a human reader; the author and the readers are one model
family in separate contexts.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] gives
$|\Lambda|>2^{-53}K^{-25/6}$ at both signs, used in (c) and (d).
Corollary 6.2 of the proof of the tier 0
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
gives the quadratic forms for $K\le2^{8192}$ and $K\le2^{48}$; it
rests on Khinchin's Theorems 13 and 19. Clause (e) uses Khinchin's
Theorem 19 directly. Through L14700 the proof also rests on the
published bounds on primes that L13505 uses.

## How to verify

In the [proof](_proof.md) check the sign rule at $-1/3$, the
inequality $-\ln(1-u)<u/(1-u)$ for $0<u<1$, and the substitution
$x=y/c$, which keeps the parity of the numerator because $c$ is
odd. Then run the
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence/_index|evidence program]],
which tests every clause on cycles from parity words and from the
maps $3y+c$.

## Roadmap

Clause (e) turns a lower bound on the least point into the
statement that $n/K$ is a convergent. With a verified range for the
least point this bounds $K$ from below, as
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]]
does for $3x-1$. The same can be done for any $3x+c$ whose small
cycles are known.
[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|L14722]]
uses clause (d) as stated to bound the cycles of spread at most $5/2$
for every odd $c$ prime to 3, and to list them for $|c|\le2000$.
