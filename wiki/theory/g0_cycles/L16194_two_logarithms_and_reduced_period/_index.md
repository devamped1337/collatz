---
name: theory/g0_cycles/L16194_two_logarithms_and_reduced_period
desc: |
  A two-interval integral gives an explicit separation for
  integer combinations of ln 2 and ln 3. The asymptotic
  growth of its clearing factor gives an exponent strictly
  below 33/8. On the ceiling the reduced period eventually
  exceeds the odd count to power 8/41.
tags: []
sources: []
id: L16194
statement: |
  Write lg=log_2, theta=lg 3 and ln for the natural log.
  Put F=397448/10^8, z=2(271829/100000)^2 and
  kappa=ln(8102z)/ln(1/(Fz)) < 33/8.
  (a) For all integers p>=1 and S, |S ln 2-p ln 3|
  exceeds 2^(-160) p^(-89/20) and is at least an absolute
  positive constant times p^(-kappa). The latter constant
  is not made effective here.
  (b) If S=ceil(p theta), P=p/gcd(p,S), then
  P>(2^(-160) p)^(20/109) and P >> p^(1/(1+kappa)).
  In particular P>p^(8/41) for all sufficiently large p.
  (c) For integers n>=1, D(n)=lcm(1,...,n) satisfies
  D(n)<=2^(391n/250) and ln D(n)~n. Over primes q<=x,
  sum ln q ~ x and sum (q-1) ~ x^2/(2 ln x) as x grows.
  [map: none, pure Diophantine approximation]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:49:33Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16194_two_logarithms_and_reduced_period

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_proof|_proof]]: A two-pole integral gives an explicit lower bound for
the linear form in the logarithms of two and three. The asymptotic
growth of the clearing factor improves the exponent and yields a
lower bound for the reduced odd period.

[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence/_index|evidence/]]: Check the clearing factor, cubic enclosure and exponent comparisons.

***

**The same pair of integrals controls both signs of a logarithmic difference and gives a power bound on the reduced period.**

## Statement

Use $\lg=\log_2$, $\theta=\lg 3$ and natural logarithms $\ln$. Put

$$
 F=\frac{397448}{10^8},\qquad z=2\left(\frac{271829}{100000}\right)^2,\qquad
 \kappa=\frac{\ln(8102z)}{\ln(1/(Fz))}<\frac{33}{8}.
$$

**(a)** For every integer $p\ge1$ and every integer $S$,

$$
 |S\ln2-p\ln3|>2^{-160}p^{-89/20},\qquad
 |S\ln2-p\ln3|\gg p^{-\kappa}.
$$

The second inequality has an absolute constant whose value is not extracted here.

**(b)** On the ceiling $S=\lceil p\theta\rceil$, put $P=p/\gcd(p,S)$. Then

$$
 P>(2^{-160}p)^{20/109},\qquad P\gg p^{1/(1+\kappa)}.
$$

In particular $P>p^{8/41}$ for all sufficiently large $p$.

**(c)** For integers $n\ge1$ let $\mathcal L(n)=\operatorname{lcm}(1,\ldots,n)$. Then

$$
 \mathcal L(n)\le 2^{391n/250},\qquad
 \ln\mathcal L(n)\sim n,\qquad
 \sum_{q\le x}\ln q\sim x,\qquad
 \sum_{q\le x}(q-1)\sim\frac{x^2}{2\ln x},
$$

where $q$ runs over primes and the asymptotics concern the corresponding variable tending to infinity.

## What it says

The [proof](_proof.md) clears two integrals over adjacent intervals with a common factor containing $\mathcal L(2l+1)$ at odd order $l$. Their simple poles give the logarithms of $4/3$ and $9/8$. Choosing the integrand according to the sign of the linear form makes the cleared integer strictly positive. The elementary upper bound in (c) gives the explicit inequality. The asymptotic for $\mathcal L$ reduces the exponent.

On the ceiling the absolute linear form for the reduced pair is less than $P/p$. Comparing it with the lower bound at $P$ explains the additional one in $1+\kappa$.

## What it does not give

The argument supplies no explicit starting period for the strict $8/41$ comparison. A large reduced period alone does not rule out an integer cycle.

## What was on file and what is new

[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] gives the stronger explicit bound $2^{-53}p^{-79/19}$ with its stated inputs. [[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|L15739]] gives an effective exponent $409/100$ on the binary form. The contribution here is a separate integral certificate with proofs of both clearing estimates and the prime sums needed for phase counting.

## Standing

Proved, tier 0. The statement and proof come from internal notes on simultaneous rational integrals and reduced periods. The card author derived the pole clearing, sign, exponent comparison, contour limit and period implication at the finite arithmetic inputs. A GPT-6.3 Astra reader independent of the source writer and card author examined the source proof and code, taking the finite comparisons as inputs. This reading did not include a replay or review of this version.

**Dependency roles.** None. The proof supplies the logarithmic and prime estimates internally.

## How to verify

Check the two endpoint logarithms in (30), the sign of the residue and the loss from rounding to an odd order. For the clearing asymptotic, first fix the contour radius and only then let the truncation time grow. Run the [finite checks](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence/main.py
~~~

These check the least common multiples through 100000, the cubic enclosures and the exponent comparisons. The contour argument and the induction above the finite cutoff remain necessary.

## Roadmap

[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_index|L16195]] uses the strict exponent margin for narrow words and the prime sums for sharpness. [[theory/g0_cycles/L16196_roots_and_odd_range/_index|L16196]] converts reduced-period bounds to bounds in the original odd count.
