---
name: theory/g2_divergence/L16197_reverse_competition_and_path_length
desc: |
  A larger competitor sharing an endpoint and duration reduces
  the growth bound over an interval. Relative entropy measures
  pressure loss at three scales. The loss grows but need not
  force a strict slope gap. Four parity blocks also bound the
  length of a simple shortcut path.
tags: []
sources: []
id: L16197
statement: |
  Use binary logs, theta=log 3, beta=theta-1. On positive integers
  T halves evens and sends odd x to (3x+1)/2. On positive odds set
  g(x)=v_2(3x+1), F(x)=T^(g(x)) x, x_i=F^i x, G_i=sum_{j<i}g(x_j),
  a(x)=3x/(3x+1), A_i=product_{j<i} a(x_j). Fix m>=1.
  (a) At i<m take any tests with i<j<=m and integer k>=0. A test
  uses all positive odd z congruent to x_i mod 2*3^k reaching x_j
  in j-i odd returns of total duration G_j-G_i. Let d_i be the
  greatest positive z-x_i over the tests, U_i the fraction above
  x_i in any one test. Use zero for absent data. Set
  R_i=max_{i<=t<m} 2^(G_t-G_i) 3^(i-t) d_t, l(u)=log(3u/(3u-1)),
  D=1-sum_{i<m}l(1+R_i)/(beta m). Then log((x_m+1)/(x+1)) is at
  most beta m(1-D) and D>=sum_{i<m} 2U_i/(1+U_i)/m.
  (b) Fix 0<q<=1/2 throughout the horizon. For 0<=i<=m normalize
  weights x^(-2) A_i^2 x_i^q and one extra atom of weight 1 by
  their sum C_i to get mu_i. Put D=0 at this atom. Define
  H=sum_{i<m} [g(x_i)-1-(2/q-1)log a(x_i)], H(*)=beta m.
  L=beta m-(log(C_m/C_0))/q is the minimum of E_nu H plus
  relative entropy in bits of nu to mu_0 divided by q over laws
  with finite terms, attained by mu_m. For a=log m, log a>=170,
  L>=2^(-16)a(a/log a)^(1/8) uniformly.
  (c) For m>=2 let b_m be m, log m or 1. Respectively admit
  log x=o(m), x<=m^A for some fixed A, or bounded x. Let V be
  the supremum of limsups of (log x_m)/m on admitted subsequences
  m tending to infinity. Put q=lambda b_m/m. As lambda tends to
  0+ in the first case or infinity otherwise,
  V=beta-lim_lambda liminf_m L/m
   <=beta(1-liminf_lambda liminf_m E_mu_m D).
  (d) Simple shortcut paths with distinct sites including endpoints
  and maximum height H have length O_gamma(H^gamma) for every
  gamma>(2/3)(log(sqrt(1+6z^2+z^4))-2(log z)/theta), z=83/50.
  The threshold is below .9353. On odd escapes max_{i<=m}x_i
  eventually exceeds m^(1/.9353).
  [map: shortcut T and odd return F]
status: proved
tier: 0
depends_on: [L16198]
created: 2026-12-27T11:51:13Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16197_reverse_competition_and_path_length

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16197_reverse_competition_and_path_length/_proof|_proof]]: Compare reverse observations through interval displacements and
express the pressure loss by relative entropy. Four blocks of
parity data bound the length of simple paths.

[[theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence/_index|evidence/]]: Check local competitor counts, tilt increments, inverse rows,
entropy constants and ordinary and edited paths.

***

**A larger rival at one date restricts growth at earlier dates too.
The size of the displacement determines the size of the restriction.**

## Statement

Use binary logs, $\theta=\log 3$ and $\beta=\theta-1$. On positive
integers $T$ halves evens and sends odd $x$ to $(3x+1)/2$. For
positive odds set $g(x)=v_2(3x+1)$, $F(x)=T^{g(x)}x$,
$$
 x_i=F^ix,\quad G_i=\sum_{j<i}g(x_j),\quad
 a(x)=\frac{3x}{3x+1},\qquad A_i=\prod_{j<i}a(x_j).
$$
Fix $m\ge1$.

**(a) Interval penalty.** At each $0\le i<m$ choose any collection
of tests, possibly depending on the path. For integers $i<j\le m$
and $k\ge0$ one test takes all positive odd $z$ with
$$
 z\equiv x_i\pmod{2\cdot3^k},\qquad
 F^{j-i}z=x_j,\qquad G_{j-i}(z)=G_j-G_i.
$$
Write $d_i$ for the greatest positive $z-x_i$ across the tests and
$U_i$ for the fraction above $x_i$ in any one test. Use zero if
no such displacement or no such test exists, respectively. Define
$$
 R_i^*=\max_{i\le t<m}2^{G_t-G_i}3^{i-t}d_t,\quad
 l(u)=\log\frac{3u}{3u-1},\qquad
 D=1-\frac1{\beta m}\sum_{i<m}l(1+R_i^*).
$$
Then
$$
 \log\frac{x_m+1}{x+1}\le\beta m(1-D),\qquad
 D\ge\frac1m\sum_{i<m}\frac{2U_i}{1+U_i}.
$$

**(b) Finite pressure loss.** Keep $0<q\le1/2$ fixed throughout
the horizon. For $0\le i\le m$ normalize weights $x^{-2}A_i^2x_i^q$
on all positive odd starts and one extra atom of weight one by
their sum $C_i$ to get a probability law $\mu_i$. Set $D(*)=0$,
$$
 H_q(x)=\sum_{i<m}\left[g(x_i)-1-(2/q-1)\log a(x_i)\right],
 \qquad H_q(*)=\beta m .
$$
For probability laws with finite displayed terms,
$$
 L_m(q)=\beta m-\frac1q\log\frac{C_m}{C_0}
 =\min_\nu\left(\mathbb E_\nu H_q+
 \frac1q\sum_{s:\nu(s)>0}\nu(s)\log\frac{\nu(s)}{\mu_0(s)}\right).
$$
The minimum occurs at $\mu_m$. Uniformly in this range of $q$,
$$
 a=\log m,\quad \log a\ge170
 \quad\Longrightarrow\quad L_m(q)\ge 2^{-16}a(a/\log a)^{1/8}.
$$

**(c) Three slopes.** For $m\ge2$ put $q=\lambda b_m/m$.
Use each of the following choices separately.

| $b_m$ | Admitted starts | Limit of $\lambda$ |
|---|---|---|
| $m$ | $\log x=o(m)$ | $0^+$ |
| $\log m$ | $x\le m^A$ for some fixed $A$ | $+\infty$ |
| $1$ | bounded $x$ | $+\infty$ |

Let $V$ be the supremum of upper limits of $(\log x_m)/m$ along
subsequences $m\to\infty$ with admitted starts. Then
$$
 V=\beta-\lim_\lambda\liminf_{m\to\infty}\frac{L_m(q)}m
 \le\beta\left(1-\liminf_\lambda\liminf_{m\to\infty}
                         \mathbb E_{\mu_m}D\right).
$$
The inner limits only need $q\le1/2$ eventually in the indicated
outer ranges.

**(d) Simple paths.** Put $z=83/50$ and
$$
 \gamma_0=\frac23\left(\log\sqrt{1+6z^2+z^4}
                   -\frac{2\log z}{\theta}\right)<0.9353.
$$
Every shortcut segment of maximum height $H$ with distinct
vertices including endpoints has length $O_\gamma(H^\gamma)$
for every $\gamma>\gamma_0$. On an escape from an odd start,
$\max_{0\le i\le m}x_i>m^{1/0.9353}$ eventually.

## What it says

A hit at $t$ with modulus $2\cdot3^k$ gives $R_i^*\ge2^{k+1}$
for $\max(0,t-k)\le i\le t$. Taking the maximum avoids counting
overlapping intervals twice. If $U_i\le1/2$ and the double lower
mean in (c) with $m^{-1}\sum U_i$ in place of $D$ is at least
$1/4$, then $V\le2\beta/3$.

The proof also compares growth of $C_i$ with independent gaps
of law $3/4^g$. The log increment on a source is
$q(\theta-g(x_i))+(2-q)\log a(x_i)$, zero on the extra atom.
This differs from the displacement in (a). Integrating the
variance of the log increment under intermediate weights gives
the exact comparison in equation (7). Its independent factor
per step is $2^{q\beta}3/(4-2^{-q})$. Each intermediate law
$\mu_i$ enters before conditioning on any final peak. The interval
penalty in (c) uses $\mu_m$ instead.

## What it does not give

There is no positive lower bound here on the limiting frequency
of hits. The proved lower bound for the loss grows sublinearly. Replacing the terminal
speed by its minimum with a cap $K>\beta$ preserves the slope
limits, without an identity of finite pressures. The height in
(d) is a running maximum. The edited gap schedules in the proof
match a total duration without matching the independent gap law.

## What was on file and what is new

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_index|L15467]]
connects harmonic sums with even departures. Its separated-date
estimate already gives a squared-logarithmic loss eventually by
the same convexity argument. Here the loss comes from a periodic
piece bound with an explicit onset. The comparison in L16198
with [[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718]]
also gives a stronger explicit exclusion sufficient
for the same convexity argument. The reverse test propagates
a displacement to earlier cuts and gives a nonlinear probability
penalty, together with a variational formula for squared weights.

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
gives a stronger power saving for visits in intervals using the
finite-place Subspace Theorem. Part (d) instead derives its
four-block estimate from the polynomial argument below.

## Standing

Proved, tier 0. The [proof](_proof.md) develops working notes on
reverse competition, pressure interpolation and four parity blocks.
The derivation propagates the reverse remainder, minimizes by
relative entropy and bounds the number of pairs sharing a block.
A GPT-6.3 Astra reader independent of the source and card writers
examined the source arguments including the scale and polynomial
inputs. The reader took numerical tests and control data as inputs.
No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_index|L16198]]
supplies the stronger source exclusion in section 5 for (b),
the polynomial lemma in section 6 for (d), and the period
estimate applied to simple minimizing histories.

## How to verify

Check the duration restriction after appending a suffix, the
normalization of the extra atom, the chord bound at $q=1/2$,
and the choice of a starting date for four blocks.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test controls, reverse
comparisons, tilted sums and height estimates. They cannot
verify a positive limiting encounter frequency.

## Roadmap

For [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
the proof reduces the question to uniform decay of the endpoint
masses $\sum_{x_m=y}x^{-2}A_m^2$. Even a strict speed improvement
would still permit slower escape.
