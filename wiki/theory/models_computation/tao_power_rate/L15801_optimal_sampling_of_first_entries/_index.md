---
name: theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries
desc: |
  Determine the least total variation error given equally
  likely inputs for the first site and its clocks. Compute
  the best list of odd counts from site and time. The joint
  comparison in progressions fails at the critical exponent.
tags: []
sources: []
id: L15801
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positives, binary logs except ln.
  Fix 0<=a<b, let integral Y and X/Y tend to infinity, and
  start uniformly on integers in (aX,bX]. Observe on first
  entry into [1,Y], time zero allowed, (1) the site, (2)
  site and date, or (3) both and the odd count before entry.
  Keep absence separate. Let d_i(m) be the least total
  variation error of any deterministic report from m
  equally likely inputs for observation i. Put v=log(X/Y),
  M_1=Y, M_2=M_3=Y sqrt(v), theta=log 3, gamma=1-theta/2,
  c=theta/(2 gamma^(3/2)), h=log(b/a)/theta (infinity at
  a=0). There are continuous functions D_i on [0,infinity]
  with endpoint values 1,0 and strictly between elsewhere,
  such that d_i(m)=D_i(m/M_i)+o(1) uniformly over integers
  m>=1. The D_i are given by the amplitude integrals (4)
  in the proof. For s tending to infinity,
   D_1(s)~1/(24s), D_2(s)~c sqrt(2 ln s) min(1,h)/(12s),
   D_3(s)~c sqrt(2 ln s) h/(12s) for a>0 and
   D_3(s)~c sqrt(2) (ln s)^(3/2)/(18 theta (ln 2) s) for a=0.
  For b<=3a, D_2=D_3. Given site and date, the best list of
  l possible odd counts succeeds with probability
   (b-max(a,b/3^l))/(b-a)+o(1)
  uniformly over integers l>=1, counting absence as failure.
  The least positive period of m d_i(m) is the least common
  denominator of the actual atom probabilities. For a=0
  this is the number N of starts for all large Y, and at
  m=floor(N/2), liminf m d_1(m)/Y >= 1/8.
  If 0<beta<1, Y=floor(X^(1-beta)), q comparable to X^beta,
  then sampling any class modulo q in [1,X] instead of all
  starts through X has total variation bounded away from
  zero for the site and tending to one for site and date.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15800, L14159, L15067]
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof|_proof]]: Optimize the rounding of masses by a common threshold.
Apply the site profile and the two-clock local law before
or after summing the hidden count. Evaluate the resulting
integrals at high resolution.

[[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence/_index|evidence/]]: Compare exact finite optima with the rounding formula.
Test periods, even progressions and lists of odd counts.

***

**The number of equal weights needed for vanishing error
changes by a factor of order $\sqrt{\log(X/Y)}$ when the
date is recorded along with the first site. The best
single prediction of the odd count from this pair succeeds
with probability tending to $2/3$ for starts through $X$.**

## Statement

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$,
and binary logarithms except for $\ln$. Let
$Y,X/Y\to\infty$, with $Y$ integral. Start uniformly on
the integers in $(aX,bX]$ for fixed $0\le a<b$. On first
entry into $[1,Y]$ record one of

1. the site,
2. the site and the time,
3. the site, time and number of preceding odd departures.

Include a separate absence symbol in each experiment. Write
$P_i$ for the respective laws and define
$$
 d_i(m)=\inf_Q d_{\rm TV}(P_i,Q)
$$
where $Q$ ranges over laws on the same alphabet obtained from
$m$ equally likely inputs. Equivalently the atom probabilities
of $Q$ are integer multiples of $1/m$. Write
$$
 v=\log(X/Y),\quad M_1=Y,\quad M_2=M_3=Y\sqrt v,\quad
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 c=\theta/(2\gamma^{3/2}).
$$
There are continuous functions $D_i$ on $[0,\infty]$ such that
$$
 d_i(m)=D_i(m/M_i)+o(1)
$$
uniformly over positive integers $m$. Each $D_i(0)=1$ and
$D_i(\infty)=0$. Each lies strictly between zero and one
at every finite positive argument. For fixed $a>0$, put
$h=\log(b/a)/\theta$. As $s\to\infty$,
$$
 \begin{aligned}
 D_1(s)&\sim 1/(24s),\\
 D_2(s)&\sim \frac{c\sqrt{2\ln s}}{12s}\min(1,h),\\
 D_3(s)&\sim \frac{c\sqrt{2\ln s}}{12s}\,h .
 \end{aligned}                                                   \tag{1}
$$
When $a=0$ the same formulas hold for $D_1,D_2$ with
$\min(1,h)=1$, and
$$
 D_3(s)\sim\frac{c\sqrt 2(\ln s)^{3/2}}{18\theta(\ln 2)s}.
                                                                    \tag{2}
$$
The large-$s$ equivalents concern the limiting functions.
The uniform $o(1)$ controls absolute error. The exact period
below shows that relative accuracy can fail when $m/M_i$ grows.

For $0<a<b\le3a$ one has $D_2=D_3$ at **every** argument.
In fact, up to an event of probability $o(1)$, the time
and site then determine the odd count.

In particular, sample on any class modulo an integer $q$ comparable to
$X^\beta$ in $[1,X]$, with fixed $0<\beta<1$ and
$Y=\lfloor X^{1-\beta}\rfloor$. The distance from unrestricted
sampling for the site alone is bounded away from zero.
For time and site it tends to one. This applies to every
such modulus and every class, including powers of
a fixed odd prime within this size range. The site
distance can tend to one for even moduli,
as the example below shows. These conclusions concern the
failure of a joint comparison at the equality in [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]].

For any observation the product $m d_i(m)$ has least
positive period equal to the least common denominator of
the finite atom probabilities. In an initial interval
$a=0$ this period equals the number $N$ of starting
integers for all sufficiently large $Y$. At
$m=\lfloor N/2\rfloor$ one has
$\liminf (m/Y)d_1(m)\ge1/8$.

Given the site and date, allow a list of at most $l$
possible counts of odd departures. A miss counts as a
failure. The largest success probability is
$$
       \frac{b-\max(a,b\,3^{-l})}{b-a}+o(1)
$$
uniformly over positive integers $l$.

## What it says

A deterministic rule with $m$ possible equally likely
inputs can approximate the site law to vanishing total
variation error precisely when $m/Y\to\infty$. The
second and third observations require
$m/(Y\sqrt v)\to\infty$. Formula (4) of the
[proof](_proof.md) gives all three limiting functions.
One can assign inputs to outcomes in any way. A
specified arithmetic progression is among these rules.

## What it does not give

The error is absolute. Taking $m=N$ gives zero error at
every finite scale. With $m$ near $N/2$ the exact period
can also change the high resolution answer. These facts
preclude a uniform relative version of (1) and (2) in
the full range. The clock estimate says nothing about
what happens after the entry.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] assumes the finite-place rational Subspace
Theorem and fixed odd prime support in the comparison
strictly below the boundary exponent $1-\beta$.
For the single form $x$ on $[1,X]$, a fixed odd prime
$p$ and $q=p^{\lfloor\beta\log_p X\rfloor}\le X^\beta$,
the site and time already force total variation to one
at equality. Adding later observations cannot diminish
this distance. This conclusion uses the ordinary
sampling law and the size of the class alone. [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]] gives a rate for
ordinary first sites. [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]] supplies the local
two-clock law. [[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|L15370]] looks at arrival profiles for
a randomly chosen intercept. This result optimizes the
assignment of a finite set of inputs and gives a failure
of the progression comparison at equality for every
class of the indicated size.

The search included the register and the proofs on first
sites, local clocks, sampling in progressions and sparse
moduli. The rounding rule for a specified finite law is
elementary. We use it after identifying the limiting
amplitudes and their distribution.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
discrete optimum, limiting comparison and clock constants
independently of the writers and the card author. The card
author derived the argument in full, including the revisions. No
step rests solely on a reading report.

**Dependency roles.** The scaled site probabilities and
their integrability come from [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]]. We use [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]
for the joint local limit and [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]] for comparison of
the cumulative site laws. The proof derives the rounding
and prediction formulas. The comparison with [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
does not require its progression estimates.

## How to verify

Read the [proof](_proof.md), especially the order of
summing over phases and applying the rounding function.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
