---
name: theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs
desc: |
  For 3x+b with odd b>=-1, 5x+1 and every map with a descent cy to y
  and a growing branch (an+b)/d, b nonzero and a prime to cd, no
  synchronous relation in a base dependent on c holds all orbit pairs
  above a threshold and no reversed one. It can fail for b=0. It says
  nothing about orbits: the barrier also holds for maps with extra
  cycles. For 3x+1 it adds nothing to what is on file.
tags: []
sources: []
id: L15203
statement: |
  Let H be a finite set of positive integers, f a map from the
  positive integers outside H to the positive integers, and B>=0 an
  integer with every element of H at most B. An orbit pair above B
  is a pair (n,f^t(n)) with t>=1 and f^i(n)>B for 0<=i<t. Let
  a,c,d>=2 and b be integers with b nonzero, a>d and gcd(a,cd)=1.
  Assume that (cy,y) is an orbit pair above B for every integer y>B,
  and that (n,(an+b)/d) is an orbit pair above B for every integer
  n>B with d | an+b. Put
  Y={y>=1 : for every N>=1 some j>=0 has a^N | (a-d)c^j y+b}.
  Let k>=2 be a base with k^q=c^v for some integers q,v>=1. Call a
  relation S synchronous on a set E of positive integers if some
  finite automaton decides S(x,y) correctly for all x,y in E, reading
  the canonical base-k numerals low digit first with equal powers of
  k aligned and only the high end of the shorter numeral padded, with
  zeros or with a fixed new symbol. For y_0 in Y with y_0>B let
  E(y_0) consist of y_0 and of all x in Y such that (x,y_0) is an
  orbit pair above B.
  (i) Y is a nonempty union of residue classes to one modulus. If S
  is synchronous on E(y_0) and contains every orbit pair above B with
  both entries in E(y_0), then there are z,w in E(y_0) with w>z>y_0
  such that (z,w) is an orbit pair above B and both S(z,w) and S(w,z)
  hold.
  (ii) Hence no relation synchronous on the positive integers
  contains every orbit pair above B and the reverse of none. If one
  contains every orbit pair above B, it is not well founded. If one
  is transitive and contains (n,f(n)) for every n>B, then S(z,z)
  holds for infinitely many z in Y.
  (iii) Let V be a set of positive integers with f(n) in V for every
  n in V outside H, and suppose V omits some y_0>B in Y. Then E(y_0)
  is disjoint from V, so (i) applies to relations given only outside
  V. If moreover f(cy)=y for every y>B and f(n)=(an+b)/d for every
  n>B with d | an+b, then no irreflexive transitive relation on Y
  minus V that is synchronous there contains (n,f(n)) for every n>B
  with n and f(n) both in Y minus V.
  (iv) For odd a>=3 and odd b>=2-a let T_{a,b}(n)=n/2 for even n and
  (an+b)/2 for odd n. With H empty, c=d=2 and every B>=0 this map
  satisfies all the assumptions, so (i)-(iii) hold in every base
  k=2^m, m>=1. For a=3 the set Y consists of the y in which 3 has the
  same exponent as in b. For the shortcut map T=T_{3,1} it is the set
  of integers prime to 3, and halting T at 1 changes no orbit pair
  above B when B>=1.
  [map: shortcut T and T_{a,b}]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_proof|_proof]]: The growing branch lands exactly on c^j y from a start with
fewer digits. A chain of such landings and a repeated automaton
state turn a forced pair into the reverse of an orbit pair.

[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/evidence/_index|evidence/]]: Exact integer checks of the power lemma, the set Y, the landings
and forced pairs for eleven maps and settings, the state transfer,
and the refutation of every complete deterministic automaton with
two states for three maps.

***

**For $3x+b$ with odd $b\ge-1$, for $5x+1$ and for every map with a
descent $cy\mapsto y$ and one growing branch $n\mapsto(an+b)/d$ with
$b\ne0$ and $a$ prime to $cd$, a finite automaton that reads two
numerals digit by digit in base $c$ cannot accept all orbit pairs above
a threshold and refuse all reversed ones.**

## Statement

Let $H$ be a finite set of positive integers and
$f:\mathbb Z_{>0}\setminus H\to\mathbb Z_{>0}$. Let $B\ge0$ be an
integer such that every element of $H$ is at most $B$. An **orbit pair
above $B$** is a pair $(n,f^t(n))$ with $t\ge1$ and $f^i(n)>B$ for
$0\le i<t$. Its end $f^t(n)$ may be at most $B$. Its **reverse** is
$(f^t(n),n)$.

Let $a,c,d\ge2$ and $b\ne0$ be integers with $a>d$ and
$\gcd(a,cd)=1$. Assume two things.

- **Descent.** $(cy,y)$ is an orbit pair above $B$ for every integer
  $y>B$.
- **Growing branch.** With $g(n)=(an+b)/d$, the pair $(n,g(n))$ is an
  orbit pair above $B$ for every integer $n>B$ with $d\mid an+b$.

Put
$$
 Y=\{y\ge1:\text{ for every }N\ge1\text{ some }j\ge0\text{ has }
 a^N\mid(a-d)c^jy+b\}.
$$
Let $k\ge2$ satisfy $k^q=c^v$ with $q,v\ge1$. A relation $S$ is
**synchronous on** a set $E\subseteq\mathbb Z_{>0}$ if a finite
automaton decides $S(x,y)$ correctly for all $x,y\in E$. It reads the
canonical base-$k$ numerals low digit first, with equal powers of $k$
in one column. Only the high end of the shorter numeral is padded,
with zeros or with a fixed new symbol. For $y_0\in Y$ with $y_0>B$ let
$$
 E(y_0)=\{y_0\}\cup\{x\in Y:(x,y_0)\text{ is an orbit pair above }B\}.
$$

1. $Y$ is a nonempty union of residue classes to one modulus. If $S$
   is synchronous on $E(y_0)$ and contains every orbit pair above $B$
   with both entries in $E(y_0)$, then there are $z,w\in E(y_0)$ with
   $w>z>y_0$ such that $(z,w)$ is an orbit pair above $B$ and
   $$
    S(z,w),\qquad S(w,z).
   $$

2. Hence no relation synchronous on $\mathbb Z_{>0}$ contains every
   orbit pair above $B$ and the reverse of none. A synchronous
   relation that contains every orbit pair above $B$ is not well
   founded. If it is transitive and contains $(n,f(n))$ for every
   $n>B$, then $S(z,z)$ holds for infinitely many $z\in Y$.

3. Let $V\subseteq\mathbb Z_{>0}$ satisfy
   $f(V\setminus H)\subseteq V$ and omit some $y_0>B$ in $Y$. Then
   $E(y_0)\cap V=\emptyset$, so part 1 applies to relations given only
   outside $V$. Suppose moreover that $f(cy)=y$ for every $y>B$ and
   $f(n)=g(n)$ for every $n>B$ with $d\mid an+b$. Then no irreflexive
   transitive relation on $Y\setminus V$ that is synchronous there
   contains $(n,f(n))$ for every $n>B$ with $n,f(n)\in Y\setminus V$.

4. For odd $a\ge3$ and odd $b\ge2-a$ let $T_{a,b}(n)=n/2$ for even $n$
   and $(an+b)/2$ for odd $n$. With $H=\emptyset$, $c=d=2$ and every
   $B\ge0$ this map satisfies all the assumptions. So parts 1 to 3
   hold in every base $k=2^m$, $m\ge1$. For $a=3$ the set $Y$ consists
   of the $y$ with $v_3(y)=v_3(b)$. For $T=T_{3,1}$ it is the set of
   integers prime to 3, and halting $T$ at 1 changes no orbit pair
   above $B$ when $B\ge1$.

## What it says

A finite automaton sees two aligned numerals, and it must be right
only above $B$. It still cannot tell "$n$ reaches $m$" from "$m$
reaches $n$". The forward pair $(z,w)$ is a genuine piece of an
orbit. The pair $(w,z)$ is only accepted by the automaton, and it
need not follow an orbit.

Part 1 does not require $S$ to be transitive. It asks for correct
answers only on $E(y_0)$, the integers of $Y$ that reach one target.
The numerals may also be read high digit first with padding on the
left. The paired word is then reversed, and the reversal of a regular
language is regular.

The two assumptions hold for $3x+b$ with odd $b\ge-1$, for $5x+1$ and
for $7x+1$ in the form $T_{a,b}$. For $a=3$ and $a=5$ the set $Y$ is
fixed by the exponent of $a$ in $y$. For $7x+1$ it is the set of
$y\equiv1,2,4\pmod7$. The assumptions allow the descent and the
branch to take several steps, as $n\mapsto3n+1\mapsto(3n+1)/2$ does.

Small cases are explicit. For $T$ the pairs $(8,2)$ and $(227,512)$
are orbit pairs above 1. Take a complete deterministic automaton with
two states that reads zero-padded binary numerals low digit first. If it
accepts $(8,2)$, it also accepts $(512,227)$. Nondeterministic and
incomplete automata count in the theorem too. The proof makes them
deterministic and complete before it counts states.

## What it does not give

It gives nothing about orbits, and so nothing towards the exclusion
of cycles or of divergent orbits. The same barrier holds for
$T_{3,-1}$, which has the cycles through 5 and 17, and for $T_{5,1}$,
which has the cycles through 13 and 17. So it cannot tell $3x+1$ from
maps on which the analogue of the conjecture is false. It does not
come from those cycles either. The largest member of the cycles of
$T_{3,-1}$ through 1, 5 and 17 is 136, and the statement holds there
for every $B\ge136$, where none of the three lies above $B$.

For $T$ itself it adds nothing to what is on file, as the next section
explains.

Containing the single steps is not enough. A synchronous relation that
contains them but omits longer orbit pairs need not be excluded, and
such a relation is not transitive. For example,
$\{(n,T(n)):n>1\}$ is synchronous, contains every step, and is well
founded exactly when the Collatz conjecture holds.

The bases are those with $k^q=c^v$, so only powers of 2 for the maps
$T_{a,b}$. The statement does not cover numerals aligned at their
leading digits or two heads that move independently. It gives no
density of the points $z$. For a complete deterministic automaton with
$Q$ states the proof uses at most $Q(Q+3)/2$ orbit pairs, but the
integers in them grow too fast for a practical search.

The coprimality of $a$ and $c$, the descent, the growing branch and the
condition $b\ne0$ are each needed. Section 8 of the
[proof page](_proof.md) gives maps with synchronous strict orders that
contain every step. In the first example
only $\gcd(a,c)=1$ fails. It covers every $a$ and $c$ with a common
prime that does not divide $b$, once $B$ is large enough, such as
$a=4$, $b=1$, $d=3$, $c=2$ with every $B\ge0$. In the second the
descent is missing, and in the third no branch grows. In the fourth
only $b\ne0$ fails. It covers $b=0$ for all pairwise coprime $a,c,d$
and every $B\ge0$, such as $a=5$, $d=3$, $c=2$. The bound $d\ge2$ is
not used in the proof.

## What was on file and what is new

For $T$ all of it is on file or follows directly from what is.
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
excludes a synchronous strict order in base 2 that contains the steps,
also on the integers prime to 3 and on complements of invariant sets.
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430]]
gives a cycle, with no bound on its length, in every synchronous
relation that contains the orbit pairs above 1. Both are recovered
here with $f=T$, $B=1$ and $k=2$.

The two-way comparison for $T$ is on file as well.
[[theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_index|L14156]]
gives $S(u,v)$ and $S(v,u)$ on orbits of $T$ in every base, not only
in powers of 2, and for a positive lower density of $u$. For $T$ at
$B=1$ that is more than part 2 gives. In base 2 the theorem
`thm_run_pair_cycles` (b) of
`paper/parts/p06_certificates/automatic_relations.tex` gives it on
every nonempty set of integers prime to 3 that contains, with each
member, its predecessors above 1 that are prime to 3. Its corollary
`cor_no_automatic_strict_order` gives a point $S(z,z)$ on such a set
when $S$ is transitive and contains the steps there. That covers
complements of invariant sets without the assumption of L9486 that
$n\in V$ exactly when $2n\in V$. The section on related work,
`paper/parts/front_matter/related_work.tex`, reports that a preprint it
cites also proves opposite comparisons in base 2 for relations that
contain the halted orbit pairs of $T$. The preprint was not read for
this card.

The theorem of the paper and its corollary give parts 1 to 3 for $T$ at
every threshold. Let $y_0>B$ be prime to 3. An orbit that meets
infinitely many of the numbers $2^iy_0$ returns to $y_0$, so it is
periodic and bounded, which is impossible. Hence some
$y'=2^iy_0>\max(B,1)$ lies on no orbit started in $[1,\max(B,1)]$. The
integers prime to 3 that reach $y'$, with $y'$ itself, form a set as in
the theorem. All of them exceed $B$ and lie in $E(y_0)$. The theorem on
this set gives part 1, and the corollary gives the transitive clauses of
parts 2 and 3. The same follows in base $2^m$, since grouping binary
digits by $m$ turns a base-$2^m$ automaton into a binary one. The
transfer step of the proof here, which closes a two-way comparison
without lengthening a string of zeros, is the one of that theorem.

[[theory/models_computation/L347_automatic_certificate_kills/_index|L347]]
treats automatic certificates for $T$ at any threshold $N_0$. These are
synchronous binary relations that contain $(T(n),n)$ for $n\ge N_0$, are
closed under composition with these pairs and are irreflexive. L347
excludes them up to four states, and its statement lists five states as
open. By Corollary 0.3 of its proof page the converse of such a relation
contains every orbit pair above $N_0-1$ and the reverse of none. So part
2 excludes them for every number of states, five included, and the
theorem of the paper already does.
[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|L15204]]
states this consequence, for $T$ and for the maps of this card.

[[theory/models_computation/L7713_regular_level_and_reachability_bounds/_index|L7713]]
treats the separators of part 2 for $T$ at $B=1$ in base 2. It shows
that a deterministic automaton, reading low digit first, that accepts
the orbit pairs above 1 and refuses their reverses and the diagonal has
at least 170 states. Part 2 says that there is none of any size, and so
do L14156 and the theorem of the paper.
[[theory/models_computation/L7721_diagonal_return_separation/_index|L7721]]
gives at least eighteen states for an irreflexive transitive relation
that contains the steps of $T$ from $n>1$. By L9486 there is no such
relation.

New to the corpus are the class of maps, with the set $Y$ described
for general $(a,b,c,d)$, the landing on $c^jy$ for any such branch, and
the examples that show which assumptions are needed. For $3x-1$ and
$5x+1$ two kinds of remark are on file.

Remarks of the first kind use the known cycles. The proof page of L9486
notes that a transitive relation containing the steps of a cycle is
reflexive on it. The card of L347 notes that the cycle of $3x-1$
through 5 makes the conditions of a certificate unsatisfiable. The
section "Four control cycles" of the
[[research/models_computation/automatic_order_exploration/_index|page on automatic orders]]
notes that no well-founded relation contains all steps of a cycle of
$3x-1$ through 5 or 17 or of $5x+1$ through 13 or 17. The page on
[[research/models_computation/automatic_order_compatibility/centre_renewal/controls|control cycles]]
notes that the cycles of $3x-1$ through 5 and of $5x+1$ through 13
prevent a strict order that contains every step. Other pages repeat
such remarks, among them the proof pages of
[[theory/models_computation/L7714_regular_invariant_partial_comparison/_index|L7714]],
[[theory/models_computation/L9483_padding_rank_increments/_index|L9483]]
and
[[theory/models_computation/L9485_automatic_scalar_output_obstruction/_index|L9485]],
which treat comparisons for $T$. None of these cycle remarks says
anything at thresholds above the cycles.

Remarks of the second kind use expanding periodic 2-adic points and
large positive starts near them, and not the cycles.
[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600]]
proves for $T$ that a transitive relation containing every step holds
for some $x<y$ arbitrarily close to each such point, so it is not
locally numerical there.
[[theory/models_computation/L7601_endpoint_window_order_obstruction/_index|L7601]]
excludes for $T$ the transitive well-founded relations that contain
every step and are decided by bounded windows at the first and last
difference and a finite state of the common prefix. The proof page of
L7600 carries its obstruction over to $3x-1$ and $5x+1$. The
[[research/models_computation/automatic_order_exploration/constructions/_index|page of construction tests]]
says that both obstructions hold for these two maps. The proof page of
[[theory/models_computation/L7707_automatic_finite_height_cut/_index|L7707]],
which bounds the finite-height part of a synchronous strict order for
$T$, notes that its periodic points and its pumping argument also apply
to them. All of these concern transitive relations that contain every
step. They exclude special classes of such relations or restrict their
form. They do not exclude general synchronous relations, and they do
not treat relations that are not transitive.

[[theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_index|L14155]]
is not a special case. It treats transitive relations read by two
independent heads, in two bases that may differ.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library cards and the paper were searched for
synchronous and regular relations and comparisons, automatic orders and
automatic certificates, orbit pairs, run pairs, reversed pairs,
separators, two-cycles, expanding and coprime branches,
multiplicatively dependent bases and remarks on the control maps $3x-1$
and $5x+1$, and for every page that cites L347, L7600, L7601, L7713,
L7721, L9486, L13430 or L14156. No page states the result for a map
other than $T$, apart from the card of L15204, which takes it from this
claim. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument on the
[proof page](_proof.md), which is complete on its own. No review under
`docs/verification.md` is filed.

**Dependency roles.** None. The statement and the proof use no other
claim and no theorem from the literature. The claims named above are
compared with the result and not used.

## How to verify

Read the [proof](_proof.md). Check that the landing in Section 3 is an
exact integer path whose start has few enough digits, that every
source used exceeds $B$, and that the state after the low block
depends on $z$ alone. The [evidence](evidence/_index.md) tests the
finite steps with exact integers on eleven maps and settings. For three
of the maps it refutes every complete deterministic automaton with two
states. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/evidence/main.py
```

## Roadmap

The stated results are proved and nothing in them is open. Three
questions are not settled here:

- whether part 2 holds for these maps in a base that is
  multiplicatively independent of $c$. For $T$ at $B\le1$ L14156 gives
  it. For $T$ at every threshold part (iv) of
  [[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|L15204]]
  excludes, in every base, a synchronous strict order that contains the
  steps. It does not settle part 2 for relations that are not
  transitive;
- what happens when $\gcd(a,c)>1$ and every common prime of $a$ and
  $c$ divides $b$. When some common prime does not divide $b$, the
  conclusion fails for the first map in Section 8 of the
  [proof page](_proof.md), for every $B$ with $(a-d)(B+1)+b>0$;
- what happens when $b=0$ and $\gcd(c,d)>1$, for example with $a=3$ and
  $c=d=2$. When $\gcd(c,d)=1$, the conclusion fails for the fourth map
  in Section 8 of the proof page, for every $B$.
