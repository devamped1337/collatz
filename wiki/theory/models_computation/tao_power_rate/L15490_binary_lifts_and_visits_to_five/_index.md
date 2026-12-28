---
name: theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five
desc: |
  Two finite tests for visiting five disagree in the limit
  with probability twice the variance of that mark times
  the density of starts missing one. Under explicit prime
  estimates this holds when sampling one prime at a time
  with a prescribed low block. Vanishing remains open.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, finite-place rational Subspace Theorem on p. 741"
  - "J. H. Evertse, On sums of S-units and linear recurrences, Theorem 2, display (14)"
id: L15490
statement: |
  Use positive T(2n)=n, T(2n+1)=3n+2. Put T(0)=0 in
  prefix calculations. Let f,h indicate ever visiting
  1,5 respectively, including date zero, d,v their natural
  densities. Let h_B indicate visiting 5 by ceil(5B).
  Assume the finite-place rational Subspace Theorem for the
  visit assertions. Put B=log_2 X, gamma=1-(log_2 3)/2.
  For x uniform on the integers in (X,2X], 1<=k<=B^0.58
  integral, 0<=a,b<2^k integral, let G=abs(J_k(a)-J_k(b)),
  J_k counting odd departures before k. For F=f,h or h_B
  with p=d,v or v respectively, the chance F differs at
  2^k x+a and 2^k x+b is 2p(1-p)erf(G sqrt(gamma/B))+o(1)
  uniformly. For k=floor(sqrt B), a=1 and fixed positive b,
  it tends to zero if b reaches 1 and has positive lower
  limit otherwise. For k=floor(B^0.55), take L tending to
  infinity with (gamma k-L)/sqrt B tending to infinity.
  Choose a independently and uniformly among all or all odd
  integers in (2^L,2^(L+1)]. With b=1 and F=h or h_B the
  limit is 2v(1-v)(1-d). Here 0<v<1, and d=1 iff all reach 1.
  For the prime assertions assume (P) below. The same visit
  assertions hold with x prime or Wx+c prime, W=2^s,
  1<=s<=B/10000, 1<=c<W odd. In the low octave a can
  also be uniform among primes. For Y=2^k X take a uniform
  prime p in (Y,2Y] subject to a=p mod 2^k lying in
  the low octave, optionally requiring a to be prime. Then
  Pr(h_B(p) differs from h_B(p-a+1))->2v(1-v)(1-d).
  For F=h,h_B with unrestricted x or with 2^k x+c prime
  (c odd in [1,2^k)), the mismatch probability equals
  (2v(1-v)+o(1))erf(D sqrt(gamma/B)), D the limit of
  E|J_{k+j}(2^k x+a)-J_{k+j}(2^k x+b)| for x uniform
  modulo 2^j as j tends to infinity. For either single
  prime experiment, if instead k->infinity, k=o(sqrt B),
  L->infinity, L=o(k), the liminf and limsup of sqrt(B)/k
  times the mismatch probability lie between C_v c_0 (1-d)
  and C_v (1-d)/2, C_v=4v(1-v)sqrt(gamma/pi),
  c_0=1/log_2(10/3)-1/2.
  More generally under (P), compare x uniform to x under
  primality of Wx+c. Keep its interval among <=X^0.0008,
  and for fixed many integral affine rows Ax+b comparable
  to AX keep first date, site and count in [1,K] or miss,
  and site and count at n, K<=X^0.0002, n>=(1-0.0005)B/gamma.
  For A=2^i 3^j l, i,j>=0 integral, i+j<=B/10000 and odd
  1<=l<=X^o(1), the joint total variation is o(1) uniformly
  for fixed comparison constants and prescribed slope budget.
  (P) assumes Evertse (14) with positive constant over Q
  at infinity, 2 and 3, and the following uniform bounds.
  Put Z=WX,Q=X^0.01. In H consecutive terms of any positive
  progression with step a power of 2 there are O(H/log H)
  primes for H>=2. On any subinterval of [Z,3Z] the Mangoldt
  exponential sum at frequency xi within r^-2 of a reduced
  fraction of denominator Q<r<=ceil(2W X^0.99) has modulus
  <=X^(0.9951+o(1)). For primitive characters of conductor
  <=WQ including 1, take all nontrivial zeros rho through
  height X^0.05. On each subinterval of [Z,3Z] assume the
  Mangoldt sum against each character equals the integral
  of the principal indicator minus the sum of t^(rho-1)
  over its zeros up to error O(Z X^(-1/20) B^C). Assume
  the sum of Z^(Re rho-1) over these characters and zeros
  is O(B^C), saving every inverse power of B on restricting
  to power-of-two conductors including 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14125, L14130, L14131, L14132, L14135, L14401]
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_proof|_proof]]: Prescribing the low block leaves a multiple of a power
of three. Separate two ranges of the gap in exponents.
The lower orbit determines which range occurs.

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence/_index|evidence/]]: Exact checks for lifted counts, visit clocks, finer
classes, cell words and the dyadic character sum.

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/progressions|progressions]]: A prime comparison for bounded trigonometric polynomials
of the quotient in a prescribed dyadic class. Count rational
centers separately in each dyadic numerator class and use
Parseval on the part of the conductor over two.

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/records|records]]: Trim the deterministic parities of each affine row.
Read the whole first short run and a few digit blocks
of later runs. The resulting tests fit the progression
estimate even at slopes containing a growing power of three.

***

**Testing for a visit to five at two nearby starts detects
the density of starts that never reach one.** The two low
blocks are chosen together. Averaging over the whole block
would give zero regardless of that density.

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Write $J_k(x)$
for the number of odd sites before date $k$. Let $f,h$ be
the indicators of ever visiting one and five, respectively,
including date zero. Their natural densities are $d,v$.
Fix $B=\log_2 X$, $\theta=\log_2 3$, and $\gamma=1-\theta/2$.
Write $h_B$ for the test of visiting five by $\lceil 5B\rceil$.

Assume the finite-place rational Subspace Theorem. Sample
$x$ uniformly on the integers in $(X,2X]$. For integer
$1\le k\le B^{0.58}$ and integers $0\le a,b<2^k$ put
$G=|J_k(a)-J_k(b)|$, using $T(0)=0$ for a zero block. Then
uniformly for $(F,p)=(f,d),(h,v),(h_B,v)$,
$$
 \Pr\big(F(2^k x+a)\ne F(2^k x+b)\big)
   =2p(1-p)\operatorname{erf}(G\sqrt{\gamma/B})+o(1).       \tag{1}
$$
Here $\operatorname{erf}(t)=2\int_0^t e^{-s^2}ds/\sqrt\pi$.
For $k=\lfloor\sqrt B\rfloor$, $a=1$, and fixed $b\ge1$,
the left side tends to zero if $b$ reaches one. Otherwise
its lower limit is at least
$$
 2p(1-p)\operatorname{erf}
   \left(\left(\frac1{\log_2(10/3)}-\frac12\right)\sqrt\gamma\right)>0.
                                                               \tag{2}
$$

Now put $k=\lfloor B^{0.55}\rfloor$, and let $L\to\infty$
with $(\gamma k-L)/\sqrt B\to+\infty$. Choose $a$ independently
and uniformly on the integers of $(2^L,2^{L+1}]$, or on the
odd integers there. Then
$$
 \Pr\big(h_B(2^kx+a)\ne h_B(2^kx+1)\big)
          \ \longrightarrow\ 2v(1-v)(1-d).                   \tag{3}
$$
This holds for $h$ as well. We have $0<v<1$, and $d=1$ iff
every positive start reaches one.

## Prime versions

Assume also (P) below. The conclusions hold with $x$ sampled
uniformly from primes in the upper octave, or from those
integers there for which $Wx+c$ is prime, where
$W=2^s$, $1\le s\le B/10000$, $1\le c<W$ odd.
In (3) the independent lower input can also be uniform on
the primes in its octave.

There is a single-prime version. Put $Y=2^k X$ and sample
a uniform prime $p$ on $(Y,2Y]$ subject to its least residue
$a\bmod 2^k$ lying in $(2^L,2^{L+1}]$. One may additionally
require that $a$ be prime. In both experiments
$$
 \Pr\big(h_B(p)\ne h_B(p-a+1)\big)\ \longrightarrow\
                   2v(1-v)(1-d).                              \tag{4}
$$

## Slowly growing blocks

There is a relative form of (1) for $F=h,h_B$. Take
unrestricted integer $x$, or condition on $2^k x+c$ prime
with any fixed choice of odd $1\le c<2^k$ at each scale.
Only the latter needs (P). Order $J_k(a)\le J_k(b)$ and put
$y=3^{J_k(a)}x+T^k a$, $y'=3^{J_k(b)}x+T^k b$. Define
$$
       D=\lim_{j\to\infty}\mathbb E_{\rm fair}
                |G+J_j(y')-J_j(y)|.
$$
The fair average uses $x$ uniform modulo $2^j$ with positive
lifts. Then $G\le D\le G+O(1+\sqrt k)$ and uniformly
$$
 \Pr\big(F(2^k x+a)\ne F(2^k x+b)\big)
   =\big(2v(1-v)+o(1)\big)\operatorname{erf}(D\sqrt{\gamma/B}).
                                                              \tag{1a}
$$
For $D=0$ both bits coincide exactly.

In (4) we can instead take $k\to\infty$, $k=o(\sqrt B)$,
$L\to\infty$, $L=o(k)$. Write $M_B$ for the left side
multiplied by $\sqrt B/k$, $C_v=4v(1-v)\sqrt{\gamma/\pi}$
and $c_0=1/\log_2(10/3)-1/2$. Then
$$
 C_v c_0(1-d)\le\liminf M_B\le\limsup M_B
                             \le C_v(1-d)/2.                  \tag{4a}
$$
Thus a subsequence with $M_B\to0$ would suffice for
convergence of every start.

## Comparison of records

The prime input to these statements is the following comparison
under (P) alone. Take $W,c$ as above. Compare $x$ uniform on
the integers of $(X,2X]$ with $x$ uniform under primality of
$Wx+c$. Take any fixed number of integer rows $Ax+b\asymp AX$
throughout the interval, where
$$
 A=2^i3^j l,\qquad i,j\ge0,\qquad i+j\le B/10000,\qquad
               1\le l\le X^{o(1)}\ \text{odd}.
$$
The exponents $i,j$ are integers. Keep the starting interval
of $x$ in a partition into at most $X^{0.0008}$ intervals.
For each row keep its site and odd count at date $n$, and
the first date, site, and odd count upon entry into $[1,K]$,
with a symbol if there is no such visit. For integers
$$
             n\ge(1-0.0005)B/\gamma,\qquad 1\le K\le X^{0.0002}
                                                               \tag{5}
$$
the two joint laws have total variation distance $o(1)$.
Uniformity holds for fixed size comparison constants and any
prescribed subpower bound for $l$.

## Prime hypotheses (P)

Take Evertse's (14) with positive constant as specified under
Standing. Put $Z=WX$, $Q=X^{0.01}$, $\Delta=X^{-0.99}$,
$e(t)=\exp(2\pi\mathrm i t)$, and write $\Lambda$ for the
von Mangoldt function. Assume the following uniform estimates.

1. Among $H\ge2$ consecutive terms in a progression of
   positive integers of step a power of two there are
   $O(H/\ln H)$ primes.
2. For $(a,r)=1$, $Q<r\le\lceil2W/\Delta\rceil$, and
   $|\xi-a/r|\le r^{-2}$, the sum of $\Lambda(m)e(\xi m)$
   over any subinterval of $[Z,3Z]$ is $O(X^{0.9951+o(1)})$.
3. For each primitive Dirichlet character $\chi$ of conductor
   $r_\chi\le WQ$, including the character of conductor one,
   let the zeros $\rho$ of its $L$-function with
   $0<\Re\rho<1$ and $|\Im\rho|\le X^{1/20}$ be counted
   with multiplicity. Assume, for $Z\le u\le v\le3Z$,
   $$
   \begin{aligned}
    \sum_{u<m\le v}\Lambda(m)\chi(m)
     &=\mathbf1_{r_\chi=1}(v-u)
        -\sum_{\rho}\int_u^v t^{\rho-1}dt\\
     &\quad +O(Z X^{-1/20} B^C).
   \end{aligned}                                               \tag{6}
   $$
   Assume $\sum_{\chi,\rho} Z^{\Re\rho-1}\ll B^C$,
   and $\ll_D B^{-D}$ for every fixed $D>0$ if only
   conductors that are powers of two, including one,
   are counted. The constant $C$ is fixed.

## What it says

The [lift calculation](_proof.md) keeps the same low integer
on both sides of the passage from its own trajectory to a
test on much larger starts. A fixed miss forces a positive
change in the probability of a visit to five. Randomizing the
low integer over a shorter octave turns that change into (3).
The [prime comparison](records.md) allows a binary class of
polynomially small probability and powers of three in the row
slopes. The [arithmetic estimate](progressions.md) separates
the dyadic and odd parts of rational frequencies after the
class is fixed.

## What it does not give

The zeros and exponential sums in (P) are hypotheses. The
comparison uses the same prescribed class on both sides.
It gives no reason to average only over specially selected
residues without keeping their weights. Neither (3) nor (4)
gives an upper bound tending to zero.

## What was on file and what is new

A search on 2026-12-26 of the ledger, theory, research, and
library Markdown used binary and dyadic lifts, prime quotients,
dyadic classes, odd-count gaps, $J_k(a)$, $2v(1-v)$, and
visits to five.
[[theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_index|L14382]]
compares words after flipping a departure bit.
[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
averages over a shift.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]]
compares fixed affine sections of an invariant. The experiment
here uses a prescribed low binary block, including a growing
one, and keeps its own odd count. The search found no matching
test (3), (4), or (4a). It does not establish priority outside the
corpus.

## Standing

Proved, tier 0, under the hypotheses stated for each part.
An Astra writer proposed the lifted visit tests and the affine
comparison in binary prime classes in working notes. A separate
Astra reader, independent of the writer and this card's author,
read both arguments including the wider low octave and the
prime estimate. Another Astra reader checked the source
argument for relative precision and slowly growing blocks.
These are source readings only. This card's
Astra author read both arguments in full and derived the
tests, the character estimates, and the passage to dynamical
records. The shortest path proof of the numerator bound and
the use of all digits in one very short initial run are
direct derivations here. The inputs in (P) were not derived.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the densities and positivity at unit targets.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
control the low octave and late visits to five.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
erases a ternary class in one or two rows.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
removes integer translations and pays for rounding the counts.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the small-gap law and the bound on its constant. For large
gaps we use the separated scales lemma in
`paper/parts/p02_two_starts/shifts_and_residues.tex`
at zero translation. The visit tests assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three through these label and progression
estimates. The prime comparison uses
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse, Theorem 2, display (14)]]
over the rationals with those three places, target place
infinity, fixed number of terms, and positive constant.
Both library records have status **claims checked**. Their
proofs are unverified here.

## How to verify

Check the scale of the count difference first. Then check
the two comparisons at the lower and upper prime samples in
their actual order. In the prime argument check the squared
character coefficient sum at a fixed conductor and the order
of choosing finitely many grids before taking a limit. Run the
[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence/_index|exact checks]] for the prefix, finite clocks,
and character factors.

## Roadmap

- [ ] Bound the left side of (3) along a sequence without
  using the density of the basin of one. An upper bound
  tending to zero would suffice.
