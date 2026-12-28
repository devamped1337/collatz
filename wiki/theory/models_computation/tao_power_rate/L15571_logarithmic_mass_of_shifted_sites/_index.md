---
name: theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites
desc: |
  For mixtures of shifted sites through first descent, the
  mean log squared modulus has an asymptotic constant computed
  by a matrix of returns. Its infimum over finite subsets of
  a single orbit is attained exactly for bounded orbits.
tags: []
sources: []
id: L15571
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on integers, binary logs
  except ln. Take X tending to infinity, R tending to
  infinity with R<=sqrt(X), and N0<=16 log X with
  N0/log log X tending to infinity. Put
   H=2^floor(2^(-16) sqrt((log R)(log log R)/2)).
  Outside o(X) starts 1<=x<=X first entry of x_t=T^t x
  below R occurs by 16 log X. On any interval I of N>=N0
  dates from zero through that entry inclusive, take any
  nonempty set D of integers in [-H,H], any unit complex
  column v on D, arbitrary fixed unit phases chi(2),chi(3),
  and independent uniform phases for z and the other
  primes. Extend chi multiplicatively to positive rationals.
  Put W=sum_(r in D,t in I) v_r z^t chi(x_t-r).
  Let B_rq=(z/2)^h chi(3^J/2^h) if the first positive hit
  from r in D occurs at q after h steps and J odd inputs,
  zero otherwise. Put K=(Id-B)^(-1)+(Id-B*)^(-1)-Id.
  Put g=int_0^infinity (-ln t)exp(-t)dt, m=N/(log log X),
  and C(v)=exp(E_z ln(v* K v)). Uniformly for 0<=eta<=1,
   E ln(eta+|W|^2) = ln N - g + ln C(v)+O(m^(-1/2)),
   (13-sqrt(17))/16 <= C(v) <= 1.
  For one shift r, C(v) is 1-4^(-d) if r is periodic of
  least period d and one otherwise. With chi(2)=chi(3)=1
  and all entries of v positive real it equals one iff no
  positive iterate of any r in D belongs to D. Multiplying
  W by any k>=1 factors 1-a z^h for |a|=1 and integral h>=1
  makes no change at eta=0 and costs O_k(N^(-1/(4k))) in
  general. Choices precede the random phases.
  For any integer s minimize C(v) on at most n distinct sites
  of the orbit from s, without shift cutoff. The minimum C_n
  is independent of the two fixed phases. For an unbounded
  orbit or a cycle of length p>n from the start, every
  minimizer uses n consecutive sites. With A=cos(pi/(n+1)),
   C_n=(3/8)(5/4+sqrt(25/16-A^2))+E_n > 3/4.
  Here E_n is zero at p=n+1. Otherwise it is positive and
  of order n^(-5) uniformly as n tends to infinity. On a
  cycle C_n=3/4 for n>=p. With a nonempty tail leading
  into a cycle of length p, C_(p+1)<3/4. The infimum over
  all finite sets of orbit sites is attained iff the
  orbit is bounded. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15569, L15570]
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/_proof|_proof]]: Normalize the short classes and use Fourier integrals to
estimate logarithms. Bound the constant by projection and
compare its value on a string of shifts with a three by
three Gram determinant.

[[theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence/_index|evidence/]]: Test the predecessor projection, periodic shifts, moments
of independent phases, the determinant comparison and
endpoint estimates for the minimum on an orbit.

***

**The logarithmic mean of a mixture of shifted sites has
a constant determined by the orbit graph of the shifts.
Over finite subsets of any one orbit, the least possible
constant is attained exactly when the orbit is bounded.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the integers and binary
logs except for $\ln$. As $X\to\infty$ take $R\to\infty$,
$R\le\sqrt X$, and $N_0\le16\log X$ with
$N_0/\log\log X\to\infty$. Put
$$
          H=2^{\lfloor2^{-16}\sqrt{(\log R)(\log\log R)/2}\rfloor}.
$$
Outside $o(X)$ starts $1\le x\le X$, first entry of
$x_t=T^t x$ below $R$ occurs by $16\log X$. Use any
interval $I$ of $N\ge N_0$ dates from zero through entry,
including the entry date if desired. Choose any nonempty
set $D$ of integers in $[-H,H]$ and a complex vector $v$
on $D$ with $\sum_r|v_r|^2=1$.

Fix $\chi(2),\chi(3)$ of modulus one. Give $z$ and each
other prime independent uniform phases and extend $\chi$
multiplicatively to positive rationals. Put
$$
 W=\sum_{r\in D,\ t\in I}v_r z^t\chi(x_t-r).
$$
For each $r\in D$ having a first return to $D$ at positive
time $h$, landing at $q$ after $J$ odd departures, set
$B_{rq}=(z/2)^h\chi(3^J/2^h)$. All other entries are zero.
Define
$$
 \begin{aligned}
 K&=(\mathrm{Id}-B)^{-1}+(\mathrm{Id}-B^*)^{-1}-\mathrm{Id},\\
 C(v)&=\exp\int \ln(v^*K v)\,dz,\qquad
 \gamma_E=-\int_0^\infty e^{-t}\ln t\,dt ,
 \end{aligned}
$$
where $dz$ means normalized circle measure. Uniformly
for $0\le\eta\le1$, with $m=N/\log\log X$,
$$
 \begin{aligned}
 \mathbb E\ln(\eta+|W|^2)
    &=\ln N-\gamma_E+\ln C(v)+O(m^{-1/2}),\\
       (13-\sqrt{17})/16&\le C(v)\le1.                            \tag{1}
 \end{aligned}
$$
One can multiply $W$ by a product of $k\ge1$ factors
$1-a z^h$, $|a|=1$, $h\ge1$ integral. At $\eta=0$ the
expectation is unchanged. For $0\le\eta\le1$ allow
an additional error $O_k(N^{-1/(4k)})$. The choices of
coefficients and factors precede the random phases.

For a singleton $D=\{r\}$,
$$
 C(v)=\begin{cases}
       1-4^{-d}&r\text{ has least positive period }d,\\
       1& r\text{ is not periodic}.
       \end{cases}                                             \tag{2}
$$
For $\chi(2)=\chi(3)=1$ and all $v_r$ positive real,
$C(v)=1$ exactly when no positive iterate of a member of
$D$ lies in $D$.

**Optimization over one orbit.** For each integer $s$
write $C_n(s)$ for the infimum of $C(v)$ over unit
columns supported on at most $n$ distinct members of
$\{T^j s:j\ge0\}$. Use the deterministic formula, with
no restriction on the size of a shift. The two fixed
prime phases do not affect these infima. Put
$$
 A_n=\cos\frac{\pi}{n+1},\qquad
 M(a)=\tfrac38(5/4+\sqrt{25/16-a^2}).
$$
On an unbounded orbit, or on a cycle of length $p>n$
from the start, every minimum is attained on $n$
consecutive sites and
$$
 \begin{aligned}
 C_n(s)&=M(A_n)+E_n,\qquad M(A_n)>3/4,\\
 E_n&=0\quad(p=n+1),\\
 E_n&>0,\quad E_n\asymp n^{-5}
       \quad(p\ge n+2\text{ or an unbounded orbit}).
 \end{aligned}                                                   \tag{3}
$$
The comparison as $n\to\infty$ is uniform. A cycle of
length $p$ from the start has $C_n(s)=3/4$ for $n\ge p$.
For a nonempty tail entering a cycle of length $p$,
$C_{p+1}(s)<3/4$. Consequently the infimum over all
finite sets of orbit sites is attained if and only if
the orbit is bounded.

## What it says

The shifts $0,-1$ both give $C=3/4$. They test the
graphs with terms $x_t$ and $x_t+1$, respectively.
The shifts $1,2$ each give $15/16$. For positive shifts
$r\ge3$, having limiting constant one in (2) for every
fixed $r$ is equivalent to there being no further
positive cycles. For mixtures the dimension can grow
up to $2H+1$ without a loss in (1). The interval may
be chosen after observing the trajectory. Equation (3)
resolves the lowest value of the leading term up to a
sharp error, even when the cycle has just one site
more than the size of the support. Each fixed finite set
of shifts is eventually eligible in (1).

## What it does not give

A nonperiodic point can feed into a cycle or escape.
Formula (2) assigns one to both possibilities. The
criterion does not force attainment. The estimate on
initial descents of varying starts does
not give a bound on a cofinal family of cuts at a
single fixed start.

## What was on file and what is new

The character estimates in [[theory/g1_tower/L3719_free_chain_energy_floor/_index|L3719]], [[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752]], [[theory/g1_tower/L11123_private_head_floor/_index|L11123]]
and [[theory/g1_tower/L12487_private_prime_peeling/_index|L12487]] include energy floors, tests for boundedness
and estimates using independent directions. A search
for logarithmic mass, free heads and character sums
leads to those cards. Here the asymptotic includes the
constant term and works on simultaneous mixtures. The
matrix estimate of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]] controls second moments and
the log determinant. Passing to the expectation of the
log squared modulus requires control near zero and
independence within the expansion into classes. The
minimum over a single orbit uses a separate estimate
relating the logarithmic mean to the determinant of
three consecutive correlations.

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the passage to the logarithm, the
predecessor projection and the sharp minimum on an orbit
independently of the author and the writers of that argument.
The author derived the proof in full. No step rests solely on a
reading report.

**Dependency roles.** We use [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]] for independent prime
directions and [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]] for the estimates on $K$ and the
decomposition into short and long classes. The disk
bound, the numerical lower bound on $C(v)$ and the
optimization on one orbit are derived here.

## How to verify

Read the [proof](_proof.md), in particular the
normalization by the variance of the short classes,
the comparison (7) and the two endpoints of a string
of shifts. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
