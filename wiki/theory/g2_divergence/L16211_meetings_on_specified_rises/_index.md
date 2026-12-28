---
name: theory/g2_divergence/L16211_meetings_on_specified_rises
desc: |
  The fourth-rise example of Subbarao has 109 smaller odd
  visitors, all with the same peak. No smaller start reaches
  the preceding or side sites. All four examples persist at
  positive density with the entire lists of arrivals.
tags: []
sources: []
id: L16211
statement: |
  On positive odd starts S(x)=odd part of 3x+1. For
  (a,r,n,k)=(231872130919,3,9,3),(267781664615,3,9,3),
  (641257172839,3,9,5),(14128432524415,8,8,4), write u=S^r a,
  q=S^k u, p=S^(k-1) u, t=(S^n u-21)/64, h=2u-1. At q the
  numbers of smaller odd visitors are 1,26,3,109. Of these
  1,19,1,77 are prime to three. No such unit visits p,t,h.
  In row four no smaller positive integer reaches p,t,h under
  the shortcut. All unit visitors to q have equal maximum odd
  site within each row. Their least odd times are 78,51,39,62,
  attained uniquely. For each row a'=a+2^b 3^K m, b=21 if r=3,
  26 if r=8, preserves these word lists and peak ties except on
  sets of m of natural densities summable in K>=1. Peak values
  and starts change affinely. [map: S and positive shortcut T]
status: proved
tier: 0
depends_on:
- L16210
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16211_meetings_on_specified_rises

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16211_meetings_on_specified_rises/_proof|_proof]]: List arrivals with bounded peak by odd inversion. A last
unlisted small site must begin an excursion through the
cutoff. Check these excursions and copy the lists by slope.

[[theory/g2_divergence/L16211_meetings_on_specified_rises/evidence/_index|evidence/]]: Reconstruct the four odd trees, certify completeness by
checking the excursions above the cutoff, and verify
every visitor's time, peak, and affine coefficients.

***

**In the fourth example every one of 109 smaller odd visitors
minimizes the peak. Only one minimizes the time.**

## Statement

Take positive odd $a$ and write $Sx$ for the odd part of $3x+1$.
Put $u=S^ra$, $y=S^nu$, and
$$
      p=S^{k-1}u,\qquad q=Sp,\qquad t=(y-21)/64,\qquad h=2u-1.
$$
The first $r$ exponents $\nu_2(3x+1)$ are $1,1,2$ for $r=3$
or six ones and two twos for $r=8$. Next come $n$ ones and a
seven. A rise means one of these $n$ steps with exponent one.
Use the following four cases of Muralidhara Subbarao.

| Row | $a$ | $(r,n,k)$ | $p$ | $q$ |
|---|---:|---|---:|---:|
| I | 231872130919 | (3,9,3) | 880389497087 | 1320584245631 |
| II | 267781664615 | (3,9,3) | 1016733507839 | 1525100261759 |
| F | 641257172839 | (3,9,5) | 5478239988287 | 8217359982431 |
| D | 14128432524415 | (8,8,4) | 305518730029631 | 458278095044447 |

A visitor at $z$ is an odd start $0<x<a$ with $S^jx=z$
at any $j\ge0$. A unit visitor is prime to three. Count all
visitors at $q$ and the units among them. The last three
columns give the unique fastest unit start $X$, its time $j$
in odd steps, and the maximum $P$ of the odd sites from $X$
through $q$.

| Row | All | Units | $X$ | $j$ | $P$ |
|---|---:|---:|---:|---:|---:|
| I | 1 | 1 | 213765551263 | 78 | 832857766091045 |
| II | 26 | 19 | 214019855599 | 51 | 231363358228325 |
| F | 3 | 1 | 584444299775 | 39 | 1662138592001837 |
| D | 109 | 77 | 11895998569631 | 62 | 292967176826292353 |

There is one arrival per visitor at each target. All visitors
to $q$ have the displayed peak except for $178521109743$ in
row II, which maps to $a$ in one step. This is the sole
visitor at $p$ in II. There is none at $p$ in the other rows.
At $t$ the only visitor in each of I, II, and F is
$(2t-1)/3$, a multiple of three. There is none in D. No
visitor reaches $h$ in any row. In rows I, F, and D, $X$
is uniquely fastest even among all odd visitors.

For each row put $b=21$ if $r=3$ and $b=26$ if $r=8$. Change
$a$ to
$$
                     a'=a+2^b3^K m,\qquad K,m\ge1 .
$$
Outside sets of $m$ of natural densities summable in $K$,
these conclusions persist. Specifically, the reference
exponents above and the exact lists of arrival words at the
four targets are unchanged, including eligibility modulo six.
All sites on the copied paths vary affinely in $a'-a$. Each
group sharing a peak in the table still shares one, at the
corresponding indices. In particular each pattern holds on a
set of positive natural density among starts.

## What it says

Among unit competitors $q$ is the first shared odd site. For
the ordinary shortcut $T$ with **all** smaller positive starts
allowed, the first contact dates $(H,B)$ counting shortcut
steps and odd steps are
$$
                  (7,6),\quad(0,0),\quad(9,8),\quad(14,12).
$$
Row D answers all three outstanding exclusions in
[[../library/subbarao_2026_collatz_companion/section_22_4|Section 22.4]].
In particular there is no later competitor with peak at least
$10^6a$ at any of $p,t,h$.

## What it does not give

The words end at the specified targets. This does not prescribe
the future beyond them, and the count of odd starts does not
include their even multiples.

## What was on file and what is new

Subbarao gives the four starts and the optima in time and peak
among starts coprime to six. His [[../library/subbarao_2026_collatz_companion/section_21_1|third-rise examples]]
and [[../library/subbarao_2026_collatz_companion/section_22_3|fifth-rise example]]
have unrestricted first contact among units. In F his uniqueness
test covers $j\le60$ or peak $<100P$. In D he proves two
peak minimizers and excludes unit visits to $p,t,h$ for $j\le62$
or peak $<10^6a$. Here the full counts remove the cutoffs and
give entire families. The comparison concerns these examples
and does not assert priority for the general method.

## Standing

Proved, tier 0. The witness data and exclusion arguments were
rederived, with a separate reading of the source and independent
checks of the finite computations by mathematical readers
(GPT-6). This is a computational proof with explicit arithmetic
bounds. It assumes no result from the author's formalizations.

**Dependency roles.** [[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_index|L16210]]
transfers all visitors under the stated proportional bound.
The four initial counts are independent of that result.

## How to verify

Use the [[theory/g2_divergence/L16211_meetings_on_specified_rises/evidence/_index|full check]].
The short check confirms the paths and slopes below a fixed
height. Completeness requires the forward part of the full check.

## Roadmap

These are individual dates with positive-density families. A
uniform theorem for late meetings would need estimates as the
prescribed date grows.
