---
name: theory/g0_cycles/L14703_denominator_floor_quadratic_height
desc: |
  The height ceiling and denominator floor of L13575 with
  quadratic constants for K/g <= 2^8192 and exponent 31/6 for
  all K/g, at both signs of 2^n - 3^K. The unit seam floor of
  L13575 (3b) follows with 2 log2 K + 17.54.
tags: []
sources: []
id: L14703
statement: |
  Use the notation of L13575: T is the shortcut map, n > K >= 1
  are integers with Delta = 2^n - 3^K != 0 (either sign), g =
  gcd(n, K), k = K/g, and for a primitive binary word w of length
  n and weight K, H(w) is its height, q(w) its reduced denominator,
  D_+(w) its one-sided staircase discrepancy and l_sep(w) its
  combined separation.
  (1) If k <= 2^8192, then H(w) < 5938 2^(D_+(w)) k^2 and
  log2 q(w) > l_sep(w) - D_+(w) - 2 log2 k - 12.54.
  (2) For every k, H(w) < 2^(D_+(w) + 53) k^(31/6) and
  log2 q(w) > l_sep(w) - D_+(w) - (31/6) log2 k - 53.
  (3) Let n > K >= 1 be coprime and let w be obtained from the
  balanced word of L13575 (3b) by moving at most r of its ones by
  +1 or -1 with the order kept. If K <= 2^8192, then
  log2 q(w) > n/(r + 1) - 2 log2 K - 17.54, so q(w) > 1 whenever
  r + 1 <= n/(2 log2 K + 17.54). For every K,
  log2 q(w) > n/(r + 1) - (31/6) log2 K - 57.01, so q(w) > 1
  whenever r + 1 <= n/((31/6) log2 K + 57.01).
  The proof uses L13575, L14700 and Corollary 6.2 of the proof of
  L13505, and through them the published results that L13505 uses.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13505, L13575, L14700]
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14703_denominator_floor_quadratic_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_proof|_proof]]: Bound p/k - log2 3 from below at the reduced pair by
Corollary 6.2 of L13505 or by L14700, at either sign, and
insert it in the exact height ceiling and the master floor of
L13575.

[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence/_index|evidence/]]: Exact checks of the constants 5938, 12.54, 17.54 and 57.01,
and tests of the height ceilings, the master floor and the
unit seam floor on every primitive word of length at most 14
and on seam moves of balanced words.

***

**The denominator floor of L13575 loses only $2\log_2(K/g)$ to the
height for $K/g\le2^{8192}$, and $(31/6)\log_2(K/g)$ beyond, at
both signs of $2^n-3^K$.**

## Statement

Use the notation of
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]:
$T$ is the shortcut map, $n>K\ge1$ are integers with
$\Delta=2^n-3^K\ne0$ of either sign, $g=\gcd(n,K)$ and $k=K/g$. For
a primitive binary word $w$ of length $n$ and weight $K$, $H(w)$ is
its height, $q(w)$ its reduced denominator, $D_+(w)$ its one-sided
staircase discrepancy and $\ell_{\mathrm{sep}}(w)$ its combined
separation.

* **(1)** If $k\le2^{8192}$, then $H(w)<5938\cdot2^{D_+(w)}k^2$ and
  $$
   \log_2q(w)>\ell_{\mathrm{sep}}(w)-D_+(w)-2\log_2k-12.54 .
  $$
* **(2)** For every $k$, $H(w)<2^{D_+(w)+53}k^{31/6}$ and
  $$
   \log_2q(w)>\ell_{\mathrm{sep}}(w)-D_+(w)-\tfrac{31}6\log_2k-53 .
  $$
* **(3)** Let $n>K\ge1$ be coprime and let $w$ be obtained from the
  balanced word of L13575 (3b) by moving at most $r$ of its ones by
  $\pm1$ with the order kept. If $K\le2^{8192}$, then
  $$
   \log_2q(w)>\frac n{r+1}-2\log_2K-17.54,
  $$
  so $q(w)>1$ whenever $r+1\le n/(2\log_2K+17.54)$. For every $K$,
  $\log_2q(w)>n/(r+1)-(31/6)\log_2K-57.01$, so $q(w)>1$ whenever
  $r+1\le n/((31/6)\log_2K+57.01)$.

The proof uses L13575,
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] and
Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
and through them the published results that L13505 uses.

## What it says

The exact ceiling of L13575 (1),
$H(w)<2^{D_+(w)-1}\bigl(1+1/((\ln2)|p/k-\theta|)\bigr)$, needs a
lower bound for $|p/k-\theta|$ at either sign, since $\Delta$ may
have either sign. L13575 takes it from L328, with exponent $14.3$.
Corollary 6.2 of L13505 gives $1/(8230k^2)$ for $k\le2^{8192}$ and
L14700 gives $2^{-53}k^{-31/6}/\ln2$ for every $k$. The height then
grows like $k^2$, not $k^{14.3}$, in the first range.

For $2\le k\le2^{8192}$ clause (1) is sharper than the L328 form of
L13575 (1), and clause (3) with $K\ge2$ is sharper than L13575 (3b),
whose threshold is $14.3\log_2K+13.028$. For $k\ge31$ clause (2) is
sharper than the L328 form, and above $2^{8192}$ it is the sharper
of the two forms that apply. By L14700 (a) the exponent $31/6$ can
be replaced by $98/19$ throughout.

## What it does not give

At $k=1$ the constants here are worse than those of L13575. Clauses
(2) and (3a) of L13575, the low-complexity and Hamming floors, are
not restated; the same substitution improves their constants in the
same way but is not checked here. As in L13575, typical words have
$\ell_{\mathrm{sep}}(w)=O(\log n)$, and the floor gives nothing for
them.

## What was on file and what is new

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
gives the exact ceiling, the master floor and the unit seam floor,
with constants from L328. For one or two units of displacement,
[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]]
(iii) gives $q(w)>3^{\lceil K/5\rceil}/(28(2K)^{13.3})$, from Rhin's
inequality. That result also allows moving one position by two
units. In (3) each affected position moves by one. For
$4\le K<n<2K$ and $r\le2$ the main term $n/(r+1)>K/3$ is larger
than $(K/5)\log_2 3$, but L15014 settles $q(w)>1$ throughout
that range for strictly ordered positions. Its formal exceptions
at $(K,n)=(5,8)$ have a zero gap. Clause (3) gives the exclusion
for large $n$ and allows arbitrary $r$. New here are the quadratic
and $31/6$ forms and the
thresholds $2\log_2K+17.54$ and $(31/6)\log_2K+57.01$.

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for the constants $12.54$, $17.54$ and
$57.01$, the threshold $2\log_2K$, later uses of L13575, and
denominator floors for words near the balanced word found L15010,
L15013 and L15014, which bound such denominators with Rhin's
exponent, and no restatement of L13575 with other approximation
constants. No search of the literature outside the repository was
made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. The substitution and its argument
come from a working text by Claude Opus (versions 5.5 and 5.6). A
second reader, a separate fresh-context session of Claude Opus
(versions 5.5 and 5.6) charged to refute that text, found clauses
(1), (2) and (3) to hold. The card's author, a separate session of
Claude Opus (versions 5.5 and 5.6) that took no part in the working
text or its check, derived the constants and checked them in exact
arithmetic. The parts of L13575 named below, L14700 and Corollary
6.2 of the proof of L13505 are used as stated. Before the card was
filed, a further separate fresh-context session of Claude Opus
(versions 5.5 and 5.6) rederived each step of the proof and ran the
evidence; that reading is not a review under the verification rules
and confers no tier. Every reader is a language model in its own
context and none is a human reader; the author and the readers are
one model family in separate contexts.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
supplies the exact ceiling $H(w)\le2^{D_+(w)-1}t/|t-1|$, the bound
$t/|t-1|<1+1/((\ln2)|p/k-\theta|)$, the master floor
$q(w)>2^{\ell_{\mathrm{sep}}(w)}/H(w)$, and, for (3), the bounds
$\ell_{\mathrm{rep}}(w)\ge\lceil n/(r+1)\rceil-2$ and $D_+(w)<3$. These
parts of L13575 do not use L328. Corollary 6.2 of the proof of the
tier 0 [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
gives the quadratic constants; it rests on Khinchin's Theorems 13 and
19. The tier 0
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] gives
the forms for every $k$, and rests on the published bounds on primes
that L13505 uses.

## How to verify

In the [proof](_proof.md) check that the lower bounds are applied at
the reduced pair $(p,k)$, at either sign, and the arithmetic of the
four constants. Then run the
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence/_index|evidence program]],
which checks the constants and tests (1), (2) and (3) on small words.

## Roadmap

Apply the same substitution to L13575 (2) and (3a). The floor of
(3) is linear in $n$ with a loss of $2\log_2K$; it excludes integer
cycles among unit seam moves of balanced words once $n$ exceeds
$(r+1)(2\log_2K+17.54)$.
