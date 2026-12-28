---
name: theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement
desc: |
  Among starts staying at or above their initial value through
  r odd returns, the two endpoints and half their difference
  obey a simultaneous sieve with an explicit constant. At a
  small exponential cutoff the proportion has order r^-3, even
  with no denominator cancellation.
tags: []
sources: []
id: L15509
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2v)=v, T(2v+1)=3v+2, U(x)=(3x+1)/2^v_2(3x+1) on positive
  odds, theta=log_2 3, natural logs otherwise. For some fixed
  epsilon,c>0, take x uniform on any M>=3^((1-epsilon)r) consecutive
  positive odd integers, r tending to infinity. Set x_j=U^j x, y=x_r,
  m=sum_(j<r) v_2(3x_j+1), G=gcd(y-x,|3^r-2^m|), N={x_j>=x for
  1<=j<=r}. On N let R_Z require y>x and every prime factor of
  x,y,(y-x)/2 greater than Z. Write Omega_(r,n) for length n
  weight r words with theta J_i>=i at each prefix of i bits
  containing J_i ones. Let W_r=sum_(r<=n<theta r) 2^-n |Omega_(r,n)|.
  Uniformly Pr(N)=W_r(1+O_F(r^-F)) for every F>0. For R' either
  R_Z or R_Z intersect {G=1}, Pr(R'|N) is asymptotic to
  6 exp(-3 gamma_E) C_2/(log Z)^3 if Z>=4r^2 and log Z=o(r),
  with Euler's constant gamma_E and C_2=product_(p>2 prime)
  (1-1/(p-1)^2). For Z=exp(cr) both probabilities are comparable
  to r^-3 and there are exp(Omega(r)) qualifying starts. Under
  max x<=exp(C0 r) each of the three factors then has O_C0(1)
  prime factors counted with multiplicity. For any fixed profile
  parameters of L15508, shrinking epsilon if needed, given N alone
  or also R' in the subexponential range, the joint law of m and
  the profile of the first m departure bits is within o(1) in total
  variation of drawing n with probabilities 2^-n |Omega_(r,n)|/W_r
  and taking that profile on a uniform word of Omega_(r,n).
  Choose the pairs in advance for each duration.
  [map: positive odd return U of shortcut T]
status: proved
tier: 0
depends_on: [L15508]
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof|_proof]]: Sieve the local model on exact gcd atoms. Recover the final
gap with two profile refinements, impose the two small primes,
and sum the duration rows. Failed multiplier tests cost only
a subexponential number of actual starts.

[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence/_index|evidence/]]: Compare full odd periods to the exact multiplicities of
individual words. Count admissible local pairs with and
without a common divisor restriction.

***

**Both endpoints and half their difference can avoid all primes
up to an exponential cutoff on a long segment with no descent.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and
three as in [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]. Use
$T(2v)=v$, $T(2v+1)=3v+2$, and on odd positive integers set
$$
 U(x)=\frac{3x+1}{2^{v_2(3x+1)}},\qquad
 x_j=U^j(x),\qquad y=x_r,\qquad
 m=\sum_{j=0}^{r-1}v_2(3x_j+1),\qquad G=\gcd(y-x,|3^r-2^m|).
$$
In particular $y=T^m x$. Take $x$ uniformly from $M$ consecutive
positive odd integers, where $M\ge3^{(1-\epsilon)r}$ for
a sufficiently small fixed $\epsilon>0$. Put
$$
 \mathcal N_r=\{x_j\ge x\text{ for }1\le j\le r\},\qquad
 \mathcal R_Z=\{y>x,\ P^-(xy(y-x)/2)>Z\}.
$$
Here $P^-$ is the least prime factor on positive integers,
with $P^-(1)=\infty$. A zero difference fails the test.

Put $\theta=\log_2 3$ and use natural logarithms otherwise.
Let $\Omega_{r,n}$ be the words of length $n$ with $r$ ones
and $\theta J_i\ge i$ for every prefix of length $i$ containing
$J_i$ ones. Write
$$
 w_{r,n}=2^{-n}|\Omega_{r,n}|,\qquad
 W_r=\sum_{r\le n<\theta r}w_{r,n},\qquad
 C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
$$
with the product over primes.

As $r\to\infty$, uniformly in the location and length of the
sample,
$$
 \Pr(\mathcal N_r)=W_r(1+O_F(r^{-F}))\qquad(F>0).
$$
For $\mathcal R'$ equal either to $\mathcal R_Z$ or to
$\mathcal R_Z\cap\{G=1\}$ we have
$$
 \Pr(\mathcal R'\mid\mathcal N_r)
 \sim\frac{6e^{-3\gamma_{\rm E}}C_2}{(\log Z)^3}
 \qquad(Z\ge4r^2,\ \log Z=o(r)),                                  \tag{1}
$$
where $\gamma_{\rm E}$ is Euler's constant. For some fixed $c>0$,
$$
 \Pr(\mathcal R'\mid\mathcal N_r)\asymp r^{-3}
                       \qquad(Z=e^{cr}).                         \tag{2}
$$
In particular at least $e^{c'r}$ starts qualify even with $G=1$
for some fixed $c'>0$ and all large $r$. If the sample lies
below $e^{C_0r}$, all three integers in this last assertion
have $O_{C_0}(1)$ prime factors counted with multiplicity.

Choose for each duration the pairs of L15508 with fixed profile
parameters. One may decrease $\epsilon$ for these parameters.
Given $\mathcal N_r$ alone, or also $\mathcal R'$ in (1), the
joint law of $m$ and the profile of the first $m$ departure bits
differs by $o(1)$ in total variation from the following law.
Choose $n$ with masses $w_{r,n}/W_r$, then take the profile
of an independent uniform draw from $\Omega_{r,n}$ given $n$.

## What it says

These are arithmetic progressions $x,(x+y)/2,y$ whose endpoints
are linked by the prescribed number of odd returns. The sieve
acts on the endpoints and the common difference. The prime
factors of the cancelled part $G$ up to the cutoff are excluded
already. This accounts for the same leading constant with
$G=1$. The interval may be shorter than one parity period
for the most probable durations under $\mathcal N_r$.

## What it does not give

Avoiding small primes gives no simultaneous primality assertion.
There is no restriction on the factors of the middle term.
The inequalities compare the sites with the start and allow
decreases between successive sites. The large-$r$ estimates
do not decide convergence of an individual orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504]]
controls how a prefix continues beyond the initial binary
precision. [[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index|L14526]]
compares first-contact events with their profile laws.
Here we condition on staying above the start through $r$ odd
returns and simultaneously sieve the actual displacements
and both endpoints.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for almost primes, joint
sieves, levels of distribution, non-descent with primes, the
twin prime constant, simultaneous roughness, and $(y-x)/2$.
The comparison is internal. There was no outside literature
search or priority assessment.

## Standing

Proved at tier 0 under the stated input. An Astra working
argument supplied the grouped sieve and the duration comparison.
Other Astra readers separate from the writer and the card
author checked the product, endpoint tests, and transfer to
positive starts. The Astra card author read the full argument
and derived the bounds using two fixed profile refinements
and a direct estimate at failed multiplier tests. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]
supplies the row mass and the level with the gcd retained,
at tier 0. Section 5 of its proof gives the prime estimates.
The rational Subspace Theorem also bounds the exceptional
starts directly here. No separate lower bound for two logarithms
is required.

## How to verify

Check the relative sieve error, the two classes modulo three,
and the duration tail in the [[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof|proof]].
The [[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence/_index|finite checks]]
compare complete odd periods with word counts and test the
small-prime restrictions separately.

## Roadmap

The relative profile comparison allows a path limit
[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_index|even after imposing (1)]].
The upper and lower estimates in (2) give only the order of
magnitude at a fixed positive exponential rate.
