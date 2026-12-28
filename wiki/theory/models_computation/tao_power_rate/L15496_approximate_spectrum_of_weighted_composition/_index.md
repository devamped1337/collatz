---
name: theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition
desc: |
  Composition weighted by the shortcut slope has the same
  approximate spectrum on all positive starts and on the
  basin of one. It consists of a circle and an annulus
  containing one in its interior. A nonzero fixed vector
  detects escape. The spectral calculation leaves escape open.
tags: []
sources: []
id: L15496
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers and
  w(x)=1/2 at even x, 3/2 at odd x. Take D all positive
  integers or the basin of one. On complex ell^p(D) let
  Lf(x)=w(x)^s f(Tx), 1<=p<infinity, s>0, r=sp>1.
  Put a=2^(-s), b=(3/2)^s, G_n(x)=product_(0<=j<n) w(T^j x).
  Let m_n be the minimum over y in D prime to three of
  sum_(x in D prime to three, T^n x=y) G_n(x)^r. The limit
  rho=lim m_n^(1/(pn)) is the same on both domains and
  a<rho<1<b. The bounded operator L has approximate point
  spectrum exactly |z|=a or rho<=|z|<=b. Each such z has
  unit approximate eigenvectors of pairwise disjoint finite
  supports tending to infinity in the basin of one, nonnegative
  if z>0. The spectrum and Fredholm essential spectrum are both
  |z|<=b. On all positive integers, at each fixed m there are
  unit vectors f_j with ||Lf_j-f_j||_p -> 0 and
  limsup |f_j(m)|>0 iff T^n m -> infinity. Such m admit
  a fixed vector nonzero there. Thus 1 is an eigenvalue iff
  an escape exists. Let u in (1/2,1) solve H_2(u)=u log_2 3
  for binary entropy in bits. Write R(t)=1+t/3 for
  0<t<=3u/(1-u), t^u for t>3u/(1-u). Using L14177 one has
  rho^p=2^(-r)R(3^r) and L on the basin of one has no
  eigenvalues. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14177]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_proof|_proof]]: A root with slowly growing inverse mass can be moved into any
ternary unit class. Put a long odd path above it and lift into
the basin of one. Two children of a power of two witness the
range defect. An infinite product detects escape at a fixed site.

[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/evidence/_index|evidence/]]: Compare inverse masses over full trit grids with direct
forward sums. Check the two ends of three finite approximate
eigenvectors by exact composition at both signs.

***

**The basin of one already supports approximate eigenvectors at
one, even though every fixed vector must vanish on that basin.**

## Statement

Take $T(2x)=x$ and $T(2x+1)=3x+2$ on positive integers. Work
on either the full set or $D_1=\{x\ge1:T^n x=1\text{ for some }n\ge0\}$.
Call the chosen set $D$. On complex $\ell^p(D)$, for $1\le p<\infty$,
$s>0$, and $r=sp>1$, define
$$
 \omega(x)=\begin{cases}1/2&x\ \mathrm{even},\\
                         3/2&x\ \mathrm{odd},\end{cases}
 \qquad L f(x)=\omega(x)^s f(Tx),\qquad
 G_n(x)=\prod_{j=0}^{n-1}\omega(T^j x).
$$
Write $a=2^{-s}$ and $b=(3/2)^s$. For $U=\{x\in D:3\nmid x\}$
put
$$
 W_n(y)=\sum_{x\in U:\,T^nx=y}G_n(x)^r,\qquad
 m_n=\min_{y\in U} W_n(y),\qquad
 \rho=\lim_{n\to\infty}m_n^{1/(pn)} .
$$
The operator is bounded. The limit exists and is the same for
both choices of $D$, with $a<\rho<1<b$.

**(a)** The approximate point spectrum, where $L-\lambda I$ fails
to be bounded below, is
$$
 \{|\lambda|=a\}\ \cup\ \{\rho\le|\lambda|\le b\}.
$$
Every such $\lambda$ admits unit vectors $f_j$ with
$\|(L-\lambda I)f_j\|_p\to0$ whose supports are finite, pairwise
disjoint subsets of $D_1$ with minima tending to infinity.
The vectors can be nonnegative if $\lambda>0$. Both the ordinary
spectrum and the Fredholm essential spectrum are $\{|\lambda|\le b\}$.
Here $L-\lambda I$ is Fredholm if its range is closed, its kernel
is finite dimensional, and its range has finite codimension. The
Fredholm essential spectrum consists of the failures of this test.

**(b)** On the full space fix any $m\ge1$. The following are equivalent.

- The path from $m$ tends to infinity.
- Some $f$ with $Lf=f$ satisfies $f(m)\ne0$.
- Some unit vectors $f_j$ have $\|Lf_j-f_j\|_p\to0$ and
  $\limsup_j |f_j(m)|>0$.

Thus one is an eigenvalue exactly when some positive path escapes.

**(c)** Take $u\in(1/2,1)$ with $H_2(u)=u\log_2 3$, where
$H_2$ is binary entropy in bits. Using the minimum rate of L14177,
$$
 \rho^p=2^{-r}R(3^r),\qquad
 R(t)=\begin{cases}
  1+t/3&0<t\le 3u/(1-u),\\
  t^u&t>3u/(1-u).
 \end{cases}
$$
On $D_1$ the point spectrum is empty.

## What it says

For an approximate eigenvector a long run of odd predecessors
can supply a large norm while the much later levels contribute
a small residual. A power of two realizes both requirements.
In (b), keeping mass at one prescribed site prevents the supports
from moving entirely out of view. That condition restores the
information about the orbit of this integer.

## What it does not give

The construction supplies no fixed site with the positive limsup
in (b). It leaves both escape and extra positive cycles undecided.
Part (c) concerns the point spectrum only on the basin of one.

## What was on file and what is new

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
finds a large fixed space for the forward map on basis vectors
without weights and a zero fixed space for its adjoint.
[[theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_index|L14211]]
compares norms and singular values of polynomials in the parity
pieces and their adjoints on $\ell^2$. The
[[research/kills_and_linear_floor/barriers|transfer operator obstruction]]
concerns an essential disk on total variation. Here the slopes
weight composition on counting measure. The calculation separates
the approximate point spectrum from the essential disk for every
$p$ in the stated range and compares approximate and exact fixed
vectors at a specified site.

For comparison, at $p=2$ the
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof|adjoint of the monomial transfer in L15475]]
on positive indices in its normalized basis at $\alpha=-2s$ has
weight $((Tx+1)/(x+1))^s$. On the odd inputs this agrees with
$\omega(x)^s$. At every even input the weights differ.

**The search behind “new”.** On 2026-12-26 the search covered the
ledger, theory, research, and library pages for weighted composition,
Koopman operators, approximate eigenvectors, approximate and point
spectra, Fredholm and essential spectra, Bergman quotients, and forms
of $L_s f(x)$ and $\omega(x)^s f(Tx)$. The closest comparisons are
above and in the dependency paragraph. There was no literature search.

## Standing

Proved, tier 0. An Astra writer proposed the spectrum and fixed-site
test in a working argument on weighted composition. A separate Astra
reader independent of that writer and this card's author checked the
argument through its inner-radius formula. The Astra card author read
the whole argument and derived the [proof](_proof.md), using a direct
pair of predecessors for infinite codimension and a comparison by
first exit to pass to the full rows. No formal verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
supplies the minimum full level over unit targets at odd weight
$3^r$, at tier 0, for (c) alone. Its minimum rate is taken as
stated. The reciprocal estimate in the
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof|proof of L13865, (7)]]
is rederived for the shortcut in §5.

## How to verify

Check the nested order of choices in §3. The trits fixing a long
odd prefix can change the constant in the later growth bound.
In §4 check the two children of the largest power used in a
finite linear combination. In §5 distinguish disjoint supports
from mass retained at one site. The
[finite checks](evidence/_index.md) test the row identities and
the residual construction.

## Roadmap

The spectral calculation is complete. To exclude escape by (b)
one must show vanishing at each fixed site for every sequence
of approximate fixed vectors of unit norm.
