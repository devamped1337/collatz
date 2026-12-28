---
name: theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap
desc: |
  Stop two neighbors at their first growing gap in odd
  counts. One uniform variable gives both minimum logarithmic
  shifts that restore agreement. For shifts selected after
  reading a fixed block, binary entropy gives the optimal
  remaining disagreement. Access to one later observation
  changes the required information by a vanishing factor.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16127
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, J_t the odd count before t,
  binary logs, theta=log 3, gamma=1-theta/2. For x uniform
  on integers in [X,2X), B=log X, N=floor(B/gamma),
  r=floor(B/8), take integers d tending to infinity with
  d=o(sqrt B). Stop x,x+1 at first absolute count gap d.
  At date t order the sites Z,Y by increasing counts a,a+d.
  Keep E where t<=floor(d^2 min(d,sqrt(B)/d)) and
  abs(Y-3^d Z)<=(1+3^d)d^12. A record is site and count.
  Use mismatch A of original records at r, P of never
  agreeing in records, or F of unequal indicators of ever
  visiting one. For P, F, and the length assertion assume
  the finite-place rational Subspace Theorem at infinity,
  two and three. Write L=lim_l E_fair abs(J_l(v+1)-J_l(v)),
  p the natural visitor density. For test M=A,P,F use
  scale s=sqrt r,sqrt N,sqrt N and coefficient c=2/sqrt(pi),
  2/sqrt(pi),4p(1-p)/sqrt(pi) respectively. Then d Pr(E)->L
  and s Pr(M)->cL with s Pr(M outside E)->0.
  On E allow integer shifts of Z,Y to positive sites keeping
  counts and continuing the test (visitation ignores counts).
  Given M with c>0 the least log(1+abs(shift)) on each side
  alone to remove mismatch, D_-,D_+ (infinity on failure or
  off E), satisfy (z* D_-/d,D_+/(2d))->(U,1-U) in law for
  U uniform on [0,1]. Here z*=(q-1/2)/(1-theta q) with
  H_2(q)=theta q for q in (1/2,1/theta), H_2 binary entropy.
  For fixed b_-,b_+>0, allowing both shifts of magnitudes
  <2^(b_- d), <2^(b_+ d), the conditional probability no
  choice works tends to (1-z* b_--b_+/2)_+. A single choice
  using O(d) further low bits attains this failure limit.
  On F the P and F searches have the same joint limit with
  the same U. For R(y)=3y+2^v_2(y), L_j=floor(log R^j),
  F differs from abs(L_N(x+1)-L_N(x))>N/10 on o(1/sqrt N).
  Instead, on each kept prefix let shifts K_-,K_+ be
  randomized functions of the next m bits W of x, 1<=u<=m,
  m=o(d^2), with values 2^(m-u)j, 0<=j<2^u. Bound each
  I(W;K_i) by h_i in bits on uniform W, 0<=h_i<=u.
  Let v_i solve u(1-H_2(1/2-v_i/u))=h_i, 0<=v_i<=u/2.
  Let M' be the new mismatch, false off E. Both infima
  of s Pr(M') and s Pr(M and M') equal
  cL (1-(v_-+v_+)/d)_+ + o(1).
  For u>=2d allow the upper shift alone also to use the
  flag A. Put Q=d/sqrt B. With I((W,A);K_+) measured per
  kept prefix on fair continuations, O(Q d^2/u) bits
  suffice for sqrt r Pr(A')->0 with uniform marginal shift.
  Under a uniform o(Q d^2/u) budget the upper records with
  and without shift at r differ on E with probability
  o(1/sqrt r) over the whole octave, even without the
  marginal constraint. [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14135, L14401, L15406, L15413, L15456, L15498]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/_proof|_proof]]: Stop at the count gap, order a growing family of records,
and locate its unique change by intermediate powers of
three. Bound the count bias of a chosen parity suffix by
entropy. Condition separately on the two flag outcomes.

[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/evidence/_index|evidence/]]: Check shifts with a prescribed parity bias and the flag
correction on full blocks. Compare joint and separate
searches at an early count gap.

***

**After the odd counts separate, one random cut determines
how far each site must move for the records to agree.
If the shift sees only a block of further digits, its
information about that block has a sharp cost.**

## Statement

Use binary logs and $T(2y)=y$, $T(2y+1)=3y+2$ on positive
integers. Let $J_t$ count the odd departures before date $t$.
Write $\theta=\log 3$, $\gamma=1-\theta/2$, $B=\log X$,
$N=\lfloor B/\gamma\rfloor$, and $r=\lfloor B/8\rfloor$.
Take $x$ uniformly on the integers in $[X,2X)$, $X\to\infty$.
For integers $d\to\infty$, $d=o(\sqrt B)$ stop $x,x+1$ at
the first absolute count gap $d$. At this date $t$ order
the sites $Z,Y$ by increasing counts $a,a+d$. Keep the
prefix on the event
$$
 E=\{t\le H,\ |Y-3^d Z|\le (1+3^d)d^{12}\},\qquad
 H=\lfloor d^2\min(d,\sqrt B/d)\rfloor.
$$
A missing stop fails this test. A record is the current site
and accumulated count. For the original pair consider these
events $M$, each with its scale $s$ and coefficient $c$.

| Event | Mismatch | $s$ | $c$ |
| --- | --- | --- | --- |
| $A$ | Different records at $r$ | $\sqrt r$ | $2/\sqrt\pi$ |
| $P$ | No common date of equal records | $\sqrt N$ | $2/\sqrt\pi$ |
| $F$ | Exactly one start ever visits one | $\sqrt N$ | $4p(1-p)/\sqrt\pi$ |

Here $p$ is the natural visiting density. For $P,F$ and the
binary length conclusion assume the finite-place rational
Subspace Theorem at infinity, two, and three. The conclusions
for $A$ alone need no such hypothesis. Let
$$
 L=\lim_{\ell\to\infty}\mathbb E_{\rm fair}
       |J_\ell(v+1)-J_\ell(v)|,
$$
using uniform low $\ell$ bits. Then $0<L<\infty$ and
$$
 d\Pr(E)\to L,\qquad s\Pr(M)\to cL,\qquad s\Pr(M\setminus E)\to0.
 \tag{1}
$$
On $E$ shift the sites at $t$ by integers to positive sites,
keeping their counts. Compare at $r$ for $A$, from $t$ onward
for $P$, or by eventual visitation from the new sites for $F$.

### 1. Searching the entire window

Let $D_-,D_+$ be the least $\log(1+|k|)$ needed to
remove the mismatch by shifting only $Z$ or only $Y$,
respectively. Set a failed search or a search off $E$ to
infinity. Write $H_2$ for the entropy of a binary law in bits.
Define
$$
 H_2(q_*)=\theta q_*,\quad \tfrac12<q_*<1/\theta,\qquad
 z_*=\frac{q_*-1/2}{1-\theta q_*}.
$$
For $c>0$, conditional on $M$,
$$
 (z_*D_-/d,\ D_+/(2d))\ \Longrightarrow\ (U,1-U),
             \qquad U\ \text{uniform on }[0,1].                 \tag{2}
$$
Allowing both magnitudes $|k_\pm|<2^{b_\pm d}$ with
fixed $b_\pm>0$, the conditional probability that no choice
succeeds tends to
$$
                    (1-z_* b_- - b_+/2)_+.                    \tag{3}
$$
Failure off $E$ is understood. A single choice of the pair
using only $O_{b_-,b_+}(d)$ further low bits attains this
failure limit. On $F$ with $0<p<1$, the two searches for
$P$ and $F$ satisfy (2) jointly with the same $U$.

Set $R(y)=3y+2^{v_2(y)}$, where $v_2$ denotes the exponent
of two, and $L_j(y)=\lfloor\log R^j(y)\rfloor$. Then
$$
 \Pr\big(F\triangle\{|L_N(x+1)-L_N(x)|>N/10\}\big)=o(N^{-1/2}).
 \tag{4}
$$
Thus the length event can also serve as the conditioning
event in the assertion on $F$ when $0<p<1$.

### 2. Paying for information

On each kept prefix let the pair of shifts $K_-,K_+$ use
only the next $m$ low bits $W$ of $x$ and independent
randomness, possibly shared. Take integers $1\le u\le m$,
$m=o(d^2)$. Both shifts take values in
$$
                  \{2^{m-u}j:0\le j<2^u,\ j\ \text{integral}\}.
$$
Measure mutual information in bits on uniform $W$, separately
on each prefix. For prescribed budgets $0\le h_\pm\le u$ impose
$I(W;K_\pm)\le h_\pm$. Define $v_\pm\in[0,u/2]$ by
$$
       C_u(v_\pm)=h_\pm,\qquad C_u(v)=u(1-H_2(1/2-v/u)).
$$
Let $M'$ be the mismatch after shifting, false off $E$.
Taking infima separately over all such rules gives
$$
 \begin{aligned}
 \inf s\Pr(M')&=cL\left(1-\frac{v_-+v_+}{d}\right)_++o(1),\\
 \inf s\Pr(M\cap M')&=cL\left(1-\frac{v_-+v_+}{d}\right)_++o(1).
 \end{aligned}                                                \tag{5}
$$

### 3. Learning one later bit

Suppose $2d\le u$ and shift only $Y$. Also allow the rule
to see $\mathbf1_A$, the unshifted result at $r$. Measure
$I((W,\mathbf1_A);K_+)$ on each kept prefix using fair
continuations. Write $Q=d/\sqrt B$. There is a rule with
uniform marginal shift on every such prefix, using
$O(Qd^2/u)$ bits, for which $\sqrt r\Pr(A')\to0$.
For every rule with uniform budget $o(Qd^2/u)$, even with
unrestricted marginal, the probability over the whole
octave of $E$ and different upper records at $r$ with and
without the shift is $o(1/\sqrt r)$.

## What it says

The lower and upper searches have unequal scales. The first
uses unusually many odd departures and the second unusually
few. With just the block $W$ and one allowed shift, the
threshold in (5) for $A$ is $C_u(d)$ when $u\ge2d$. This
is of order $d^2/u$. One later bit lowers that order by
the factor $Q$.

## What it does not give

The shifts act on current sites. There is no assertion that
they arise from shifts of the original neighbors. The
information bounds concern precisely the two observation
rules given here. None of the conclusions evaluates $p$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|L15498]]
gives distances to visitors in a single window.
[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
gives moments of one length difference. Here the two windows
are chosen at a stopping time and the target is the other
record. The block rules constrain how the shifts can depend
on the continuation.

**The search behind "new".** The local comparison used the
ledger, research, theory, and library pages for adaptive
and minimum shifts, ordered cuts, and information budgets,
and the stated results on windows, lengths, and growing
families. No external priority search was made.

## Standing

GPT-6 reconstructed the argument from working proofs on
minimum shifts and on information in a continuation. The
author derived the common stopping estimate, the comparison
of the two searches, and the information bounds for all
three tests, using the following inputs as premises.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives uniform two-sided survival bounds.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives relative pair estimates and conditional labels.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
gives the intercept drift and tie correction.
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]]
bounds the total error over adjacent pairs on fair bits.
[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|L15498]]
provides its initial fair count bounds and the selection
of high counts in a window. [[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
gives the actual length approximation in (4). The arithmetic
hypothesis in the integer limits for $P,F$ and (4) is
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
over the rationals at infinity, two, and three, in fixed
dimensions at least two with independent local forms and a
fixed positive exponent. The library checked its statement
only.

## How to verify

In the [proof](_proof.md) check the mass outside the kept
prefixes, the error summed over an entire window, and the
conditional entropy after observing the flag. The
[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/evidence/_index|finite checks]]
test the parity permutations, the prescribed bias, and
the uniformity of both shift constructions.

## Roadmap

A convergence argument by shifting still needs control of
unshifted mismatches. Removing the shifted ones alone is
possible even for the record test with positive limiting
coefficient.
