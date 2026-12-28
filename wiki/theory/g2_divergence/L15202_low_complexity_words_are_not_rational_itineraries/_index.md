---
name: theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries
desc: |
  No rational of odd denominator, of either sign, has a parity word
  that is not eventually periodic and has liminf p(m)/m below
  1/(log_2 3 - 1) = 1.7095..., p(m) its number of factors of length
  m. Sturmian words of every slope and intercept are included. An
  explicit inequality in the height holds at every length. It gives
  no superlinear floor and holds equally for 3x-1.
tags: []
sources: []
id: L15202
statement: |
  Use the shortcut map T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd
  x on the rationals with odd denominator, the parity of x=r/q with q
  odd being the parity of r. Fix integers r and q>=1 with q odd, put
  x=r/q, let w_t be the parity of T^t(x) for t>=0, and let p_w(m)
  count the distinct factors of length m of w. Logarithms are binary
  and beta=log 3-1, so 1/beta=1.7095... . (a) If s>=0, v>=1, L>=0 and
  w_(s+i)=w_(s+v+i) for 0<=i<L, then either w_(t+v)=w_t for every
  t>=s, or L<1+beta(s+v)+log(|r|+q). (b) If w is not eventually
  periodic, then m<1+beta p_w(m)+log(|r|+q) for every m>=1. (c) Hence
  if an infinite binary word w is not eventually periodic and
  liminf_m p_w(m)/m<1/beta, no rational with odd denominator, of
  either sign, has parity word w. In particular no such rational has
  as its parity word a word with exactly m+1 factors of each length
  m, nor a mechanical word floor((t+1)alpha+rho)-floor(t alpha+rho)
  or ceil((t+1)alpha+rho)-ceil(t alpha+rho) (t>=0) with alpha in
  (0,1) irrational and rho real.
  [map: shortcut T on rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_proof|_proof]]: Follow the numerators of the orbit under 3x+q. Two equal
factors make the two numerators agree modulo a power of two,
while the numerators grow at most by the factor 3/2.

[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/evidence/_index|evidence/]]: Exact integer checks of the growth bound, the congruence of
repeated factors and clauses (a) and (b) on random signed
rationals, on small rationals that follow long mechanical
prefixes and on 3x-1 and 5x+1, with the two constants
bracketed and controls that show which parts are sharp.

***

**A word that is not eventually periodic, whose number of factors
of length $m$ is below $c\,m$ for some $c<1.7095...$ at infinitely
many $m$, is the parity word of no rational number, of either
sign.**

## Statement

Use $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$ on
the rationals with odd denominator. The parity of $x=r/q$, $q$ odd,
is the parity of $r$. Fix integers $r$ and $q\ge1$ with $q$ odd,
put $x=r/q$, and let $w_t$ be the parity of $T^t(x)$ for $t\ge0$.
Let $p_w(m)$ count the distinct factors of length $m$ of $w$.
Logarithms are binary and
$$
 \beta=\log 3-1,\qquad \frac1\beta=1.7095... .
$$

- **(a) Stammers.** If $s\ge0$, $v\ge1$, $L\ge0$ and
  $w_{s+i}=w_{s+v+i}$ for $0\le i<L$, then either $w_{t+v}=w_t$ for
  every $t\ge s$, or $L<1+\beta(s+v)+\log(|r|+q)$.

- **(b) Complexity.** If $w$ is not eventually periodic, then
  $m<1+\beta\,p_w(m)+\log(|r|+q)$ for every $m\ge1$.

- **(c) Low-complexity words.** If an infinite binary word $w$ is not
  eventually periodic and $\liminf_m p_w(m)/m<1/\beta$, then no
  rational with odd denominator, of either sign, has parity word $w$.
  In particular no such rational has as its parity word a word with
  exactly $m+1$ factors of each length $m$, or a mechanical word
  $\lfloor(t+1)\alpha+\rho\rfloor-\lfloor t\alpha+\rho\rfloor$ or
  $\lceil(t+1)\alpha+\rho\rceil-\lceil t\alpha+\rho\rceil$
  ($t\ge0$) with $\alpha\in(0,1)$ irrational and $\rho$ real.

## What it says

The rationals with odd denominator are the rational points of the
2-adic integers, and on them the 2-adic shortcut map is the map
above. So (c) says that the 2-adic integer whose parity word is $w$
is irrational. For a Sturmian word, at every slope and intercept,
this holds with no hypothesis on the slope.

Clause (b) is a height floor: a rational $r/q$ whose parity word is
not eventually periodic has $|r|+q>2^{m-1-\beta p_w(m)}$ at every
length $m$. Clause (a) is its form for one repetition $UVV'$ with
$|U|=s$, $|V|=v$ and $V'$ of length $L$ continuing the period of
$V$. The alternative in (a) is the case that $w$ is
$U V V V\cdots$, and it cannot be dropped: $x=-1$ has word
$1^\infty$, and $L=3$, $s=0$, $v=1$ breaks the inequality.

## What it does not give

- **No slope above $1/\beta$.** The floor $1/\beta=1.7095...$ is
  linear. Words of slope at least $1/\beta$, such as words with $2m$
  or $2m+1$ factors of each large length $m$, are not reached.
  [[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796(1)]]
  gives $p(m)/m\to\infty$ on every escaping positive orbit of odd
  denominator, and
  [[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_index|L15201(3)]]
  gives it for rationals of either sign. Both rest on the Subspace
  Theorem and give no effective bound. Beside them (b) is weaker in
  slope and gains only an explicit inequality with an elementary
  proof.
- **None of the targets.** For positive integers (b) gives back the
  known floor: a divergent orbit already has
  $\liminf p_w(m)/m\ge1/\beta$. So the claim excludes no divergent
  orbit that was still possible, and it does not advance
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] or
  its two cases
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
  Sturmian words have bounded runs, so they do not have the depths
  tending to infinity that L527 is about. Cycles have eventually
  periodic words, which (b) and (c) exclude by hypothesis, so nothing
  here concerns
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
- **No separation of $3x+1$ from $3x-1$.** The argument holds equally
  for $3x-1$, whose numerators follow $(3n-q)/2$ with the same growth
  and the same constant. Its cycles through 5 and through 17 have
  eventually periodic words.
- **Nothing for $5x+1$.** The same argument gives the slope
  $1/(\log 5-1)=0.7564...$ there. Every word that is not eventually
  periodic has $p_w(m)\ge m+1$, the standard one-sided form of the
  Morse–Hedlund bound, so the slope $0.7564...$ excludes nothing. The
  [[../library/morse_hedlund_1938_symbolic_dynamics/theorem_7_4|library page of their Theorem 7.4]]
  records the two-sided theorem and says that the one-sided form is
  not in that paper.
- **No upper bound and no transcendence.** Nothing here bounds the
  complexity of a rational's word from above, and (c) gives
  irrationality only.

## What was on file and what is new

The argument is that of Dubickas's Theorem 5, as its
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|library card]]
records it: equal blocks force divisibility of the difference of
two states by a power of two, the two states are distinct because
the orbit is unbounded, and the growth $x_k<(3/2)^k(x_0+1)$ bounds
the difference. The card records that theorem for positive integer
orbits tending to infinity, at claims-checked status with the proof
followed and not verified. Here the same steps run on the numerators
of a rational under $3x+q$, with $|n_t|+q$ in place of $x_t+1$. The
states may have either sign and may change sign, and they are
distinct because the word is not eventually periodic.

On file for positive orbits:

- [[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796(1)]]
  covers positive rationals of odd denominator, with a fixed
  denominator. If the word of such a rational is not eventually
  periodic, its numerators are distinct positive integers, so they
  tend to infinity, and L13796(1) gives $p(m)/m\to\infty$. A tail of
  a word has no more factors than the word, so the same holds for a
  negative start whose orbit becomes positive. For all these
  rationals (c) therefore already follows from L13796(1), which
  rests on the Subspace Theorem. L13796 does not treat orbits that
  stay negative.
- [[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558(a)]],
  at tier 0 and with no outside theorem, is an explicit repetition
  floor for positive rationals $p/q$ of odd denominator. Suppose $p/q$
  follows the first $N$ letters of $XYYY\cdots$, where $Y$ has
  $K\ge1$ letters 1 and $3^K>2^{|Y|}$. Comparison with the negative
  rational that follows all of $XYYY\cdots$ gives
  $\max(p,q)\ge2^N/(3^k(2^z+1))$, with $k$ letters 1 and $z$ letters
  0 in $XY$. In the terms of (a), $|X|=s$, $|Y|=v$, $N=s+v+L$ and
  $k+z=s+v$, so $L\le1+\beta k+\log\max(p,q)$. As $k\le s+v$, this
  implies the inequality of (a) for those rationals and periods, and
  it is usually sharper because it counts only the letters 1.
- L13558(b) finds, among the first $2n+1$ letters of a balanced word,
  two equal factors of length $n$ that start at some $i<j\le n+1$.
  Take a mechanical word, which is balanced, of irrational slope above
  $\log_3 2$. Its periods $j-i$ tend to infinity with $n$, since the
  slope is irrational, so their share of ones is above $\log_3 2$ for
  large $n$, and L13558(a) gives
  $\log\max(p,q)\ge n-1-\beta(n+1)$. This tends to infinity, so no
  positive rational has that parity word. The Sturmian part of (c)
  thus follows from L13558, without the Subspace Theorem, for
  positive rationals and slopes above $\log_3 2$. The card of L13558
  does not state this consequence.
- [[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|L13723(a)]]
  treats positive rationals whose word is coded by gaps $d+r_i$ with
  bounded $r_i$ and a gap word of at most $Cn$ factors of each length
  $n$. With no outside theorem it excludes a fixed rational once $d$
  is large enough for $C$ and the bound on $r_i$.
- [[theory/g2_divergence/L4717_orbit_factor_complexity/_index|L4717]]
  gives the inequality of (b) for divergent positive integer orbits,
  without the leading 1. The
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape-time lead]]
  (Theorem A, Corollary A1) has the same floor for positive integer
  orbits with distinct values, as a candidate.
  [[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544(c)]]
  proves the bracket $1.7095<1/\beta<1.7096$ and quotes a floor of
  slope 1.7095 in the part it leaves open.
- Two unreviewed research leads at tier 0 have further relatives of
  (a) for positive integers. The
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition-length lead]]
  shows that $j$ consecutive copies of a block of length $L$ read
  from time $k$ force $2^{L(j-1)}\mid x_{k+L}-x_k$. So either
  $x_{k+L}=x_k$ or $L(j-1)\le\log\max(x_k,x_{k+L})$. The
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision-face lead]]
  (Proposition F) bounds any two equal factors in the same way, for
  words written in runs of two or three odd steps with one even step
  between them.
- [[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546(ii)]]
  takes a fixed positive integer start with
  $\liminf(\ln x_i)/i>0$ and the first position $b(n)$ at which a
  factor of length $n$ repeats an earlier one. It gives
  $\liminf b(n)/n\ge\ln2/\ln(3/2)=1/\beta$ and further relations
  between lengths, assuming the Subspace Theorem.
- [[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623(c)]]
  refines the floor by the upper odd density for divergent positive
  orbits.
- [[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]
  excludes balanced parity words for divergent positive integer
  orbits, and its Proposition U is a repetition law for positive
  orbits.
- [[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151(3)]]
  gives superlinear complexity for positive integers, through the
  Subspace Theorem.
- The same divisibility and growth argument, with a count of factors,
  is on file for increasing sequences of positive integers under other
  recurrences. In a first group both letters have the same multiplier.
  [[theory/g2_divergence/L10302_fixed_source_code_height/_index|L10302]]
  gives an explicit complexity inequality for $qg'=pg+c+e$,
  $e\in\{0,1\}$, and
  [[theory/g2_divergence/L11095_ordinary_repetition_complexity/_index|L11095]]
  gives the linear floor for $by'=ay+Me$ with $b$ a power of 2.
  [[theory/models_computation/annular_gluing/L12832_native_repeat_clock/_index|L12832]]
  gives an explicit inequality for $Qy'=Py+(P-Q)e$ with coprime
  $P>Q\ge2$.
  [[theory/g2_divergence/L9349_ge_repetition_index_bound/_index|L9349]],
  [[theory/g2_divergence/native_remainder/L9161_binary_repetition_price/_index|L9161]],
  [[theory/models_computation/source_elimination/L10015_binary_block_repetition/_index|L10015]]
  and
  [[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020]]
  give the floor at the multiplier $243/128$. The words of this group
  are not parity words of $T$, whose two letters have different
  multipliers. In a second group the multiplier depends on the letter,
  as it does for $T$.
  [[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_index|L5179]]
  has the closest form: for branches $(3^kZ+16679\cdot2^k)/2^{k+11}$
  with $19\le k\le K$ it gives an explicit inequality for two equal
  factors and
  $\log(Z_0+100)>30n-g_K\,p(n)$, $g_K=K\log3-K-11$.
  [[theory/g2_divergence/L9391_integer_return_code_complexity/_index|L9391]]
  gives an explicit inequality for two equal factors and a linear
  floor for two branches of multipliers $3^{12}/2^{19}$ and
  $3^{13}/2^{20}$. In both, every branch increases the state, and the
  letters name return branches and not single parities.

On file for rationals of either sign, the claims nearest to this one:

- L15201(3) gives $p(m)/m\to\infty$ for every rational of odd
  denominator whose orbit is not eventually periodic, which by
  Sections 1 and 4 of the proof means that its word is not. So (c)
  already follows from L15201(3), including for orbits that stay
  negative, under the Subspace Theorem and with no effective bound.
  The present claim gives the linear floor with an explicit
  inequality and no outside theorem.
- [[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797(b)]],
  at tier 1, is an explicit inequality of the kind of (a) for another
  series. If $\sum_j a_j(128/243)^j$ with $a_j=\pm1$ has the
  rational 2-adic value $u/v$, of either sign, then a right-maximal
  run of length $R$ on which $a_{i+k}=\sigma a_i$, $\sigma=\pm1$,
  starting at $i_0$, has
  $7R-(i_0+k)\log(243/128)<\log(|u|+\tfrac{243}{115}|v|)$. The
  $a_j$ are coefficients of that series and not parities under $T$.
- [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]],
  at tier 1 and through the Subspace Theorem, treats parity words
  with infinitely many runs of both letters. If the $k$th run of ones
  starts at $r_k$ and the seed is rational, then
  $\limsup_k r_{k+J}/r_k\le\log3$ for every fixed $J$. It excludes
  words whose runs grow fast and says nothing about words with
  bounded runs, such as Sturmian words.
- [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]],
  at tier 1 and through the Subspace Theorem, sharpens this. In the
  same words let $d_k$ be the length of the $k$th run of ones, and let
  $B_k$ be its symbolic height at $r_k$, which it takes to tend to
  infinity. If the seed is rational, then
  $\limsup_k(r_{k+J}-r_k+d_{k+J})/B_k\le1$ for every fixed $J$.
- [[theory/models_computation/L7950_subrecord_word_complexity/_index|L7950]]
  covers $3x-1$ on positive integers, that is $T$ on negative ones,
  as well as $3x+1$. A segment of $m$ steps that stays below its
  endpoint $y\ge2$ has $m\le q+p_w(q)-1$ whenever $q\le m$ and
  $2^q\ge y$, with the factors counted inside the segment. The bound
  uses the endpoint and not the height of the start.
- L13623(a,b) exclude such rationals for the block words of a
  prefix-free expanding two-block pair that are not eventually
  periodic and that stammer enough, or whose block complexity slope
  is below $L_{\min}/g_{\max}$ in its notation.
  [[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|L13625(b)]]
  excludes such rationals for words over three such block pairs whose
  block choices come from sequences with a Mahler equation of order
  one.
- [[theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_index|L8997]]
  has the comparison of L13558(a) for a positive integer that follows
  $UV^r$, $r\ge2$. Its proof runs it on the numerators of a rational
  of either sign, with the alternative $UVVV\cdots$, to show that one
  coding of the Thue–Morse word has an irrational seed.
- Further claims exclude rational seeds for single explicit words by
  other methods, among them
  [[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822]]
  (tier 1) and
  [[theory/models_computation/pair_trace/L6052_square_defect_irrationality/_index|L6052]].
- [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593(b)]],
  [[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594(a)]]
  and
  [[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]]
  exclude such rationals for two-block words in which one block
  occurs at quadratic positions or with long gaps, L13624 through the
  Subspace Theorem.
- [[theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows/_index|L14436(1),(2)]]
  bound the least height of a signed rational that follows a prefix
  of a lower mechanical word of slope $\log_3 2$. The bound tends to
  infinity with the prefix, which excludes that one slope, though the
  card does not state the consequence. Its proof already compares
  signed numerators over one denominator: equal factors of length $n$
  make them congruent modulo $2^n$, and the count of at most $n+1$
  factors then bounds the height. Its growth bound,
  $|P_t|\le(3+t)H$ for the numerators $P_t$ at height $H$, is special
  to the slope $\log_3 2$.
- [[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560(c)]]
  counts the common first letters of two rationals by a 2-adic
  valuation, which is the comparison behind L13558(a).

In research,
[[research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/_index|the sub-kappa stratum lead]]
states as a candidate that a word with the divergence property DIV*
and slope below $1/\beta$ has a seed that is not a nonnegative
integer.
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|The conjugacy dictionary]]
places the question whether a rational seed must have an eventually
periodic word as the open half of the Periodicity Conjecture, with
density floors and cycle exclusions as the only published partial
results it records.

[[research/spine_potential/g1_tower_kill_l527/leads/sturmian_conjugacy_transcendence/_index|The Sturmian transcendence lead]]
overlaps the Sturmian part of (c). It records a density floor that
excludes rational seeds for Sturmian words of slope below
$\log_3 2$; an unrefereed note, read there, that claims
transcendence for the characteristic word, its two one-letter
extensions and all their shifts at slopes below
$(3+\sqrt5)/(4\log3)=0.8258...$; and three unrefereed notes, not
read there or here, that claim irrationality on every Sturmian word.
Clause (c) gives irrationality only, but at every slope and intercept
and with a proof on file.

The
[[../library/lopez_stoll_2009_sturmian_conjugacy/_index|López–Stoll card]]
records, from the text layer, that the abstract calls it unknown
whether a parity vector that is not eventually periodic can have an
eventually periodic image. An eventually periodic image is a rational
of odd denominator, so (c) shows that no such parity vector of
complexity slope below $1/\beta$ has one. Under the Subspace Theorem
L15201(3) extends this to every such vector with finite
$\liminf p(m)/m$. The question stays open for the other words.

New here are:

- the inequality (a) for every rational of odd denominator, of either
  sign, and every repetition, in terms of $s+v$ and $|r|+q$ alone.
  L13558(a) already implies it for positive rationals when the period
  has $3^K>2^v$, $K$ its number of letters 1. The cases added are the
  rationals that are not positive and the periods with $3^K<2^v$;
- the inequality (b) for every such rational and every length;
- a proof of (c), for every word it covers, that uses no outside
  theorem. It includes the orbits that stay negative, which L13796
  does not treat and L15201 treats only under the Subspace Theorem.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library
cards were searched for 1.7095, 1/(log_2 3 - 1), Sturmian,
mechanical word, factor complexity, complexity slope, liminf p,
odd denominator, Q_odd, rational seed, rational follower, aperiodic,
repeated block, equal factors, stammer, repetition, X Y Y Y, balanced
word, height floor, irrational seed, negative start, Periodicity
Conjecture and Dubickas, and the statements found that bear on the
claim were read. No search of the outside literature was made beyond
the library cards.

## Standing

Proved at tier 0. The card's author derived the argument, which is
Dubickas's repetition argument run on numerators. No review under
`docs/verification.md` is filed.

**Dependency roles.** None. The proof is self-contained: it derives
the congruence of repeated factors, the growth bound and the
complexity of mechanical words on the proof page. The claims and
library pages above are comparisons only.

## How to verify

Read the [proof](_proof.md). Check that the growth step on an odd
step uses only $|3n+q|\le3|n|+q$, so that it holds for negative
numerators and across a change of sign, and check in Section 4 that
the alternative in (a) is exactly the case of equal numerators. Then,
from the repository root, run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/evidence/main.py
```

which takes up to about three minutes on a loaded machine, or a few
seconds with `--quick`. The [evidence page](evidence/_index.md) says
what it checks.

## Roadmap

The claim is closed. An elementary or effective proof of a slope above
$1/\beta$, for rationals of either sign, would improve it. A slope
above 2 would reach the codings of irrational rotations by intervals
whose two endpoints lie in different orbits of the rotation, which
have $2m$ factors of each large length $m$. L346 (Proposition J7) and
the sub-kappa lead treat those codings only for divergent positive
orbits and only in restricted ranges of the drift.
