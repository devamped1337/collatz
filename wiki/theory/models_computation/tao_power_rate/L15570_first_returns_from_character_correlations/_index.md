---
name: theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations
desc: |
  On long intervals of most initial descents the correlation
  matrix of integer shifts recovers the first returns of
  the shifts. Its mean log determinant has a first-return
  formula with a uniform error per shift. For the pair
  of one and r it distinguishes hitting one from missing it.
tags: []
sources: []
id: L15570
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on integers, binary logs
  except ln. Let X tend to infinity, R to infinity with
  R<=sqrt(X), H=2^floor(2^(-16) sqrt((log R)(log log R)/2)).
  Take N0<=16 log X with m=N0/log log X tending to infinity.
  Outside o(X) starts 1<=x<=X the first entry of x_t=T^t x
  below R occurs by 16 log X and the following is uniform.
  Use any interval I of N>=N0 dates through entry inclusive,
  any nonempty set D of integers in [-H,H] with k elements,
  and any fixed unit phases chi(2),chi(3). The other primes
  have independent uniform circle phases. Extend chi
  multiplicatively to positive rationals. For |z|=1 put
   Z_r=N^(-1/2) sum_(t in I) z^t chi(x_t-r),
   G_rq=E[conjugate(Z_r) Z_q], r,q in D.
  For the first positive hit T^h r=q in D, set B_rq=
   (z/2)^h chi(3^J/2^h), J the odd count in those h steps.
  All other entries are zero. Put
   K=(Id-B)^(-1)+(Id-B*)^(-1)-Id.
  Then ||B||<=1/sqrt(2) in operator norm and
   G>=K-O(m^(-1/2)) Id, K>=(3-2 sqrt(2)) Id.
  With normalized circle integration in z, the integral
  of the trace norm of G-K is O(k m^(-1/2)), and
   integral ln det G =
   sum_(q in D) ln(1-sum_(r hitting q first) 4^(-h))
   + O(k m^(-1/2)).
  For a unit column v independent of z, the integral of
  |v*(G-K)v| is O(m^(-1/2)). With u=N/log log X the
  operator norm of G-K at every z is
   O(u^(-1/2)+(log H+log log X) log^2(2u)/u).
  For the entire interval from zero through entry it is
   O((log log X)^(7/2)/sqrt(log X)).
  All constants are absolute. For fixed r>=3 and D={1,r},
  the integral of ln(det G/(G_11 G_rr)) tends to zero if
  r misses one and to ln(1-(16/15)4^(-h)) if the first hit
  of one from r is at h. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15569, L15327]
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_proof|_proof]]: Test word counts on overlapping pieces after strict records.
Use independent character directions and separate long
classes by looking both forward and backward. Compare the
remaining matrix with the sum over first returns.

[[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence/_index|evidence/]]: Check the branch matching rule, weights and composition
of first returns, truncation and the pair with one.

***

**A matrix of correlations measured on a long initial
descent has a logarithmic determinant given by the first
returns of the shifts themselves. The estimate holds for
every subset of a growing interval of shifts.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the integers.
Use binary logs except for $\ln$. As $X\to\infty$ let
$R\to\infty$ with $R\le\sqrt X$ and put
$$
 H=2^{\lfloor2^{-16}\sqrt{(\log R)(\log\log R)/2}\rfloor},
 \qquad m=N_0/\log\log X\longrightarrow\infty,\qquad
 N_0\le16\log X .
$$
Outside $o(X)$ starts $1\le x\le X$, the first entry of
$x_t=T^t x$ below $R$ occurs by $16\log X$ and the
following estimates hold uniformly.

Take any interval $I$ of $N\ge N_0$ dates from time zero
through entry inclusive. Let $D$ be any nonempty subset
of the integers in $[-H,H]$, $k=|D|$. Fix arbitrary unit
complex numbers $\chi(2),\chi(3)$. Give each other prime
an independent uniform unit complex number and extend
$\chi$ multiplicatively to positive rationals. For
$|z|=1$ set
$$
    Z_r=N^{-1/2}\sum_{t\in I}z^t\chi(x_t-r),\qquad
    G_{rq}(z)=\mathbb E_\chi[\overline{Z_r} Z_q],
                    \qquad r,q\in D .
$$
The expectation leaves $z,\chi(2),\chi(3)$ fixed.

For $r\in D$ let $h_r$ be the first **positive** time
$T^{h_r}r$ is in $D$, infinite on a miss. Write $r\to q$
if that first hit is $q$. With $J_h(r)$ the count of odd
departures through the first $h$ steps, put
$$
 B_{rq}=\begin{cases}
   (z/2)^{h_r}\chi(3^{J_{h_r}(r)}/2^{h_r})&r\to q,\\
    0&\text{otherwise},
 \end{cases}
 \qquad
 K=(\mathrm{Id}-B)^{-1}+(\mathrm{Id}-B^*)^{-1}-\mathrm{Id}.
$$
Then $\|B\|_{\rm op}\le1/\sqrt2$ and in Hermitian order
$$
  G\ \ge\ K-O(m^{-1/2})\mathrm{Id},\qquad
  K\ \ge\ (3-2\sqrt2)\mathrm{Id}.                              \tag{1}
$$
With normalized circle measure in $z$ and trace norm
$\|\cdot\|_1$,
$$
 \begin{aligned}
   \int\|G-K\|_1&=O(km^{-1/2}),\\
   \int\ln\det G
      &=\sum_{q\in D}\ln\left(1-\sum_{r\to q}4^{-h_r}\right)
           +O(km^{-1/2}).                                    \tag{2}
 \end{aligned}
$$
For each unit column $v$ independent of $z$,
$\int|v^*(G-K)v|=O(m^{-1/2})$. Moreover with
$u=N/\log\log X$,
$$
 \sup_{|z|=1}\|G-K\|_{\rm op}
    \ll u^{-1/2}+(\log H+\log\log X)\frac{\log^2(2u)}{u}.
$$
On the entire interval from zero through entry this is
$O((\log\log X)^{7/2}/\sqrt{\log X})$, even for the
full set of shifts. All constants are absolute.

For fixed $r\ge3$ take $D=\{1,r\}$. Then
$$
     \int\ln\frac{\det G}{G_{11}G_{rr}}
       \longrightarrow
       \begin{cases}
          \ln(1-(16/15)4^{-h})&\text{first hit of one at }h
                                  \text{ from }r,\\
          0&\text{on a miss}.
       \end{cases}                                             \tag{3}
$$

## What it says

The same set of ordinary starts works for all choices
of shifts, even the full interval $[-H,H]$. In (2) the
error per shift tends to zero. Identity (3) uses large
positive sites on a sampled descent to test a fixed
integer $r$ that can be much smaller than every sampled
site. In particular Collatz is equivalent to strict
negativity of these limiting two-shift integrals for
every integer $r\ge3$.

## What it does not give

On short intervals the upper error at a single frequency
can be large even for a single shift.
The absolute error in (3) can exceed the size of a
nonzero limit for a long time. The formula does not
prove strict negativity for all $r$, or any bound on
the first hit time from the error alone.

## What was on file and what is new

Searching for character sums, block independence,
resolvents and logarithmic mass in the register gives
[[theory/g1_tower/L3726_independent_block_character_norms/_index|L3726]], [[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752]] and [[theory/g1_tower/L11123_private_head_floor/_index|L11123]]. Those results concern
one graph or its block directions. Here the full
correlation matrix of a family of shifts recovers their
first-return weights, with an error per shift independent
of the number chosen. The arithmetic input is the
simultaneous independence in [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]].

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the word frequencies, backward
branching and matrix error at growing dimension independently of
the author and the writers of that argument. The author derived
the proof in full. No step rests solely on a reading report.

**Dependency roles.** We use [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]] for the triangular
prime divisors and the recurrence of strict records in
its proof. We use the upper bound of [[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]](b) at
offset one to test frequencies on intervals following
those records. All matrix estimates are proved here.

## How to verify

Check the uniform word frequencies, the backward count
of words, and the treatment of long classes in the
[proof](_proof.md). From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the
checks.

## Roadmap

No mathematical obligation remains for this statement.
