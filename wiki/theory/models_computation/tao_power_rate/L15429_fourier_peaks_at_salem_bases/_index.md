---
name: theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases
desc: |
  For Salem bases every fixed-ratio frequency interval has
  an inverse logarithmic Fourier peak. The geometric digit
  law transfers both peaks and the opposite decay estimate
  to empirical averages of a shortcut observable. The peaks
  do not decide absolute continuity.
tags: []
sources: []
id: L15429
statement: |
  Fix real algebraic beta>1, M its Mahler measure, u=1/beta.
  For independent identically distributed digits X_i let mu
  be the law of sum_(i>=0) u^i X_i. Use cycles for frequency.
  If beta is Salem of degree d and the digits have finite
  support in a real affine image of Q(beta), then for every
  b>1 some C>0 gives max_(R<=xi<=bR) |hat mu(xi)|>=(ln R)^(-C)
  for all large R. For two atoms of masses p,1-p one may
  take any C>(d-2) log_beta(1/max(p,1-p)). For geometric
  digits Pr(X_i=j)=2^(-j), j>=1, the peak bound holds for
  every C>((d-2)/2) log_beta 3. For fair independent signs,
  |hat mu(xi)|=o((ln |xi|)^(-a)) for every a>0 iff beta=2 or
  M>beta. For geometric digits this holds iff M>beta.
  For shortcut T(2v)=v, T(2v+1)=3v+2 on positive integers
  put E_j(n)=number of even departures before step j and
  H_u(n)=sum_(j>=0) u^(E_j(n)). Put gamma=-log_2((1+u)/2).
  Fix 0<eps<gamma and use the empirical Fourier transform of
  H_u(n) over 1<=n<=Y, Y integral. As |xi| grows with
  |xi|<=Y^(gamma-eps), for M>beta its modulus is bounded by
  exp(-c B(ln |xi|)), c>0, B(t)=(ln t)^2 divided by ln ln t
  only when M=beta^2. For Salem beta the geometric peak
  bound above holds for that transform for all large R with
  bR<=Y^(gamma-eps). [map: real powers and shortcut T]
status: proved
tier: 0
depends_on: [L13721, L15426]
created: 2026-12-26T08:04:26Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/_proof|_proof]]: Count lattice points in boxes by preserving the norm.
Switch embeddings to avoid small Fourier factors. Average
period costs for two atoms and use a uniform lower bound
for geometric digits. Transfer the law to finite starts.

[[theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/evidence/_index|evidence/]]: Compare quartic multiplication matrices with the two quadratic
embeddings and verify a trace approximation by integer squares.

***

**Every sufficiently large fixed-ratio interval contains an inverse
logarithmic Fourier peak at a Salem base. For geometric digits this
also describes a frequency range for finite averages over positive
Collatz starts.**

## Statement

Fix real algebraic $\beta>1$, put $u=1/\beta$ and let $M$ be the
positive leading coefficient of its primitive minimal polynomial
times the product of $\max(1,|z|)$ over its conjugates, including
$\beta$. A Salem base here is an algebraic integer $\beta>1$
with all other conjugates in the closed unit disk and at least one
on its boundary. Let $\mu$ be the law of $\sum_{i\ge0}u^i X_i$
for independent identically distributed digits as below. Write
$\widehat\mu(\xi)=\int e^{2\pi i\xi x}\,d\mu(x)$.

**Peaks.** Suppose $\beta$ is Salem of degree $d$. For finite
digit support contained in a real affine image of $\mathbb Q(\beta)$,
and for every $b>1$, there exists $C>0$ such that
$$
                 \max_{R\le\xi\le bR}|\widehat\mu(\xi)|
                      \ge(\ln R)^{-C}                          \tag{1}
$$
for all sufficiently large $R$. For two atoms of masses $p,1-p$
one may take every $C>(d-2)\log_\beta(1/\max(p,1-p))$.
For the infinite geometric law $\Pr(X_i=j)=2^{-j}$, $j\ge1$,
(1) holds for every $C>((d-2)/2)\log_\beta 3$.

**Classification.** For independent fair signs,
$$
 \left(\forall a>0,\quad
 |\widehat\mu(\xi)|=o((\ln|\xi|)^{-a})\right)
          \quad\Longleftrightarrow\quad \beta=2\ \text{or}\ M>\beta.
$$
For geometric digits the same decay holds exactly when $M>\beta$.

**Shortcut averages.** Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive
integers. Let $E_j(n)$ count the even terms among
$n,\ldots,T^{j-1}(n)$, with $E_0(n)=0$, and put
$$
 H_u(n)=\sum_{j\ge0}u^{E_j(n)},\qquad
 F_Y(\xi)=\frac1Y\sum_{n=1}^Y e^{2\pi i\xi H_u(n)},\qquad
 \gamma=-\log_2((1+u)/2).
$$
Fix $0<\epsilon<\gamma$ and integer $Y\ge1$.

- If $M>\beta$, then uniformly at large $|\xi|\le Y^{\gamma-\epsilon}$,
  $|F_Y(\xi)|\le\exp(-c B(\ln|\xi|))$ for some $c>0$.
  Here $B(t)=(\ln t)^2$, divided by $\ln\ln t$ only for $M=\beta^2$.
- If $\beta$ is Salem, (1) holds with $F_Y$ in place of
  $\widehat\mu$ for each of the geometric exponents above and all
  large $R$ with $bR\le Y^{\gamma-\epsilon}$.

## What it says

The geometric distribution occurs as the digit law in the limit
over positive starts. The uniform estimate for the finite average
uses a frequency range growing as a power of the sample size.
At $u=2/3$ this gives decay faster than any inverse power of the
logarithm in that range.

## What it does not give

These are estimates for laws and empirical averages. They give no
bound on an individual orbit. The upper bound falls short of the
power decay sought in
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516(d)]]
for the biased law at $2/3$. The Salem lower bound allows a fixed
inverse logarithmic upper bound and by itself does not decide
absolute continuity.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]]
has qualitative decay for noninteger rational bases.
[[../library/openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/_index|The library entry on non-Pisot Bernoulli convolutions]]
records singularity for the two quartic Salem parameters in $(1,2)$
in its account of Theorem 5.1. That is a different conclusion.

For the fair law the non-Salem part gives the criterion asked for in
[Sahlsten, Problem 2.7](https://arxiv.org/abs/2311.00585v3)
when the rate means faster than every inverse logarithmic power.
The upper-bound question in Problem 2.6 is separate. For $1<\beta<2$
and $M>\beta$, the qualitative upper decay also follows from
[Cheng, Fang, Ma and Zhang, Theorem 6.5](https://arxiv.org/abs/2612.39357v1)
by summing over fixed-ratio windows and taking the Fourier product.

[Marshall-Maldonado and Solomyak, Propositions B.2–B.3](https://arxiv.org/abs/2601.15035v1)
exclude fair upper bounds $\exp(-c(\ln\ln|\xi|)^{1+a})$ for $a>1$.
For $0<p<1/2$ their obstruction on a uniform inverse logarithmic
exponent is $\frac12(d-1)\log_\beta(1/(1-2p))$. The bound here
is smaller since $(1-p)^2>1-2p$, and works on every fixed-ratio
interval. For the two quartic parameters in $(1,2)$,
[Cheng, Fang, Ma and Zhang, Lemma 6.2 and Proposition 6.3](https://arxiv.org/abs/2610.12072v2)
give stronger peaks along selected subsequences. Their choice
$J_k=\lceil1/\Delta_k\rceil$ and $E_k=o(\ln(1/\Delta_k))$
gives a log loss $o(\ln J_k)$ in their product.

**The search behind "new".** On 2026-12-26 I checked the ledger,
theory, research and library for Salem bases, reciprocal Pisot,
Bernoulli convolution, inverse logarithmic decay, Fourier peaks,
Fourier dimension and the geometric digit law. I compared the
selected statements above. I found no matching general peak or
empirical bound there. This was no systematic outside search.

## Standing

Author-recorded, tier 0. The source was an Astra argument on Salem
peaks and the fair criterion. An Astra reader independent of the
writer and of me examined these arguments, taking the positive decay
bound as input. As Astra author of this card I rederived the proof
and added the geometric digit estimate and the transfer to finite
averages. The source reading did not cover those additions. I read
the outside comparison statements and the displayed quartic
parameters without rederiving the cited papers. No independent verification
tier is claimed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|L15426]]
supplies upper decay for $M>\beta$.
[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721(c)]]
supplies finiteness and the Wasserstein distance estimate solely
for the shortcut averages. Only the first part of its proof of (c)
through that bound is needed.

## How to verify

The [proof](_proof.md) gives the box count, the two coordinate
estimates, the mean cost of a two-atom factor and the transfers.
The [finite checks](evidence/_index.md) illustrate the norm and
trace identities used in the lattice argument. They do not test
the asymptotic distribution of the selected points.

## Roadmap

The peak estimate leaves the best exponent undetermined. At
$u=2/3$ a power bound in the empirical range would be stronger
than the decay established here.
