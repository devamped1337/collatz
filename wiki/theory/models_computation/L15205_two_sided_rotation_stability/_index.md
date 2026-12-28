---
name: theory/models_computation/L15205_two_sided_rotation_stability
desc: |
  The largest rotation sum of an integer word exceeds its balanced
  value by an exponential area of its excess times a weight, and the
  smallest falls short by one of its deficit times a weight. For
  geometric weights both weights lie in a window alpha^(1+2|delta|).
  A nontrivial positive integer cycle of T has least element at most
  (N_L/D)(1-2^(-delta)ln2/K); away from the critical slope, rounding
  N_L/D down to an odd integer is mostly stronger. Excludes no cycle.
tags: []
sources: []
id: L15205
statement: |
  Let alpha>1 and beta>0 be real, K>=1 and A integers, theta=A/K,
  g=gcd(K,A) (g=K if A=0), k=K/g, U_n=ceil(n theta) and
  L_n=floor(n theta). A word of type (K,A) is an integer vector
  w=(e_0,...,e_(K-1)) of sum A. Its path has E_0=0,
  E_(n+1)=E_n+e_(n mod K) and E_(n+K)=E_n+A for all integers n;
  H_n=E_n-n theta, and P^r_j=E_(r+j)-E_r. For positive reals
  c_0,...,c_(K-1) put V_r=sum_(j<K) c_j alpha^(P^r_j),
  M^+=max_r V_r, M^-=min_r V_r, N_U=sum_j c_j alpha^(U_j),
  N_L=sum_j c_j alpha^(L_j), pi^+_j=c_j alpha^(U_j)/N_U,
  pi^-_j=c_j alpha^(L_j)/N_L, rho^+=M^+/N_U-1 and rho^-=1-M^-/N_L.
  At an r with H_r=min H put t_j=P^r_j-U_j, and at an r with
  H_r=max H put s_j=L_j-P^r_j (0<=j<K). Then t,s>=0, and
  Theta^+=sum_j(alpha^(t_j)-1), Theta^-=sum_j(1-alpha^(-s_j)) and
  sigma=#{j: s_j>=1} do not depend on the choice of r.
  (i) min_j pi^+_j Theta^+ <= sum_j pi^+_j(alpha^(t_j)-1) <= rho^+
  <= max_j pi^+_j Theta^+.
  (ii) min_j pi^-_j Theta^- <= sum_j pi^-_j(1-alpha^(-s_j)) <= rho^-
  <= max_j pi^-_j Theta^-.
  (iii) Let c_j=beta^(K-1-j), delta=A-K log_alpha(beta),
  kappa_-=alpha^(-|delta|) ln(alpha)/((alpha-1)K) and
  kappa_+=alpha^(1+|delta|) ln(alpha)/((alpha-1)K). Every pi^+_j and
  every pi^-_j lies in [kappa_-,kappa_+], so
  kappa_- Theta^+ <= rho^+ <= kappa_+ Theta^+ and
  kappa_- Theta^- <= rho^- <= kappa_+ Theta^-. Moreover
  K min_j pi^+_j and K min_j pi^-_j are at most
  alpha^(1/k+2|delta|) ln(alpha)/(alpha-1), and K max_j pi^+_j and
  K max_j pi^-_j are at least alpha^(1-1/k-2|delta|) ln(alpha)/(alpha-1).
  (iv) Let alpha=2, beta=3 and c_j=3^(K-1-j) as in (iii), every
  e_j>=1 and D=2^A-3^K>0, and let T be the shortcut map x/2
  (x even), (3x+1)/2 (x odd) on the rationals with odd denominator,
  x being odd when its numerator is. Put x_r=V_r/D for 0<=r<K and
  x_K=x_0. These are positive rationals, T^A(x_0)=x_0, the odd ones
  among T^i(x_0), 0<=i<A, are x_0,...,x_(K-1) in this order, and T
  takes e_r halvings from x_r to x_(r+1), counting the one in
  (3x+1)/2. The x_r repeat exactly when w is a power of a shorter
  word. An odd y_0>0 with T^A(y_0)=y_0 whose odd ones among T^i(y_0),
  0<=i<A, are y_0,...,y_(K-1) in this order, with these halving
  counts, has y_r=x_r. The least element x_min of the cycle of x_0 is
  M^-/D, and
  x_min <= (N_L/D)(1-2^(-delta) ln(2) Theta^-/K)
  <= (N_L/D)(1-2^(-1-delta) ln(2) sigma/K).
  (v) If in (iv) the x_r are pairwise distinct integers and the cycle
  is not {1,2}, then sigma>=2 and
  x_min <= (N_L/D)(1-2^(-delta) ln(2)/K).
  [map: shortcut T in (iv) and (v); (i)-(iii) concern words only]
status: proved
tier: 0
depends_on: [L1064]
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15205_two_sided_rotation_stability

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15205_two_sided_rotation_stability/_proof|_proof]]: At a min-cut the path is the ceiling path plus a nonnegative excess,
which gives the largest value exactly from below; subadditivity of
the ceiling bounds every rotation by the rotated excess. The mirror
argument at a max-cut treats the smallest value. Geometric sums
bound the weights. For integer cycles the product of the points
bounds the letters by 2, so support one is a unit carry; a monomial
difference, L1064 and a block factor rule out support zero and one.

[[theory/models_computation/L15205_two_sided_rotation_stability/evidence/_index|evidence/]]: Exact checks of clauses (i)-(iii) on every word of a box for eight
base pairs and random positive weights, clause (iv) on all small
positive words of (2,3), the letter bound and the finite steps of
clause (v), its comparison with L2983 and L15011, and the 3x-1
and 5x+1 controls. Clause (v) has no testable instance.

***

**How far the largest and the smallest rotation sum of a word move
from their balanced values is measured by two exponential areas, of
the word's excess and of its deficit; for the weights
$\beta^{K-1-j}$ this holds on both sides up to a factor
$\alpha^{1+2|\delta|}$.**

## Statement

Let $\alpha>1$ and $\beta>0$ be real, $K\ge1$ and $A$ integers,
$\theta=A/K$, $g=\gcd(K,A)$ ($g=K$ if $A=0$), $k=K/g$,
$U_n=\lceil n\theta\rceil$ and $L_n=\lfloor n\theta\rfloor$. A word of
type $(K,A)$ is an integer vector $w=(e_0,\dots,e_{K-1})$ of sum $A$.
Its path has $E_0=0$, $E_{n+1}=E_n+e_{n\bmod K}$ and
$E_{n+K}=E_n+A$ for all integers $n$; put $H_n=E_n-n\theta$ and
$P^r_j=E_{r+j}-E_r$. For positive reals $c_0,\dots,c_{K-1}$ put
$$
 V_r=\sum_{j<K}c_j\alpha^{P^r_j},\quad M^+=\max_rV_r,\quad M^-=\min_rV_r,\quad
 N_U=\sum_j c_j\alpha^{U_j},\quad N_L=\sum_j c_j\alpha^{L_j},
$$
$\pi^+_j=c_j\alpha^{U_j}/N_U$, $\pi^-_j=c_j\alpha^{L_j}/N_L$,
$\rho^+=M^+/N_U-1$ and $\rho^-=1-M^-/N_L$. At an $r$ with
$H_r=\min H$ (a *min-cut*) put $t_j=P^r_j-U_j$, and at an $r$ with
$H_r=\max H$ (a *max-cut*) put $s_j=L_j-P^r_j$, for $0\le j<K$. Then
$t,s\ge0$, and
$$
 \Theta^+=\sum_{j<K}(\alpha^{t_j}-1),\qquad
 \Theta^-=\sum_{j<K}(1-\alpha^{-s_j}),\qquad
 \sigma=\#\{j:s_j\ge1\}
$$
do not depend on the choice of the cuts.

**(i)** $\min_j\pi^+_j\,\Theta^+\le\sum_j\pi^+_j(\alpha^{t_j}-1)
\le\rho^+\le\max_j\pi^+_j\,\Theta^+$.

**(ii)** $\min_j\pi^-_j\,\Theta^-\le\sum_j\pi^-_j(1-\alpha^{-s_j})
\le\rho^-\le\max_j\pi^-_j\,\Theta^-$.

**(iii)** Let $c_j=\beta^{K-1-j}$, $\delta=A-K\log_\alpha\beta$ and
$$
 \kappa_-=\frac{\alpha^{-|\delta|}\ln\alpha}{(\alpha-1)K},\qquad
 \kappa_+=\frac{\alpha^{1+|\delta|}\ln\alpha}{(\alpha-1)K}.
$$
Every $\pi^+_j$ and every $\pi^-_j$ lies in $[\kappa_-,\kappa_+]$,
so $\kappa_-\Theta^\pm\le\rho^\pm\le\kappa_+\Theta^\pm$. Moreover
$K\min_j\pi^\pm_j\le\alpha^{1/k+2|\delta|}\ln\alpha/(\alpha-1)$ and
$K\max_j\pi^\pm_j\ge\alpha^{1-1/k-2|\delta|}\ln\alpha/(\alpha-1)$.

**(iv)** Let $\alpha=2$, $\beta=3$ and $c_j=3^{K-1-j}$ as in (iii),
every $e_j\ge1$ and $D=2^A-3^K>0$. Let $T(x)=x/2$ for even $x$ and
$(3x+1)/2$ for odd $x$ on the rationals with odd denominator, $x$
being odd when its numerator is. Put $x_r=V_r/D$ for $0\le r<K$ and
$x_K=x_0$. These are positive rationals, $T^A(x_0)=x_0$, the odd ones
among $T^i(x_0)$, $0\le i<A$, are $x_0,\dots,x_{K-1}$ in this order,
and $T$ takes $e_r$ halvings from $x_r$ to $x_{r+1}$, counting the one
in $(3x+1)/2$. The $x_r$ repeat exactly when $w$ is a power of a
shorter word. An odd $y_0>0$ with $T^A(y_0)=y_0$ whose odd ones among
$T^i(y_0)$, $0\le i<A$, are $y_0,\dots,y_{K-1}$ in this order, with
these halving counts, has $y_r=x_r$. The least element of the cycle of
$x_0$ is $x_{\min}=M^-/D$, and
$$
 x_{\min}\le\frac{N_L}{D}\Bigl(1-\frac{2^{-\delta}\ln2\,\Theta^-}{K}\Bigr)
 \le\frac{N_L}{D}\Bigl(1-\frac{2^{-1-\delta}\ln2\,\sigma}{K}\Bigr).
$$

**(v)** If in (iv) the $x_r$ are pairwise distinct integers and the
cycle is not $\{1,2\}$, then $\sigma\ge2$ and
$x_{\min}\le(N_L/D)(1-2^{-\delta}\ln2/K)$.

## What it says

The balanced value $N_U$ is the least possible largest rotation
value of a type, and $N_L$ the greatest possible smallest one. Clause
(i) says how much larger the largest value of an arbitrary word is.
Rotate the word to a min-cut, where its path lies on or above the
ceiling path $U$, and record the excess $t\ge0$. The relative excess
$\rho^+$ is then the exponential area $\Theta^+$ times a weight. At
the min-cut itself the excess is exactly the weighted sum in the
middle of (i), so that sum is a lower bound. Every other rotation is
bounded above by the same profile, rotated, so $\Theta^+$ times the
largest weight is an upper bound. Clause (ii) is the mirror statement
at a max-cut for the smallest value, with the deficit $s$ below the
floor path $L$. Each deficient prefix costs at most one weight
whatever its depth, so for the minimum the natural size is the number
$\sigma$ of deficient prefixes. Clauses (i) and (ii) use only that the
weights are positive.

For the geometric weights, clause (iii) puts every weight within
$\kappa_\pm$, which are of order $1/K$. So
$\rho^\pm$ is $\Theta^\pm/K$ up to factors between
$\alpha^{-|\delta|}\ln\alpha/(\alpha-1)$ and
$\alpha^{1+|\delta|}\ln\alpha/(\alpha-1)$. By Bernoulli's inequality
$\Theta^+\ge(\alpha-1)\sum_jt_j$, and $\Theta^-\ge(1-\alpha^{-1})\sigma$.
The last sentence of (iii) shows that the weight bounds themselves
cannot be improved when $\log_\alpha\beta$ is irrational, as for
$(2,3)$: along the types of its convergents, where $\delta\to0$ and
$k\to\infty$, the ratios $\min_j\pi^\pm_j/\kappa_-$ and
$\max_j\pi^\pm_j/\kappa_+$ tend to $1$. When $\log_\alpha\beta$ is
rational, small $|\delta|$ forces $\delta=0$ and a fixed $k$, and the
window is not approached in this way.

For $\alpha=2$, $\beta=3$ the rotation values are the numerators of
the odd points of the rational cycle of $T$ with the word as its
halving counts, and $N_L$ is the numerator written rho_minus in
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]],
with $(p,k)=(A,K)$. Clause (iv) gives every such cycle whose word is
not a rotation of the lower mechanical word $l$ (path $L$), that is
$\sigma\ge1$, a least element strictly below
$N_L/D$, by a relative amount at least $2^{-1-\delta}\ln2/K$. For a
positive integer cycle other than $\{1,2\}$ clause (v) doubles this,
since its word has support at least two. The integral points force
$A<2K$, so every letter of $l$ is 1 or 2, and a word of support one
is then a single unit carry of $l$. The proof shows that no positive
integer cycle other than $\{1,2\}$ whose odd points $x_r$ are
pairwise distinct has a rotation of $l$ or of such a carry as its
word.

## What it does not give

No cycle is excluded. Clause (v) moves the least element of a
hypothetical integer cycle below $N_L/D$ by a relative amount of
order $2^{-\delta}/K$. Away from the critical slope this is at most
types weaker than rounding $N_L/D$ down to an odd integer, which
L15011 (a) already allows; the comparison is made below. Clauses (i)
and (iii) give the largest odd element of the cycle a gap of the same
order above $N_U/D$ whenever $\Theta^+>0$. Nothing here bounds the
largest element of an integer cycle from above, so the two gaps do not
meet.

The law is informative only when $|\delta|$ is bounded. The window
$\kappa_+/\kappa_-=\alpha^{1+2|\delta|}$ grows exponentially in
$|\delta|$: for $(\alpha,\beta)=(2,3)$ at $A=2K$ one has
$\delta=(2-\log_23)K=0.415...K$, and at $A=3K$ one has
$\delta=1.415...K$. For a positive integer cycle of $T$, the
approximation form (iii) of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] gives
$\delta<K/(3x_{\min}\ln2)$, so the window is bounded when
$K/x_{\min}$ is bounded. This card gives no bound on $K/x_{\min}$.

The constants of the law for $\rho^\pm$ are not shown to be sharp;
only the weight bounds are, and those only when $\log_\alpha\beta$ is
irrational. No exact ordering of words by $\Theta^+$
follows: from the law alone, two words are ordered by their largest
rotation value only when their values of $\Theta^+$ differ by more
than the factor $\alpha^{1+2|\delta|}$.

Clauses (i)-(iii) use no integrality of the cycle points and hold
for every integer word, so they apply equally to the rational cycles
of $x\mapsto(mx+d)/2^e$ for odd $m\ge1$ and odd $d$, with $\beta=m$
and odd points $dV_r/D$ when $d/D>0$; the proof page carries the
argument of (iv) over. This includes $3x-1$ and $5x+1$, where
nontrivial integer cycles exist. Clause (v) does not transfer: the
cycle $\{5,7\}$ of $3x-1$ has the balanced word $(1,2)$, so
$\sigma=0$, and the cycle $\{1,3\}$ of $5x+1$ has word $(1,4)$ with
$\sigma=1$. The evidence computes both.

Clause (v) concerns cycles that are not known to exist, so no
instance of it can be tested. Nothing here bears on divergent orbits:
every statement concerns finite periodic words.

## What was on file and what is new

The minimization of the largest value, $M^+\ge N_U$ with equality
only on the balanced necklace, is on file at tier 0 for $(2,3)$ in
[[theory/models_computation/L9596_all_type_cycle_minimax/_index|L9596]],
[[theory/models_computation/L9691_mechanical_whole_height_minimax/_index|L9691]],
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]],
[[theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_index|L13130]]
and, for coprime types,
[[theory/g0_cycles/L11663_balanced_minimum_maximum/_index|L11663]],
and for $x\mapsto(mx+1)/2^a$ in
[[theory/g0_cycles/L2549_balanced_word_minimax/_index|L2549]]. The
other half, $M^-\le N_L$, is on file for $(2,3)$ too.
L12780 states it with equality only on the balanced necklace.
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011 (a) gives every binary word of length $A$ with $K$ ones a rotation whose numerator is at most $N_L$]],
for either sign of $2^A-3^K$. For positive words this is
$M^-\le N_L$, since a binary rotation of least numerator starts with
a one.
The section "Other exact first tests" of the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/window_obstructions|research page on aligned windows]]
proves, by rotating at a maximum of the discrepancy, that among the
words with letters $1+bk_i$, $k_i\ge0$, of fixed length and
fixed $\sum_ik_i$, the floor-coded word has the largest least cycle
value; for $b=1$ these are all positive words, and the
floor-coded word is $l$. The library's transcription of
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen and Hungerbühler (1997)]]
defines $M_{l,n}$ as the largest, over the binary words of length
$l$ with $n$ ones, of the least value of their counting function
over the rotations. Its Lemma 5 proves, by the same rotation, that
the word with ceiling increments attains $M_{l,n}$, and its
Corollary 1 writes $M_{l,n}$ as a sum, which is $N_L$ with
$(K,A)=(n,l)$ term by term. Lemma 5 does not state that only the
balanced necklace attains it. Two later papers restate or cite the
lemma. Theorem 4.7 of
[[../library/knight_2026_high_cycles/_index|Knight (2026)]] says that
$N_L/D$ is at least the smallest member of any cycle of type $(K,A)$,
at $A=\lceil K\log_23\rceil$. The proof sketch of Lemma 40 of
[[../library/lopez_stoll_2021_divergent_rational_orbits/_index|López and Stoll (2021)]]
cites the lemma as a max-min equality for every prefix of a Sturmian
word $1c_\alpha$, and states the companion min-max equality, for the
largest value, for prefixes of $0c_\alpha$. The first equality needs
a prefix that is the balanced word of its length and height: for
$1/2<\alpha<\ln2/\ln3$ the prefix $1101$ has value $23$, and the
max-min there is $19$. The three papers were read here in the
library's transcriptions, not in print, and the library records no
check of its own of the proofs of these results. Its card of
Halbeisen and Hungerbühler reports two outside examinations of that
paper. An outside erratum note lists nine slips, among them a strict
inequality in the proof of Lemma 5 that should be weak, and states
that none of them invalidates a theorem. An outside Lean development
is stated to verify every result the paper proves. The note's
corrections were not checked in this corpus, and the development was
not built or audited in it. Both halves, with their equality cases,
follow from (i) and (ii), since $\rho^\pm=0$ only when
$\Theta^\pm=0$. The identity
under the lower half of (i) is display (1) of L12780's proof for
$(2,3)$, and the term argument there gives its gap $\eta$ for
unbalanced words, which the middle sum of (i) reproduces. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/balanced_slack|research page on balanced height and full-divisor slack]]
restates that identity and computes the word $(2,2,1,2,1,2,1,2)$ of
type $(8,13)$, whose largest value is
$29407=N_U+\eta$ with $N_U=26815$ and $\eta=2592$; the evidence
checks that its excess at the min-cut is a single unit. The mass
evaluator (2) of
[[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120]],
taken at a max-cut, is the identity under the lower half of (ii) for
$(2,3)$. None of these gives the minimum a gap below $N_L/D$ that is
proportional to $N_L/D$.

For integer cycles, the setting of (v), a gap of another kind is on
file. L15011 (a) says that the least element is odd and at most
$\lfloor N_L/D\rfloor$, so it is at most the largest odd integer $q$
with $q\le N_L/D$. For $K\log_23<A<2K$, the range that (v) concerns,
this is already strict: by the numerator gcd of
[[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]],
$D$ divides $N_L$ only when $2^{A/g}-3^{K/g}=1$, that is, when $A=2K$.
Clause (v) gives more than $q$ exactly when its absolute gap
$(N_L/D)2^{-\delta}\ln2/K$ exceeds $N_L/D-q$, which lies between $0$
and $2$. Near the critical slope it does: the bound of (v) is
$21.3094...$ against $q=23$ at $(K,A)=(5,8)$, $852.6467...$ against
$867$ at $(41,65)$ and $71895.0068...$ against $72057$ at
$(306,485)$. Elsewhere it mostly does not: the bound of (v) is
$23.0059...$ against $23$ at $(10,16)$ and $8.2739...$ against $7$ at
$(8,13)$. Of the $32920$ types with $2\le K<400$ and
$K\log_23<A<2K$, clause (v) is the smaller bound at $150$. These are
$79$ of the $100$ types with $\delta<1/4$, among them every type with
$\delta<0.147$, and $71$ of the other $32820$, at which the absolute gap
is below $0.81$ and $N_L/D$ lies closer than that above an odd integer.

Two claims bound the least element through the same deficits.
[[theory/g0_cycles/L2983_fractional_position_depth_mass/_index|L2983 bounds an odd point of the cycle of any positive word with $D>0$ by sums over the depths $\lfloor tA/K\rfloor-E_t$]],
at any root. Rooted at a max-cut the depths are the $s_t$. With
$r_t=tA\bmod K$, its bounds for $K$ bins and for one bin give
$$
 x_{\min}<\frac{2^A}{3D}\sum_{t<K}2^{-r_t/K-s_t},\qquad
 x_{\min}<\frac{2^A(K-\Theta^-)}{3D}.
$$
[[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|L2976 has the second bound on coprime types when the depths at the least element are nonnegative]],
that is, when the least element sits at a max-cut. These bounds are
measured against $2^A/(3D)$, not against $N_L/D$. Since
$N_L=(2^{A-\delta}/3)\sum_t2^{-r_t/K+t\delta/K}$, the first right side
at $s=0$ is $N_L/D$ times a factor between $1$ and $2^\delta$. It
falls below $N_L/D$ only when the deficits outweigh that factor. Near
the critical slope they can, and the bound is then sometimes sharper
than (iv). Take the word whose only deficit is $s_m=1$ at the $m$
with $mA\equiv1\pmod K$. In units of $N_L/D$, the first bound above
is $0.9167...$ at $(K,A)=(5,8)$, $0.9893...$ at $(41,65)$ and
$0.9982...$ at $(306,485)$, against $0.9342...$, $0.9916...$ and
$0.9988...$ for the first bound of (iv). At $(8,13)$ it is
$1.0481...$, against $0.9653...$. The bounds of (iv) are below
$N_L/D$ at every type as soon as $\sigma\ge1$.

[[theory/g0_cycles/L2673_balance_shape_limits/_index|L2673]] goes the
other way: the discrepancy range of a positive rational cycle with
minimum $m$ and maximum $M$ is at most $\log_2(M/m)+K/(3m\ln2)$, so it
is small when both $M/m$ and $K/m$ are small.
[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636]] shows,
for $3^K<2^A<4^K$, that a primitive word with $\max x_i\le2\min x_i$
is mechanical.
[[theory/g0_cycles/L2436_top_clock_forcing_tail/_index|L2436]]
expands an odd point at a maximum of the floor discrepancy as a sum
with weights below $2/(3d)$, $d=D/2^A$, and the deficits as
exponents, and bounds the error of truncating it; it does not compare
the point with $N_L/D$.

The case $\sigma=0$ of (v), that no nontrivial positive integer cycle
has a balanced word, is on file in
[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|L8151]]
and in
[[theory/g0_cycles/L367_rc0_statement/_index|L367]].
[[theory/g0_cycles/L2971_balanced_profile_unit_exclusion/_index|L2971 is the case of coprime types, for the same path $L$]]:
there $\gcd(D,N_L)=1$, so an integer cycle has type $(K,A)=(1,2)$.
[[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]] gives
the conductor $|2^a-m^k|$ of every rotation of a balanced word, for
every odd $m\ge3$, coprime or not. For $3x+1$,
[[theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_index|L13130]]
states the same conductor on every type and that it exceeds 1 when
$\log_23<A/K<2$, which covers the noncoprime types in the range of
(v). The proof here settles the case $\sigma=0$ in a few lines,
without computing that conductor.

Most of the case $\sigma=1$ is on file. Once integral points force
every letter of $l$ to be 1 or 2, a word of support one is a single
unit carry of $l$ on the deficit side, and on coprime types L1064
excludes every such carry.
[[theory/g0_cycles/L372_area1_shell/_index|L372]] excludes every
single height defect of either sign at the convergent types of
$\log_23$ of level at least 3, from the type $(5,8)$ on.
[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (iii) excludes, at every coprime type with $4\le K<A<2K$, every total displacement of one or two units of the heights $L_n$]],
outside five formal lists at $(5,8)$ that have a zero letter; a
single unit carry of $l$ is a displacement of one unit. For the word
of an integer cycle as in (v), on a coprime type with $K\ge4$, it
gives more than (v) uses. The word is not balanced, since
$\sigma\ge2$, so $\sum_js_j\ge3$. With $\sigma\ge2$ this gives
$\Theta^-\ge5/4$, the value at the depths $1$ and $2$. The ceiling
path is a rotated floor path on coprime types, so $\sum_jt_j\ge3$
and $\Theta^+\ge3$ as well. Clause (v) is
stated uniformly over all types and is not the best on these. On
noncoprime types the carry is either an exchange of
two adjacent unequal letters, $(2,1)\to(1,2)$, or a carry on two
equal letters, $(2,2)\to(1,3)$. The exchange is excluded by
[[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_index|L8158]],
whose single-exchange case includes noncoprime mechanical bases, by
the second sentence of
[[theory/g1_tower/L10766_balanced_adjacent_transfer_obstruction/_index|L10766]],
which treats one transfer between adjacent distinct letters of a
repeated word $W^v$, $v\ge2$, at every odd multiplier, and by
[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_index|L14359]],
which forces $\gcd(A,K)=1$ for cycles obtained by disjoint adjacent
swaps of $12$ and $21$. The proof of L10766 is the block-factor
argument used here. A research sketch, not a claim card, the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|signed carry residuals page]],
excludes by a contraction argument one positive prefix carry inside
one copy of a noncoprime mechanical base $u^g$ with $A<2K$. That
carry raises one prefix of the floor path, to $L+1_m$; the carry
needed in (v) lowers one, to $L-1_m$, which the sketch does not
treat.

New here are the upper halves of (i) and (ii), the weight bounds (iii)
with their sharpness, and the statement for arbitrary real bases and
positive weights. In the lower half of (ii) and in (iv) and (v), what
is new is a gap proportional to $N_L$: it holds for every $\delta$ and
every rational cycle, is strict as soon as $\sigma\ge1$, and has a
constant that depends only on the type. For some words near the
critical slope a gap below $N_L/D$ already follows from L2983. For
integer cycles, (v) improves on the odd integer bound of L15011 (a)
only where its absolute gap exceeds the loss in rounding; in the range
computed above that is so at most of the types with $\delta<1/4$ and
at few others. Of the
exclusions behind $\sigma\ge2$ in (v), only the carry on two equal
letters of a noncoprime type is not in the statements above, and
L10766's block-factor argument covers it without change.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, the theory and research pages and the library cards
were searched for: exponential area, two-sided stability, relative
excess, stability law, excess profile, deficit profile, rho_plus,
rho_minus, minimax height, maximin, Delta(t), 2^t_j, 2^(t_j,
1-2^(-s, min-cut, max-cut, minimum-H rotation, subadditiv,
near-balanced, near-mechanical, least element, minimum is at most,
below the balanced, height gap, Hamming distance, carry distance,
adjacent exchange, adjacent transfer, adjacent swap, swap, repeated
word, repeated positive, unit carry, one carry, prefix carry,
noncoprime, deficit and support one. The ledger rows of the claims
whose statements name a floor or ceiling path or a mechanical word
were scanned. A second search, for largest least, least carry,
greatest smallest, smallest rotation, largest rotation,
floor-coded, maximizes the minimum, M_{l,n}, Lemma 5, rho_minus/D,
rho_-/D and N_L/D, covered the same places. The search found the
claims, L2976 and L2983 among them, the three research pages and the
three papers named above. It also found the transcription of a 2009
paper of López and Stoll, which identifies a value of theirs with
$M_{\ell,n}$ in a footnote. It found no two-sided bound of
$\rho^\pm$ by $\Theta^\pm$. Of the papers, Lemmas 4 and 5 and
Corollary 1 of Halbeisen and Hungerbühler, Theorem 4.7 of Knight and
the sketch of Lemma 40 of López and Stoll were read, in the
transcriptions only. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument on the proof
page from the definitions and the cited claim L1064. No review under
`docs/verification.md` is filed.

Clauses (i)-(iv) are self-contained. Clause (v) rests, for coprime
types, on the unreviewed tier-0 claim L1064 and, through it, on the
unreviewed tier-0 claim L1053.

**Dependency roles.**
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064 excludes one carry of a coprime mechanical word]]:
its statement, for $K\ge2$, $\gcd(A,K)=1$, $2^A>3^K$ and positive
letters, that $2^A-3^K$ divides the numerator of no rotation of the
lower mechanical word changed by $-1$ at letter $m-1$ and $+1$ at
letter $m$, gives $\sigma\ne1$ in (v) on coprime types, since a
support-one word of an integer cycle is such a word (proof, section
6). L1064 stands at tier 0. Its proof uses the tier-1
[[theory/g1_tower/L328_rhin87_effective_measure/_index|effective two-logarithm measure of L328]],
for $K\ge500$, and an exact finite computation over 305 coprime cells
for $K<500$. It also uses the unreviewed tier-0 claim
[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053, by which $D$ divides the norm of each normalized multiple of the word polynomial of an integral word on a coprime type]].
L328 consumes
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition (1987, p. 160), a lower bound for linear forms in 1, log 2 and log 3]],
as published; its proof is not re-derived in the corpus. L1064 and
L328 carry that qualification, and clause (v) inherits it on coprime
types.

## How to verify

Read the [proof](_proof.md). Check the subadditivity step that bounds
every rotation by the rotated profile, the two signs of $\delta$ in
(iii), the transport identity $2^{e_r}V_{r+1}=3V_r+D$ in (iv), and,
in (v), the bound $A<2K$ from the product of the transport identity
and that a support-one word is then the word L1064 treats. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15205_two_sided_rotation_stability/evidence/main.py
~~~

which takes one to two minutes; `--quick` takes a few seconds. The
[[theory/models_computation/L15205_two_sided_rotation_stability/evidence/_index|evidence page]]
says what it checks.

## Roadmap

Sharp constants for $\rho^\pm$ itself, as opposed to the weights,
are open. An exclusion of integer cycles of 3x+1 whose words have
support at most $m$ would give $\Theta^-\ge(m+1)/2$ and raise the gap
of (v) in proportion. An exclusion by area does not do this for the
least element, since $\Theta^-\le\sigma$ whatever the depths; an
exclusion of excess area at most $m$ would instead raise the gap of
the largest odd element above $N_U/D$ in proportion, through
$\Theta^+\ge\sum_jt_j$. On coprime types with $K\ge4$, L15014 (iii) is
such an exclusion with $m=2$. L8158 excludes, for $K\ge10^6$, words within
at most $\sqrt K/2$ adjacent exchanges of a mechanical word on
$\{1,2\}$; this measures distance by exchanges, and no bound on the
support follows from it here. A bound on the largest element of an
integer cycle above $N_U/D$ by a factor $1+O(1/K)$ would, with (i)
and (iii), bound $\Theta^+$ of the cycle's word when $\delta$ is
bounded; no route to such a bound is known here. The claim restricts
where the least and the largest elements of a hypothetical cycle can
lie, and does not bring
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the absence of nontrivial cycles of T]]
closer.
