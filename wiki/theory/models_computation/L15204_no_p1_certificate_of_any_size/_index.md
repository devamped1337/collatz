---
name: theory/models_computation/L15204_no_p1_certificate_of_any_size
desc: |
  No P1 certificate of L347 exists for the shortcut map, with any
  number of states and at any threshold, and none in any other base.
  The same holds for 3x-1, 5x+1 and similar maps in bases tied to
  their descent. Such a certificate exists exactly when a synchronous
  strict order contains the steps. It says nothing about cycles or
  divergent orbits.
tags: []
sources: []
id: L15204
statement: |
  Let H be a finite set of positive integers, f a map from the
  positive integers outside H to the positive integers, k>=2 a base
  and N0>=1 an integer above every element of H. A relation on the
  positive integers is synchronous in base k if a finite automaton
  decides it from the canonical base-k numerals, low digit first,
  equal powers of k aligned, only the high end of the shorter numeral
  padded, with zeros or with a fixed new symbol. A certificate for f
  in base k at N0 is a synchronous relation U with (a) U(f(n),n) for
  every n>=N0, (b) U(x,n) whenever n>=N0 and U(x,f(n)), and (c) U(x,x)
  for no x. For f=T, the shortcut map T(n)=n/2 for even n and
  (3n+1)/2 for odd n, and k=2 this is a P1 certificate of L347,
  restricted to positive integers.
  (i) T has no P1 certificate, at any threshold N0>=1 and with any
  number of states. Call it a forced verdict at N0 to accept
  (T^j(z),T^i(z)) or to refuse (T^i(z),T^j(z)), where z>=1, 0<=i<j and
  T^l(z)>=N0 for i<=l<j. By Corollary 0.3 of L347 clauses (a)-(c)
  imply all of them. For all N,N0>=1 some set of at most N(N+3)/2
  forced verdicts at N0 is met in full by no complete automaton with
  at most N states on zero-padded pairs of binary numerals.
  (ii) Let f, H, B, a, b, c, d satisfy the assumptions of L15203 and
  let k^q=c^v with integers q,v>=1. Then f has no certificate in base
  k at any threshold N0<=B+1. If moreover f(cy)=y for every y>B and
  f(n)=(an+b)/d for every n>B with d | an+b, it has none at any
  threshold. This covers T_{a,b}(n)=n/2 for even n and (an+b)/2 for
  odd n, for all odd a>=3 and all odd b>=2-a, in every base 2^m,
  m>=1.
  (iii) For all f, H, k and N0 as above, f has a certificate in base k
  at N0 if and only if some irreflexive transitive relation P that is
  synchronous in base k contains (n,f(n)) for every n>=N0. From a
  certificate U one may take P(n,m) to mean that {x : U(x,m)} is a
  proper subset of {x : U(x,n)}. From P one may take U(x,y)=P(y,x).
  (iv) T has no certificate in any base k>=2 at any threshold. Hence
  for no k>=2 and N0>=1 does an irreflexive transitive relation that
  is synchronous in base k contain (n,T(n)) for every n>=N0.
  [map: shortcut T, T_{a,b} and the maps of L15203]
status: proved
tier: 0
depends_on: [L347, L14156, L15203]
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15204_no_p1_certificate_of_any_size

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_proof|_proof]]: Finitely many forced verdicts on one chain of integers contradict
each other for N states. Inclusion of rows turns a certificate
into a strict order. For T in other bases, an automatic set
absorbs the orbits that start below the threshold.

[[theory/models_computation/L15204_no_p1_certificate_of_any_size/evidence/_index|evidence/]]: Exact checks of the landings and forced pairs, an exhaustive
refutation of every automaton with at most five states at small
thresholds, exact decisions of the three clauses for many automata,
and the construction of the strict order.

***

**No synchronous automaton of any size is a P1 certificate for the
shortcut map at any threshold, and there is no such certificate in any
other base either. In every base $2^m$ the same holds for every map with
branches $n/2$ and $(an+b)/2$, where $a\ge3$ and $b\ge2-a$ are odd, such
as $3x-1$ and $5x+1$.**

## Statement

Let $H\subset\mathbb Z_{>0}$ be finite,
$f:\mathbb Z_{>0}\setminus H\to\mathbb Z_{>0}$, let $k\ge2$ be a base
and let $N_0\ge1$ be larger than every element of $H$. A relation on
$\mathbb Z_{>0}$ is **synchronous in base $k$** if a finite automaton
decides it from the canonical base-$k$ numerals, low digit first, with
equal powers of $k$ in one column. Only the high end of the shorter
numeral is padded, with zeros or with a fixed new symbol.

A **certificate for $f$ in base $k$ at $N_0$** is a synchronous relation
$U$ such that

- (a) $U(f(n),n)$ for every $n\ge N_0$;
- (b) $n\ge N_0$ and $U(x,f(n))$ imply $U(x,n)$;
- (c) $U(x,x)$ holds for no $x$.

For $k=2$ and $T(n)=n/2$ for even $n$, $T(n)=(3n+1)/2$ for odd $n$, this
is a P1 certificate of
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347]],
which defines the notion, restricted to positive integers.

1. $T$ has no P1 certificate, at any threshold $N_0\ge1$ and with any
   number of states. More precisely, call it a **forced verdict at
   $N_0$** to accept $(T^j(z),T^i(z))$ or to refuse $(T^i(z),T^j(z))$,
   where $z\ge1$, $0\le i<j$ and $T^l(z)\ge N_0$ for $i\le l<j$. By
   Corollary 0.3 of L347 clauses (a) to (c) imply all of them. For all
   $N,N_0\ge1$ some set of at most $N(N+3)/2$ forced verdicts at $N_0$
   is met in full by no complete automaton with at most $N$ states on
   zero-padded pairs of binary numerals.

2. Let $f,H,B,a,b,c,d$ satisfy the assumptions of
   [[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]],
   which excludes synchronous separators for these maps, and let
   $k^q=c^v$ with $q,v\ge1$. Then $f$ has no certificate in base $k$ at
   any threshold $N_0\le B+1$. If moreover $f(cy)=y$ for every $y>B$ and
   $f(n)=(an+b)/d$ for every $n>B$ with $d\mid an+b$, then $f$ has none
   at any threshold. This covers the maps $T_{a,b}$, equal to $n/2$ for
   even $n$ and $(an+b)/2$ for odd $n$, for all odd $a\ge3$ and all odd
   $b\ge2-a$, in every base $2^m$, $m\ge1$.

3. For all $f,H,k,N_0$ as above, $f$ has a certificate in base $k$ at
   $N_0$ if and only if some irreflexive transitive relation $P$,
   synchronous in base $k$, contains $(n,f(n))$ for every $n\ge N_0$.
   From $U$ one may take
   $$
    P(n,m)\iff\{x:U(x,m)\}\subsetneq\{x:U(x,n)\},
   $$
   and from $P$ one may take $U(x,y)=P(y,x)$.

4. $T$ has no certificate in any base $k\ge2$ at any threshold. Hence
   for no $k\ge2$ and $N_0\ge1$ does a strict order that is synchronous
   in base $k$ contain $(n,T(n))$ for every $n\ge N_0$.

## What it says

A P1 certificate at $N_0$, with a check that every $n<N_0$ reaches the
cycle $\{1,2\}$, would prove that $T$ has no other cycle, by Lemma 0.1
of L347. Part 1 says that this method has no instance.

The proof of part 1 uses only forced verdicts. For example $(512,227)$
must be accepted and $(8,2)$ refused at every $N_0\le4$, and no automaton
with two states does both. For more states the pairs come from a chain
$y_0<y_1<\dots<y_N$ in which $y_l$ climbs to $2^jy_{l-1}$ and has at most
$j$ digits. In two of the pairs the same high digits then stand above low
blocks of different lengths. No implication between undecided verdicts
is needed.

In the bases $2^m$ the sign of the constant in $3x+1$ plays no role. The
maps $3x-1$ and $5x+1$ have no certificate in any of these bases at any
threshold, also above their known cycles.

Certificates do exist for other maps. For $n/2$ on even $n$ and $n+2$ on
odd $n$, the relation $U(x,y)$ that places $y$ before $x$ is one at
$N_0=1$, if every even number stands before every odd one, larger even
numbers before smaller ones and smaller odd numbers before larger ones.

By part 3 a certificate is as strong as a synchronous strict order,
although it need not be transitive itself. The thresholds agree.

## What it does not give

It gives nothing about orbits of $T$. The
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of nontrivial cycles]]
would have followed from a certificate and a finite check. Its absence
does not suggest that a cycle exists. In every base $2^m$ the same barrier
holds for $3x-1$, which has the cycles through 5 and 17, and for $5x+1$,
which has the cycles through 13 and 17. So it does not separate $3x+1$
from maps for which the analogue of the conjecture is false. In other
bases part 4 is proved for $T$ only. Whether it holds there for these
maps is not known here.

Clause (b) is needed. The relation $\{(T(n),n):n\ge3\}$ is
synchronous in base 2 and satisfies (a) and (c) at $N_0=3$. It fails
(b). Relations of this kind are not excluded by this claim.

Part 1 does not decide the finite systems of L347. The 5174 words of its
Section 1, at the sixty exponents $40\le m<100$, may or may not be met by
an automaton with five states. Part 1 does not verify the twelve
verdicts of L347 for four states either, at the exponents $39\le m<51$.
Theorem P, Lemma C and the count of surviving automata there are not
affected.

The number of pairs in part 1 is small but the integers are not. From
$y_0=2$, with the least $\ell$ and $j$ that Lemma 2 of the proof page
allows, the construction gives a $y_1$ with 79 binary digits. The
exponent $j$ for $y_2$ is then prescribed modulo $2\cdot3^{137}$, again
with the least $\ell$. So part 1 gives no practical search for a
contradiction.

Numerals aligned at their leading digits, two heads that move
independently, and ranks computed by weighted automata are not covered.
Outside $T$, bases with no power in common with $c$ are not covered.
When the assumptions of L15203 hold only through longer paths, part 2
covers the thresholds up to $B+1$ and no more.

## What was on file and what is new

L347 proves that there is no P1 certificate with at most three states,
by enumeration, and none with at most four, by twelve SAT verdicts that
its evidence does not run again. Its statement says "N = 5 remains open
(compute-bound)". Its door
[[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window]]
sets out the sixty systems above as a way to settle five states. Part 1
settles that question, and every larger number of states, without them. It also
gives the statements for three and four states without a computation.
The door
[[research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification/_index|n4_window_reverification]]
asks for the twelve verdicts themselves. They are not verified again
here. Only the conclusion that L347 draws from them has a second proof.

At the thresholds 1 and 2 more was on file.
[[theory/models_computation/L7713_regular_level_and_reachability_bounds/_index|L7713]]
gives at least 170 states for a deterministic automaton, low digit
first, that accepts the halted orbit pairs $(x,T^r(x))$ and refuses their
reverses and the diagonal. A certificate at $N_0\le2$ becomes such an
automaton when its two numbers are exchanged and the padding symbol of
L7713 is read as zero. Neither step changes the number of states. So
certificates with fewer than 170 states were excluded at these
thresholds. L14156 excludes them there for every number of states and in
every base, since by it a synchronous relation that contains all halted
pairs also contains the reverse of one. For base 2 the section on related
work, `paper/parts/front_matter/related_work.tex`, reports that a
preprint it cites already proves opposite comparisons for such relations.
The preprint was not read for this card.

The door
[[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|third_obligation_class]]
asks which obligations an impossibility proof uniform in the threshold
needs. The proof of part 1 needs only forced verdicts, on pairs of
unbounded depth with the shared high digits at two different positions.
It uses no implications between verdicts that are themselves undecided,
and it does not use the sign of the constant. By part 2 the map $3x-1$
has no certificate in the bases $2^m$ either. This does not conflict with
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]], which the
door cites. L42 refutes proofs of termination that stay valid when the
sign is changed, and part 1 proves no termination.

The door
[[research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture/_index|modulo_base_architecture]]
describes a search for a certificate of the form $B\cup U$ with a fixed
regular part $B$. Such a union would be a P1 certificate, so the search has no
solution.

The door
[[research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|register_avoidance]]
asks for a proof that a certain family of conflicts between forced
verdicts is empty at high thresholds. In that family two orbit segments
share their high digits above one common position. Part 1 does
not decide whether the family is empty, but no answer can lead to a
certificate. The pairs of part 1 are not of that kind, since they share
high digits at two different positions.

For $T$ in base 2, and so in every base $2^m$ by grouping binary digits,
the mathematics was on file. The card of L15203 notes that its part (ii)
excludes these certificates. The theorem
`thm_run_pair_cycles` (b) of
`paper/parts/p06_certificates/automatic_relations.tex` does so as well,
on a set of integers above the threshold that the card of L15203 names.
Part 1 is a short consequence, and its chain is the one of that theorem.
The section "Opposite comparisons at a change of parity" of the same file
reports a further result of the preprint mentioned above: for any strict
binary automatic order and any fixed number of steps, some start above a
cutoff has no descent in the order within that many steps. With one step,
a cutoff of at least $N_0$ and part 3, this gives the first sentence of
part 1 as well, without its count of verdicts.
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
excludes a synchronous strict order in base 2 that contains
$(n,T(n))$ for every $n>1$. By part 3 this is the case $N_0=2$.

For $3x-1$ the card of L347 notes that the cycle through 5 makes the
corresponding conditions unsatisfiable. This excludes certificates at the
thresholds up to 5. The proof page of L9486 notes that a transitive
relation containing the steps of the cycles of $3x-1$ through 5 and 17,
or of $5x+1$ through 13 and 17, is reflexive on them. The smallest
element of the cycle through 17 is 17 for both maps. So by part 3 this
remark excludes certificates for both maps, in every base, at the
thresholds up to 17.

The two kinds of pairs behind the $N(N+3)/2$ verdicts of part 1 are not
new here either. Section 4 of the
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_proof|proof page of L15203]]
builds them for all its maps, and the card of L15203 gives the same
count. Part 1 reads them as forced verdicts and builds the chain for $T$
by a shorter argument.

New to the corpus are the equivalence in part 3, part 2 for the maps
other than $T$, as a consequence of L15203 and apart from the thresholds
up to 17 for $3x-1$ and $5x+1$, and part 4 at thresholds above 2 in
bases that are not powers of 2. L14156 and
[[theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_index|L14155]]
exclude a synchronous strict order in every base when it contains the
steps from every $n>1$. A strict order that contains the steps only from
$n\ge N_0$ need not meet that hypothesis when $N_0>2$.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library cards and the paper were searched for P1
certificates, automatic certificates, descent certificates, inductive and
transition invariants, regular model checking, synchronous relations,
strict orders, separators, five-state automata, orbit pairs and halted
pairs, and for every page that cites L347 or L7713. Apart from pages that
cite this card for it, no page states the result for five or more states
at every threshold except the card of L15203, in a remark. No literature
search was made.

## Standing

Proved at tier 0. The card's author derived the argument on the
[proof page](_proof.md) from the claims below. No review under
`docs/verification.md` is filed.

**Dependency roles.**
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347]],
at tier 0, supplies the definition of a P1 certificate and the forced
verdicts of Corollary 0.3 of its proof page, in whose terms part 1 is
stated. The proof page here derives these verdicts again, and it uses none
of the theorems of L347.
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]],
at tier 0, supplies part 2. Its part (ii) excludes a synchronous relation
that contains every orbit pair above $B$ and the reverse of none, and its
part (iv) checks the assumptions for $T_{a,b}$.
[[theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_index|L14156]],
at tier 0, is used in part 4 only. It gives $R(u,v)$ and $R(v,u)$ on
paths to a target prime to 3 for a synchronous relation $R$ in any base
that contains every halted pair. L14156 rests in turn on
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132 (the density of the predecessors of a target)]]
and
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135 (the coalescence of neighbouring orbits)]],
both at tier 0, and on lemmas of the paper. The main one is the sampling
lemma for automatic sets, `automatic_relations_sampling` in
`paper/parts/p06_certificates/automatic_relations.tex`. Parts 1 and 3
have complete proofs here and depend on no other claim beyond the
definition. Part 2 rests on L15203 and part 4 on L14156, both without a
filed review.

## How to verify

Read the [proof](_proof.md). For part 1 check that the start $x$ in
Lemma 2 has at most $j$ digits, and that the first number of a
certificate pair is the later point of the orbit. For part 3 check that
the witness $x=f(n)$ makes the inclusion proper. For part 4 check that
the set $G$ absorbs every orbit from $[1,B]$ and misses some integer
prime to 3. The [evidence](evidence/_index.md) excludes P1 certificates
with at most five states at the thresholds 1, 2 and 3 by exhaustive
search, without the chain of the proof. It also decides the three
clauses exactly for many automata, maps and bases. From the repository
root:

```sh
uv run --no-sync python wiki/theory/models_computation/L15204_no_p1_certificate_of_any_size/evidence/main.py
```

## Roadmap

The stated results are proved and nothing in them is open. Two questions
are not settled here:

- whether maps other than $T$ that satisfy the assumptions of L15203 have
  a certificate in a base with no power in common with $c$;
- whether an automaton with five states meets all 5174 verdicts of L347
  at some exponent $m\ge40$, which part 1 does not answer.
