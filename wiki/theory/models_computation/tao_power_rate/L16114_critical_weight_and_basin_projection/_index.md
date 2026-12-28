---
name: theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection
desc: |
  The critical weighted forward operator has an essential
  disk and one exterior root set per positive cycle. Its
  normalized even powers converge to a basin projection.
  Unrestricted coefficient solutions detect escape, while
  a polynomial growth bound gives uniqueness.
tags: []
sources: []
id: L16114
statement: |
  On positive integers take T(2m)=m, T(2m+1)=3m+2.
  Let 0<u<1, a=log_3(1/u), h=log_3 2, c0=1-h,
  r=2^(-a). On complex sequences of finite norm
  sum_n n^a |v_n| put M e_n=u^(n mod 2) e_(Tn).
  (a) The essential norm is r. The spectrum modulo compact
  operators is |lambda|<=r, every interior point an eigenvalue
  of infinite multiplicity. The remaining spectrum consists of
  lambda^l=u^k over positive cycles of least period l and odd
  count k. Each exterior eigenvalue is isolated and semisimple,
  with multiplicity the number of contributing cycles.
  The spectral radius is sqrt(u). The open annulus between r
  and sqrt(u) is free of spectrum iff {1,2} is the only cycle.
  (b) A=M^2/u satisfies ||A^t-E||<=2(25/27)^(a t) for integer
  t>=0 with E a projection onto span(e_1,e_2), E e_n nonzero
  exactly when n visits 1. The limit of ||A^t-E||^(1/t)
  is max of r^2/u and all u^(2k/l-1) from other cycles.
  (c) The vector series sum_(t>=0) M^t e_n/lambda^(t+1)
  near infinity extends holomorphically to |lambda|>r iff n
  escapes to infinity. For eventual period l with k odd sites
  it extends meromorphically off zero with simple poles
  precisely at lambda^l=u^k.
  (d) All complex sequence solutions of
  f(n)=u^((n mod 2)-1/2) f(Tn) form a product of one line
  on the basin of 1 and one line per escaping component
  (orbits meeting with arbitrary time shifts). On the first
  basin the normalized generator f_+ has f_+(1)=1, is zero
  elsewhere and satisfies 0<=f_+(n)<=n^a. For a<=b<=a/(2c0)
  the solutions O(n^b) are exactly its multiples.
  (e) Let b=a beta with beta>1/(2c0), and E_t(x) count even
  departures through t steps. On an escaping component fix x.
  For T^j y=T^t x put H(y)=E_t(x)-E_j(y)-(t-j)/2.
  A nonzero solution O(y^b) there exists iff
  sup_y (-H(y)-beta log_3 y)<infinity. It requires
  E_t(x)<=c t+beta ln(2t)/(6(beta-1)ln 3)+O_x(1) for t>=1,
  c=(beta c0-1/2)/(beta-1). Thus if every escaping orbit has
  liminf E_t/t>c, global O(n^b) solutions are again multiples
  of f_+. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_proof|_proof]]: Delete the cycles meeting an initial interval and bound
the remaining powers. Deleting only the trivial cycle
gives a geometric bound for the projection error.
Distinct odd sites and the gaps between even steps
control the endpoint of polynomial uniqueness.

[[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence/_index|evidence/]]: At a rational critical weight compare iterated columns
with their limit from the first hit. Check the projection
estimate and the residuals of truncated eigenvectors.

***

**At the weight that balances the two branches, the spectrum
outside the essential disk comes entirely from positive cycles.
A norm limit selects the basin of one.**

## Statement

On positive integers put $T(2m)=m$, $T(2m+1)=3m+2$. Fix
$$
 0<u<1,\quad a=\log_3(1/u),\quad h=\log_3 2,\quad
 c_0=1-h,\quad r=2^{-a}=u^h.
$$
On the complex sequence space with norm
$\|v\|=\sum_{n\ge1}n^a|v_n|$ define $M$ on coordinate
vectors by $M e_n=u^{n\bmod2}e_{Tn}$.
A cycle has least period $\ell$ and $k$ odd sites.
Write $E_t(x)$ for the number of even sites among
$x,\ldots,T^{t-1}x$, with $E_0(x)=0$.

**(a) Spectrum.** The distance of $M$ to compact operators
is $r$, and its spectrum modulo compact operators is the
closed disk $|\lambda|\le r$. Each interior point is an
eigenvalue of infinite multiplicity. All further spectrum
consists of the roots
$$
 \lambda^\ell=u^k
$$
from positive cycles. These eigenvalues are isolated and
semisimple, each with multiplicity equal to the number
of cycles contributing that root. The spectral radius
is $\sqrt u$. The annulus $r<|\lambda|<\sqrt u$ is free of
spectrum exactly when the only positive cycle is $\{1,2\}$.

**(b) Projection.** With $A=M^2/u$, a projection $E$ onto
$\operatorname{span}(e_1,e_2)$ satisfies
$$
 \|A^t-E\|\le 2(25/27)^{at}\quad(t=0,1,\ldots).
$$
Here $E e_n\ne0$ exactly for starts that reach one.
The limit of $\|A^t-E\|^{1/t}$ is the largest of $r^2/u$
and all $u^{2k/\ell-1}$ for cycles other than $\{1,2\}$.

**(c) Individual starts.** The vector series
$\sum_{t\ge0}\lambda^{-t-1}M^t e_n$ near infinity
extends holomorphically to $|\lambda|>r$ precisely when
$T^t n\to\infty$. If the orbit enters a cycle, it extends
meromorphically to $\lambda\ne0$ with simple poles exactly
at the roots for that cycle.

**(d) Coefficients.** Two starts are in one component if
their forward paths meet, allowing different times. All
complex sequences satisfying
$$
 f(n)=u^{(n\bmod2)-1/2}f(Tn)                                     \tag{1}
$$
form a product of one line on the basin of one and one
line per escaping component. They vanish on all other
cycles and their basins. The generator $f_+$ on the first
basin, normalized by $f_+(1)=1$ and extended by zero,
satisfies $0\le f_+(n)\le n^a$. For
$a\le b\le a/(2c_0)$ the solutions $O(n^b)$ are exactly
its multiples.

**(e) Larger exponents.** Put $b=a\beta$ with
$\beta>1/(2c_0)$. Fix $x$ in an escaping component $G$.
For $y\in G$ choose $j,t\ge0$ with $T^j y=T^t x$ and put
$$
 H(y)=E_t(x)-E_j(y)-(t-j)/2.
$$
This is well defined. A nonzero solution on $G$ of
growth $O(y^b)$ exists exactly when
$$
 \sup_{y\in G}\big(-H(y)-\beta\log_3 y\big)<\infty .
$$
In that case, for $t\ge1$,
$$
 E_t(x)\le c t + \frac{\beta\ln(2t)}{6(\beta-1)\ln3}
               {}+ O_x(1),\qquad
 c=\frac{\beta c_0-1/2}{\beta-1}.
$$
If every escaping orbit has $\liminf E_t(x)/t>c$,
the global solutions of growth $O(n^b)$ are again exactly
the multiples of $f_+$.

## What it says

Uniqueness up to scaling without a growth restriction in
(1) tests absence of escape. With the specified polynomial
restriction the result holds without settling that
question. In formal series, for $F(z)=\sum_{n\ge1}f(n)z^n$
and $\omega=\exp(2\pi i/3)$, (1) reads
$$
 F(z^3)=u^{-1/2}F(z^6)+\frac{u^{1/2}}{3z}
              \sum_{j=0}^2\omega^j F(\omega^j z^2).
$$
The sum selects indices $3m+2$, giving exactly the odd
equation. The first term gives the even one.

## What it does not give

The projection could annihilate some coordinate vectors.
The estimate on $E_t$ in (e) is necessary for an additional
solution. It controls only a forward path, while the
growth test uses the whole component. A product of
infinitely many lines is not a direct sum.

## What was on file and what is new

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
and L1131 treat the unweighted Hilbert space.
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_index|L15475]]
studies forward transport on a weighted Hilbert space.
[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_index|L15496]]
studies slope-weighted composition. Here the forward
operator on weighted $\ell^1$ has finitely many eigenvalues
outside any disk centered at zero of radius greater than
$r$, and its normalized even powers have a rank-two limit. The formal equation specializes at $u=1$ to the
zero-constant case of
[[../library/berg_meinardus_1995_collatz_functional_equations/conjecture_3|Berg and Meinardus, equation (18)]].
The spectral and uniqueness claims require $u<1$.

**Search scope.** The ledger, related operator pages, and
library indexes were compared for essential spectra,
cycle projections, and functional equations. No external
priority is claimed.

## Standing

Proved, tier 0. The statements originate in working notes
on Collatz operators. The card author (GPT-6) derived the
spectrum by separating finitely many cycles, the precise
root rate by deleting the two trivial sites, and the
coefficient bounds from a direct count of even steps.
No independent verification record is filed here.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is used. The functional
equation citation is a comparison only.

## How to verify

In the [proof](_proof.md) check the uniform estimate for
paths avoiding small cycles, the normalization before
first entry, and the logarithmic gain at the endpoint.
The [[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence/_index|finite checks]]
test powers, the projection limit on terminating examples,
and the coefficient recursions.

## Roadmap

The sharp rate $r^2/u$ is equivalent to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|absence of further positive cycles]].
Whether (1) has only the one line without a growth
restriction is equivalent to
[[theory/spine_potential/L529_no_divergent_orbit/_index|absence of escape]].
