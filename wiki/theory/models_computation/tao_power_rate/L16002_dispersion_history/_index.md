---
name: theory/models_computation/tao_power_rate/L16002_dispersion_history
desc: |
  Near the fastest odd-return speed, the squared-slope row has
  superpolynomially small mass beyond an explicit moving cutoff.
  Simple histories require many periodic pieces. Three pressure
  slopes characterize tail decay. First arrivals determine the
  unique maxima through depth 105.
tags: []
sources: []
id: L16002
statement: |
  On positive integers let T(2u)=u,T(2u+1)=3u+2. On positive
  odds let g(x)=v_2(3x+1), F(x)=T^(g(x)) x, G_m=sum_(i<m) g(F^i x),
  P_m(y)=sum_(F^m x=y) 9^m 4^(-G_m(x))/y^2. Logs are binary.
  (a) For log log m>=1300 put r=2^(-20) log m log log m.
  Sum P_m over y>=(3/2)^m 2^(-r) is at most 2^(1-r).
  The same bound holds for the mass from starts whose first m
  shortcut steps have distinct vertices including both ends
  and at most (log m log log m)/65536 constant runs.
  (b) On N shortcut steps from x with all N+1 vertices distinct
  let q_P be the fewest consecutive periodic pieces partitioning
  the N departure parities, with integer periods at most P>=1.
  For L=log(N/(P+1+log x)), log L>=1280 gives q_P>=L log L/8192.
  Always q_P>=N/(P+log H) where H is the largest vertex.
  For integers h>=2, U=2^(32h), at most U^9 powers t of eight
  with log t>=U^5 admit any such segment of length t starting
  at x<=2^(t/2) with q_floor(t/U^2)<=h.
  (c) Fix K>0, 0<delta<=1. Write s_m(y)=min(K,log y/m^delta),
  Phi(l)=limsup_m log(1+sum_y P_m(y) 2^(l b_m s_m(y)))/b_m.
  Use b_m=m (delta=1 only), log m, or 1, admitting odd starts
  x_m with log x_m=o(m), x_m<=m^A for some fixed A, or bounded,
  respectively. Let V be the supremum of limsup s_m(F^m x_m)
  over admitted subsequences m tending to infinity. Then
  Phi(l)/l tends to V as l decreases to zero in the first case
  and as l tends to infinity in the other two. For 0<a<K,
  the mass on y>=2^(a m^delta) decays exponentially, faster
  than every inverse power, or to zero, respectively, if a>V.
  The corresponding decay fails if a<V.
  (d) P_m has unique maximizer 1 for 1<=m<=13 and 41<=m<=105,
  and F^m(27) for 14<=m<=40. Restricting to x<=32767 makes
  53 the unique maximizer at m=85. [map: shortcut T, odd return F]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T06:34:04Z
updated: 2026-12-27T06:35:36Z
---

# theory/models_computation/tao_power_rate/L16002_dispersion_history

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16002_dispersion_history/_proof|_proof]]: Bound the number of exceptional scales by a polynomial
multiplicity estimate. Count periodic pieces on disjoint
intervals and compare arrivals by remaining time to one.

[[theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence/_index|evidence/]]: Bound the largest squared-slope row mass through depth 105
by first arrivals and check the finite identities and edited paths.

***

**The mass near the fastest possible growth from a fixed
start decays faster than every inverse power of the date.**

## Statement

Write $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers,
$X$ for the positive odd integers and $\log=\log_2$. For $x\in X$
put $g(x)=v_2(3x+1)$, $F(x)=T^{g(x)}x$,
$G_m(x)=\sum_{i=0}^{m-1}g(F^ix)$ and $\beta=\log(3/2)$.
The squared-slope row and its mass at $y\in X$ are
$$
 T_2 f(y)=\sum_{\substack{g\ge1\\2^gy\equiv1\bmod3}}
 9\,4^{-g} f((2^gy-1)/3),\qquad
 B_m=T_2^m1,\quad P_m(y)=B_m(y)/y^2 .
$$
Equivalently $P_m(y)$ sums $9^m4^{-G_m(x)}/y^2$ over $F^mx=y$.

**(a) Moving cutoff.** For $\log\log m\ge1300$ set
$r_m=2^{-20}\log m\log\log m$. Then
$$
 \sum_{y\ge (3/2)^m2^{-r_m}}P_m(y)\le2^{1-r_m}.
$$
The same upper bound applies, with no endpoint restriction, to
contributions from starts whose first $m$ shortcut steps have
distinct vertices including both ends and at most
$(\log m)\log\log m/65536$ constant parity runs.

**(b) Simple histories.** Call a segment of $N$ shortcut steps
simple if its $N+1$ vertices are distinct. Partition its departure
parities into nonempty consecutive pieces, each agreeing with a
periodic word of integer period at most $P\ge1$. Write $q_P$
for the least number of pieces and $H$ for the maximum vertex.
For a simple segment starting at $x$,
$$
 q_P\ge N/(P+\log H),\qquad
 q_P\ge L\log L/8192\quad\text{if }\log L\ge1280,
 \quad L=\log\frac{N}{P+1+\log x}.
$$
For every integer $h\ge2$, put $U=2^{32h}$. At most $U^9$ powers
$t$ of eight with $\log t\ge U^5$ admit even one simple segment
of length $t$ starting at $x\le2^{t/2}$ with
$q_{\lfloor t/U^2\rfloor}\le h$.

**(c) Tail transitions.** Fix $K>0$ and $0<\delta\le1$. Write
$f_m=m^\delta$, $s_m(y)=\min(K,\log y/f_m)$. For $\lambda>0$
put
$$
 \Phi(\lambda)=\limsup_{m\to\infty}\frac{1}{b_m}
 \log\left(1+\sum_{y\in X}P_m(y)2^{\lambda b_m s_m(y)}\right).
$$
Use the following three choices separately.

| $b_m$ | Admitted odd starts $x_m$ | Tail decay | Limit in $\lambda$ |
|---|---|---|---|
| $m$ with $\delta=1$ | $\log x_m=o(m)$ | $O(2^{-cm})$ for some $c>0$ | $0^+$ |
| $\log m$ | $x_m\le m^A$ for some fixed $A$ | $O_B(m^{-B})$ for every $B>0$ | $+\infty$ |
| $1$ | bounded | $o(1)$ | $+\infty$ |

Let $V$ be the supremum over admitted subsequences of dates
$m\to\infty$ and starts of $\limsup s_m(F^mx_m)$.
In each row $\Phi(\lambda)/\lambda$ tends to $V$ in the
indicated limit. For $0<\alpha<K$ the indicated decay of
$\sum_{y\ge2^{\alpha f_m}}P_m(y)$ holds for $\alpha>V$ and
fails for $\alpha<V$.

**(d) Finite maxima.** Over all $y\in X$, $P_m$ has unique
maximizer 1 at depths 1 through 13 and 41 through 105.
At depths 14 through 40 it has unique maximizer $F^m(27)$.
Keeping only starts $x\le32767$ gives a different unique
maximizer, 53, at depth 85.

## What it says

The deficit $r_m$ exceeds every fixed multiple of $\log m$
eventually. The history bound controls even starts of
polynomial size in $m$ with periods up to $m^{1-\gamma}$
for fixed $0<\gamma<1$. For a fixed positive peak threshold
each arrival minimizing $2^{G_m(x)}F^m x/3^m$ at the
given site is eventually simple whenever
the threshold is met. The [proof](_proof.md) also gives
a bound for the tilted sum over the first period in (7),
a parity entropy bound for escape of polynomial height and
examples of edited paths with slower growth and positive
limiting transported mass.

## What it does not give

The cutoff leaves every fixed positive exponential speed
below $\beta$ untreated. Part (c) does not evaluate the
transition speeds or decide decay at equality. Part (d)
stops at 105. Even zero speed for all fixed starts would
allow subexponential escape. Both
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
on divergence and
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
on extra cycles remain open.

## What was on file and what is new

The register comparison for simple histories and periodic
pieces gives two related bounds.
[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_index|L14201]]
controls total period for a fixed number of pieces and permits
a repeated endpoint.
[[theory/g0_cycles/L15821_cost_of_periodic_pieces/_index|L15821]]
also allows edits and relates their cost to the height of the
whole path under a sublinear period budget. Here (b) uses
an explicit bound on the number of exceptional scales.
It allows the number of pieces to grow without requiring a
bound on later heights. The row applications concern a
shrinking speed deficit, three different starting size ranges
and a finite first-arrival computation.

## Standing

Proved at tier 0. No independent verification is filed.
The statement and proof develop the project's arguments
on squared slopes and simple histories. Two separate
GPT-6.3 Astra readers independent of the original text
and this card examined the source. One checked the polynomial
and scale argument and the other checked the pressure,
controls and finite reduction.
The proof here derives each part, including the determinant
order and the reduction to finite rational comparisons.
Neither reading assigns a higher tier.

**Dependency roles.** The periodic-piece results above
provide comparisons only. The proof uses no external
approximation theorem or other claim as a premise.

## How to verify

Read the [proof](_proof.md), in particular the isolation
argument in §5 and the treatment of rivals at lags two and
three in §8. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence/main.py
```

The [evidence page](evidence/_index.md) specifies the
smaller range of the quick check.

## Roadmap

No mathematical obligation remains for this statement.
