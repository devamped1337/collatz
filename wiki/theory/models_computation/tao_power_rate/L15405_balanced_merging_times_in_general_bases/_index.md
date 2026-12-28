---
name: theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases
desc: |
  Under a finite reachability condition, the balanced merging
  time on common random digits has an effective leading constant
  in any admissible base. Counting departures from ties gives
  a relative error estimate for moving affine starts. General
  reachability is a separate question.
tags: []
sources:
  - "Aleksandar Petojević and Shunya Tamura, Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps, arXiv:2611.39424v1, Sections 13 and 14, Problem 14.2"
  - "David Leen, Exact rates in Collatz synchronization, version 1, Theorems 7.2 and 7.3"
  - "David Leen, Late synchronization and the geometry of Collatz families, version 1, Theorem 9.4 and Corollary 9.5"
id: L15405
statement: |
  Fix coprime integers l,m>=2 with m^(l-1)<l^l. Use integers
  r_0=0, r_j=-mj mod l and mj+r_j>1 for 1<=j<l. On Z_l use
  T(z)=(m^(e_j) z+r_j)/l at j=z mod l with e_j=1 if j!=0,
  else 0. Let J_t count nonzero departures before date t.
  Set R=max |r_j| and D the largest divisor prime to lm of
  gcd((l-1)r_1, r_j-r_1 for 2<=j<l). Assume that for each
  c in D Z with 0<|c|<=R(l+1)/(l^2-m) a finite residue word
  on x gives x,x+c equal sites and counts at the same date.
  Canonical residues 0<=r_j<l satisfy this and D=1.
  Take Haar x, y=m^d x+b with integers d>=0,b. Put
  K_t=d+J_t(y)-J_t(x), tau the first t>=0 with K_t=0 and
  T^t y=T^t x, infinity if none. H=|b|/(1+m^d), lambda=2(l-1)/l^2.
  If b!=r_1 sum_(0<=j<d)m^j mod D then tau is always infinite.
  Otherwise (a) Pr(tau>t) << (1+d+sqrt(log(2+H)))/sqrt t
  for all t>=1. (b) psi=lim E|K_t|=d+E U is finite, where U
  counts moves away from K=0. Order sites V,W by descending
  adjusted count, retaining the preceding order at ties and
  putting y first initially. Then psi is harmonic on states
  (g,I)=(|K_t|,V-m^g W), positive except at (0,0), with
  effective error
  0<=psi-E|K_t| <<_(d,b) 1/sqrt t. (c) For fixed data
  Pr(tau>n)=l psi/sqrt(pi(l-1)n)+O_(d,b)(n^(-3/4)log^3(2n)).
  For some delta>0, uniformly if log(2+H)<=delta n,
  Pr(tau>n)=erf(psi/sqrt(2 lambda n)) times
  1+O(n^(-1/4)log^3(2n)+log(2+H)/n).
  Constants may depend on the map and certificate.
  [map: generalized shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_proof|_proof]]: Bound the time spent at equal counts, then sum over the last
departure of the count difference from zero. Averaging over
intercepts controls how many moves occur by a given date.

[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence/_index|evidence/]]: Compare direct integer paths with the pair transition and
the last-departure formula. Check certificates on six maps,
including signed residues and a composite base.

***

**For two starts separated by a compatible shift, the leading
constant for failure to merge in balance is proportional to the
expected number of departures from equal counts.**

## Statement

Fix coprime integers $\ell,m\ge2$ with $m^{\ell-1}<\ell^\ell$.
Take integers $r_0=0$, $r_j\equiv-mj\pmod\ell$ with $mj+r_j>1$
for $1\le j<\ell$. On $\mathbb Z_\ell=\varprojlim\mathbb Z/\ell^t\mathbb Z$
use
$$
 T(z)=\frac{m^{e_j}z+r_j}{\ell},\qquad
 j=z\bmod\ell,\quad e_j=\mathbf 1_{\{j\ne0\}},\quad
 J_t(z)=\sum_{i=0}^{t-1}e_{T^i z\bmod\ell}.
$$
A word lists the residues on departure. Put $\rho=r_1$ and
$R=\max_j|r_j|$. Let $D$ be the largest divisor prime to
$\ell m$ of
$$
             \gcd\big((\ell-1)\rho,r_2-\rho,\ldots,r_{\ell-1}-\rho\big),
$$
omitting the differences for $\ell=2$.

**Reachability hypothesis.** For each $c\in D\mathbb Z$ with
$0<|c|\le R(\ell+1)/(\ell^2-m)$ there is a finite word on $x$
giving $T^t(x+c)=T^t x$ and $J_t(x+c)=J_t(x)$ at its length $t$.
The words form the certificate. For canonical residues
$0\le r_j<\ell$ the hypothesis holds and $D=1$.

Take $x$ Haar, so that $x\bmod\ell^t$ is uniform for every $t$.
For integers $d\ge0$ and $b$ set
$$
 \begin{aligned}
 y&=m^d x+b,\quad K_t=d+J_t(y)-J_t(x),\\
 \tau&=\inf\{t\ge0:K_t=0,\ T^t y=T^t x\},\qquad
 H_0=\frac{|b|}{1+m^d},\\
 p&=(\ell-1)/\ell,\quad \lambda=2p(1-p),\qquad
 \Sigma(d)=\sum_{j=0}^{d-1}m^j.
 \end{aligned}
$$
Take $\inf\varnothing=\infty$. Call the pair **compatible** if
$b\equiv\rho\Sigma(d)\pmod D$. Otherwise $\tau=\infty$ for every
$x$. For compatible pairs the following hold. Logs are natural,
dates are integers, and constants may depend on the map and its
certificate.

**(a) All dates.** Uniformly for $t\ge1$,
$$
       \Pr(\tau>t)\ll\frac{1+d+\sqrt{\log(2+H_0)}}{\sqrt t}.
$$
The event depends only on $x\bmod\ell^t$, so the same estimate holds
on every complete period. In particular $\tau$ is almost surely finite.

**(b) The constant.** Put
$U=\#\{t\ge0:K_t=0,\ K_{t+1}\ne0\}$. Then
$$
 \psi(d,b)=\lim_{t\to\infty}\mathbb E|K_t|=d+\mathbb E U<\infty,
 \qquad 0\le\psi(d,b)-\mathbb E|K_t|\ll_{d,b} t^{-1/2}
 \quad(t\ge1).
$$
The error bound is effective. The value is zero at $(0,0)$ and
at least $2/\ell$ elsewhere. It is harmonic for the ordered pair
state. At any date write $V,W$ for the sites in descending order
of adjusted count. Keep the preceding order at ties and put $y$
first initially. The state is
$(g,I)=(|K_t|,V-m^{|K_t|}W)$. Its expected value of $\psi$ after
one step equals $\psi(g,I)$.

**(c) Physical time.** For fixed compatible data,
$$
 \Pr(\tau>n)=\frac{\ell\psi(d,b)}{\sqrt{\pi(\ell-1)n}}
        +O_{d,b}\big(n^{-3/4}\log^3(2n)\big).
$$
There is $\delta>0$ such that uniformly for
$\log(2+H_0)\le\delta n$,
$$
 \Pr(\tau>n)=
 \operatorname{erf}\left(\frac{\psi(d,b)}{\sqrt{2\lambda n}}\right)
 \left(1+O\left(n^{-1/4}\log^3(2n)
              +\frac{\log(2+H_0)}{n}\right)\right),
$$
where $\operatorname{erf}(z)=2\pi^{-1/2}\int_0^z e^{-u^2}\,du$.
At $(0,0)$ both sides are zero. At every other compatible start this
is a relative asymptotic when $\log(2+H_0)=o(n)$, with no further
restriction on $d$.

## What it says

Take $\ell\ge3$, $d=0$, and $b=c\ne0$ with $D\mid c$. These are
the shifts of [Petojević and Tamura, Problem 14.2](https://arxiv.org/abs/2611.39424v1).
Their condition $(A_r)$ is the reachability hypothesis above,
$d_r=D$, and $f_n(c)=\Pr(\tau>n)$ counts failure after $n$ steps
of $T$. Thus the requested limit, representation, and approximation
are given by
$$
 \kappa_r(c)=\lim_{n\to\infty}\sqrt n\, f_n(c)
       =\frac{\ell}{\sqrt{\pi(\ell-1)}}\,\mathbb E U .
$$
The finite averages of $|K_t|$ give lower bounds for $\mathbb E U$
with a computable error in Section 4 of the [proof](_proof.md).
Multiply the resulting interval by rational bounds for the
prefactor, for instance using the alternating series for
$\pi/4=\arctan 1$ and bisection for the square root.

At $\ell=5,m=2$ with canonical residues and $c=1$, initial residues
$1,3$ give immediate absorption, residue $2$ repeats the same tie,
and $0,4$ break the tie. The probability of making a first departure
from zero is $(2/5)\sum_{j\ge0}(1/5)^j=1/2$. Counting each date
at equal counts before absorption would give a different constant.

## What it does not give

The proof does not decide whether negative drift alone forces the
certificate for arbitrary admissible residues, the question in
Problem 14.3. It gives no termination test for a failed search for
words and no practical complexity bound for approximating $\psi$.
The probability law concerns common random digits. It does not decide
eventual agreement or convergence for a specified integer pair.

## What was on file and what is new

For the binary shortcut,
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives an upper bound and a moving-gap limit.
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
identifies the fixed constant on fair bits, and
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the fair-bit relative law for $d=O(\sqrt n)$ and
$\log(2+|b|)=o(n)$. At $(\ell,m,r_1)=(2,3,1)$ the present
coefficient is $2\psi/\sqrt\pi$, with $\psi=L_{d,b}$ of
`pair_absolute_gap` in `paper/parts/p02_two_starts/pair_law.tex`.
Leen gives the binary fixed-state coefficient in
[Exact rates in Collatz synchronization](https://doi.org/10.5281/zenodo.23268751),
Theorems 7.2 and 7.3, and a relative law for growing translations
in [Late synchronization and the geometry of Collatz families](https://doi.org/10.5281/zenodo.23268753),
Theorem 9.4 and Corollary 9.5.

Petojević and Tamura give the fixed-shift order $n^{-1/2}$ under
their hypotheses in Theorems 13.19 and 13.49 with the extension
following Theorem 13.38. Here the comparison of the move count
with $2(\ell-1)(n\wedge\tau)/\ell^2$ gives the coefficient and
a uniform error for affine starts, including composite bases
and systems with a nontrivial congruence obstruction.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, problem pages, and library were searched for balanced
coalescence, balanced fusion, merging time, admissible residues,
obstruction index, Petojević, 2611.39424, departure constants,
$\kappa_r(c)$, and error-function formulas including `erf`.
The comparisons found for the leading constant on common digits
were binary. The sources above were compared directly. No general
outside literature search or priority claim is made.

## Standing

Proved, tier 0. The statement and argument come from a working
text by an Astra researcher. Three Astra readers independent of
the writer and the card author examined the waiting and occupation
bounds, the physical time estimate, and the walk and uniform
asymptotic, respectively. These were focused readings of the
underlying argument. The card author read and derived the whole
pair proof, including the canonical certificates, and used the
vanishing offset after absorption to sharpen the effective error.
The finite form of the last-departure identity is derived here.
No independent verification record is filed.

**Dependency roles.** The proof derives all estimates here. Its
pair transition, obstruction, and descent follow Lemmas 13.3
and 13.9, Proposition 13.37, and Theorem 13.38 of Petojević and
Tamura. The comparison with their order bounds and question uses
the text of arXiv:2611.39424v1. The occupation and intercept
estimates adapt `two_paths_common_bits_occupation` and
`two_paths_common_bits_atom` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
The binary results and the order bounds are comparisons. Their
statements were read without relying on their proofs.

## How to verify

In the [proof](_proof.md) check the minimum divisibility depth in
Section 2, the restart of the drift on surviving paths in (10),
and the departure at $j=v$ in (13). In (17) the numerator count
bounds a joint mass before conditioning on any future block.
Check both one-sided averages for (18) when $\psi$ stays bounded.
The [[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence/_index|finite checks]]
compare the state transitions and the last-departure formula with
direct iteration over complete residue classes.

## Roadmap

The estimate assumes a certificate for the map. Extending it to
every admissible map with negative drift would require resolving
the general reachability question or replacing the hypothesis.
