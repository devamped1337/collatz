---
name: theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth
desc: |
  On word samples with nonnegative drift and on the starts
  satisfying corresponding growth tests, the late polynomial
  classification holds even for tests using linearly many
  sites across their monomials. Signed power sums have large
  least absolute residue simultaneously.
tags: []
sources: []
id: L15566
statement: |
  Use the shortcut T with x_i=T^i x and F_i(Z) its affine
  prefix maps for the departure word, theta=log_2(3), and
  integer dates. Fix 1/theta<=p<1, 0<delta<1 and integers
  D,m>=1. For a length N word put r=floor(p delta N/4).
  There are k,c,epsilon>0 as follows for large N.
  Choose in advance at most 2^(kN) integral polynomials in
  the sites at dates in [delta N,N], each of total degree
  at most D and sum of absolute coefficients at most 2^(kN).
  In each monomial the dates occurring together have span
  at most kN. Also include all integral degree <=D polynomials
  of height <=2^(kN) on at most m late dates with no span
  condition. For independent letters with one probability p,
  outside probability O(exp(-cN)), simultaneously for all
  these tests on every integral lift, vanishing modulo 3^r
  is equivalent to exact vanishing and to the zero polynomial
  identity upon substituting the F_i.
  The same conclusion, with relative exceptional fraction
  O(exp(-cN)), holds for starts 2^n<=x<2^(n+1), n<=N<=
  (1+epsilon)n, subject separately to either terminal growth
  x_N>=2^(dN)x or prefix growth x_i>=2^(di)x at every
  1<=i<=N, with d=theta p-1. At N=n a third allowed
  restriction is x_N>=2^(di)x_(N-i) for every 1<=i<=N.
  Strict versions are allowed. In every version one may also
  require simultaneously, for 1<=h<=D, that every nonempty
  sum of at most kN distinct late x_i^h with signs +/-1
  has least absolute residue modulo 3^r greater than 2^(kN).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15565]
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/_proof|_proof]]: Use the first loss of integrality after reducing local terms.
Use the leading integral coefficients for signed sums.
Tilt the word law to bound errors relative to growth events.

[[theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence/_index|evidence/]]: Check grouping, nonzero leading coefficients and lifting
into the events for terminal and prefix growth.

***

**Among starts that stay above their initial height, even
signed sums using a small positive fraction of the late
sites usually stay far from zero modulo a large power of
three.**

## Statement

Let $T(x)=(3^e x+e)/2$ with $e=x\bmod2$.
A departure word of length $N$ specifies affine prefix
maps $F_i(Z)$ and sites $x_i=T^i x$ on each integral lift.
Use integer dates, $\theta=\log_2 3$, fixed
$1/\theta\le p<1$, $0<\delta<1$ and fixed positive
integers $m,D$. Put
$$
     r=\lfloor p\delta N/4\rfloor,\qquad d=\theta p-1.
$$
Late dates are those in $[\delta N,N]$.

There exist $k,c,\epsilon>0$ with the following properties
for large $N$. Use integral polynomials of total degree at
most $D$ in the late sites. Include both families below.

* In advance choose at most $2^{kN}$ tests with sum of
  absolute coefficients at most $2^{kN}$ each. In
  **each monomial** the dates occurring together have
  span at most $kN$. There is no limit on the gaps
  between different monomials.
* Include all polynomials of coefficient height at
  most $2^{kN}$ on at most $m$ sites, with arbitrary gaps.

For independent bits with probability $p$ of one, outside
probability $O(\exp(-cN))$, the following hold simultaneously
on every integral lift.

1. Every test vanishing modulo $3^r$ is a polynomial
   identity after substituting the corresponding $F_i(Z)$.
   This is equivalent to exact vanishing on the lift.
2. For $1\le h\le D$, every sum of one to $kN$ terms
   $\pm x_i^h$ at distinct late dates has least absolute
   residue modulo $3^r$ greater than $2^{kN}$.

The same conclusions hold on actual starts
$2^n\le x<2^{n+1}$ for any $n\le N\le(1+\epsilon)n$
with relative exceptional fraction $O(\exp(-cN))$ under
each of the following restrictions, considered separately.
Strict versions are allowed.

* $x_N\ge2^{dN}x$.
* $x_i\ge2^{di}x$ for every $1\le i\le N$.
* When $N=n$, $x_N\ge2^{di}x_{N-i}$ for every $1\le i\le N$.

## What it says

Take $p=1/\theta$. The second restriction then tests
for no descent, even up to a time a fixed proportion
beyond $n$. At every retained start outside the exception,
all sums over subsets of at most $kN/2$ late dates have
mutually separated residues with circular gaps exceeding
$2^{kN}$. Subtract two sums and cancel their common terms
to see this. The result includes zero as the empty sum.

## What it does not give

This is a relative bound for a finite period of growth.
It gives no uniform assertion on a prescribed start and
no bound on how long an exceptional start can grow.
In the first family a product of sites at distant dates
may fail the span restriction even when each variable
has degree one.

## What was on file and what is new

The register entries on sparse sums, polynomial tests
and long repeats include [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689]], [[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]] and [[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|L15315]].
They concern collisions for certain masks, pairs of
trajectories or divisibility with a height condition.
[[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]] treats bounded numbers of late sites. The present
argument allows a linear number of terms, with a span
condition only within each monomial, and gives relative
bounds on the sets of surviving starts.

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the cut argument, conditioning and
the longer horizon independently of the author and the writers
of that argument. The author derived the proof in full. No step
rests solely on a reading report.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]] supplies the fixed-arity
case, the fresh block bound, interpolation and the parity
bijection. The integral coefficient argument and the
change of measure are proved here.

## How to verify

Read the [proof](_proof.md), especially the order of
conditioning when a coefficient first ceases to be integral.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence/main.py
```

See the [evidence page](evidence/_index.md) for the finite tests.

## Roadmap

No mathematical obligation remains for this statement.
