---
name: theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change
desc: |
  The limiting time and log multiplicity of the earliest
  visit have proportional right tails. The same rate
  function gives the survival probability for the first
  change of a binary mark in a critical window.
tags: []
sources:
  - "W. FitzGerald, R. Tribe and O. Zaboronski, Asymptotic expansions for a class of Fredholm Pfaffians and interacting particle systems, arXiv:2107.14504v2, Theorem 3 and Corollary 7."
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L16153
statement: |
  Use positive shortcut T(2x)=x, T(2x+1)=3x+2. Assume
  the rational Subspace Theorem at infinity, 2 and 3
  and the Gaussian asymptotics of FitzGerald, Tribe
  and Zaboronski in Theorem 3 and Corollary 7.
  Fix 0<p<1. Run coalescing standard Brownian motions
  to time one from a countable dense
  subset of [0,infinity) including zero. Mark distinct
  images independently with probability p, independently
  of paths. V_p is the least marked position, R_p the
  supremum of its starting positions. These are the
  limiting time and log multiplicity in L16152 for
  visits to a fixed finite target of visiting density p.
  Put z=4p(1-p), a(p)=Li_(3/2)(z)/(4 sqrt(pi)) plus
  sqrt(-ln z) if p>1/2, c(p)=exp(kappa_2(p)) from
  Corollary 7 (33)-(35). As u tends to infinity,
  Pr(R_p>u) is asymptotic to c(p) exp(-a(p) u) and
  Pr(V_p>u)/Pr(R_p>u) tends to sqrt(1-p).
  For a binary mark of natural mean p unchanged by T
  outside a finite set let u be the Brownian interval
  length in L16147 at fixed critical scale lambda.
  The limiting all-one and all-zero probabilities are
  p Pr(R_(1-p)>u) and (1-p) Pr(R_p>u). Their sum is
  the limiting survival of log_2(first positive shift
  changing the mark)/sqrt(b) at lambda, b log octave
  height. As lambda tends to infinity this sum is
  asymptotic to c(q) exp(-a(q) u) times 1-q if q<1/2,
  or times 1 if q=1/2, for q=min(p,1-p). Arithmetic
  limits are taken first. [map: shortcut T]
status: proved
tier: 0
depends_on: [L16147, L16152]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_proof|_proof]]: Compare time-one interval and half-line gaps.
Derive the signed Gaussian kernel from moving
cuts and subtract the two constant terms.

[[theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence/_index|evidence/]]: Compare forward lattice counts with a determinant
and Pfaffian calculation from backward cuts. Check
the constant shift using numerical Gaussian integrals.

***

**The limiting time of the earliest visit has a right
tail asymptotic to $\sqrt{1-p}$ times that of the
limiting log multiplicity. The same rates determine
the cost of a long interval with no change of mark.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Assume the rational Subspace Theorem at $\infty,2,3$
for the arithmetic inputs. Assume also the two
Gaussian Pfaffian asymptotics specified under Standing.
All logarithms below are natural
unless a base is indicated. Fix $0<p<1$.

### 1. Earliest visits

Run coalescing standard Brownian motions to time one
from a countable dense subset of $[0,\infty)$ including
zero. They are independent up to contact and identical
thereafter. Mark each distinct position independently
with probability $p$, independently of the motions.
Let $V_p$ be the least marked position and $R_p$ the
supremum of its starting positions. Put
$$
 E_p(u)=\Pr(V_p>u),\qquad G_p(u)=\Pr(R_p>u).
$$
These are tails for the two limits in L16152. There
$x$ is uniform on the integers of $[2^b,2^{b+1})$
and the window consists of the integers in $[x,x+2^L)$,
with $b,L$ positive integers. Take a fixed finite
target $F$ whose visiting set has natural density $p$.
Put $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$B=b-L$ and $\sigma_B=\theta\sqrt B/(2\gamma^{3/2})$.
As $B\to\infty$ and $L/\sqrt B\to\infty$ the earliest
visit, centered at $L+B/\gamma$ and divided by $\sigma_B$,
and the base-two logarithm of the number of starts tied
for it, divided by $(\sigma_B/\theta)\log_2(L/\sqrt B)$,
have joint limit $(V_p,R_p)$.

Write
$$
 z=4p(1-p),\qquad d=\sqrt{-\ln z},\qquad
 a(p)=\frac1{4\sqrt\pi}\sum_{n\ge1}\frac{z^n}{n^{3/2}}
                         +\mathbf1_{\{p>1/2\}}d .
$$
Let $c(p)$ be the positive constant in Section 3.
Then, as $u\to+\infty$,
$$
 G_p(u)\sim c(p)e^{-a(p)u},\qquad
 \frac{E_p(u)}{G_p(u)}\longrightarrow\sqrt{1-p}.                  \tag{1}
$$
The half-line Pfaffian for $E_p$ at finite $u$ is given
in [Section 2 of the proof](_proof.md).

### 2. The first change of a mark

Use the same octave and window, now with $b\to\infty$
and $L/\sqrt b\to\lambda\in(0,\infty)$. Let $f$ be
binary of natural mean $p$ with $f(Ty)=f(y)$ off a
finite set. The indicator of ever visiting $F$ is an
example under the density hypothesis above. Let $H$
be the first positive shift with $f(x+H)\ne f(x)$,
or infinity if absent.

With $H_2$ binary entropy in bits, take the root $p_*$
of $H_2(p_*)=\theta p_*$ in $(1/2,1/\theta)$. Set
$$
 u=2\sqrt\gamma\,\lambda\left(
       \frac{p_*-1/2}{1-\theta p_*}+\frac12\right).
$$
Write $A_1(u),A_0(u)$ for the limiting probabilities
of an all-one and all-zero window respectively. Then
$$
 \begin{aligned}
 A_1(u)&=pG_{1-p}(u), & A_0(u)&=(1-p)G_p(u),\\
 S_p(u)&:=\lim_{b\to\infty}
    \Pr\big(\log_2 H/\sqrt b>\lambda\big)=A_1(u)+A_0(u).
 \end{aligned}                                                   \tag{2}
$$
For $q=\min(p,1-p)$, as $\lambda\to\infty$,
$$
 S_p(u)\sim c(q)e^{-a(q)u}
   \begin{cases}
          1-q,&q<1/2,\\
          1,&q=1/2 .
   \end{cases}                                                  \tag{3}
$$
For $q<1/2$ the window carrying only the less frequent
mark has probability asymptotic to
$$
        \frac{q\,c(1-q)}{(1-q)c(q)}e^{-du}                       \tag{4}
$$
times that of the window carrying only the more frequent
mark. At equality both contribute exactly half the survival
probability. In particular (1) and (2) give
$E_p(u)/A_0(u)\to1/\sqrt{1-p}$.

### 3. The constant

For $n\ge2$ and $0<z<1$ use
$$
 h_n=\sum_{j=1}^{n-1}\frac1{\sqrt{j(n-j)}},\qquad
 D(z)=\sum_{n\ge2}\frac{h_n z^n}{4\pi n},\qquad
 Q(d)=\sum_{n\ge1}\frac{\operatorname{erfc}(d\sqrt n)}n
 \quad(d>0).
$$
The three cases of FitzGerald, Tribe and Zaboronski,
Corollary 7, give
$$
 \ln c(p)=
 \begin{cases}
  \displaystyle D(z)+\ln\frac{\sqrt{1-2p}}{1-p}, &p<1/2,\\[5pt]
  \displaystyle\ln2-\frac14+
      \sum_{n\ge2}\frac{h_n-\pi}{4\pi n}, &p=1/2,\\[6pt]
  \displaystyle D(z)+\ln\frac{\sqrt{2p-1}}{4(1-p)d^2}
                         -Q(d), &p>1/2 .
 \end{cases}                                                     \tag{5}
$$

## What it says

At the same Brownian length $u$, a window with no
visitor to $F$ in the critical limit has probability
exactly $(1-p)G_p(u)$. Its large-length comparison
with $E_p(u)$ includes the factor from the first
domain. The latter probability describes a limit
in a different arithmetic regime.

## What it does not give

The arithmetic limits come first. There is no uniform
estimate here for $\lambda$ or $u$ growing with $b$,
or for $p$ changing. No value for the density of visits
to one is assumed. If that density is one, its
corresponding earliest-visit tails are the Gaussian
cases in L16152, outside (1).

## Comparison

L16152 relates upper and lower decay rates. L16147
gives a generating function at fixed interval length.
This calculation gives multiplicative equivalents
and the ratio in (1) for those limiting laws. The
Brownian asymptotic inputs, including the shift in
the constant term, are due to FitzGerald, Tribe and
Zaboronski.

## Standing

Proved at the stated inputs, tier 0. The card author
(GPT-6) read the working arguments on earliest and
critical visits, checked the source statements,
and derived the half-line kernel by ordered paths
and the constants by Gaussian integration. This is
an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_index|L16152 (1)–(3)]]
identifies the visit and tie variables and gives the
finite-interval Pfaffian for $G_p$.
[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_index|L16147 (3)–(4)]]
gives the mark and first-change laws. Their arithmetic
inputs assume the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals with fixed independent forms at
$\infty,2,3$ in each fixed dimension at least two.

Use FitzGerald, Tribe and Zaboronski,
[arXiv:2107.14504v2](https://arxiv.org/pdf/2107.14504v2),
[[../library/fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/corollary_7|Corollary 7, pp. 18–19]]
for the interval asymptotic and
[[../library/fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/section_3_3|Theorem 3, p. 12]]
for the half-line asymptotic.
Only pure coalescence at time one and independent
retention with probability in $(0,1)$ are used.
The library checks the statements. The external
proofs are assumed. We derive the half-line kernel
from moving cuts, independently of FTZ (29). The [proof](_proof.md) explains
why (36) and (37) on pp. 19–20 need sign and limit
corrections and derives the required forms directly.

## How to verify

Check the lattice cut identity, the passage to the
half-line, the two Gaussian variances and
the three constant differences in the [proof](_proof.md).
The [[theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence/_index|finite checks]]
test the kernel sign, Gaussian integrals and constants.

## Roadmap

Uniform estimates beyond these iterated limits would
require controlling the arithmetic approximations on
the same scale as the small tail probabilities.
