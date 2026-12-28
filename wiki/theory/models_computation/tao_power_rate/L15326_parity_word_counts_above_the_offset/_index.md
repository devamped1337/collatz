---
name: theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset
desc: |
  For the odd rule (3x+q)/2 a count of parity words bounds the
  orbits that stay above m by C X m^(-eta), for every eta below
  eta_0 = 0.05004... and every m >= |q|/(eta_0 - eta), with C
  free of q and without L15072. The starts that never fall
  below themselves get an explicit bound. For bounds that hold
  for every q, the thresholds and eta_0 cannot be improved.
tags: []
sources: []
id: L15326
statement: |
  Let q be an odd integer prime to 3, of either sign, Q=|q|,
  p=max(q,0), and T_q(x)=x/2 for even x, (3x+q)/2 for odd x on
  the integers. Put theta=log_2 3, H the binary entropy and
  eta_0=1-H(1/theta), so 0.0499<eta_0<0.0501. Let P(y), m_y,
  W(y) be as in L15323, v_q(L)=#{2^L<=y<2^(L+1): T_q^i y>=y
  for 0<=i<=L} and S_q(M)=#{1<=y<=M: T_q^i y>=y for all i>=0}.
  (a) For 0<eta<eta_0 there is C, not depending on q, with
  #{1<=|x|<=X: |T_q^i x|>=m for all i>=0}<=C X m^(-eta) for
  all X>=1 and m>=Q/(eta_0-eta). (b) With the same C,
  W(y)<=C m_y^(-eta) when m_y>=Q/(eta_0-eta). (c) For L>=0,
  v_q(L)<=2^((1-eta_0)L) (1+p/(3 2^L))^(L/3). For M>=1:
  S_q(M)<=2.1 M^(1-eta_0) if q<0;
  S_q(M)<=2q(1+2 log_2 q)+2.4 M^(1-eta_0) if q>0; and
  S_q(M)<=p/(3(eta_0-eta))+2.1 M^(1-eta) for 0<eta<eta_0. T_q
  has at most S_q(M)+S_(-q)(M) cycles with a nonzero member in
  [-M,M]. (d) For A<1 and eta>0 no C gives the bound of (a)
  for all q and all m>=Q^A. For 0<eta<eta_0 a bound
  S_q(M)<=C M^(1-eta) for all q and all M>=Q^A holds exactly
  when A>=1/(1-eta), also for cycles. For B<1 no bound
  S_q(M)<=C(q^B+M^(1-eta)) holds for all q>0 and M>=1. (e) For
  n>=8 and j=floor(n/theta), T_q has at least
  2^((1-eta_0)n)/(n(n+1)) cycles with all members >=3^(j-1)
  and least member <2j 3^(j-1) at q=2^n-3^j>0, and at least
  2^((1-eta_0)n)/(3n(n+1)) cycles with all members >=3^j and
  least member <=(j+1)3^j at q=2^n-3^(j+1)<0. Hence for
  eta>eta_0 no C gives S_q(M)<=C M^(1-eta) for all q<0 and
  M>=1, and for every c>=1 no C gives the bound of (a) for all
  q and all m>=cQ. Clauses (c) to (e) are explicit and
  elementary, with L15325. Clauses (a) and (b) use the record
  cells of L15324 and L15323 at q=1, hence L15322 (a) and T1,
  and not L15072.
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L15322, L15323, L15324, L15325]
created: 2026-12-26T02:02:54Z
updated: 2026-12-26T19:16:10Z
---

# theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_proof|_proof]]: Count the parity words with enough odd letters. On every
interval of 2^L integers this count is the same binomial tail
for every odd offset, so it replaces the image count in the
finite test of L15324 with no factor of q. The cycles at
q = 2^n - 3^j show that the thresholds and the exponent
cannot be improved.

[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/_index|evidence/]]: Exact tests of the parity words on intervals, of the two
binomial counts and their closed forms, of the block count of
starts that stay above themselves against brute force, of the
count of arrivals by date, and of the cycles at
q = 2^n - 3^j for j next to n/log_2 3.

***

**Above a height proportional to $|q|$, a count of parity words
bounds the orbits of the odd rule $(3x+q)/2$ that stay large,
with no factor of $q$ and for every exponent below
$\eta_0=0.05004\ldots$. Among bounds that hold for every offset,
neither the height nor the exponent can be improved.**

## Statement

Let $q$ be an odd integer prime to $3$, of either sign,
$Q=|q|$ and $q^+=\max(q,0)$. On the integers put $T_q(x)=x/2$
for even $x$ and $T_q(x)=(3x+q)/2$ for odd $x$. Put
$\theta=\log_23$, $H(p)=-p\log_2p-(1-p)\log_2(1-p)$ and
$$
 \eta_0=1-H(1/\theta)=0.05004\ldots,\qquad
 0.0499<\eta_0<0.0501 .
$$
For a positive integer $y$ let $P(y)$ be the set of positive
integers $x$ with $T_q^nx=y$ for some $n\ge0$, $t_y(x)$ the least
such $n$, $m_y=\min P(y)$ and
$$
 W(y)=\sup_{X\ge1}\frac{\#(P(y)\cap[1,X])}X
      +\sup_{n\ge0}\sum_{x\in P(y):\,t_y(x)=n}\frac1x ,
$$
as in
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]].
For an integer $L\ge0$ and a real $M\ge1$ put
$$
 v_q(L)=\#\{y\in[2^L,2^{L+1}):\ T_q^iy\ge y
 \text{ for }0\le i\le L\},\qquad
 S_q(M)=\#\{1\le y\le M:\ T_q^iy\ge y\text{ for all }i\ge0\}.
$$

**(a) Orbits that stay large.** For every real $\eta$ with
$0<\eta<\eta_0$ there is a constant $C$, depending on $\eta$ and
not on $q$, such that for every $q$, every $X\ge1$ and every
$m\ge Q/(\eta_0-\eta)$,
$$
 \#\{x\in\mathbb Z:1\le|x|\le X,\ |T_q^ix|\ge m
 \text{ for all }i\ge0\}\le C\,X\,m^{-\eta} .
$$

**(b) Visits.** With the same $C$, for every $q$ and every
positive integer $y$ with $m_y\ge Q/(\eta_0-\eta)$,
$$
 W(y)\le C\,m_y^{-\eta} .
$$

**(c) Starts that never fall below themselves.** For every
$L\ge0$,
$$
 v_q(L)\le2^{(1-\eta_0)L}\Bigl(1+\frac{q^+}{3\cdot2^L}\Bigr)^{L/3} .
$$
For every $M\ge1$:

1. if $q<0$ then $S_q(M)\le2.1\,M^{1-\eta_0}$;
2. if $q>0$ then $S_q(M)\le2q(1+2\log_2q)+2.4\,M^{1-\eta_0}$;
3. for every real $\eta$ with $0<\eta<\eta_0$,
   $S_q(M)\le q^+/(3(\eta_0-\eta))+2.1\,M^{1-\eta}$.

$T_q$ has at most $S_q(M)+S_{-q}(M)$ cycles with a nonzero member
in $[-M,M]$. This is at most $2Q(1+2\log_2Q)+4.5\,M^{1-\eta_0}$,
and at most $Q/(3(\eta_0-\eta))+4.2\,M^{1-\eta}$ for
$0<\eta<\eta_0$. The bounds on $v_q$ and $S_q$ hold for every odd
$q$.

**(d) Thresholds.** In each statement the bound is asked for
every odd $q$ prime to $3$.

1. Let $A<1$ and $\eta>0$. No constant $C$ gives the bound
   $CXm^{-\eta}$ of (a) for all $X\ge1$ and all $m\ge Q^A$.
2. Let $0<\eta<\eta_0$ and $A>0$. A constant $C$ with
   $S_q(M)\le CM^{1-\eta}$ for all $M\ge Q^A$ exists exactly when
   $A\ge1/(1-\eta)$. The same holds for the number of cycles
   with a member in $[1,M]$ and for the number of cycles with a
   nonzero member in $[-M,M]$.
3. Let $0<\eta<1$ and $B<1$. No constant $C$ gives
   $S_q(M)\le C(q^B+M^{1-\eta})$ for all $q>0$ and all $M\ge1$.

**(e) The exponent.** Let $n\ge8$ and
$j=\lfloor n/\theta\rfloor$.

1. At $q=2^n-3^j>0$, $T_q$ has at least
   $2^{(1-\eta_0)n}/(n(n+1))$ cycles of positive integers in
   which every member is at least $3^{j-1}$ and the least member
   is less than $2j\,3^{j-1}$.
2. At $q=2^n-3^{j+1}<0$, $T_q$ has at least
   $2^{(1-\eta_0)n}/(3n(n+1))$ cycles of positive integers in
   which every member is at least $3^j$ and the least member is
   at most $(j+1)3^j$.
3. Hence, for every $\eta>\eta_0$: no constant $C$ gives
   $S_q(M)\le CM^{1-\eta}$ for all $q<0$ and all $M\ge1$; and
   for every $c\ge1$ no constant $C$ gives the bound
   $CXm^{-\eta}$ of (a) for all $q$, all $X\ge1$ and all
   $m\ge cQ$.

Clauses (c), (d) and (e) are elementary and every constant in
them is explicit; (d) and (e) use the cycles of
[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|L15325]].
Clauses (a) and (b) hold relative to the record cells of the
proofs of
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]]
and L15323, hence to clause (a) of
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
and to the residue estimate T1. They do not use
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]].
Their thresholds are explicit; no numerical value of $C$ is
claimed.

## What it says

An orbit that stays above $m$, or a start that never falls below
itself, must take odd steps at a rate of at least about
$1/\theta$: otherwise the factors $1/2$ win. For every odd $q$
the first $L$ parities of the starts in an interval of $2^L$
consecutive integers run once through all words of length $L$.
So the number of starts of the interval with at least $L/\theta$
odd steps is a binomial tail, about $2^{(1-\eta_0)L}$, whatever
the offset. L15324 bounds the same starts through the image
count of L15072, which gives a better exponent but costs a
factor $Q^\sigma$, because that count is made on the classes
modulo $Q$. The count of words costs no such factor.

Clause (a) is therefore not trivial at heights of the order of
$Q$. At $m=cQ$ the bound $CX(Q/m)^\sigma$ of L15324 (a) is a
constant times $X$, while (a) here gives $CXQ^{-\eta}$ as soon as
$c\ge1/(\eta_0-\eta)$. For $\sigma>\eta$ the bound here is the
smaller one, up to constants, when
$m\le Q^{\sigma/(\sigma-\eta)}$, and the bound of L15324 is the
smaller one beyond. The same holds for the starts that never
fall below themselves: the bound
$Q/(3(\eta_0-\eta))+2.1M^{1-\eta}$ is below
$CQ^\sigma M^{1-\sigma}$ for $Q\le M\le Q^{\sigma/(\sigma-\eta)}$,
up to constants.

Clause (c) has no unknown constant. For a negative offset the
bound $2.1\,M^{1-\eta_0}$ does not involve $q$ at all: the
correction $q/(3x)$ of an odd step then only lowers the orbit.
For $q=-1$ it bounds, for example, the starts $1$, $5$ and $17$
of the three known cycles of $3x-1$. At a positive offset the
factor $(1+q/(3\cdot2^L))^{L/3}$ in the bound for the count
comes from the entropy estimate. It stays bounded once $2^L\ge Lq$.
Below that height the bound counts every integer, giving the term
$2q(1+2\log_2q)$. At $q=1$ statement 2 reads
$S_1(M)\le2+2.4\,M^{1-\eta_0}$.

Clauses (d) and (e) say that these forms cannot be improved
among bounds that hold for every offset. A height $Q^A$ with
$A<1$ is never enough for (a). For the starts that never fall
below themselves and an exponent $\eta<\eta_0$, a bound
$CM^{1-\eta}$ without a term in $q$ holds from $M\ge Q^A$ on
exactly when $A\ge1/(1-\eta)$; the term in $q$ of (c) is
necessary up to a power of $\log q$. With a height proportional
to $Q$, the exponent of (a) can be any number below $\eta_0$ and
no number above it. For negative offsets the exponent
$1-\eta_0$ of statement 1 of (c) is the least possible. The
reason is the cycles at $q=2^n-3^j$ with $j$ next to $n/\theta$:
there are about $2^{(1-\eta_0)n}$ of them, they sit at the
height $3^j$, and $|q|$ can be an arbitrarily small fraction of
$3^j$.

So the exponent that a bound uniform in $q$ can reach depends
on the height from which it is asked. From $cQ$ on it is
$\eta_0$. For $g=0.093689$,
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]] (d)
gives the bounds of L15324 (e) from height $Q^{94053/364}$ on,
retaining $m_y\ge cQ$ for visits.

## What it does not give

The exponent is below $\eta_0$, about half of the exponent
$g=0.093689$ of L15324, L15323 and L15073. For a fixed offset,
and for heights above $Q^{\sigma/(\sigma-\eta)}$, those claims
are stronger. The case $\eta=\eta_0$ of (a) and (b) is not
decided. Clause (d) determines the optimal threshold exponent
only below $\eta_0$. For $g$ the sufficient power $94053/364$
leaves the optimal threshold open.

The proof gives no numerical value for the common constant
$C$ of (a) and (b). Its record bound $c_2$ uses the unspecified
constants of T1 and of `walk_averaging` (a).

For (a) alone at $\eta=6/125$ one may take $C=2^{402}$ even
when testing only through $\lceil256\log_2 X\rceil$. Indeed
$m\ge Q/(\eta_0-\eta)>1024Q/3$ since $\eta_0<0.0501$.
If $m>X$ use date zero. Otherwise apply
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_index|L15379(a)]]
with $N=\lfloor X\rfloor$ and parameter $m/2$ on $[1,N]$
and $[-N,-1]$ separately. Since $3\nmid q$, outside a fraction
at most $2^{400}(2/m)^\eta$ on each side some date by the
deadline has $|T_q^i x|\le m/2+512Q/3<m$. Summing the two
bounds gives the stated constant for (a).

Clause (b) is the pointwise bound only, for targets with
$m_y\ge Q/(\eta_0-\eta)$. No limit of the kind (d) or (e) is
proved for it. The two sums over targets of L15323 (b) are not
made uniform in $q$.

Clauses (d) and (e) concern bounds that hold for every offset.
They say nothing about a fixed offset: at $q=1$ they do not
limit any exponent. The lower bounds use the special offsets
$2^n-3^j$. The bounds exclude no divergent orbit and no cycle of
any $T_q$.

## What was on file and what is new

The count of parity words is classical for $q=1$.
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Theorem 1.2 of Terras (1976)]]
and Theorem 1 of
[[../library/everett_1977_iteration/_index|Everett (1977)]]
give the correspondence between the parity words of length $k$
and the classes modulo $2^k$.
[[../library/lagarias_1985_generalizations/_index|Lagarias (1985)]]
states as Theorem D that the starts with stopping time above $k$
have density at most $2^{-\eta k}$ with
$\eta=1-H(1/\theta)$, and as Theorem F that at most
$c_1x^{1-\eta}$ integers up to $x$ have infinite stopping time;
the library card records Theorem F as not checked. So at $q=1$
the bounds of (c) on $S_1$ are Theorem F with explicit
constants.

In the corpus,
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]
(iii) proves the correspondence for every odd offset, and
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]
bounds the surviving words of length $k$ by the binomial tail
and by $r^k$ with an explicit $r<1.932$, for the test
$3^{a_i}>2^i$ on the coefficients, which does not see the
offset.
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769]]
(a) bounds the starts in $[2^m,2^{m+1})$ that stay above
themselves through their binary length by
$18627.87\cdot2^{(1-\eta_0)m}m^{-3/2}$ for $T$, and by a constant
times $2^{(1-\eta_0)m}m^{-3/2}$ for the offsets $-1$ and $5$.
This has the sharper factor $m^{-3/2}$, for three offsets.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
has the same exponent for the sites of a divergent orbit of $T$.
[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_index|L14143]]
and
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501]]
count stopping times of $T$ beyond the horizon $\log_2X$, with
the Subspace Theorem.
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708]]
(a) carries a count on translated intervals to the offsets
$-1$, $1$ and $5$ with a loss of at most $|d|$ and bounds the
starts whose orbit stays above $B$ by a constant, depending on
the offset, times $XB^{-781/10000}$.
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
is the case $q=1$ with the exponent $g$, L15323 the case of
each $q$ with constants that depend on $q$, and L15324 the
uniform form with the factor $(Q/m)^\sigma$. L15325 gives the
cycles at $q=2^n-3^j$, their heights at
$j=\lfloor n/2\rfloor$, and the limits used in (d).
[[theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site/_index|L14557]]
studies rational cycles of $T$ at the weight
$\lfloor n/\theta\rfloor$ for the shape of a single cycle, not
for counts by height. The product over a cycle used in (e) is
that of the
[[theory/g0_cycles/L895_minimum_parity_decoder/_proof|proof of L895]]
and of L15325 (b).

New here are: the bounds (a) and (b) with constants that do not
depend on $q$, no factor of $Q$ and an explicit threshold
proportional to $Q$; their independence of L15072 and of the
Subspace Theorem; the count of the arrivals at a target by
their words (Lemma 2.3 of the proof), which removes the offset
from the short arrivals; the explicit bound (c) for every odd
offset, free of $q$ for negative $q$; the exact threshold
exponents of (d); and clause (e), which places about
$2^{(1-\eta_0)n}$ cycles at the height $3^j$ for the two values
of $j$ next to $n/\theta$ and shows that $\eta_0$ is the limit
of what a bound from the height $cQ$ on can reach.

**The search behind "new".** On 2026-12-26 the ledger, the
research and theory pages, the library Markdown and the paper
sources under `paper/parts` were searched for 0.05004, binary
entropy, entropy exponent, stopping time, coefficient stopping,
never fall, below themselves, below itself, Terras, Everett,
uniform in q, uniformly in q, every offset, all offsets, $T_q$,
3x+q, 3x+k, ballot, 2^n-3^j, floor(n/theta, critical ratio,
parity vector, Theorem D and Theorem F. The ledger rows that
match were read, together with the library pages named above.
The page hits number in the hundreds for several of these terms
and were not read one by one; the area `theory/g0_cycles` holds
many claims on cycles from parity words, and a statement there
that overlaps clause (e) may have been missed. No search of the
external literature was made. The count of (c) stands in the
line of Terras, Everett and Lagarias, and both it and the
families of (e) may well be known for general $q$.

## Standing

Proved at tier 0 relative to its inputs. The card and the proof
were written by Claude Fable. No independent review is filed, and
no Lean declaration covers the claim. Clauses (c), (d) and (e)
use only the parity words, the product formula of an orbit and
L15325, which is elementary. Clauses (a) and (b) use Lemmas 3.1
to 3.4 and 5.1 of the proof of L15324 at another value of the
tilt, and through them Lemma 3.3 of the proof of L15323 at
$q=1$, so a gap in those proofs would reach (a) and (b). L15322,
L15323, L15324 and L15325 are themselves at tier 0 without
review. L15324 lists L15072 among its dependencies; the lemmas
used here do not use it, so this claim does not rest on L15072
or on the Subspace Theorem.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]]
supplies, through its proof and not through its statement, the
sign, affine and product facts, the record cells with masses
that do not depend on $q$ (its Lemmas 3.1 to 3.4), the reduction
of an orbit that stays large to a target with $D_i\le0$ (the
first paragraph of the proof of its Lemma 4.1), and the
reduction of $W(y)$ to the sum of $1/z$ over the targets
$z\leadsto y$ (its Lemma 5.1). Its Lemma 2.1 and its statement
are not used.
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
supplies the definitions of $P(y)$, $m_y$ and $W(y)$, the parity
words (fact (1.6) of its proof), and, inside Lemma 3.3 of the
proof of L15324, the recursion for record cells at $q=1$, which
rests on the residue estimate T1; the walk estimate
`walk_averaging` (a) of the paper bounds the strip masses.
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
supplies the class translation, clause (a), which carries a
record cell of $T_q$ to a record cell of $T$ inside Lemma 3.2
of the proof of L15324, and at $q=1$ the residue sum of its
clause (c), which is T1.
[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|L15325]]
supplies the cycle of a word at $q=2^n-3^j$ (its clause (a)),
the counts at $j=\lfloor n/2\rfloor$ (its clause (c)) and the
limit on thresholds (statement 2 of its clause (d)).

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_proof|proof]],
whose opening list names the places where the offset enters.
Check the numerical bounds (1.2); Lemma 2.1 and its two uses;
Lemma 2.3, where a start is recovered from its word, its target
and its date; the passage in Section 3 that says which lemmas of
the proof of L15324 are used at the tilt $\eta_0-\eta$ and why
they do not need L15072; Lemma 6.1 and the three sums of
Proposition 6.2; and the two families of Section 8 with Lemma
8.4. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/_index|finite tests]]
check the parity words, the integer inequalities of (1.2), the
two counts of words and their closed forms, the block count of
(c) against brute force, Lemma 2.3, and the cycles of clause (e)
for $8\le n\le16$. They do not test the record cells or any
asymptotic count.

## Roadmap

Proved relative to L15322, L15323, the proof of L15324 and
L15325. Open here: the case $\eta=\eta_0$ of (a) and (b); a
limit of the kind (d) or (e) for the visit bound (b); and the
best exponent of a bound uniform in $q$ from a height $Q^A$ on,
for $1<A$ below the threshold of L15324 (e). The question of
L15324, whether its threshold for the count of starts with the
exponent $g$ can be lowered to $1/(1-g)$, is settled here only
for exponents below $\eta_0$. The sums over targets of L15323
(b) with constants that do not depend on $q$ stay open.
