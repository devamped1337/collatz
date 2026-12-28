---
name: theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift
desc: |
  For all positive integers k outside a set of density zero, L(0,k) is
  asymptotic to sqrt(log_2 k/(gamma pi)), half of the steps before
  collapse are moves, and the chance of no agreement by date m follows
  an arcsine law. The proof uses no Subspace Theorem and gives
  no rate for the exceptional set common to all three conclusions.
tags: []
sources: []
id: L14667
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, let J_j count the odd inputs
  before step j and let gamma=1-(log_2 3)/2. For an integer
  k>=1 take u with independent fair binary digits, let
  sigma_k be the first j with T^j u=T^j(u+k) and
  J_j(u)=J_j(u+k), infinity if none, and let L(0,k) be the
  constant of L14311 for the pair u, u+k. Let chi_k and M_k
  be the collapse date and the number of moves before it, as
  in L14664 for this pair. There is a set K of positive
  integers of natural density one such that, as k tends to
  infinity in K:
  (a) gamma chi_k/log_2 k and 2 gamma M_k/log_2 k tend to 1
  in probability;
  (b) L(0,k)/sqrt(log_2 k/(gamma pi)) tends to 1;
  (c) the supremum over integers m>=1 of the absolute
  difference between Pr(sigma_k>m) and
  (2/pi) arcsin sqrt(min(1,log_2 k/(gamma m))) tends to 0.
  Moreover:
  (d) the mean of L(0,k) over 1<=k<=X is asymptotic to
  sqrt(log_2 X/(gamma pi)) as X tends to infinity;
  (e) for every epsilon in (0,1) and all real rho above some
  rho_epsilon at least 2^((1-epsilon) gamma pi rho^2)
  integers k have L(0,k)<=rho, with L(0,0)=0 and
  L(0,-k)=L(0,k).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14311, L14558, L14664, L14665]
created: 2026-12-24T10:35:38Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_proof|_proof]]: Restart steps make the odd counts of one start close to
sums of fair bits. Two starts in separate cells are
independent, so the squared increments of the count gap
give the number of moves. A sandwich at the collapse date
gives the constant.

[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence/_index|evidence/]]: Exact enumeration checks the independence of two starts in
their cells, the block sums that count the moves, and the
lower bound for the intercept. Seeded runs for random shifts
are printed and not checked. No limit is tested.

***

**For almost every shift $k$ the constant $L(0,k)$ is asymptotic
to $\sqrt{\log_2k/(\gamma\pi)}$, by a proof on fair digits that does
not use the Subspace Theorem.**

## Statement

On the integers and on $\mathbb Z_2$ let $T(2x)=x$,
$T(2x+1)=3x+2$, let $J_j(x)$ count the odd inputs $T^ix$ for
$0\le i<j$, and put $\gamma=1-\tfrac12\log_23$. For an integer
$k\ge1$ take $u$ with independent fair binary digits. Let
$$
 \sigma_k=\inf\{j\ge0:\ T^ju=T^j(u+k),\ J_j(u)=J_j(u+k)\},
$$
with value $\infty$ if the set is empty, and let $L(0,k)$ be the
constant of L14311 for the pair $u,\ u+k$. Let $\chi_k$ be the
collapse date of this pair and $M_k$ the number of moves before it,
as defined in
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]].
There is a set $\mathcal K$ of positive integers of natural density
one such that, as $k\to\infty$ in $\mathcal K$:

* **(a)** $\gamma\chi_k/\log_2k\to1$ and $2\gamma M_k/\log_2k\to1$
  in probability;
* **(b)** $L(0,k)\sim\sqrt{\log_2k/(\gamma\pi)}$;
* **(c)** $\displaystyle\sup_{m\ge1}\Bigl|\Pr(\sigma_k>m)
   -\frac2\pi\arcsin\sqrt{\min\Bigl(1,\frac{\log_2k}{\gamma m}\Bigr)}\Bigr|
   \to0$.

Moreover:

* **(d)** $\dfrac1X\sum_{1\le k\le X}L(0,k)
   \sim\sqrt{\dfrac{\log_2X}{\gamma\pi}}$ as $X\to\infty$;
* **(e)** for every $0<\epsilon<1$ and every real $\rho$ above some
  $\rho_\epsilon$ at least $2^{(1-\epsilon)\gamma\pi\rho^2}$ integers
  $k$ have $L(0,k)\le\rho$, where $L(0,0)=0$ and
  $L(0,-k)=L(0,k)$.

## What it says

The intercept of the pair $u,\ u+k$ starts at $k$. In the
comparison chain the multiplier has expected binary logarithm
$-\gamma$. This gives the time scale $\log_2 k/\gamma$ for
collapse. By (a) the two parities differ at about half of
these steps when $k$ is typical. The count gap is then the position
of a simple walk after about $\log_2k/(2\gamma)$ steps, and its mean
absolute value is the main term of (b).

In the metric of L14558, $L(0,k)$ is the distance from the identity
to the shift by $k$. By (e) the ball of radius $\rho$ contains at
least $2^{(1-\epsilon)\gamma\pi\rho^2}$ shifts. By (b) the shifts in
this ball have proportion $o(1)$ among $1\le k\le X$ when
$X\ge2^{(1+\epsilon)\gamma\pi\rho^2}$ and $\rho\to\infty$.

Clause (c) describes the finite-time law. For every fixed
$\epsilon>0$ the chance that a typical pair agrees before
$(1-\epsilon)\log_2k/\gamma$ steps tends to $0$. At the date
$m=\log_2k/(\gamma\vartheta)$ with $0<\vartheta<1$ the chance that
the pair has not agreed tends to $\frac2\pi\arcsin\sqrt\vartheta$.
For large $m$ this matches the tail $2L(0,k)/\sqrt{\pi m}$ of
L14558 (c).
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401 counts the starts that never agree with their shift]]
when $\log k=o(\log X)$. With (b) it gives, for
$k\in\mathcal K$ and $k\to\infty$, that the proportion of $x\le X$
for which $x$ and $x+k$ never agree in site and odd count together
is asymptotic to $\frac2\pi\sqrt{\log k/\log X}$. The count in
L14401 and this deduction do not use the Subspace Theorem.

## What it does not give

* No joint rate. The proof gives no explicit set $\mathcal K$
  for (a)–(c) and only density zero for its complement.
  [[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_index|L14666]]
  bounds the exceptional set for a smaller leading factor.
* The proof does not settle (b) for $3^r$ or $2^r+1$. For $k=2^r$
  no move happens in the first $r$ steps. The bound of
  [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
  with $\log_2 k-\gamma v_2(k)=(1-\gamma)r$ gives
  $\limsup_{r\to\infty}L(0,2^r)/\sqrt{r/(\pi\gamma)}\le\sqrt{1-\gamma}<1$,
  so (b) fails on powers of two.
* No bounded error in (b). The mean gap at the collapse date is close
  to the main term in seeded runs, but $L(0,k)$ also contains the
  departures from a tie after that date. Their mean number is bounded
  and not small, so $L(0,k)$ itself is well above the main term at
  small $k$.
* Nothing about which orbits reach 1. The digits are fair, and
  replacing $x$ by $-x$ gives the same constants for the map $3x-1$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
(b) states that $L(0,k)/\sqrt{\log_2K}\to1/\sqrt{\pi\gamma}$ in mean
square for $k$ uniform on $1,\ldots,K$. It is the theorem **A typical
shift**, `pair_typical_shift` in
`paper/parts/p02_two_starts/pair_law.tex`. Its proof assumes the
finite-place rational Subspace Theorem: it reads the constants from
the mean square change of a mark of positive variance under a shift,
through L14136 and the label law of L14401. Since
$\log_2k\sim\log_2K$ for all but $o(K)$ of the $k\le K$, the mean
square limit gives the convergence in (b) outside a set of density
zero, the mean (d) and the count (e). So under the Subspace Theorem
clauses (b), (d) and (e) are on file in L14560 (b), and the leading
constant $1/\sqrt{\gamma\pi}$ is not new. L14560 (a) is an arcsine
law for the mean square change of a mark at a typical shift, also
under that theorem. L14136 and the theorem **Leading digits**,
`thm_arcsine_leading_digits` in
`paper/parts/p02_two_starts/erased_digits.tex`, contain the arcsine
law for marks when a proportion of the binary digits of a random
integer is redrawn.

The
[[research/basin_section_rigidity/kernel_geometry|average over shifts]]
shows without the Subspace Theorem that the mean of $L(0,k)$ over
$k\le X$ has order $\sqrt{\log X}$. The upper bound of this order
is the theorem `pair_absolute_gap` in
`paper/parts/p02_two_starts/pair_law.tex`. Neither gives an
asymptotic formula. The lemma **Moves before a small gap**,
`two_paths_common_bits_clock`, gives the rate $\tfrac12$ of moves
for every pair whose normalized intercept is at most polynomial in
the length of the run, as long as the count gap stays large. Here
the intercept is exponential in that length.

What this claim adds:

* Clauses (b), (d) and (e) without the Subspace Theorem. The proof
  uses fair digits, the restart lemma for one track and L14664. No
  mark and no label law enters.
* Clause (a): the collapse date and the number of moves before it,
  to first order, for a typical single shift. No page on file holds
  either.
* Clause (c): the law of the date of first agreement on fair digits
  for a typical single shift, uniformly in the date. L14560 (a) and
  (c) concern integers through $X$ and, in (c), only the range
  $\log K=o(\log X)$.

The date of first agreement also occurs in the proof of
[[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]],
the lemma **Different initial gaps**, `ph_fair_mixed` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
There the parities of $x$ are independent and odd with probability
$\tfrac34$, the other start is $2^ax+h$, and its path is read $a$
steps later. The chance that the two paths agree at some date but not
by the date $t$ is at most $Ce^{Ca-ct}$. For $a=0$ this decay is
exponential and holds for every shift $h$. On fair digits the chance
of no agreement by the date $m$ has order $m^{-1/2}$ for a fixed
shift, and neither estimate gives the other.

In fact (b) gives both L14560 (b) and (c) without the Subspace
Theorem. For $k$ uniform on $1,\ldots,K$, clause (b) here and
$\log k/\log K\to1$ in probability give the limit in L14560 (b)
in probability. The ratio $L(0,k)/\sqrt{\log_2K}$ is bounded by
L14665 (b), so the convergence holds in mean square. When
$\log K=o(\log X)$ the normalized proportion in L14560 (c) is
$$
 (1+o(1))\sqrt{\gamma\pi}\,L(0,k)/\sqrt{\log_2 K}
$$
uniformly for $1\le k\le K$ by L14401. It therefore tends to one
in mean square. The conclusion for marks in L14560 (a) still uses
the Subspace Theorem.

**The search behind "new".** On 2026-12-24 the ledger, the theory
and research pages, the library cards and the manuscript were
searched for the notations $L(0,k)$, $L(0,1)$, $L_{0,k}$ and $b(p)$,
for typical shift, almost every shift, almost all shifts, density
one, average over shifts, rate of moves, moves before, collapse
date, normalized intercept, the products $\pi\gamma$ and $\gamma\pi$
written in words and in TeX, and for arcsine, clock, mean square and
typical size on the pages that speak of coalescence. The search found
L14560 and the manuscript theorem named above, and no page that
proves (b), (d) or (e) without the Subspace Theorem or that holds (a)
or (c). No literature search was made.

## Standing

Proved, tier 0. No verification record is filed, and no reading
named below is a review under the verification rules.

**Origin and readers.** The statement and its argument come from a
working text written by a language model, Claude Opus. A second
reader, a separate session that started without the writer's context
and was charged to refute the text, read it. The card's author,
another separate session, took no part in the working text or in its
check and derived the [proof](_proof.md) for this card. A further
separate session, also without earlier context, rederived each step
of that proof and ran the evidence program before the card was filed.
All of them are Claude Opus (versions 5.5 and 5.6). Every reader is a
language model in its own context, and none is a human reader. The
writer, the readers and the card's author are one model family in
separate contexts.

**Derived and read.** The card's author derived the eight sections
of the proof from the inputs named next. The reader of the card's
proof checked the hypotheses of `tracks_restart` along the generated
histories and read the proofs of `tracks_restart` and
`tracks_erasing_residue`. The digit estimate `eng_digit_lemma` (b)
was read in its statement only and is not derived here. All of (a)
to (e) rest on it. L14664, L14665 and L14666 do not use it.

**Manuscript lemmas.** The rate of moves in (a) rests on the lemma
**One restart step**, `tracks_restart` in
`paper/parts/p02_two_starts/pair_law.tex`, in its form for a single
track. That lemma rests on **Erasing a ternary class**,
`tracks_erasing_residue` in the same file, and through it on part
(b) of the digit lemma, `eng_digit_lemma` in
`paper/parts/p07_machinery/ternary_digits.tex`. Part (b) is proved
in `paper/parts/p07_machinery/two_paths_common_bits.tex` through
`lem_two_track_digit_round`. It says that one more ternary digit of
the offset of a random parity word is nearly uniform given the lower
digits and the odd count. Only its case of two equal tracks is used.
The proof here takes this estimate as stated. The proof also uses
`eng_pair_chain`, directly and through L14664, the theorem
`pair_absolute_gap` through L14664, and the arctangent formula of
`lem_reflection_zeros` (iii) in (c).

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]]
supplies the collapse date with its upper tail, the walk of the
moves, and $L(0,k)=\mathbb E|S_M|+O(1)$.
[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665]]
(b) bounds $L(0,k)$ for the exceptional shifts in the mean (d).
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
supplies the error-function limit after the collapse date, used in
(c) only.
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
supplies the constant on fair digits and the restart of a pair at a
date.
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
supplies the symmetry $L(0,-k)=L(0,k)$ used in (e). All these inputs
are at tier 0.

No published theorem beyond textbook probability is used. None of
the inputs above uses the Subspace Theorem in the parts consumed
here.

## How to verify

In the [proof](_proof.md) check the hypothesis of `tracks_restart`
along the generated histories, and that each test reads its first
count more than $s$ dates after the restart. Check that the two
starts are independent once their cells are fixed, that Section 3 holds
for each single shift, and the loss of a factor three at each
departure from a tie in Section 4. The
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence/_index|evidence program]]
checks the finite identities of Sections 2 to 4. It cannot test the
digit estimate or a limit.

## Roadmap

For fixed $0<v<1$, L15406 counts $X^{v^2+o(1)}$ shifts
$1\le k\le X$ with $L(0,k)\le v\sqrt{\log_2 X/(\gamma\pi)}$.
The same upper bound holds with $\log_2 k$ in the threshold.
The pointwise upper estimate of L15406 leaves only finitely
many $k$ with $L(0,k)\ge v^{-1}\sqrt{\log_2 k/(\gamma\pi)}$.

Find the leading term when $v_2(k)$ is a fixed share of
$\log_2k$. L15406 gives the upper bound with height
$\log_2k-\gamma v_2(k)$ in place of $\log_2k$. Decide whether
$L(0,k)=\sqrt{\log_2k/(\gamma\pi)}+O(1)$ for almost every $k$.
