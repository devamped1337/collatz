---
name: theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks
desc: |
  Each nonconstant character block has spectral radius strictly
  below its norm. Their orthogonal sum has approximate spectrum
  the entire closed annulus between the two triangle bounds,
  including the outer circle. This leaves the closure of the finite spectra open.
tags: []
sources: []
id: L16113
statement: |
  For e>1 coprime to 6 let V_e have orthonormal complex basis
  d_r for elements of Q/Z of exact order e. Halve within the
  odd order subgroup. Put P d_r=d_(r/2),
  Q d_r=exp(2 pi i (r/2)) d_(3r/2), L_e=P+uQ, and let o,m
  be the orders of 2,3 modulo e. Then p_e=det(I-zL_e) belongs
  to Z[z,u]. A term z^n u^k requires 2^n=3^k mod e.
  At u=0 it equals (1-z^o)^(phi(e)/o), and
  det(L_e)=(-1)^(phi(e)-phi(e)/o)(1-(-u)^m)^(phi(e)/m).
  For u>0, L_e has norm 1+u and spectral radius strictly
  smaller. If n>=1 and 8*3^n<=e, then
  ||L_e^n d_(2^n/e)||^2 >= (1+u)^(2n)/(2(n+1)).
  On the Hilbert direct sum over these e, L=sum_e L_e
  has spectrum and approximate point spectrum both exactly
  |1-u|<=|lambda|<=1+u for u>0. Every such lambda admits
  approximate unit eigenvectors on single blocks of strictly
  increasing order. [map: shortcut branches x/2 and (3x+1)/2]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_proof|_proof]]: Closed permutations give the polynomial support.
A nontrivial commutator excludes equality for an eigenvector.
Rectangles of powers of two and three give the full annulus
on the orthogonal sum.

[[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence/_index|evidence/]]: Expand finite determinants with phases as residues.
Check both edge polynomials, support, commutator,
transient phase bounds, and rectangle boundary norms.

***

**Every nonconstant block has spectral radius less than
$1+u$, yet the full circle of that radius consists of
approximate eigenvalues on the sum.**

## Statement

For $e>1$ coprime to six let $V_e$ be the Hilbert space with
orthonormal basis $d_r$ indexed by elements $r$ of exact order
$e$ in $\mathbb Q/\mathbb Z$. Write $\chi(t)=\exp(2\pi i t)$.
Division by two takes place in the subgroup of odd order.
Define
$$
 P d_r=d_{r/2},\qquad Qd_r=\chi(r/2)d_{3r/2},\qquad L_e=P+uQ.
$$
These are the character actions of the shortcut branches
$x/2$ and $(3x+1)/2$ with a weight on the odd branch.
Let $d=\varphi(e)$, $o=\operatorname{ord}_e(2)$, and
$m=\operatorname{ord}_e(3)$.

**(a)** The polynomial $p_e(z,u)=\det(I-zL_e)$ lies in
$\mathbb Z[z,u]$. A nonzero coefficient of $z^n u^k$
requires $2^n\equiv3^k\pmod e$. Also
$$
 p_e(z,0)=(1-z^o)^{d/o},\qquad
 \det L_e=(-1)^{d-d/o}(1-(-u)^m)^{d/m}.
$$

**(b)** For real $u>0$ the operator norm is $1+u$ and the
spectral radius is strictly smaller. For $n\ge1$ with
$8\cdot3^n\le e$,
$$
 \|L_e^n d_{2^n/e}\|^2\ge\frac{(1+u)^{2n}}{2(n+1)} .
$$

**(c)** For real $u>0$ on the Hilbert direct sum over all
the indicated $e$, both the spectrum and approximate point
spectrum of $L=\bigoplus_e L_e$ are
$$
 \{\lambda\in\mathbb C: |1-u|\le|\lambda|\le1+u\}.
$$
In fact each such $\lambda$ has unit vectors $v_j$ on
individual blocks with strictly increasing conductors and
$\|(L-\lambda I)v_j\|\to0$.

## What it says

The strict radius bound on a single matrix gives no
uniform exponential saving for the powers of all the
blocks. The vectors in (c) use a rectangular set of
frequencies on which the phases are uniformly small.

## What it does not give

Points of the outer circle are never eigenvalues of
the individual matrices. This argument neither determines the
closure of their eigenvalues nor gives cancellation
after summing their traces.

## What was on file and what is new

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/conductor_trace_cancellation|conductor trace calculation]]
groups characters by exact order. The
[[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_index|signed cycle product]]
uses the same two branches, including the constant block.
Here the norm and spectral radius are separated on each
nonconstant block, and the infinite sum has a full annulus
of approximate eigenvalues. In contrast, L15496 studies
composition on positive integers with a slope weight.

**Search scope.** The ledger, related research pages, and
library indexes were compared for approximate point
spectrum, order blocks, and character sums. This comparison
is internal.

## Standing

Proved, tier 0. The construction comes from working notes
on Collatz operators. The card author (GPT-6) derived the
polynomial identities, the strict finite radius inequality,
and both inclusions for the spectrum of the sum. No
independent verification record is filed here.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is used. All block
calculations start from the two displayed actions.

## How to verify

Check the phase accumulated on each cycle of $P^{-1}Q$
in the [proof](_proof.md). For the approximate eigenvectors
include the extra row and column reached by the shifts.
The [[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence/_index|finite checks]]
compute small determinants and test the frequency construction.

## Roadmap

The spectral assertions are complete. A uniform estimate
for the finite spectral radii would be a different result
and would still require control of transient growth to
bound the powers.
