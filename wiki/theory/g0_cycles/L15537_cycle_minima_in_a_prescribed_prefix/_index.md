---
name: theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix
desc: |
  Count positive rational cycles whose minimum has any prescribed
  admissible parity prefix and lies just below a fixed real value.
  Even with full denominator, their simultaneous real and 2-adic
  limits are exactly the pairs passing all prefix comparisons.
tags: []
sources: []
id: L15537
statement: |
  On rationals of odd denominator use T(u)=u/2 for even numerator,
  T(u)=(3u+1)/2 for odd. For a binary departure word w, let F_i
  apply the prescribed branches through the first i letters, a_i
  their number of ones, and z(w) the 2-adic start with parities w
  for infinite w. A prefix of length k is admissible at real x>0
  if F_i(x)>=x for 1<=i<=k. Let r be the minimum of a positive
  rational cycle of least period N. Full means reduced denominator
  2^N-3^a_N.
  The accumulation set of distinct (r,r) in Z_2 x R_{>0} equals
  {(z(w),x): every prefix of w is admissible at x}. This holds
  even requiring full denominator and approach strictly from below
  in the real coordinate. Collatz holds iff this set contains
  no (m,m) with m an integer greater than one.
  Fix x>0, 0<epsilon<x, theta=log_2 3 and 0<rho<1/theta.
  Put c=1/(3x+1). Take any nonempty open interval I with closure
  in {0<u<1: x(1-2^(-u))<c epsilon/3}. For any nonempty prefix
  admissible at x set b=log_2((F_k(x)+1)/x), L=ceil(theta t+b)
  for a positive integer t, N=k+L, Delta=2^N-3^(a_k+t).
  Require t/L>=rho and L-theta t-b in I. As L tends to infinity,
  the number of cycles of least period N and weight a_k+t whose
  minimum realizes this prefix and lies in (x-epsilon,x) is
  comparable to (1+b) binom(L,t)/L. If L/(ln N)^4 tends to
  infinity the count requiring full denominator is comparable
  to this expression times phi(Delta)/Delta. Constants depend
  only on x, epsilon, rho and I. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15536]
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_proof|_proof]]: Enclose the possible suffixes in a shifted positive bridge.
Prescribe initial ones and terminal zeros to get a second
bridge whose fixed point is a strict minimum.

[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence/_index|evidence/]]: Enumerate suffixes at five integer starts and one formal
real input. Check strict comparisons, exact displacement,
and reduced denominators.

***

**Every finite prefix that keeps the formal orbit above or
at its starting value admits many rational cycles with a
minimum just below that value.**

## Statement

Use shortcut $T$ on rationals of odd denominator, with parity
of the reduced numerator. For a binary word $w$, let $F_i$
apply the first $i$ branches in order, $u\mapsto u/2$ at
zero and $u\mapsto(3u+1)/2$ at one. Set $F_0(u)=u$.
Write $a_i$ for the number of ones through these $i$ steps.
For infinite $w$ let $z(w)\in\mathbb Z_2$ be the unique
start with this sequence of departure parities.

A prefix of length $k$ is **admissible** at $x>0$ real when
$$
                 F_i(x)\ge x\qquad (1\le i\le k).
 \tag{1}
$$
The branches are prescribed. The real input has no parity
condition in (1). Count positive rational cycles once each,
starting at their minimum $r$. For a cycle of least period $N$,
call its minimum **full** if its reduced denominator equals
$2^N-3^{a_N}$.

### Accumulation set

In $\mathbb Z_2\times\mathbb R_{>0}$ the accumulation set
of distinct pairs $(r,r)$ is
$$
 \{(z(w),x):x>0,\ F_i(x)\ge x\text{ for all }i\ge1\}.
 \tag{2}
$$
Every such pair is a limit of full minima approaching $x$
strictly from below. Thus Collatz holds if and only if (2)
contains no $(m,m)$ with $m>1$ an integer.

### Count at a prescribed length and weight

Fix $x>0$, $0<\varepsilon<x$, $\theta=\log_2 3$, and
$0<\rho<1/\theta$. Put $c=1/(3x+1)$. Take any nonempty open
interval $I$ whose closure lies in
$$
         \{0<u<1:x(1-2^{-u})<c\varepsilon/3\}.
 \tag{3}
$$
Such intervals exist by continuity at zero. For any nonempty
admissible prefix and any positive integer $t$ set
$$
 \begin{aligned}
 y&=F_k(x),& b&=\log_2((y+1)/x),\\
 L&=\lceil\theta t+b\rceil,& \omega&=L-\theta t-b,\\
 N&=k+L,& \Delta&=2^N-3^{a_k+t}.
 \end{aligned}
$$
Require $\omega\in I$ and $t/L\ge\rho$. Let $\mathcal P$ be
the cycles of least period $N$ with $a_k+t$ odd departures
whose minimum realizes the prefix and lies in $(x-\varepsilon,x)$.
Uniformly as $L\to\infty$,
$$
 |\mathcal P|\asymp\frac{1+b}{L}\binom Lt .
 \tag{4}
$$
If also $L/(\ln N)^4\to\infty$, then
$$
 \#\{r\text{ full in }\mathcal P\}
      \asymp\frac{1+b}{L}\binom Lt\frac{\varphi(\Delta)}{\Delta}.
 \tag{5}
$$
Here $\varphi$ is Euler's totient. The comparison constants
depend only on $x,\varepsilon,\rho$, and $I$.

## What it says

The prefix may contain equalities in (1) or earlier coefficient
dips. Its final height $b$ need not grow. For one positive
integer $x$ with its true departure parities, (1) is the exact
test for avoiding a strict drop through $k$ steps. The counts
keep that same center at every surviving depth.

## What it does not give

Both (4) and (5) are two-sided bounds. They do not specify
an asymptotic proportion inside the real interval. The
approximating cycles may vary with depth, and their existence
does not certify the next parity of the integer. The argument
does not exclude any integer point of (2).

## What was on file and what is new

[[theory/g0_cycles/L2591_ordinary_prefix_rational_shadows/_index|L2591]]
approximates an ordinary odd prefix above one by primitive
rational cycles. The
[[research/g0_cycles/dyadic_hole_lifting/minimum_shadows|two-sided context construction]]
retains a strict ordinary minimum. The count here prescribes
only a forward prefix, allows weak comparisons at a real
input, and controls both the least period and cancellation.
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_index|L14507]]
prescribes a numerator and finitely many compatible parities
under a zero hypothesis. Here the numerator varies.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for rational cycle minima,
rational shadows, prescribed prefixes, first contractions,
2-adic addresses, accumulation sets, full denominators,
$2^N-3^K$, $\gcd(C_N,\Delta)$, and $\varphi(\Delta)/\Delta$.
This comparison is internal. There was no outside literature
search or priority claim.

## Standing

Proved at tier 0. An Astra working text gave the two counts
and the accumulation criterion. A second Astra reader examined
the complete argument independently of the writer and the
card author. The Astra card author read the whole text and
derived both estimates, the closing inequalities, and the
integer criterion. No independent verification record is filed.

**Dependency roles.** [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_index|L15536 at tier 0]]
provides the address and return calculation and the estimates
for positive paths with prescribed weight in its
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges|bridge argument]].
The enclosing and constructed families need different shifts.
The integer escape result of that card is unused.

## How to verify

In the [[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_proof|proof]]
check the ending slope, the strict comparison at each earlier
equality, and the two orders of conditioning. The
[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence/_index|finite checks]]
enumerate suffixes at integer and formal centers.

## Roadmap

[[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_index|L15538]]
shows why (5) needs a scale restriction on arbitrary admissible
paths. For an integer center a uniform bound contradicting (5)
at arbitrarily late surviving depths, with the same phase and
scale hypotheses, would rule out survival at that center.
