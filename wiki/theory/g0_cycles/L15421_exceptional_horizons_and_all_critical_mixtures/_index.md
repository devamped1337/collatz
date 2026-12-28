---
name: theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures
desc: |
  A shifted-prime count forces many exceptional horizons and
  infinite positive moments of the limiting arithmetic factor.
  In the strict boundary regime every critical mixture occurs.
  As the parameter varies the possible pointwise limits are
  exactly steps with an arbitrary value at the cut.
tags: []
sources:
  - "J. D. Lichtman, Primes in arithmetic progressions to large moduli and shifted primes without large prime factors, arXiv:2211.09641v1, Theorem 1.1."
  - "OpenAI, Weighted dilation graphs, smooth shifted primes and totient fibers, Theorem 1.2."
id: L15421
statement: |
  Use natural logs, h=log 2, g=log 3, theta=g/h. For beta>0 put
  S(x)=x log x-(x-1)log(x-1), x*=min(theta,1/(1-2^-beta)),
  z=(S(x*)-beta h(x*-1))/g, t_c=-z. Sum exp(-beta h(K-r)) b^t over
  all distinct weight-r binary words of length K passing theta J_i>i
  at every nonempty prefix of i bits with J_i ones. Here b is the
  reduced denominator of the negative shortcut fixed point. Call
  the sum over all lengths Z_r(t) and balance log b/r<eps against
  log b/r>g-eps at t_r for fixed 0<eps<g/2. At t_c write
  c_r(beta)=1/Z_r(t_c) for the mass of the constant word.
  On I={beta>0: log(theta)/g<z<1/2}, every sequence r tending to
  infinity has a subsequence with pointwise convergence of c_r.
  Every pointwise limit is zero below a cut in the closure of I,
  one above, with some value p in [0,1] at the cut if interior.
  For fixed beta in I, c_r(beta)->p implies convergence in law of
  (K/r,log b/r) at t_c to p delta_(1,0)+(1-p) delta_(theta,g).
  For the following conclusions assume P(gamma) for fixed
  0<gamma<=0.2961. For all large X there are at least X^(1-o(1))
  primes 5<=p<=C X with all prime divisors of p-1 at most X^gamma
  for a fixed C. Lichtman Theorem 1.1 with shift 1 supplies this
  for gamma>15/(32 sqrt e). OpenAI Theorem 1.2 would supply it for
  each fixed gamma in (0,1/4).
  For every fixed beta>0 with z>gamma and 1<a<z/gamma, for all
  large R at least R^(1-o(1)) integers r in (R,2R] satisfy
  log Z_r(t_c)>=(log R)^a and gr(t_r-t_c)<=-(log R)^a. Along
  these horizons (K/r,log b/r) concentrates at (x*,g) at t_c.
  On I the variable A of L15420 satisfies Pr(log A>=t)
  >=exp(-C_a t^(1/a)) for large t, so E A^alpha is infinite for
  all alpha>0. For every described step c there are R_n tending
  to infinity and sets E_n of R_n^(1-o(1)) horizons in (R_n,2R_n]
  such that sup_{r in E_n}|c_r(beta)-c(beta)| tends to zero for
  every fixed beta in I. At an interior cut with 0<p<1 these may
  be chosen with all but o(1) of the nonconstant probability in
  one length K with theta r-K >> log r.
  [map: shortcut T on negative rational cycles]
status: proved
tier: 0
depends_on: [L328, L15419, L15420]
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_proof|_proof]]: Compare two inverse temperatures, force simultaneous prime
divisibility, and tune one length by a common multiplier.
The order of each projected group controls the other lengths.
A short inclusion-exclusion argument supplies the multiplier.

[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence/_index|evidence/]]: Enumerate joint exponent images and test the two coprimality
requirements on a multiplier by exact congruences.

***

**Under a shifted-prime count the critical law can select either
phase or any mixture. A single sequence of horizons permits only
one cut as the inverse temperature varies.**

## Statement

Use natural logs $h=\log2$, $g=\log3$, $\theta=g/h$, and
the sum $Z_r(t)$ of [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]] with all
powers retained. Each weight-$r$ word of length $K$ with
$\theta J_i>i$ for the count of ones in every nonempty prefix
contributes $e^{-\beta h(K-r)}b^t$, where $b$ is the reduced
denominator of its negative shortcut fixed point. Distinct
passing rotations count separately. Use the same balance $t_r$
of $\log b/r<\epsilon$ and $\log b/r>g-\epsilon$ for any fixed
$0<\epsilon<g/2$. Write
$$
 \begin{aligned}
 S(x)&=x\log x-(x-1)\log(x-1),\quad
 x_*=\min\{\theta,(1-2^{-\beta})^{-1}\},\\
 z&=(S(x_*)-\beta h(x_*-1))/g,\quad t_c=-z,\quad
 c_r(\beta)=1/Z_r(t_c),\\
 I&=\{\beta>0:\log(\theta)/g<z<1/2\}.
 \end{aligned}
$$
Here $c_r$ is the mass of the constant word. The remaining
probability uses the same normalization.

**Necessary form.** Every sequence of horizons tending to infinity
has a subsequence on which $c_r$ converges pointwise on $I$.
Every such limit has the form
$$
 c(\beta)=
 \begin{cases}
 0&\beta<\beta_0,\\
 p&\beta=\beta_0,\\
 1&\beta>\beta_0,
 \end{cases}
 \qquad \beta_0\in\overline I,\quad p\in[0,1].
$$
An endpoint of $\overline I$ gives a constant function on $I$.
For fixed $\beta\in I$, along any sequence with $c_r(\beta)\to p$
the critical law of $(K/r,\log b/r)$ tends to
$p\delta_{(1,0)}+(1-p)\delta_{(\theta,g)}$.

**Prime hypothesis.** For the remaining conclusions assume
$P(\gamma)$ for fixed $0<\gamma\le0.2961$. For some constant $C$
and all sufficiently large $X$,
$$
 \#\{5\le p\le CX:\ p\text{ prime},\
       \text{every prime factor of }p-1\text{ is at most }X^\gamma\}
 \ \ge X^{1-o(1)}.                                               \tag{1}
$$

**Exceptional horizons.** At any fixed $\beta>0$ with $z>\gamma$,
for $1<a<z/\gamma$ and every sufficiently large $R$, at least
$R^{1-o(1)}$ integers in $(R,2R]$ satisfy
$$
 \log Z_r(t_c)\ge(\log R)^a,\qquad gr(t_r-t_c)\le-(\log R)^a.
$$
At those horizons the critical law concentrates at $(x_*,g)$.
For $\beta\in I$ the variable $A$ of
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]] satisfies for every such $a$
$$
 \Pr(\log A\ge t)\ge e^{-C_a t^{1/a}}\quad(t\text{ large}).
$$
In particular $\mathbb E A^\alpha=\infty$ for every $\alpha>0$.

**Attainment.** Every step $c$ above occurs. There are scales
$R_n\to\infty$ and sets $E_n\subset(R_n,2R_n]$ of
$R_n^{1-o(1)}$ distinct horizons such that
$$
 \sup_{r\in E_n}|c_r(\beta)-c(\beta)|\to0
 \qquad\text{for every fixed }\beta\in I.
$$
In particular, at each fixed $\beta\in I$ every $p\in[0,1]$
occurs with this count in arbitrarily large dyadic windows.
At an interior cut with $0<p<1$ one can also arrange that the
nonconstant probability outside a single row $K$ tends to zero,
with $\theta r-K\gg\log r$ on that row.

## What it says

In the range $I$ the constant word takes asymptotically all the
mass on a set of natural density one. The exceptional count can
still have exponent one. For an interior mixture the construction
changes both exponents in one row by the same multiplier. This
keeps its small-prime contribution and tunes its height. The
other lengths can be suppressed simultaneously.

## What it does not give

The lower counts do not give positive density. The arbitrary
mixture count holds in arbitrarily large dyadic intervals.
Only the two exceptional inequalities are asserted in every
large dyadic interval. The classification concerns pointwise
limits on the open interval $I$. It asserts neither finite-horizon
monotonicity nor a rate uniform over $\beta$. The prime input
is separate from the necessity of the step form.

## What was on file and what is new

The [[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|critical products of L14456]]
force large cancellation at positive rational returns.
[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
constructs classes with divisibility at negative returns. Here
the whole normalized law is controlled at a fixed critical field.
The need to suppress every competing row is specific to the
mixture construction.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for critical mixtures,
primitive pressure, critical horizons, balancing fields, forced
denominators, smooth shifted primes, and prime predecessors.
The comparison is internal apart from the cited sources. No
general literature search or priority claim is intended.

## Standing

Proved at tier 0, with (1) explicit for sufficiency and the
exceptional estimates. An Astra writer gave the exceptional
construction, dilation, and step argument. Other Astra readers
examined the pressure argument and the fixed-parameter dilation
separately from the writer and card author. One reader gave
a way to use integers with no small prime factors. A separate
Astra reader examined the ordering and derived simultaneous
attainment on whole sets of horizons from the fixed-target
construction. The Astra card author read and derived the full
argument, including the sieve, the moving row error, the count of
distinct horizons, and the pointwise classification. No independent
verification tier is assigned.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
gives the distance bound for irrational rotation at every
positive integer denominator. [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]]
gives the critical reduction, crossing, and concentration at
fixed $\beta$. [[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]] supplies the
limit variable, ballot bounds including $s\le\log^3 n$,
record asymptotic, and fixed-offset prime tail in $I$.

[[../library/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|Lichtman's Theorem 1.1]]
with shift $1$ and exponent $\gamma>15/(32\sqrt e)$ gives
$\gg X/(\log X)^C$ such primes in $(X,2X]$. This implies (1)
with upper limit $2X$, for instance at $\gamma=0.29$.
[[../library/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|OpenAI Theorem 1.2]]
would give (1) with upper limit $5X$ for any fixed
$0<\gamma<1/4$. At that strength the exceptional inequalities
hold for every fixed $\beta>0$ and every fixed $a>1$, by choosing
$\gamma<z/a$. Neither implication needs uniformity in $\gamma$.
Both library statements have claims checked and proofs unverified.
The library lists no refereed publication of the second work. The card
author read the result pages for their statements and parameters
and did not derive either prime theorem.

## How to verify

In the [[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_proof|proof]] distinguish the shift
relative to the chosen row from the ordinary offset relative to
$\lfloor\theta r\rfloor$. Check the error at the chosen row before
rounding the multiplier. The
[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence/_index|finite check]] tests
preservation of valuations and the simultaneous congruence bound.

## Roadmap

The bound for an arbitrary mixture leaves open whether the same
count holds on every large dyadic interval. The construction uses
a subsequence on which a maximum of weighted prime sums has
controlled growth.
