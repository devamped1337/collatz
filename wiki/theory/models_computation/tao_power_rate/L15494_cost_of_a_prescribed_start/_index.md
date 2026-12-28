---
name: theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start
desc: |
  The finite Poisson test rejects a specified visitor to one at
  a scale set by the sum and peak of its orbit. Prescribing all
  smaller integers gives a distance obtained by averaging paths.
  Neither estimate bounds the time to reach one.
tags: []
sources:
  - "Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311–342, Theorem 3."
id: L15494
statement: |
  For positive integers use T(2x)=x, T(2x+1)=3x+2. Let n>=1,
  N=n+1, Q=3^n, 2<=m<=Q. Take (1)–(3) of L15443 with rho=1-d
  for all misses and sufficiently large fixed rational C.
  Write e_r=C(1+r)/3^r. Maximize 0<=t<=1 with
  |U_r(m)-t/m|<=e_r whenever m<=3^r. The conclusions hold
  with either 0<=z<=1 or 0<=z<=kappa=ln(4/3)/2, and also
  with z>=c_* t/m for some absolute c_*>0.
  (a) For a visitor m let A,P be the sum and peak of T^j m
  before the first one, starting at j=0. Put V=(NA+N^2 P)/Q,
  with V=infinity on a miss. The maximum lies between
  min(1,cV) and min(1,C'V). For a visitor the first such
  depth rejecting t=1 has Q comparable, with constants
  depending on C, to A ln(2A)+P ln^2(2A).
  (b) Add |U_r(i)|<=e_r for all i<m whenever m<=3^r,
  or whenever i<=3^r. For a probability law on simple
  undirected paths from m to a positive integer below m
  let p_x be the probability of using x->Tx in either
  direction, keeping parallel edges distinct. Let W be
  the minimum of (N sum_x x p_x+N^2 max_x x p_x)/Q
  over these laws, infinity without paths. The maximum
  lies between min(1,W) and min(1,C'W). This lower bound
  assumes Bugeaud–Laurent Theorem 3 on independent rational
  two-adic units. Here c>0 is absolute and C' depends only
  on C. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13897, L15442, L15443]
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_proof|_proof]]: Sum signed rows along a path for the upper bounds. For
the single start use the maximum site for one trial and
distribute the value among all sites for the other.

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/corrections|corrections]]: A potential for the fair affine walk removes many small
sources at once. A change on the last digit can keep the
scalar fixed when the sources are sparse.

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence/_index|evidence/]]: Test the scaled edge equation at both parities, solve for
an exact correction of a signed source, and compare explicit
path mixtures with shortest paths under a dual charge.

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/occupation|occupation]]: The fair affine walk has bounded expected visits to a
short initial interval over four times the depth. Pairing
the bits gives small Fourier coefficients after the first
few steps, assuming the two-adic logarithm bound.

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/paths|paths]]: Dual edge charges define a function vanishing at every
smaller start. Thin sets of changing edges and a strict
arrival count control the scalar after correction.

***

**How late can one specified integer still look like a miss?**
The peak of a visiting orbit pays for a single concentrated
error. Its sum pays for many small changes. Both terms enter
the bounds for the same integer.

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
Use integers $n\ge1$, $N=n+1$, $Q=3^n$, and $2\le m\le Q$.
Use the all-level test for all misses in
[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|L15443 (1)–(3)]].
Explicitly $d(x)$ is $1$ on even inputs and $3x/(3x+1)$ on
odd inputs. For $0\le r\le n$ write $q=3^r$, $e_r=C(1+r)/q$.
Use real tables of sum zero, consistent under summing over
the three lifts, with
$$
 -e_r\le U_r(i)\le 1/i+e_r\quad(1\le i\le q),\qquad
 U_r(1)\le e_r.
$$
At $0\le r<n$ require
$$
 \begin{aligned}
 R_r(i)&=d(i)U_r(i)-\tfrac12 U_r(i/2)
      -\tfrac32 U_{r+1}((3i+1)/2)+z/q,\\
 \sum_{i=1}^q|R_r(i)|&\le C(1+r)^2/q.
 \end{aligned}
$$
Use modular division at the indicated depth, with the
least positive representative. Take $0\le z\le1$.
Maximize $0\le t\le1$ with
$$
              |U_r(m)-t/m|\le e_r\qquad(m\le3^r).
$$
Write $\kappa=\tfrac12\ln(4/3)$. The conclusions hold also
if one imposes $z\le\kappa$, $z\ge c_*t/m$, or both, for
some absolute $c_*>0$.

Take any sufficiently large fixed rational $C$. Below $c>0$
is absolute and $C'$ depends only on $C$.

**(a) One specified start.** Write $t_n(m)$ for the maximum.
For a start that reaches one let $\tau$ be its first visit
and put
$$
 A=\sum_{0\le j<\tau}T^jm,\qquad
 P_m=\max_{0\le j<\tau}T^jm,\qquad
 V=\frac{NA+N^2P_m}{Q}.
$$
Use $V=\infty$ for a start missing one. Then
$$
             \min(1,cV)\le t_n(m)\le\min(1,C'V).                \tag{1}
$$
For a visitor, at the first depth with $3^n\ge m$ rejecting
$t=1$,
$$
             3^n\asymp_C A\ln(2A)+P_m\ln^2(2A).                \tag{2}
$$

**(b) All smaller starts prescribed.** Add $|U_r(i)|\le e_r$
for every $i<m$ at each depth with $3^r\ge m$. One may
instead start each such constraint when $3^r\ge i$.
Write $t_n^{<}(m)$ for the resulting maximum.

Draw a simple path from $m$ to a positive integer below $m$
in the undirected graph with one edge per $x\to Tx$. Record
use in either direction and distinguish parallel edges.
Write $p_x$ for the probability of using the edge indexed by $x$.
Take
$$
 W=\min_{\text{path laws}}\frac{N\sum_x xp_x+N^2\max_x xp_x}{Q},
$$
with $W=\infty$ if there is no such path. Then
$$
          \min(1,W)\le t_n^{<}(m)\le\min(1,C'W).                 \tag{3}
$$
The lower bound in (3) assumes the two-adic rational case
of Bugeaud–Laurent Theorem 3.

## What it says

The residual budget is shared across the whole row. In (3) one
can average the paths first and then take the maximum load on
an edge. For instance, from $4$ the paths
$4,2$ and $4,8,5,3$ have peak edge indices $4$ and $8$.
Using the first with probability $2/3$ reduces the maximum
load to $8/3$. The weighted sum of the edge indices also
enters the test.

The upper bounds use the top two levels with the errors
specified here. The lower bounds supply tables at every
level through $n$. The optional scalar floor ensures that the
construction can carry mass of order at least $t/m$ even
when the imposed zeros cover all smaller integers.

## What it does not give

These costs involve actual orbits or paths. The argument gives
no bound on the first descent as a function of $m$. It allows a
miss in a component disjoint from all smaller starts. The
additional zeros only test that component. No assertion is
made for the different errors of the two-level program in
L15443 (6), for extra exact edge constraints, or for the escape
test. The proof does not give a numerical threshold for $C$.

## What was on file and what is new

The [[research/models_computation/moving_scale_hubs/residue_forcing|full-box Poisson equation]]
counts boundaries of finite components. Its residue counts
and missing digit have different constraints.
[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|L14688]]
identifies the Poisson boundary of the affine walk.
L15443 tests whether the specified start survives at unbounded
depth. Here the size of its admissible value at a given depth
is compared in both directions with explicit path costs.

**The search behind "new".** On 2026-12-26 a search of the
ledger, theory, research, and library for Poisson equations,
programs, tables and certificates, prescribed smaller starts,
path laws, peak costs, residual budgets, $U_r(i/2)$, and
$N^2P(m)$ did not locate these comparisons. No outside
literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI, subject in (3) to
the stated hypothesis. An Astra writer proposed the path
comparisons, the corrections of the ternary tables, and the
scalar floor. A second Astra reader, independent of the writer
and the card author, checked the working arguments for these
results and supplied the small-modulus specialization of the
arrival count. The card author (Astra) read those arguments in
full and derived the proofs here, including the residue estimate
on short blocks and the interval bound using a finite kernel.
The cited inputs are used at their stated standing. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|L15443]]
defines the finite constraints and supplies the component
tables for actual misses.
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|L15442]]
gives the Poisson identity for a function changing on finitely
many edges, and identifies the stationary law.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
controls centered entries on blocks of $2^k$ consecutive starts.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a), (b)]]
controls the last ternary digit through the second moment
increment and moments just above two. These inputs are tier 0.
In [the arrival estimates](../../../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex),
T4 with its small-modulus corollary gives strict arrivals to
a unit, and the strict count upper bound and first-minimum
decomposition bound the support of a negative source in (3).
Only the lower bound in (3) uses
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent Theorem 3]],
at claims checked, proof unverified. It bounds the two-adic
valuation for bases $3,-h/c$ and exponents $n-s_i,1$ in the
[occupation estimate](occupation.md).

## How to verify

Read the [two last levels and one-start construction](_proof.md),
then the [source corrections](corrections.md) and the
[construction with smaller starts](paths.md).
The [[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence/_index|exact checks]]
exercise the modular rows, the last digit adjustment, and
the path comparison.

## Roadmap

The comparison leaves the cost of connecting each specified
start to a smaller integer to be bounded independently. A
uniform bound that forces $t_n^{<}(m)<1$ at some depth for
each $m>1$ would imply convergence to one by strong induction.
