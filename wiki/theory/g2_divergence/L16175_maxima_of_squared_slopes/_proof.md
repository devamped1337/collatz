---
name: theory/g2_divergence/L16175_maxima_of_squared_slopes/_proof
desc: |
  Compute first visits to one and separate routes through 53. A
  bound on the starts entering the table in one step gives a
  uniform error for each competing site.
tags: []
sources: []
created: 2026-12-27T10:44:12Z
updated: 2026-12-27T10:45:34Z
---

# theory/g2_divergence/L16175_maxima_of_squared_slopes/_proof

***

For [[theory/g2_divergence/L16175_maxima_of_squared_slopes/_index|L16175]]
we use the mass identity (2), its source tail bound, and the parity coding
in
[[theory/g2_divergence/L16173_pressure_and_peak_height/_proof|L16173, §§1 and 2]].
As there, $F$ takes the odd part of $3x+1$ on positive odd $x$, $G_m$ sums
the first $m$ gaps, and $A_m$ multiplies the $m$ factors $a(x)=3x/(3x+1)$.
The
[[theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence/_index|finite computation]]
uses the exact comparisons below. The analytic tail estimates apply to all
omitted positive odd starts, including any that never visit one.

## 9. Exact maxima and the omitted mass

For depths 1 through 46, propagate all odd starts through 8191, storing
current odd site and total gap. At each site sum $9^m/(4^{G_m}y^2)$ over
its arrivals. The exact finite comparison gives a gap greater than
$1/16382$ between the claimed partial winner and every rival, covering the
whole omitted mass by the cited source tail bound. The winner is 1 at 1
through 13 and 41 through 46. At 14 through 40 it is $F^m(27)$, including
445 and 167 at dates 17 and 18, and 5 at 40. At depth 85 the same
computation with starts through 32767 makes **53** a maximizer of the truncated
mass with strictly greater mass than at 1. The omitted mass matters there.

### 9.1. First arrivals

Set $C=2^{28}-1=268435455$. For each odd $x\le C$ record the first odd date
$t$ at 1, total shortcut time $g$ to that date and a bit for passage
through 53 including the initial label. Use the date-zero record at 1. In
increasing order of starts, follow odd steps from each larger start until
below that start, concatenating the cached record there, adding the two
times and taking the logical OR of the bits. The code may skip an earlier
descent within a block. It only needs to stop at a smaller odd label
without skipping 1 or an unrecorded 53 in the interior. Check bounds before
packing each record. Use 16 low bits for shortcut duration, the next 15 for
the first odd date, and the high bit for passage through 53.

Here is the jump rule for any current odd label $y\ge2^{16}$. For each odd
residue $b<2^{16}$ start with $v=b$, $a=1$ and apply shortcuts to $v$,
multiplying $a$ by 3 at each odd departure. Stop at time $g=15$ or at an
odd site with $a<2^g$, whichever occurs first. Before that stop every odd
departure has multiplier $a/2^g\ge1$, hence the actual site is at least $y$
by the nonnegative offset. By the parity coding in §2 of
[[theory/g2_divergence/L16173_pressure_and_peak_height/_proof|L16173, §§1 and 2]]
the output is exactly
$$
 v+(a\,2^{16-g})\lfloor y/2^{16}\rfloor .
$$
If even, strip all remaining powers of two and count them. All parities
through time 15 were determined by $b$, so no hidden odd departure can be 1
or 53. Smaller current labels use ordinary odd steps with the bit tested at
departure. The output of a block is either processed next or included by
the cached record. These facts prove the enumeration by induction. No
global convergence premise is needed.

The full enumeration resolves all $134217728$ starts, with 6169 distinct
records, maximum first date 359 and largest count at one date $2363547$.
Define $H_t$ as the sum of $9^t4^{-g}$ for date $t$, $J_t$ as its part with
bit set, and $n_t$ as the number of starts at that date. The partial mass
at 1 is
$$
 R_{-1}=0,\qquad R_m=H_m+(9/16)R_{m-1}
$$
using the gap-two return. These symbols in §9 are local to this
computation.

For a rival $y\ne1$ with enumerated arrivals at $m\ge1$, the remaining time
$r>0$ to 1 is common, so every arrival is in $H_{m+r}$. The remaining $r$
steps multiply the arriving mass by $A_r(y)^2$. Undoing this factor gives
an upper bound $H_{m+r} A_r(y)^{-2}$. All $r$ departures are distinct odd
units modulo three greater than 1, since every odd output is a unit and any
repetition prevents a first hit. Thus with $u_j=5,7,11,13,\ldots$ the
increasing list of these possible units and
$K_r=\prod_{j=1}^r a(u_j)^{-2}$, use the bound $H_{m+r}K_r$. At $r=2,3$
replace it by
$$
 \max\left\{(H_{m+r}-J_{m+r})K_r,\quad
 J_{m+r}\,[a(53)a(5)a(35)^{r-2}]^{-2}\right\}.
$$
Indeed $53\to5\to1$, so the bit is common to each competitor at these lags,
and 35 is the least odd parent of 53 by the gap congruence. At lag two the
bit is equivalent to $y=53$, and at lag three to $Fy=53$. At lag one
earlier visits to 53 may mix with other routes. Let $W_m$ be the maximum of
the bounds over positive $r\le359-m$. A rival absent from the enumeration
has partial mass zero.

### 9.2. A smaller tail for any one rival

We can charge the starts above $C$ that enter the enumeration in one step
to just **one date**. For all other starts above $C$ we retain a global
bound. Precisely, every nonroot site at time $m\ge1$ receives omitted mass
at most
$$
 T_C=\frac3{8C}+\frac{10}{C^2}
       +\frac{16\max_t n_t}{15 C^2}.                              \tag{15}
$$
If both $x>C$ and $Fx>C$, split by gap $g$. The possible $x$ form part of a
progression of spacing $2^{g+1}$, because $3x+1\equiv2^g\pmod{2^{g+1}}$.
They exceed $L_1=C$ for gap one, and $L_g=2^g C/3$ for $g\ge2$ since
$Fx\ge C+2$. For a progression above $L$ of spacing $d$ the
reciprocal-square sum is at most $1/L^2+1/(dL)$ by separating the first
term and integrating. Here the linear terms sum to
$1/(4C)+(3/(2C))\sum_{g\ge2}4^{-g}=3/(8C)$, and the square terms to
$(1+9/12)/C^2=7/(4C^2)<10/C^2$.

For $x>C$ with $z=Fx\le C$, a nonroot arrival first hits 1 at time $m+r$
for some common $r>0$, so $z$ belongs to just the date $m+r-1$. If the
rival never hits 1 there is no such contribution. A multiple of three has
no parent. For other fixed $z$, the compatible gaps among these parents run
in steps of two, and the first transported weight $9/(4^g z^2)$ is at most
$1/C^2$ since it equals $9/(3x+1)^2<x^{-2}$. Their sum is at most
$16/(15C^2)$ by the ratio $1/16$. Later transport is contractive. This
proves (15), including rivals with no enumerated arrivals.

### 9.3. Comparisons

The exact comparison verifies $R_m>W_m+T_C$ for each $41\le m\le123$. Here
are outward roundings in units of $10^{-12}$.

| $m$ | Floor of $R_m$ | Ceiling of $W_m$ | Lag giving $W_m$ |
|---:|---:|---:|---:|
| 83 | 149376 | 140052 | 4 |
| 85 | 122203 | 109184 | 2 |
| 106 | 12118 | 5535 | 7 |
| 110 | 6532 | 4698 | 4 |
| 118 | 4036 | 2079 | 1 |
| 120 | 3339 | 1281 | 5 |
| 121 | 2938 | 1232 | 4 |
| 122 | 2652 | 991 | 1 |
| 123 | 2362 | 786 | 2 |

Substituting the modal count gives $T_C=458597433/320255971115809000$. The
ceiling of $10^{12}T_C$ is 1432. The smallest unrounded $R_m-W_m$ occurs at
123. At that date the floors of $10^{12}(R_m-W_m)$ and
$10^{12}(R_m-W_m-T_C)$ are 1577 and 145. The comparisons use the exact
fractions before any rounding. The entire tail $1/(2C)$ would be larger
than the retained separation there. This proves the claimed unique maxima
globally. This comparison does not determine the winner at depth 124.
