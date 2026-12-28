---
name: theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit
desc: |
  A run of zero carries of a 3-adic unit that starts at position
  p has length below (p ln 3 - ln 2)/ln(4/3), and the units
  4^(-p) attain the bound. So the number of nonzero carries grows
  at least like a logarithm, with explicit constants. This does
  not replace the Subspace Theorem.
tags: []
sources: []
id: L14695
statement: |
  Use theta=log_2 3, the carries c_p(u), p>=0, of a 3-adic unit
  u, the window digits delta_p(r) and the low frequencies r
  modulo 2^n of L14694. Put gamma=1-theta/2, so
  1/gamma=ln 4/ln(4/3)=4.8188... .
  (a) If c_p(u)=...=c_(p+l-1)(u)=0 for integers p>=1 and l>=1,
  then 2*4^l<3^(p+l), that is l<(p ln 3-ln 2)/ln(4/3).
  (b) The bound in (a) is attained at every p>=1. Let l_p be the
  largest integer l with 2*4^l<3^(p+l). For u=4^(-p) the carries
  at p,...,p+l_p-1 are zero, and those at p-1 and p+l_p are not.
  (c) For integers 1<=x<=y with y>=x/gamma some c_i(u) with
  x<=i<=y is nonzero. For every integer L>=1 at least
  1+floor(ln L/ln(1/gamma)) of c_0(u),...,c_(L-1)(u) are
  nonzero.
  (d) Let r be low modulo 2^n and j=v_3(r). For integers
  1<=x<=y with y>=x/gamma and 2y+3<(2/theta) n^(4/5) some
  delta_(j+i)(r) with x<=i<=y is nonzero.
  [map: none; powers of 4/3 modulo powers of two and three]
status: proved
tier: 0
depends_on: [L14694]
created: 2026-12-24T10:38:15Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_proof|_proof]]: In a run of zero carries the balanced residue is multiplied by
four at each step and stays below half a power of three. The
units 4^(-p) start a run from the residue one, so the bound is
attained.

[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence/_index|evidence/]]: Integer arithmetic checks the bound on zero runs, the windows
and the count for every unit modulo 3^11, the extremal units
through p = 80 and seeded low frequencies. A complete search
finds the least number of nonzero carries through length 50.

***

**A run of zero carries of a 3-adic unit is at most a fixed
multiple of its starting position long, and this bound is exact at
every position.**

## Statement

Put $\theta=\log_2 3$ and $\gamma=1-\theta/2$, so
$1/\gamma=\ln4/\ln(4/3)=4.8188...$. As in
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]],
let $S_0(u)=0$ and let $S_p(u)$, $p\ge1$, be the integer with
$|S_p(u)|<3^p/2$ congruent to $u4^p$ modulo $3^p$, for a 3-adic unit
$u$. The carries are $c_p(u)=(S_{p+1}(u)-4S_p(u))/3^p$. For an integer
$r$ with $0<|r|<2^{n-1}$ let $q_p\in[-1/2,1/2)$ have $2^nq_p$ integral
and congruent to $r4^p3^{-p}$ modulo $2^n$. The window digits are
$\delta_p(r)=4q_p-3q_{p+1}$, and $r$ is low if
$|r|\le2^{\theta n/2-n^{4/5}}$.

* **(a)** If $c_p(u)=\cdots=c_{p+\ell-1}(u)=0$ for integers $p\ge1$
  and $\ell\ge1$, then
$$
 2\cdot4^\ell<3^{p+\ell},\qquad\text{that is}\qquad
 \ell<\frac{p\ln3-\ln2}{\ln(4/3)} .                            \tag{1}
$$

* **(b)** The bound is attained at every $p\ge1$. Let $\ell_p$ be the
  largest integer $\ell$ with $2\cdot4^\ell<3^{p+\ell}$. For
  $u=4^{-p}$ the carries at $p,\ldots,p+\ell_p-1$ are zero, and those
  at $p-1$ and $p+\ell_p$ are not.
* **(c)** For integers $1\le x\le y$ with $y\ge x/\gamma$ some
  $c_i(u)$ with $x\le i\le y$ is nonzero. For every integer $L\ge1$
  at least $1+\lfloor\ln L/\ln(1/\gamma)\rfloor$ of
  $c_0(u),\ldots,c_{L-1}(u)$ are nonzero.
* **(d)** Let $r$ be low modulo $2^n$ and $j=\nu_3(r)$. For integers
  $1\le x\le y$ with $y\ge x/\gamma$ and
  $2y+3<(2/\theta)n^{4/5}$ some $\delta_{j+i}(r)$ with
  $x\le i\le y$ is nonzero.

## What it says

While the carries vanish, $S_p$ is multiplied by four at each step.
It is never zero, since $u$ is a unit, and it must stay below
$3^p/2$. The room $3^p$ grows more slowly than $4^p$, so the run
ends. This is a gap principle: the positions of the nonzero
carries increase at most geometrically, with ratio $1/\gamma$.

All constants are explicit. By (d) the digits of a low frequency
obey the same bound in the range where the pair law reads them.

## What it does not give

**It does not replace the Subspace Theorem, and no premise is
removed.** The hypothesis CD(P) of L14694 asks that a fixed
proportion of the cells between $L/10000$ and $L$ contain a nonzero
carry, for a fixed large number of cells. For large $L$ that range
holds five disjoint windows of the form in (c) and not six, since
$\gamma^{-5}<10^4<\gamma^{-6}$. So (c) guarantees about five nonzero
carries there, however large the number $P$ of cells is. By (b)
nothing better holds for a single run: for $u=4^{-p}$ and
$L=p+\ell_p$ the carries at all positions from $p$ to $L-1$ are zero,
and $p$ is close to $\gamma L$.

No claim is made that every effective argument fails, or that the
paper's scheme cannot be adapted to the positions given by (c). A
complete search gives the least number $\nu(L)$ of nonzero carries
among $c_1,\ldots,c_{L-1}$ over all units. It first takes the values
1, 2, 3, 4, 5 at $L=3,10,19,39,50$. At $L=50$ the least count with
$c_0$ is six, and (c) gives three. These are finite values and prove
no rate.

The statement concerns powers of four modulo powers of three. It is
the same beside the map $3x-1$, and it says nothing about orbits.

## What was on file and what is new

The argument is the classical gap principle. A close relative is on
file for chains of integers: a run of free steps
$x\mapsto mx/q$ needs $q$ to divide $x$ each time, so it is at
most $\log_qx$ long
([[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]],
which also names a theorem in print of this kind for powers of a
rational number near the integers). The numbers $S_p/3^p$ follow
the same recursion with $m/q=4/3$ but are not integers, and here it is
the size of $S_p$ that ends the run. For real numbers
[[theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold/_index|L14543]]
gives a window of the same shape, with a factor $B$ that it does not
state explicitly: for a fixed real $\eta\ne0$ and all large $n$ some
$\eta(4/3)^i$ with $n\le i<Bn$ is at a distance from the integers
bounded below by a positive constant. It concerns one real number
and large $n$, while (c) holds for all units from the first position
on. On the ternary side the
[[research/models_computation/tao_power_rate/arithmetic_limits|page on arithmetic limits]]
records a restart schedule whose successive conductors have the
ratio $\gamma$, from the same comparison of $4$ with $3$. It states
no bound for a digit sequence. The statement for the
carries of a unit, its exact form at every position and the
consequence for low frequencies are added here.

The proof of
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
uses the same integrality for the integers
$e_i=3^{r_i}x_{i+1}-Px_i$, with $P=2^t$ and random counts $r_i$, in
the lemma **Entropy at small inputs**, `ph_zero_carries` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`. It bounds
the distance between two nonzero $e_i$ from below in terms of the
size of the phase, with constants that are not stated. Its step
**Coding a long run of zeros** uses the mechanism of (a): in a run
of zero $e_i$ the phase is multiplied by $P/3^{r_i}$ at each step and
stays at most $1/2$. It bounds such runs through the size of the
phase, by moment estimates for a random walk under the reference
law. Clause (a) bounds a run of zero carries from above in terms of
its starting position, through $|S_p|\ge1$, and (b) shows that this
bound is exact. That proof states neither.

[[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_index|L15088]] has a bound of the same kind for paths of positive integers $h_i$
in a rational base. In base $4/3$ these satisfy $3h_{i+1}=4h_i+s_i$ with
digits $s_i\in\{0,1\}$, which is the recursion of $S_p/3^p$ with the
carry as the digit. A run of $\ell$ zero digits needs $3^\ell$ to divide
$h_i$ there, as for the chains of L13511. For the predictor that always
answers zero, L15088 gives at least a constant multiple of $\ln n$ ones
among the first $n$ digits of a path with a fixed start, for large $n$.
[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]] shows under the Subspace Theorem that their number grows faster
than $\ln n$. Both need integral $h_i$ and digits zero and one. So they
do not cover the fractions $S_p/3^p$ here, and (a) to (d) say nothing
about integral paths.

**The search behind "new".** The search was made on 2026-12-24 with
`git grep` over the ledger `wiki/lemmas.md`, the theory pages, the
research pages, the library's pages and `paper/parts`. Its terms
were: gap principle, zero run, run of zero, zero digits, zero
carries, nonzero carry, carries of, 3-adic unit, balanced residue,
rational base, Mahler, nearest integer, `ln(4/3)`, `log(4/3)`,
`ln 4/ln(4/3)`, 4.8188 and 4.819. The library's pages on a gap principle concern other
equations. The constant $4.8188...$ occurs on other cards and in the
paper as $1/\gamma$, in statements that are not about these digits.
No bound on runs of zeros among these carries or digits was found.
The comparison with the ledger covers the claims through L15093
(2026-12-25). No search of the literature outside the repository was
made.

## Standing

Proved, tier 0. No published theorem is assumed.

The bound and the extremal units come from a working text on
Diophantine approximation, written by Claude Opus. A second reader,
a separate fresh-context session of Claude Opus charged to refute
that text, checked the proof and tested it on all units modulo
$3^{12}$ with a separate program. The card's author, a separate
session of Claude Opus that took no part in the working text or in
its check, derived all clauses for the card, including the exact
form of (b) at every $p$ and the count in (c). The proof quotes no
argument that was only read: its one input is L14694. A further
separate fresh-context session of Claude Opus rederived each step
of the card's proof and ran its evidence before the card was filed.
These four sessions ran Claude Opus (versions 5.5 and 5.6).

Every reader is a language model in its own context, and none is a
human reader. The writer, the readers and the card's author are of
one model family in separate contexts. None of these readings is a
review under `docs/verification.md`, and none confers a tier. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
(tier 0) defines the carries and the window digits. Its clause (a)
gives $c_0(u)=\pm1$, used in (c), and its clause (b) identifies the
digits with carries, used in (d). Clause (e) of that claim, which
concerns the Subspace Theorem, is not used.

## How to verify

In the [proof](_proof.md) check that $S_p\ne0$ and that the inequality
in (1) is strict. In (b) check both ends of the run. Then
run the
[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence/_index|evidence program]].

## Roadmap

Nothing in the statement is open. The question behind it is whether
the least number of nonzero carries among $c_0(u),\ldots,c_{L-1}(u)$
grows faster than $\ln L$ with explicit constants. For one fixed
$P$, CD(P) of L14694 gives a lower bound of order $\ln L$ by
counting occupied cells on disjoint geometric scales. If CD(P)
holds for arbitrarily large $P$, the coefficient of $\ln L$ can
be taken arbitrarily large. For this approach an effective estimate also requires control of
the thresholds in CD(P). Under the hyperplane hypothesis (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]],
[[theory/models_computation/L15425_digit_packing/_index|L15425 (2)]]
gives an effective lower bound of order
$(\ln L)^{8/7}/(\ln\ln L)^{1/7}$ by counting exceptional scales
and using disjoint parts of good prefixes. This leaves the last
exceptional scale unbounded by the argument.
