---
name: theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights
desc: |
  Count odd departures after a prescribed binary prefix
  and test a single octave of completed heights. On escape
  a bounded multiple of the preceding convergent denominator
  gives a mean bounded away from zero in every class.
  The result on primes needs a comparison at finer moduli.
tags: []
sources:
  - "Corvaja and Zannier (2005), rational Subspace Theorem on page 741"
id: L15886
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, J_n counting odd
  departures before n, Q(x)=lim_n 2^n 3^(-J_n(x)) T^n x.
  Put L=ln 2, d=ln(4/3), theta=log_2 3, e(w)=exp(2 pi i w),
  t_k=2 pi k/L. Let B(k) sum ((z mod 3)-1) Q(z)^(-1-i t_k)
  over odd z with finite Q by increasing dyadic blocks.
  For consecutive convergent denominators q_-<q of theta put
  V=q^2, s=floor(sigma V) for sufficiently small fixed sigma>0.
  Take 1<=h<=s, 0<=ell<=l(V)=o(V) integral, a any unit
  class mod 2^h 3^ell, j=J_h(a), u=V-hL+j ln 3. Sample x
  uniformly from positive integers through 2 exp(V) in that
  class. For fixed positive integer b put k=b q_-, xi=k theta
  minus the nearest integer. On exp(V)<Q(x)<=2 exp(V) put
  Z_k(x)=(2(J_(h+s)(x)-j)-s)/sqrt(s) times
  (exp(V)/Q(x))^(1+i t_k), elsewhere zero. Then uniformly
  E Z_k=(2 pi i L^2/d^2) sqrt(s) xi B(k) e(k u/L+xi u/d)
  exp(-4 pi^2 L^2 u xi^2/d^3)+o(1) as q grows.
  If any positive orbit tends to infinity, some c>0 and
  integer R>=1 give, at each large q, one b in [1,R]
  with abs(E Z_k)>c simultaneously in all these classes.
  Both conclusions also hold sampling uniformly from
  primes there, assuming for ell=0 the finite-place rational
  Subspace Theorem and L15402 (D), and for ell>0 the
  uniform prime counts and conditional late pair comparison
  (3) below at modulus 2^(h+s) 3^ell. The same assertions
  hold using (2/3)^m U^m in Z_k for U(x)=(3x+2^v_2(x))/2,
  taking m to infinity first at each q. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14133, L14150, L15402]
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_proof|_proof]]: Separate the two parities in the height count. A
difference of geometric gap laws gives a derivative
of a Gaussian, with the next term averaging to zero.
Refine the starting class through the last counted bit
before comparing primes and integers.

[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence/_index|evidence/]]: Recover unsigned and signed height counts from trit
sums at shorter odd clocks. Test the Gaussian moment
cancellation at rational parameters and enumerate
binary refinements of unit classes.

***

**One escaping orbit forces a nonzero mean at a common
frequency across all the prescribed classes, including
on primes under the stated comparisons.**

## Statement

On the positive integers take $T(2v)=v$, $T(2v+1)=3v+2$.
Let $J_n(x)$ count odd departures at dates $0,\ldots,n-1$
and put
$$
 Q(x)=\lim_{n\to\infty}2^n3^{-J_n(x)}T^n x,\qquad
 L=\ln 2,\quad d=\ln(4/3),\quad \theta=\log_2 3 .
$$
The height $Q$ can be infinite. For integral $k$ write
$e(w)=\exp(2\pi i w)$, $t_k=2\pi k/L$, and
$$
 B(k)=\sum_{\substack{z\ge1\ {\rm odd}\\ Q(z)<\infty}}
             \frac{(z\bmod 3)-1}{Q(z)^{1+i t_k}} .
$$
Use residues $0,1,2$. Sum in blocks $2^r\le z<2^{r+1}$
in increasing order from $r=0$.

Let $q_-<q$ be consecutive continued fraction denominators
of $\theta$. Put $V=q^2$, $s=\lfloor\sigma V\rfloor$ for
sufficiently small fixed $\sigma>0$. Fix a nonnegative
envelope $l(V)=o(V)$. Choose integers $1\le h\le s$,
$0\le\ell\le l(V)$, and any unit class $a\bmod 2^h3^\ell$.
Set
$$
 j=J_h(a),\qquad u=V-hL+j\ln 3
$$
using any positive representative. Sample $x$ uniformly
among the positive integers through $2\exp(V)$ in this
class. For any fixed positive integer $b$ put
$$
 k=bq_-,\qquad \xi=k\theta-\operatorname{nint}(k\theta),
$$
where $\operatorname{nint}$ denotes the nearest integer.
On $\exp(V)<Q(x)\le2\exp(V)$ take
$$
 Z_k(x)=\frac{2(J_{h+s}(x)-j)-s}{\sqrt s}
                 \left(\frac{\exp(V)}{Q(x)}\right)^{1+i t_k}.
$$
Set $Z_k=0$ elsewhere. Uniformly in $h,\ell,a$ as $q$ grows,
$$
 \mathbb E Z_k=
 \frac{2\pi iL^2}{d^2}\sqrt s\,\xi B(k)
 e\left(\frac{k u}L+\frac{\xi u}d\right)
 \exp\left(-\frac{4\pi^2 L^2 u\xi^2}{d^3}\right)+o(1).         \tag{1}
$$
If some positive orbit escapes to infinity, there are
$c>0$ and an integer $R\ge1$ such that at every sufficiently
large $q$,
$$
       \max_{1\le b\le R}\ \min_{h,\ell,a}
               |\mathbb E Z_{bq_-}|>c .                      \tag{2}
$$
Here $b$ is integral and may change with $q$.

### Sampling primes

Both assertions hold for a uniform prime in the same
range and class under the following assumptions. For
$\ell=0$ assume the finite-place rational Subspace Theorem
and the dyadic von Mangoldt estimate
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402 (D)]].

For $\ell>0$ assume the following comparison. Take
$X=2^{-r}\exp(V)\ge\exp(V/2)$ for integers $r\ge0$,
$W=2^{h+s}3^\ell$, and any unit class $a'\bmod W$
over $a$. Let $P,I$ be the uniform laws on primes and
integers in this finer class in $(X,2X]$, respectively.
For $\gamma=1-\theta/2$ put
$$
 n=h+s+\left\lceil(1-1/2000)(\log_2 X)/\gamma\right\rceil,
 \qquad Y_n(x)=(T^n x,J_n(x)).
$$
Require uniformly over these choices
$$
 \begin{aligned}
 \#\{X<p\le2X:p\text{ prime},\ p\equiv a'\bmod W\}
                   &=(1+o(1))\frac{X}{\varphi(W)\ln X},\\
 \|\mathcal L_P(Y_n)-\mathcal L_I(Y_n)\|_1&=o(1).
 \end{aligned}                                                 \tag{3}
$$
The norm sums absolute mass differences and $\varphi$
is Euler's totient. With only the dyadic assumptions
the prime conclusions use just $\ell=0$ in (1) and (2).

In both samples one may use
$Q_m(x)=(2/3)^m U^m(x)$ in $Z_k$, where
$U(x)=(3x+2^{v_2(x)})/2$ and $v_2$ counts factors of two,
taking $m\to\infty$ first at fixed $q$.

## What it says

Taking $h=1$, $\ell=0$ includes all odd primes.
The centered count has size at most $\sqrt s$, but its
mean absolute value is bounded. The normalization lets
one use a comparison with error $o(1)$ even though the
unscaled signed height average on unrestricted integers
in (12) of the proof tends to zero. Every prescribed
class itself starts odd.

## What it does not give

The result does not prove either cancellation or escape,
or decide the sign at a given height cutoff. There is no
rate here for passage from $Q_m$ to $Q$. For fixed
$\sigma>0$ the factor $2^s$ alone grows like a positive
power of $X$ on the retained octaves. A comparison limited
to $W=X^{o(1)}$ would not suffice for (3).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]]
weights starts in an octave by their reciprocals and
an exponential of the count.
[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|L15490 (5)]]
compares prime and integer records under separate
arithmetic hypotheses in a study of binary lifts.
Here the octave applies to the completed height. Its
signed count gives an explicit Fourier coefficient
at a growing frequency after the prefix is removed.

**Search scope.** The ledger, related theory and research
pages, and companion results were checked for completed
heights, signed thresholds, prime records, octave sums,
and convergent denominators. The comparison is internal.
No priority claim is made.

## Standing

Proved at tier 0 with the stated assumptions for primes.
Working notes on signed height counts and prime sampling
supplied the statement and argument. The card author
(GPT-6) derived the renewal, the cancellation of the
second term in the signed count, the Fourier coefficient,
and the transfer through the finer classes. The input
statements below were used without rederiving them.
No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1) and (2)]]
remove the odd moduli and bound the grouped trit sums.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
supplies its elementary bound for the reciprocal sum
along an escaping orbit.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive density on escape.
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402 (1)]]
provides the late pair comparison for $\ell=0$. Only
this application uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimensions at infinity, two, and three.
The library has checked the statement and imports
the proof.

## How to verify

In the [proof](_proof.md), check grouping before absolute
values, the two Gaussian moments, the sign of the Fourier
derivative, and the first moment over the refinements.
The [[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence/_index|finite checks]]
test the signed renewal weights, the cancellation, and
the parity words on mixed progressions.

## Roadmap

Vanishing for every fixed $b$ on a common subsequence
even in one chosen class would imply
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
under the stated assumptions if using primes. The mixed
comparison (3) remains an additional hypothesis.
