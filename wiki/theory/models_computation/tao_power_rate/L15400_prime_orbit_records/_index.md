---
name: theory/models_computation/tao_power_rate/L15400_prime_orbit_records
desc: |
  A prime and an integer give asymptotically the same joint
  law of first entrances, later sites, and cumulative counts.
  The short-interval prime estimate above exponent 2/15 suffices
  for cutoffs below exponent 13/15, even for several affine rows.
tags: []
sources:
  - "A. Petojević and S. Tamura, Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps, arXiv:2611.39424v1, Conjecture 12.52 and Problem 14.4"
  - "A. Gafni and T. Tao, On the number of exceptional intervals to the prime number theorem in short intervals, Essential Number Theory 5 (2026), 221–241, Theorem 1.1(ii)"
  - "C. Grogan, Prime Pairs at the Prime Number Theorem Threshold, Zenodo 23191411, Lemma 2.1"
id: L15400
statement: |
  Fix coprime integers ell,m>=2, p=1-1/ell, gamma=1-p log_ell m>0.
  Put Tz=(m^[j!=0] z+r_j)/ell for j=z mod ell, integers r_0=0,
  r_j=-mj mod ell, mj+r_j>1 for j>0. Assume D=1 and the finite
  balanced meeting certificate of L15405, automatic for canonical
  0<=r_j<ell. Write J_t for the count of nonzero departures
  before t. For 0<=alpha<1 assume that at each fixed alpha<a<1,
  L=floor(X^a), the mean absolute deviation from 1 of
  (pi(y+L)-pi(y)) ln(X)/L for integers X<=y<=2X tends to zero.
  Fix 0<eta<1-alpha, 0<c<C, and a positive integer r. Sample x
  uniformly on primes or integers of (X,2X] for integer X tending
  to infinity. Use r integer rows z_i=A_i x+I_i with
  c A_i X<=z_i<=C A_i X, 1<=A_i<=X^o(1), A_i=ell^s_i a_i
  for integer s_i>=0 and a_i prime to ell. For integer
  n>=(alpha+eta)(log_ell X)/gamma and 1<=K<=X^(1-alpha-eta),
  record T^n z_i, J_n(z_i) and the date, site, and count at
  first entrance to [1,K] or a miss symbol. Include the label
  in any partition of (X,2X] into <=X^(1-alpha-eta) intervals.
  The joint laws differ by o(1) in total variation uniformly
  given the fixed data and any prescribed subpower slope bound.
  Through X the prime and integer proportions in E differ by
  o(1) uniformly over sets E invariant above X^(1-alpha-eta).
  At alpha=2/15 the prime hypothesis follows if for each fixed
  2/15<theta<1 and epsilon>0 the real v in [X,2X] for which
  the sum of von Mangoldt weights on (v,v+v^theta] differs
  from v^theta by more than epsilon v^theta have measure o(X).
  [map: positive generalized shortcut T]
status: proved
tier: 0
depends_on: [L15405]
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15400_prime_orbit_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|_proof]]: Compare two averages using a mixed mean for products.
Approximate the joint test with counts read on short
digit intervals, retaining the terminal sites in a step
function.

[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/evidence/_index|evidence/]]: Enumerate every cell word at fixed lengths in bases two,
three, and four. Compare a direct resampling sum with the
squared norms of coordinate projections for a count test.

***

**A prime start and an ordinary start give asymptotically the
same orbit records under a short-interval prime estimate.**

## Statement

Fix coprime integers $\ell,m\ge2$ and integers $r_j$ for $0\le j<\ell$.
Write $e_j=1_{j\ne0}$. Assume
$$
 r_0=0,\quad r_j\equiv-mj\pmod\ell,\quad mj+r_j>1\quad(j>0).
$$
On the positive integers use
$$
 Tz=(m^{e_j}z+r_j)/\ell,\quad j=z\bmod\ell,\qquad
 J_t(z)=\sum_{i=0}^{t-1}e_{T^iz\bmod\ell}.
$$
Put $p=(\ell-1)/\ell$, $\gamma=1-p\log_\ell m$ and assume $\gamma>0$.
Thus $m<\ell^2$. A balanced meeting means equality of sites and of
counts at a common date. Put $R_0=\max_j|r_j|$ and let $D$ be the
largest divisor prime to $\ell m$ of
$\gcd((\ell-1)r_1,(r_j-r_1)_{1\le j<\ell})$. Assume $D=1$ and the
following finite certificate. For each integer
$$
              1\le c\le R_0(\ell+1)/(\ell^2-m)
$$
some positive $z$ and $z+c$ meet in balance. This also covers negative
shifts by exchange. All canonical choices $0\le r_j<\ell$ under the
given drift satisfy the two conditions. These include the shortcut
Collatz map at $(\ell,m)=(2,3)$.

For integer $X\to\infty$ let $N=\log_\ell X$, $D_X=(X,2X]\cap\mathbb Z$,
and let $\pi$ count primes. Fix $0\le\alpha<1$. Assume
$\mathsf P(\alpha)$, meaning that for every fixed $\alpha<a<1$,
with $L=\lfloor X^a\rfloor$,
$$
 \frac1X\sum_{y=X}^{2X}
 \left|\frac{\ln X}{L}\big(\pi(y+L)-\pi(y)\big)-1\right|\longrightarrow0.
 \tag{1}
$$

Fix $0<\eta<1-\alpha$, $0<c<C$, and a positive integer $r$.
Take $r$ integer affine forms $z_i(x)=A_i x+I_i$, with
$$
 \begin{aligned}
 &A_i=\ell^{s_i}a_i^0,\qquad s_i\in\mathbb Z_{\ge0},\quad
 \gcd(a_i^0,\ell)=1,\quad 1\le A_i\le X^{o(1)},\\
 &cA_i X\le z_i(x)\le CA_i X \qquad (x\in D_X).
 \end{aligned}
$$
For integers $n,K$ with
$$
        n\ge(\alpha+\eta)N/\gamma,\qquad 1\le K\le X^{1-\alpha-\eta}
$$
let $\tau_K(z)$ be the first $t\ge0$ with $T^tz\le K$. Record
$$
 R_{n,K}(z)=\big(T^nz,J_n(z),\tau_K(z),T^{\tau_K(z)}z,J_{\tau_K(z)}(z)\big),
$$
using a single symbol for the last three entries if the orbit never
enters. Let $\mathcal I(x)$ label the interval containing $x$ in any
partition of $D_X$ into at most $X^{1-\alpha-\eta}$ intervals.

Compare the laws for $x$ uniform on the primes of $D_X$ and uniform
on all of $D_X$. The total variation distance for
$$
              \big(\mathcal I(x),(R_{n,K}(z_i(x)))_{1\le i\le r}\big)
              \tag{2}
$$
tends to zero. This is uniform over all the indicated data given
the fixed parameters, map, and any prescribed subpower bound on the
slopes. Total variation is the supremum over events. There is no
separation requirement on the rows.

For the same map and $\eta$ one also has
$$
 \sup_{E\triangle T^{-1}E\subset[1,X^{1-\alpha-\eta}]}
 \left|\frac{\pi_E(X)}{\pi(X)}-\frac{|E\cap[1,X]|}{X}\right|=o(1),
 \tag{3}
$$
where $E\subseteq\mathbb N$ and $\pi_E$ counts primes belonging to $E$.

In particular take $\alpha=2/15$. For this application it suffices
to assume the following estimate. For each fixed $2/15<\theta<1$
and $\varepsilon>0$, the real $v\in[X,2X]$ such that
$$
 \left|v^{-\theta}\sum_{v<k\le v+v^\theta}\Lambda(k)-1\right|
     >\varepsilon
 \tag{4}
$$
have Lebesgue measure $o(X)$. Here $\Lambda(q^i)=\ln q$ for primes
$q$ and integers $i\ge1$, and $\Lambda$ vanishes elsewhere.
This gives (2) from $(2/15+\eta)N/\gamma$ on, with cutoff and
partition size up to $X^{13/15-\eta}$, and (3) at the same cutoff.

## What it says

The site and count at $n$ determine the entire future from
that date with cumulative counts. The entrance triple gives
all visits to any subset of $[1,K]$, including dates and
counts. Each function invariant above $K$ can be read from
the record. Its value is the one at first entrance if that
occurs before $n$, and the one at $T^nz$ otherwise.

For the shortcut map, (3) includes every fixed defect cutoff.
If an invariant set has natural density, it has that same
relative density among primes under the stated prime hypothesis.
The estimate is uniform even when the set depends on $X$.

## What it does not give

There is no comparison here at either endpoint exponent, or
uniformly as $\eta$ goes to zero. Observing the interval label
gives a joint law averaged over the sample. It does not give
the comparison conditional on each individual interval.
Rows may coincide. The law need not be a product. For composite
$\ell$ the slope factorization is a restriction. The result
does not decide which orbits enter or whether all reach one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] treats natural density of invariant sets for ordinary
shortcut starts. [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] compares joint records on a prescribed
progression. [[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|L14379]] studies prime factors of an ordinary start.
Its cofactor sum with error $o(X)$ at modulus one would allow
the entire prime sample as exceptions.

The present proof controls the prime sample itself. It adapts
the count maps and projections of `paper/parts/p02_two_starts/erased_digits.tex`
and the Fourier cost calculation in
[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_proof|Section 3 of L14379]].
Only one interval of orbit digits is compared with uniform
digits at a time. The terminal sites remain in a step function
whose number of changes is controlled separately. This avoids
a separation assumption between the selected frequencies.

For comparison, [Petojević and Tamura](https://arxiv.org/abs/2611.39424v1)
pose the density question in Conjecture 12.52 and the uniform
fixed-cutoff question in Problem 14.4. Their Theorems 12.53
and 13.32 use the Riemann hypothesis for the fixed-cutoff
comparison. Here (4) suffices even at a growing cutoff.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for prime
starts, prime inputs, uniform primes, density among primes,
first visits and entrances with primes, short intervals,
$\pi_E(X)$, $2/15$, $13/15$, Petojević, Gafni, and Grogan.
The related results above concern different samples or
hypotheses. No matching joint prime comparison was found
there. The external comparisons use the texts named here.
No wider literature search or priority claim is made.

## Standing

Proved at tier 0 as an implication. An Astra research writer
gave the prime comparison in a working text. Separate Astra
readers examined the mixed estimate, the two averages and
the numerical specialization, and the digit construction and
joint transfer. They worked independently of the writer and
the card author, with prior exposure to related mathematics.
Their readings were divided by subject, taking the interfaces
to other parts as given. The card author read the whole
argument, derived the comparison from the stated inputs, and
supplied the elementary upper sieve and the normalization
from (1). A further Astra reader checked the working text and
the two elementary normalization arguments. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|L15405(a)]] at tier 0 gives
the uniform bound on failure of balanced meeting used for
short translations, rounding, and resampling.
[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_proof|Section 1 of its proof]]
also gives the finite certificate and $D=1$ for canonical residues,
including composite bases. Here $D=1$ permits every integer
intercept. No meeting-time asymptotic is needed.

For the numerical specialization,
[[../library/gafni_tao_2026_exceptional_intervals/theorem_1_1|Gafni and Tao, Theorem 1.1(ii)]]
gives (4) by the application on p. 223 with zero-density
exponent $30/13$, since $1-2/(30/13)=2/15$. Its read status
is **claims checked**. The proof was not verified. Section 1
derives the required fixed-length mean statement from the
explicit hypothesis (4).

The mixed integral adapts the argument of
[Grogan, Lemma 2.1](https://doi.org/10.5281/zenodo.23191411).
The lemma was read in text form. Its longer length is at least
a constant times the square of the shorter. Section 2 gives a
proof with a subpower loss for all ordered lengths. The working
text credits the two-window method to Matomäki, Radziwiłł, and
Tao, [Sections 5–7](https://arxiv.org/abs/1707.01315v3).
This last attribution is indirect. Both analytic estimates
used here are proved in full.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|proof]] check the mean over logarithmic
frequencies in Section 2 and the order of limits in Section 3.
In Sections 5–7 check which digits are fresh, when each grid
is chosen, and why delays used to compare two nodes need not
be added to the next date. The [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/evidence/_index|finite checks]]
test the cell permutation and the decomposition by coordinates.

## Roadmap

The [[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_index|recovery from one site or two entrances]]
shows why lowering the exponent $2/15$ for the full family of
joint comparisons requires shorter prime intervals. This does
not impose that requirement on the fixed-cutoff question alone.
