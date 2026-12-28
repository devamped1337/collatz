---
name: theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class
desc: |
  A dyadic estimate for primes and the Subspace Theorem give
  a joint comparison of late sites, entrances, and exact
  extrema in every short binary prefix class. This resolves
  the scale of the two neighboring prime averages conditionally.
  It leaves open whether the length limits vanish.
tags: []
sources:
  - "Corvaja and Zannier (2005), rational Subspace Theorem on page 741"
  - "Evertse (1984), On sums of S-units and linear recurrences, Theorem 2"
id: L15402
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let J_i
  count odd departures before i, D_i=2J_i-i, N=log_2 X,
  theta=log_2 3, gamma=1-theta/2, c=1/200, e=1/100000.
  Assume the finite-place rational Subspace Theorem and,
  uniformly for powers of two 2<=R<=X^(8e), odd b,
  X/2<=y<=3X and X^(1-c)/4<=h<=X, the Mangoldt sum in
  (y,y+h] at b mod R is (1+o(1))h/phi(R).
  Take uniform primes or odd integers in (X,2X]. For
  1<=u<=eN and any nonempty union E of odd classes mod 2^u,
  joint record probabilities on E differ by o(Pr_odd(E)).
  Keep x mod 2^u and its interval among <=X^(c/5), and for
  fixed many x+d with integer -X/2<=d<=X keep site and
  count at n=u+ceil((1-c/10)N/gamma), first entrance date,
  site and count in [1,K] or absence for 1<=K<=X^(c/24),
  and all (date,D,departure bit) within o(sqrt N) of either
  extremum on [u,n], on fixed many subintervals there of
  length >=delta N, and on [0,first visit to 1] with a
  miss symbol on nonvisitors. Also keep J and next o(N)
  bits at fixed many dates >=u+delta N for fixed delta>0.
  For either law let M=floor(N/gamma), tau be the first
  simultaneous agreement in site and count of x,x+1 or
  x,x-1. Put A_+=L_(1,-1), A_-=L_(1,2) in L14311. Then
  Pr(tau>M)~Pr(tau=infinity)~2A_sign/sqrt(pi M).
  On permanent failure component labels tend in total
  variation to two independent natural labels C,C'.
  Put a_C=(period/odd departures per lap-theta)/(2gamma)
  on cyclic components, zero elsewhere, d=Pr(C=C(1)),
  K_0=2sqrt(gamma/pi) E sqrt(|a_C-a_C'|). Write L(y)
  for floor(log_2 R^M(y)), R(y)=3y+2^v_2(y), H(y) for
  1_{20L(y)>=39M}, V_sign=sqrt(|L(x+sign)-L(x)|).
  E V_sign tends to K_0 A_sign, sqrt(M) Pr(H(x) differs
  from H(x+sign)) to 4A_sign d(1-d)/sqrt(pi). Either limit
  vanishes iff all positive orbits reach 1. The alternating
  sum of V_+ over (X,2X], positive on odds, divided by X,
  tends to K_0(A_+-A_-)/2. The integer neighbor conclusions
  need only the Subspace Theorem among the two assumptions.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14135, L14311, L15400]
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof|_proof]]: Compare each short run against a product of binary words.
Three nested projections control gaps, coefficient heights,
and the cost of the Fourier expansion. Squaring the projected
coordinates keeps the error independent of the record size.

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence/_index|evidence/]]: Enumerate the cell words and reconstruct the lifted
value from a cut. Check both adjacent pairs by direct
iteration and by descent to smaller starts.

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/neighboring_lengths|neighboring_lengths]]: Comparing only prefixes where agreement has failed gives
the relative precision needed for the two prime neighbors.
Bounded visits on surviving integer pairs determine both
lifted lengths to first order.

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/phases|phases]]: An elementary bilinear estimate in a single odd class saves
a power away from very small twists of rationals. Separation
at two places leaves only twists killed by a dyadic average.

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/sparse_centers|sparse_centers]]: A second comparison for bounded trigonometric polynomials.
Short additive relations between rationals force exact
relations between dyadic truncations. This saves a power
in the number of admissible non-dyadic numerators.

***

**Even a single prescribed odd residue class can retain the
entire joint comparison of the orbit records, under a prime
estimate for dyadic progressions and the Subspace Theorem.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$ on positive integers.
Let $b_i(y)=T^i y\bmod 2$ be the bit on departure at date
$i\ge0$, $J_i(y)=\sum_{j<i}b_j(y)$, and $D_i(y)=2J_i(y)-i$.
Put
$$
 N=\log_2 X,\qquad \theta=\log_2 3,\qquad \gamma=1-\theta/2,
 \qquad c=1/200,\qquad\epsilon=1/100000.
$$
Assume the finite-place rational Subspace Theorem. For
the prime assertions assume also the following uniform
estimate with the von Mangoldt function $\Lambda$ and
Euler's totient $\varphi$,
$$
  \sum_{\substack{y<j\le y+h\\j\equiv b\bmod R}}\Lambda(j)
              =(1+o(1))\frac h{\varphi(R)}.                    \tag{D}
$$
Here $R$ ranges over powers of two in $[2,X^{8\epsilon}]$,
$b$ is odd, $X/2\le y\le3X$, and $X^{1-c}/4\le h\le X$.

### Joint comparison

Use $P$ for uniform primes and $O$ for uniform odd integers
in $(X,2X]$. Take an integer $1\le u\le\epsilon N$ and put
$$
                n=u+\lceil(1-c/10)N/\gamma\rceil.
$$
Keep the residue of $x$ modulo $2^u$ and its interval in
a partition into at most $X^{c/5}$ intervals. For a fixed
number of integer shifts $-X/2\le d\le X$, keep the following
records of each $y=x+d$.

* Keep $(T^n y,J_n(y))$. For $1\le K\le X^{c/24}$ keep the
  date, site and count at the first entrance to $[1,K]$,
  or one symbol for absence.
* On $[u,n]$ and on a fixed number of its subintervals of
  length at least $\delta N$, keep the two strips at the
  maximum and minimum of $D_i(y)$. Each strip gives **all**
  triples $(i,D_i(y),b_i(y))$ with score within a prescribed
  nonnegative width $o(\sqrt N)$ of that extremum. Width
  zero includes all ties.
* For visitors to one keep both strips on $[0,H]$, with
  $H=\min\{i:T^i y=1\}$. Use one symbol on nonvisitors.
* At a fixed number of dates $i\ge u+\delta N$ keep
  $J_i(y)$ and the next $o(N)$ bits beginning with $b_i(y)$.

For every nonempty union $E$ of odd classes modulo $2^u$,
$$
 \sup_F\left|\Pr_P(E\cap F)-\Pr_O(E\cap F)\right|
                               =o(\Pr_O(E)),                     \tag{1}
$$
where $F$ ranges over all events in the joint record.
In particular the conditional laws agree to $o(1)$ in total
variation. The comparison is uniform with fixed bounds on
the numbers of rows and observations, fixed $\delta>0$ and
fixed little-oh envelopes. Dates and choices of intervals
may vary deterministically. Within $E$ the record choices
may even be made separately in each class.

### Neighboring lengths

Let $M=\lfloor N/\gamma\rfloor$ and $\tau_\pm$ be the first
common date of agreement of $x,x\pm1$ in both site and count,
infinity if none. Use $A_+=L_{1,-1}$, $A_-=L_{1,2}$ of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]].
Explicitly for $I=-1,2$ and $G_j=1+J_j(3z+I)-J_j(z)$,
$$
 A_\pm=1+\sum_{j\ge0}\Pr(G_j=0,\ G_{j+1}\ne0)
$$
with $z$ uniform modulo $2^{j+1}$ in that summand and
positive lifts. Under either law $P,O$,
$$
  \Pr(\tau_\pm>M)\sim\Pr(\tau_\pm=\infty)
                         \sim\frac{2A_\pm}{\sqrt{\pi M}}.        \tag{2}
$$
Call two paths meeting at any dates members of the same
component. Let $\mu$ be the natural density law on components.
Conditional on $\tau_\pm=\infty$, the two component labels
converge in total variation to $\mu\otimes\mu$.

For a cyclic component $C$ with least period $p_C$ and
$q_C$ odd departures per lap put $a_C=(p_C/q_C-\theta)/(2\gamma)$.
Set $a_C=0$ otherwise. Write
$$
 d=\mu(C(1)),\qquad
 K_0=2\sqrt{\gamma/\pi}\sum_{C,D}\mu(C)\mu(D)\sqrt{|a_C-a_D|}.
$$
For $R(y)=3y+2^{\nu_2(y)}$ let $L_M(y)=\lfloor\log_2 R^M(y)\rfloor$,
$H_M(y)=\mathbf1_{\{20L_M(y)\ge39M\}}$ and
$V_\pm(x)=\sqrt{|L_M(x\pm1)-L_M(x)|}$. Under either law,
$$
 \begin{aligned}
 \mathbb E V_\pm(x)&\longrightarrow K_0 A_\pm,\\
 \sqrt M\,\Pr(H_M(x)\ne H_M(x\pm1))
                  &\longrightarrow 4A_\pm d(1-d)/\sqrt\pi .
 \end{aligned}                                                   \tag{3}
$$
Each limit is zero exactly when every positive orbit reaches
one. The signed difference of the two expectations tends to
$K_0(A_+-A_-)$, and over all integers
$$
 \frac1X\sum_{X<x\le2X}(-1)^{x+1} V_+(x)
                            \longrightarrow K_0(A_+-A_-)/2 .
$$
The integer conclusions use only the Subspace Theorem of
the two stated hypotheses.

## What it says

At $u=\lfloor\epsilon N\rfloor$ the prefixes still apart
in site or count have mass of order $N^{-1/2}$. Retaining
those prefixes costs $o(N^{-1/2})$ in (1). This is enough
to compare expectations of size $O(\sqrt N)$ supported
there. The statistic in (3) is one such example. In (2)
the ratio of right to left probabilities tends to
$A_+/A_-$, even though each probability tends to zero.

The terminal pair of site and count also allows arbitrary
observations of the subsequent path. For example the same
comparison holds at $u+2\lfloor(1-1/2500)N/(2\gamma)\rfloor$
since this date exceeds $n$ for large $X$.

## What it does not give

Neither (D) nor the Subspace Theorem is proved here.
The proof gives no rate for (1), no sign for $A_+-A_-$,
and no determination of whether either limit in (3) vanishes.
The threshold compares two neighboring lengths on a rare
event. A claim about the component of every individual
input would require more information.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]
compares sites and entrances for more general rows and at
earlier dates under a mean estimate for primes. Its absolute
error on the full sample need not control a single binary
class or the mean in (3). Here the class is fixed throughout
the arithmetic estimates. Keeping narrow strips of exact
dates also requires controlling the number of possible
outputs when the individual runs are approximated.

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
gives the fixed affine pair law on integers and
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
allows moving parameters and first-visit labels. Here the
integer law after the first step controls both lifted lengths
on the exceptional set. Equation (1) then transfers these
conclusions to prime centers.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library were searched for prime starts,
sampling in odd classes, short intervals, Mangoldt weights,
first visits, permanent disagreement, lifted lengths and
extrema at prime starts. The comparisons above concern the
corpus and the companion prime result. No outside priority
is claimed.

## Standing

Recorded at tier 0. Astra working notes supplied the binary
class and neighbor statements and the arguments using
progression sums, projected updates and surviving prefixes.
An Astra reader independent of the writers and card author
read the source arguments, including the arithmetic and
the two orientations, and checked the parameter changes.
The card author derived the proofs here, including the
joint extension to shifts, the discrete bounds on extrema,
the exponent choices and the use of bounded visits for the
lengths. The prime and character hypotheses were read as
inputs. Their external proofs were not checked. No independent
verification record is filed.

**Dependency roles.** The elementary progression bound in
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]
gives domination on short runs without its prime hypothesis.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure of agreement for rounded counts and replacement
intercepts. [[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
supplies the fair constants, natural law and delayed comparison
for the two fixed pairs. [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at ternary precision zero gives positive density for every
component. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
for fixed dimensions at infinity, two and three separates
the phases in (1) and enters the component comparison through
L14311. Its statement was checked in the library and its proof
is imported.

The optional [estimate for sparse frequencies](sparse_centers.md)
uses [[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse's Theorem 2]]
over the rationals at the same places with target infinity
and positive constant, for its numerator bound only. The
library holds the statement checked and the proof unverified.
That page gives separate explicit hypotheses on zeros for
its logarithmic savings and for a sufficient condition for
(D). Its last section gives a second proof for late records
on prefix events of mass at least a fixed inverse power
of $N$. The card conclusions do not require that argument.

## How to verify

Check [the bilinear bound and separation](phases.md) with
the increment $Q^2\xi$ in the squared sum. In
[the proof](_proof.md) check that one-run estimates survive
all choices of the previous counts, that the error in squared
coordinates is independent of the output dimension, and that
the last subdivision is chosen after the phase saving.
In [the neighbor calculation](neighboring_lengths.md) compare
the errors to $M^{-1/2}$ before multiplying by $\sqrt M$.

The [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence/_index|finite checks]] test cell words,
the lifted identity and both orientations. Run from the root
with `uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence/main.py`,
adding `--quick` for the smaller ranges.

## Roadmap

A quantitative version of (1) would allow further selection
inside each class. It would require controlling the dependence
on the number of projected groups in the separation argument.
For the signed statistic a strict comparison of the two
fixed affine constants would determine the sign whenever a
second component exists.
