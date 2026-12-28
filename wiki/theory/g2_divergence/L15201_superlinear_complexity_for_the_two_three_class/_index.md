---
name: theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class
desc: |
  Assuming the finite-place Subspace Theorem, every integer history
  with distinct states of a map with branches (3^alpha x+c)/2^l,
  alpha<=l, has p(m)/m -> infinity. States may be signed and branches
  may overlap. This covers negative T-orbits, 3x-1, every 3x+k,
  ceil(3x/2) and block languages that are not codes. It rests on the
  tier 0 integral sum lemma of L13796, holds equally for 3x-1, gives
  no rate and excludes no cycle.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
id: L15201
statement: |
  Assume the finite-place rational Subspace Theorem. A system of the
  (2,3)-class is a finite alphabet with integers l_e>=1,
  0<=alpha_e<=l_e and c_e for each letter e. The branch of e is
  x -> (3^alpha_e x+c_e)/2^l_e on the integers x for which 2^l_e
  divides 3^alpha_e x+c_e. An integer history is an infinite word
  w=w_0 w_1 ... with integers x_0,x_1,... such that each x_t lies in
  the class of w_t and x_(t+1) is its image under that branch. The
  classes may overlap, so the states need not determine the letters.
  Write p_w(m) for the number of distinct length-m factors of w.
  (1) If the states of an integer history are pairwise distinct, then
  p_w(m)/m tends to infinity.
  (2) Suppose the classes are pairwise disjoint. Let x_0,x_1,... be
  rationals with odd denominators and w a word with
  x_(t+1)=(3^alpha_e x_t+c_e)/2^l_e for e=w_t at every t. Then w is
  eventually periodic or p_w(m)/m tends to infinity.
  (3) For odd k let T_k(x)=x/2 for even x and (3x+k)/2 for odd x on
  the rationals with odd denominator, the parity being that of the
  numerator. T_1 is the shortcut map T and T_(-1) is the map 3x-1.
  For every such rational of either sign whose T_k-orbit is not
  eventually periodic, the parity word has p(m)/m -> infinity.
  (4) For every integer x_0 other than 0 and -1, the parity word of
  x_(n+1)=ceil(3x_n/2) has p(m)/m -> infinity.
  (5) Let K be a finite set of nonempty binary words, not necessarily
  a code. Let c=c_0 c_1 ... be a word over K whose concatenation is
  the T-parity word of a rational with odd denominator (including
  an integer) whose T-orbit is not eventually periodic. Then
  p_c(k)/k -> infinity.
  (6) No integer history with pairwise distinct states of a system of
  the (2,3)-class has a Sturmian word, with p(m)=m+1, or a word that
  is b-automatic for some base b>=2, that is, whose letter at n is the
  output of a finite automaton on the base-b digits of n, read most
  significant first.
  [map: (2,3)-class, including shortcut T, 3x-1, 3x+k and ceil(3x/2)]
status: proved
tier: 0
depends_on:
  - L13796
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_proof|_proof]]: Write the state at time t as a bounded sum of fixed
  generators, one per distinct arc of a compressed graph of words.
  The integral sum lemma of L13796 then gives a recent time with a
  small state, and a maximization handles signed states.

[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/evidence/_index|evidence/]]: Exact checks of the finite steps of the proof on segments of
histories of seven systems: piece identities, arc generators, the
maximization over s', repeats, the graph of words with x_t rebuilt
from one generator per arc, laps and the corollary reductions.
No check reaches the limit or the integral sum lemma.

***

**Assuming the finite-place Subspace Theorem, every integer history
with pairwise distinct states of a map with branches
$x\mapsto(3^\alpha x+c)/2^\ell$, $0\le\alpha\le\ell$, has
superlinear word complexity. L13796 proves this for positive orbits of
the shortcut map.**

## Statement

Assume the finite-place rational Subspace Theorem. A system of the
$(2,3)$-class is a finite alphabet with integers $\ell_e\ge1$,
$0\le\alpha_e\le\ell_e$ and $c_e$ for each letter $e$. The branch of
$e$ is
$$
 f_e(x)=\frac{3^{\alpha_e}x+c_e}{2^{\ell_e}}
$$
on the integers $x$ with $2^{\ell_e}\mid 3^{\alpha_e}x+c_e$, its
class. An integer history is an infinite word $w=w_0w_1\cdots$ with
integers $x_0,x_1,\ldots$ such that each $x_t$ lies in the class of
$w_t$ and $x_{t+1}=f_{w_t}(x_t)$. The classes may overlap, so the
states need not determine the letters. Write $p_w(m)$ for the number
of distinct factors of length $m$ of $w$.

1. If the states of an integer history are pairwise distinct, then
   $p_w(m)/m\to\infty$.
2. Suppose the classes are pairwise disjoint. Let $x_0,x_1,\ldots$ be
   rationals with odd denominators and $w$ a word with
   $x_{t+1}=(3^{\alpha_e}x_t+c_e)/2^{\ell_e}$ for $e=w_t$ at every $t$.
   Then $w$ is eventually periodic or $p_w(m)/m\to\infty$.
3. For odd $k$ let $T_k(x)=x/2$ for even $x$ and $(3x+k)/2$ for odd
   $x$, on the rationals with odd denominator, the parity being that
   of the numerator. Here $T_1$ is the shortcut map $T$ and $T_{-1}$
   is the map $3x-1$. For every such rational of either sign whose
   $T_k$-orbit is not eventually periodic, the parity word has
   $p(m)/m\to\infty$.
4. For every integer $x_0\notin\{0,-1\}$ the parity word of
   $x_{n+1}=\lceil3x_n/2\rceil$ has $p(m)/m\to\infty$.
5. Let $K$ be a finite set of nonempty binary words, not necessarily a
   code. Let $c=c_0c_1\cdots$ be a word over $K$ whose concatenation is
   the $T$-parity word of a rational with odd denominator
   (including an integer) whose $T$-orbit is not eventually periodic. Then
   $p_c(k)/k\to\infty$.
6. No integer history with pairwise distinct states of a system of the
   $(2,3)$-class has a Sturmian word, with $p(m)=m+1$, or a word that
   is $b$-automatic for some base $b\ge2$, that is, whose letter at $n$
   is the output of a finite automaton on the base-$b$ digits of $n$,
   read most significant first.

## What it says

In the corpus's convention the shortcut map is the system with the
two letters $(\alpha,\ell,c)=(0,1,0)$ and $(1,1,1)$, that is
$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Clause 3 with
$k=1$ says that every integer or rational with odd denominator, of
either sign, whose $T$-orbit is not eventually periodic has superlinear
parity complexity. The map $\lceil3x/2\rceil$ is the system with
letters $(1,1,0)$ on even and $(1,1,1)$ on odd inputs. The block
system of $K$ has one letter for each $B\in K$, with $\ell=|B|$,
$\alpha$ the number of ones in $B$ and $c$ the constant of the affine
map that $B$ induces under $T$.

Clause 1 needs neither positivity nor a growth rate nor a rule that
picks the letter from the state. Only a fixed start and distinct
integer states are used. The condition $\alpha\le\ell$ compares
exponents, so branches may expand: the odd branch of $T$ and both
branches of $\lceil3x/2\rceil$ have multiplier $3/2$. The class
contains every twist $c_e\mapsto qc_e$ with $q$ odd, which carries
rational starts to integer ones.

## What it does not give

- **None of the targets.** A divergent positive $T$-orbit has
  $p(m)/m\to\infty$ already by L13796(1). Nothing here concerns
  cycles, which clause 1 excludes by hypothesis, or the depths
  $v_2(x+1)$ of L527 and L528.
- **No separation of $3x+1$ from $3x-1$.** The result holds equally
  for $T_{-1}$, the map $3x-1$, which has the cycles through $1$, $5$
  and $17$, and for every $T_k$. It concerns only orbits that are not
  eventually periodic, so it cannot by itself tell these maps apart.
- **Nothing outside the class.** For $5x+1$ the multiplier is not a
  power of three, and nothing follows beyond the bound $p(m)\ge m+1$
  of every word that is not eventually periodic.
  Branches with $\alpha_e>\ell_e$, such as $x\mapsto9x/2$, and
  denominators other than powers of two are also outside.
- **No rate.** The proof is ineffective. It gives no explicit
  function $g(m)\to\infty$ with $p(m)\ge g(m)m$ and no positive
  entropy.
- **No varying starts and no cycles.** The form of L13796(1) for
  finite prefixes whose start varies with $m$, parts 2 and 3 of L13796
  and the finite tests of L14151 are not extended. Such a form needs
  some control of the height of the start: $x_0=2^n$ gives $n$ distinct
  states of $T$ with the word $0^n$.
- **Integer or rational states are needed.** Under $T$ every binary
  word is the parity word of a unique 2-adic integer. For a Sturmian
  word the states are pairwise distinct, since a repeated state would
  make the word eventually periodic. So a history in the 2-adic
  integers can have distinct states and $p(m)=m+1$.
- **No exclusion of the block language of L9960.** For
  $K=\{110,101\}$ clause 5 gives only superlinear block complexity.
  For positive followers that is already in L13723(b)(1).

## What was on file and what is new

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796(1)]]
gives $p(m)/m\to\infty$ on every escaping positive orbit of $T$ with
odd denominator, and its automatic equivalence. For positive integers
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151(3)]]
gives the same dichotomy. The orbit of $x$ under $T_k$ is $k$ times
the $T$-orbit of $x/k$ with the same parities. The states of an orbit
that is not eventually periodic are distinct and share one
denominator, so $|x_t|\to\infty$. From some time on every state has
$|x_t|>|k|/3$, and from then on the sign is constant. So the orbits of
clause 3 that are eventually of the sign of $k$ are covered by
L13796(1). The new cases of clause 3 are the orbits eventually of the
other sign: negative $T$-orbits, equivalently positive orbits of
$3x-1$. For them
[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index|L15202]]
gives the linear floor
$\liminf p(m)/m\ge1/(\log_23-1)=1.7095...$ for rationals of
either sign, which already excludes every Sturmian word. Its argument
is elementary and gives an explicit inequality at every length. Clause
3 raises the floor to infinity, under the Subspace Theorem and with no
explicit bound.

Other claims on file exclude special parity words for rationals of
either sign.
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]],
at tier 1 and through the Subspace Theorem, excludes words whose runs
of ones start at $r_0<r_1<\cdots$ with
$\limsup_kr_{k+J}/r_k>\log_23$ for some fixed $J$, as when the $r_k$
grow geometrically.
[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]],
also through the Subspace Theorem, excludes words over an expanding
pair of blocks in which one block recurs infinitely often with long
gaps.
[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|L13605(b)]],
by an elementary argument, excludes words over two blocks of equal
length with equally many ones whose block choices follow a $b$-Mahler
sequence of rank one that is not eventually periodic and meets its
parity conditions, such as the Thue–Morse word. An eventually periodic
parity word has a rational start, so none of the excluded words is
eventually periodic. Clause 3 therefore covers those with finite
$\liminf p(m)/m$, and clause 5 those whose block word $c$ has finite
$\liminf p_c(k)/k$. This card does not give the height floors of
L13605(b) on finite prefixes or the transcendence in L823.
The card of L15202 names further claims of this kind.

The
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|conjugacy dictionary]]
records as open the half of the Periodicity Conjecture which says that
a rational seed has an eventually periodic parity word. Clause 3 with
$k=1$ excludes, under the hypothesis of this card, the
counterexamples to it with finite $\liminf p(m)/m$. It leaves that
half open.

[[theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima/_index|L14355]]
already runs the method of L13796 on a different clock of five
letters, using a maximum of a binary exponent to control offsets in
repeated words. Here the new step is a maximization of the weight
$\rho$ over a final interval, which replaces the monotonicity of the
weighted state used by L13796 for positive orbits.

For $\lceil3x/2\rceil$,
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas (2009), Theorem 3 and Corollary 4]]
give the floor $\liminf p(m)/m\ge\log2/\log(3/2)$ for positive
starts; the library page records the statements as checked and the
proofs as not verified.
[[theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/_index|L13561]]
bounds the numbers of odd and even terms of positive orbits.

Clause 4 is on file.
[[theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_index|L15089]],
at tier 0 and under the same Subspace Theorem, treats the positive
integer paths of $qh'=ph+(p-q)s$, $s\in\{0,1\}$, for coprime
$p>q\ge2$. It proves that on every infinite such path the number of
length-$k$ factors, counted up to complementation, divided by $k$
tends to infinity. At $(p,q)=(3,2)$ these paths are the orbits of
$\lceil3x/2\rceil$ from positive starts, and $s$ is the parity. The
map $x\mapsto-1-x$ commutes with $\lceil3x/2\rceil$ and exchanges
the parities, so the orbits from starts below $-1$ carry the
complements of the same words. So L15089 contains clause 4, with a
stronger count, and clause 4 stands here only as a case of clause 1.

[[../library/stephan_2026_minimal_word_transcendence/theorem_c|Stephan's Theorem C]],
unrefereed and resting on the Subspace Theorem, states for $x_0\ge1$
that $\limsup p(m)/m=\infty$ or the constant
$\lim x_n(2/3)^n$ is irrational. L15089 and clause 4 give the first
alternative, as a limit. Both assume the Subspace Theorem and are
unreviewed at tier 0.
[[../library/stephan_2026_minimal_word_transcendence/theorem_b|Theorem B]]
of the same paper states for $x_0\ge1$ that if the parity word is
automatic, then that constant is transcendental. An automatic word has
at most linearly many factors of each length, so by L15089, and
equally by clause 6, none of these words is automatic. Under the
Subspace Theorem and at tier 0, the hypothesis of Theorem B therefore
never holds.

Linear floors on positive integer paths are also on file for other
systems of the class, by elementary arguments with explicit constants.
[[theory/g2_divergence/L11095_ordinary_repetition_complexity/_index|L11095]]
gives $\liminf p(m)/m\ge\log b/\log(a/b)$ for the binary word $e$ of
$by'=ay+Me$, with $a>b$ odd and $b$ a power of two.
[[theory/g2_divergence/L10302_fixed_source_code_height/_index|L10302]]
and
[[theory/models_computation/annular_gluing/L12832_native_repeat_clock/_index|L12832]]
give the same floor for further offsets and any coprime pair of
multiplier and divisor, and
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas's Theorem 3]]
gives it for $\lceil ax/b\rceil$. At the multiplier $243/128$ the floor
$\log128/\log(243/128)=7.5691...$ is also in
[[theory/g2_divergence/native_remainder/L9161_binary_repetition_price/_index|L9161]],
[[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020]],
[[theory/g2_divergence/L9349_ge_repetition_index_bound/_index|L9349]]
and
[[theory/models_computation/source_elimination/L10015_binary_block_repetition/_index|L10015]].
[[theory/models_computation/source_elimination/L10055_signed_binary_survivors/_index|L10055]]
gives the same floor for the word of sign switches of every infinite
positive orbit, other than the fixed point $1$, of
$256j+\delta\mapsto486j+\delta$, $\delta=\pm1$. Its integers $j$
satisfy $128j'=243j+(\delta-\delta')/2$, a system of the class with
the three letters $(5,7,c)$, $|c|\le1$. A factor of the word of
letters is determined by its first $\delta$ and the switches along it,
so that word has at most twice as many factors of each length as the
switch word, and clause 1 passes to the switch word.
[[theory/g2_divergence/L9391_integer_return_code_complexity/_index|L9391]]
has two branches of different multipliers, $3^{12}/2^{19}$ and
$3^{13}/2^{20}$, and
[[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_index|L5179]]
has finite alphabets of branches of multiplier $3^k/2^{k+11}$,
$k\ge19$.
[[theory/models_computation/sparse_transport/L8084_repeated_window_source_budget/_index|L8084]]
bounds the position of a repeated window of the binary digits
$\epsilon$ of $2^{63}y'=3^{40}y+c+3^{19}\epsilon$, with a fixed
integer $c>0$, and its proof page draws the floor
$63/\log_2(3^{40}/2^{63})=158.0928...$.

In all of these systems the states increase strictly. So whenever the
multipliers have the form $3^\alpha/2^\ell$ with $\alpha\le\ell$,
clause 1 raises the floor to infinity, under the Subspace Theorem and
with no explicit bound. The paths of L12832 are those of
[[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_index|L15088]],
and for them L15089 already gives the limit, under the same Subspace
Theorem, for every coprime pair $P>Q\ge2$ and with factors counted up
to complementation. The $243/128$ paths with offsets $0$ and $115$ are
among them. For these
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/two_place_costs|a research page on two-place costs]]
records that approximation by eventually periodic codes gives no
superlinear conclusion by itself. L15089 and clause 1 give the
conclusion by other routes.

One case of clause 1 with overlapping classes is on file.
[[../library/stephan_2026_steering_word_complexity/theorem_1_1|Stephan's Theorem 1.1]]
on the steering word states $p(m)/m\to\infty$ for the word
$t_n=2m_{n+1}-3m_n$, where $m_n$ is the integer nearest to $(3/2)^n$,
half-integers rounded up. The manuscript is unrefereed and argues from
the Subspace Theorem; the library page records its claims as checked
and its proof as not verified. Here $t_n\in\{-2,\ldots,2\}$ and
$m_{n+1}=(3m_n+t_n)/2$. So the $m_n$ and $t_n$ form an integer history
of the system with the five letters $(1,1,t)$, $-2\le t\le2$. The
letters $-2,0,2$ all apply to even states and the letters $-1,1$ to
odd ones. For $n\ge2$,
$m_{n+1}-m_n\ge\tfrac12(3/2)^n-1>0$, so the states are distinct from
$n=2$ on. Clause 1 applied from there recovers the statement, since
the whole word has at least the factors of its tail. A sequel,
[[../library/stephan_2026_exponent_half_complexity/theorem_c|Theorem C of the exponent-1/2 paper]],
also unrefereed, states for the same word that
$p(k)>Ck(\log k)^\eta$ for infinitely many $k$, for every real $C$ and
every real $\eta<1/2$. This card gives no rate and does not imply it.

For block languages,
[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|L13723(b)(1)]]
proves superlinear block complexity for positive followers of
$\{110,101\}^\infty$ from Schlickewei's theorem. The block maps are
$(9x+5)/8$ and $(9x+7)/8$, so a positive follower increases strictly
from block to block and its orbit is not eventually periodic. So
clause 5 recovers that part, through the integral sum lemma of L13796,
which also rests on a finite-place Subspace Theorem. It extends it to
every finite $K$, codes or not, and to orbits of either sign.
[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623(a,b)]]
is an elementary precedent for either sign. For prefix-free expanding
pairs of blocks it excludes every rational start whose block word is
not eventually periodic and has $\liminf p_c(n)/n$ below an explicit
constant, $17.65484...$ for $\{110,101\}$, and so the Sturmian words
and several named automatic words. On divergent positive $T$-orbits
[[theory/g2_divergence/L4717_orbit_factor_complexity/_index|L4717]]
and L13623(c) give linear floors, and L13623(c) gives the limit
$+\infty$ when the upper density of odd steps is $1/\log_23$. These
results use no Subspace Theorem and are partly explicit.

New here: clause 1 for the whole class, with signed states and
alphabets of any size, and its consequences for negative $T$-orbits,
for $3x-1$, for the recurrences above that had linear floors, except
on the followers of L13723(b)(1) and on the paths of L15088, and for
block languages that are not codes. Clause 4 is not new: L15089
contains it. Overlapping branches are new for the
general class only: the steering word is an earlier case, with
positive states and the single multiplier $3/2$.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages and the library cards were searched for L13796,
superlinear, `p(m)/m`, `p_w(m)/m`, factor, word and parity complexity,
complexity near `3x-1` and near negative orbits, starts and integers,
Sturmian and automatic words, `ceil(3x/2)` and its TeX form, Mahler's
map, the steering word, the nearest-integer orbit of $(3/2)^n$,
repeated factors and complexity floors of affine recurrences, the
Periodicity Conjecture, Subspace Theorem arguments on words,
exclusions of special words for rationals of either sign, and block
languages. The statements of the theory cards that cite
L13796 were read. They treat the shortcut map on positive inputs,
except L14355, which treats reversed minima, and L15202, which treats
rationals of either sign and gives a linear floor. The statements of
L14402, L15088, L15089, L15090 and L15100, which use a Subspace
Theorem without citing L13796, were read as well. All five treat
positive inputs or positive paths. No search of the literature beyond
the library's cards was made.

## Standing

Proved at tier 0. The card's author derived the whole argument on the
[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_proof|proof page]]
from the integral sum lemma of L13796, including the graph of words,
the generators, the maximization step, the count and the corollaries,
and checked its finite identities by exact computation. No review under
`docs/verification.md` is filed.

**Dependency roles.** The whole result rests on one tier 0 input,
which no review has examined.
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
supplies, on its
[[theory/g2_divergence/L13796_superlinear_parity_complexity/support|support page]],
the lemma on a recent term in an integral sum: a nonzero integer that
is a bounded sum of terms $(B_s/B_t)c_i$ has a source time $s$ within
$(\Lambda+\epsilon)m$ of $t$ with $|x_t|\le2^{(M+\epsilon)m}B_s/B_t$.
It is used once, in step 4 of the proof of clause 1, with $M=0$ and
$\Lambda$ at most $\kappa C$. Its proof uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in fixed dimension; the library records the
statement as checked and imports the classical theorem. The graph and
counting steps follow the proof of L13796 but are derived in full on
the proof page. The other cited claims and library results are
comparisons.

## How to verify

Read the [proof](_proof.md). Check that every source time of the sum
is a letter time, that each arc gives one generator however often it
is traversed, that the lap generators cost nothing at any place even
when three divides their denominator, and the inequality at the
maximizing time $s'$. Then run the
[evidence](evidence/_index.md) from the repository root:

    nice -n 19 uv run --no-sync python \
        wiki/theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/evidence/main.py

## Roadmap

- [x] Superlinear complexity for every integer history with distinct
  states in the $(2,3)$-class, and the corollaries.

- [ ] Review under the verification contract, together with the
  integral sum lemma of L13796, on which every clause rests.

- [ ] Extend to the class the varying-start form of L13796(1) and
  parts 2 and 3 of L13796, on finite prefixes and on cycles of growing
  period.

- [ ] A version of the integral sum lemma at other primes would be
  needed for maps such as $5x+1$.
