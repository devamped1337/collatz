---
name: theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements
desc: |
  Formal lists of 5+2n unit displacements at the coprime pairs
  (8+3n,13+5n), n>=1, make the integer M of L15013 vanish at the
  unique largest gap; the first has seven at (11,18). Up to k=18 no
  other list with entries in {-1,0,1} does so, apart from one rotated
  companion at each of these pairs, and no list of three unit changes
  does up to k=30. Every vanishing list found has a zero gap, so no
  integer cycle is affected.
tags: []
sources: []
id: L15215
statement: |
  Use the notation of L15013 with c=4 and h l=1 mod k: for coprime
  2<=k<l<2k put D=2^l-3^k, E_t=floor(t l/k), take a k-periodic
  list d_t in {-1,0,1} with gaps e_t=E_(t+1)-E_t+d_(t+1)-d_t, let
  B_t=4(2^d_t-2^(d_(t-h)-chi_t)), mark exactly the times with
  B_t!=0, and let M be the integer of L15013 for each intermark
  distance G ending at s; q is the odd part of the reduced
  denominator of the rational return x_0.
  (i) For n>=1 put k=8+3n, l=13+5n and let d be (0,-1,-1,-1,0,-1,0,1)
  followed by n copies of (1,0,1), a list with 5+2n entries +-1.
  Then gcd(k,l)=1, h=k-3, and B is (3,-2,0,-2,-4,-6), then 3n-1
  zeros, then (4,2,6). The distance G=3n ending at s=k-3 is the only
  one above 2, and there M=0. The gaps are (0,2,1,3,1,2,3,2), then
  n-1 copies of (0,3,2), then (0,3,1); n+1 of them are zero. The
  return is x_0=8, so q=1.
  (ii) At n=1, (k,l)=(11,18), D=84997, h=8 and
  d=(0,-1,-1,-1,0,-1,0,1,1,0,1). Here M=0 at s=8 (G=3), and M equals
  3D,6D,2D,4D,2D,2D,2D at the distances ending at s=0,1,3,4,5,9,10.
  (iii) Among all lists with entries in {-1,0,1} at the coprime pairs
  with 3<=k<=18 and k<l<2k, M vanishes at some intermark distance
  only for the lists of (i) with n<=3 and, at the same pairs, the
  lists (1,0,1,1,-1,-1,-1,0,-1,0,1) followed by n-1 copies of
  (1,0,1), whose return is x_0=4; each vanishes at exactly one
  distance, G=3n, ending at s=k-3 and at s=0 respectively.
  (iv) No list with exactly three entries +-1 and zeros elsewhere, at
  a coprime pair with 3<=k<=30 and k<l<2k, has M=0 at any intermark
  distance. Exactly ten such lists have q=1: two at (3,5), seven at
  (5,8), and (1,1,0,0,0,0,-1) at (7,11), whose gaps
  (1,1,1,2,1,1,4) are positive and whose return is x_0=-17.
  [map: formal gap lists of shortcut T]
status: proved
tier: 0
depends_on: [L15013]
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/_proof|_proof]]: At the pairs (8+3n,13+5n) the floors are ceil(5t/3)-1, so the
coefficients and the exponents near the largest gap do not depend
on n, and the nine-term sum cancels. The orbit of 8 closes. The
censuses reduce to the lists with q=1 by L15013 (i). The companion
lists are rotations of the family, with return 4.

[[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence/_index|evidence/]]: Recompute the vanishing gap integer at (11,18) and along the
family (8+3n,13+5n), find every list with q=1 among the lists
with entries in {-1,0,1} to k=18 and with three unit changes to
k=30, and sweep every gap directly in the smaller ranges.

***

**The integer at a cut of L15013 can vanish for formal lists of unit
displacements: an explicit list of seven at $(11,18)$ does so, and
it starts a family at infinitely many coprime pairs.**

## Statement

Use the notation of
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013, whose coefficients, marks and integer $M$ this card evaluates]].
Let $2\le k<\ell<2k$ be coprime, $D=2^\ell-3^k$,
$E_t=\lfloor t\ell/k\rfloor$ and $h\ell\equiv1\pmod k$, so that
$\nu=1$ and $\chi_t=[t\equiv0\bmod k]$. A $k$-periodic list
$d_t\in\{-1,0,1\}$ has gaps $e_t=E_{t+1}-E_t+d_{t+1}-d_t$. Put

$$
 B_t=4\bigl(2^{d_t}-2^{d_{t-h}-\chi_t}\bigr),\qquad
 M=\sum_{i=0}^{m}B_{s+i}\,3^{m-i}\,2^{E_{s+i}-E_s},
$$

with marks exactly at the times where $B_t\ne0$, for an intermark
distance $G$ ending at $s$ and $m=k-G$. Let $q$ be the odd part of
the reduced denominator of the rational return $x_0$.

1. For $n\ge1$ let $k=8+3n$, $\ell=13+5n$, and let $d$ be
   $(0,-1,-1,-1,0,-1,0,1)$ followed by $n$ copies of $(1,0,1)$, a
   list with $5+2n$ entries $\pm1$. Then $\gcd(k,\ell)=1$,
   $h=k-3$, and $B$ is $(3,-2,0,-2,-4,-6)$, then $3n-1$ zeros, then
   $(4,2,6)$. The distance $G=3n$ ending at $s=k-3$ is the only
   distance above two, and there $M=0$. The gaps are
   $(0,2,1,3,1,2,3,2)$, then $n-1$ copies of $(0,3,2)$, then
   $(0,3,1)$, with $n+1$ zeros. The return is $x_0=8$, so $q=1$.

2. At $n=1$ the pair is $(11,18)$, $D=84997$ and $h=8$. The list
   $(0,-1,-1,-1,0,-1,0,1,1,0,1)$ has seven unit displacements. Its
   integer vanishes at $s=8$, where $G=3$, and equals
   $3D,6D,2D,4D,2D,2D,2D$ at the distances ending at
   $s=0,1,3,4,5,9,10$.

3. Among all lists with entries in $\{-1,0,1\}$ at the coprime
   pairs with $3\le k\le18$, $M$ vanishes at some distance only for
   the lists of part 1 with $n\le3$ and, at the same pairs, the
   lists $(1,0,1,1,-1,-1,-1,0,-1,0,1)$ followed by $n-1$ copies of
   $(1,0,1)$. These companions have return $x_0=4$. Each list
   vanishes at exactly one distance, $G=3n$, ending at $s=k-3$ and
   at $s=0$ respectively.

4. No list with exactly three entries $\pm1$ and zeros elsewhere,
   at a coprime pair with $3\le k\le30$, has $M=0$ at any distance.
   Exactly ten such lists have $q=1$: two at $(3,5)$, seven at
   $(5,8)$, and $(1,1,0,0,0,0,-1)$ at $(7,11)$. The last has
   positive gaps $(1,1,1,2,1,1,4)$ and return $x_0=-17$.

## What it says

[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (ii) proves that $M\ne0$ at every gap for two distinct unit displacements]].
Part 1 shows that this nonvanishing does not extend to all formal
lists of unit displacements. It fails at the unique largest gap,
which is the gap that a size comparison would use. The failure
occurs at infinitely many coprime pairs, with $5+2n$ displacements
at $k=8+3n$. The census of part 3 shows that, with entries in
$\{-1,0,1\}$, the smallest instance is the list of part 2 and its
companion, at $k=11$.

The mechanism is visible in the states. From time six onward they
run through $13,5,4$ repeatedly: the formal loop $4\to13\to5\to4$
with gaps $0,3,2$. A state therefore recurs $3=k-h$ steps later,
with the same displacement, which a positive primitive list cannot
do. In the notation of the proof of L15013, equal states and
displacements at the times $6$ and $9$ give $v_6=0$. Since $B_t=0$
for $6\le t\le k-4$, its recurrence carries this to $v_{k-3}=0$,
and there $Dv_s=3^{G-1}M$, so $M=0$. The proof page does not rely on
this explanation; it evaluates the sum. Each further copy of the loop
adds $(3,5)$ to the pair and lengthens the largest gap by three. The
companion lists of part 3 have the same cyclic gap list, read from
time $k-3$, where the state is $4$.

By [[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013 (i)]],
$M=0$ at one distance forces $q=1$ when $\nu=1$. So every vanishing
list has a return in $\mathbb Z[1/2]$. The lists of parts 1 and 3
have the integer returns $8$ and $4$. Part 4 shows that the
classification of formal closure in L15014 (iii) does not extend to
three unit changes with positive gaps. The list at $(7,11)$ is the
cycle of $3x+1$ through $-17$, with $D=-139$.

## What it does not give

It gives no classification of the lists with a vanishing $M$. It
gives one infinite family, its companions to $k=18$, and the
exhaustive census to $k=18$ for entries in $\{-1,0,1\}$. At
$(19,31)$ the same search finds three further vanishing lists, which
run twice through the eight states $8,25,19,29,11,17,13,5$ and once
through the loop. The evidence checks them, but they are not part of
the statement, and this search covers no other pair with $k\ge19$.
Whether $M$ can vanish for three unit changes at some $k>30$ is open.

Nothing follows for cycles, and nothing is gained towards
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the absence of nontrivial positive cycles]].
At a coprime pair a list of positive gaps is primitive, since a
repetition would divide both $k$ and $\ell$. By L15013 (ii) it has
$M\ne0$, so every list with a vanishing $M$ has a gap that is zero or
negative. The lists of part 1 have $n+1$ zero gaps. No exclusion on
file is weakened. At $(11,18)$ the size test of L15013 (i) fails at
every distance, since $3^G|D|\le2WU$ with $W=15$ and $G\le3$, so
$q=1$ there is consistent with that bound whatever $M$ is.

The family has $5+2n$ displacements among $k=8+3n$ positions, more
than half of them. It says nothing about lists whose number of
changes is small compared with $k$. Those are the lists an extension
of L15014 would need.

The statement concerns formal gap lists of the shortcut map. Both
$M$ and $q$ depend only on $(k,\ell)$ and the list. Replacing $3x+1$
by $3x-1$ negates the states, so every part holds for that control
map with each return $x_0$ replaced by $-x_0$. The list at $(7,11)$
then gives the positive cycle of $3x-1$ through $17$, so the analogue
of the conjecture is false there.

## What was on file and what is new

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013]]
says under "What it does not give" that for formal lists the
difference in its proof may vanish. Part 1 gives explicit instances
at infinitely many pairs. L15014 (ii) proves nonvanishing for two
unit displacements, and L15014 (iii) classifies formal closure at
total displacement one and two. Its roadmap leaves open which
further formal lists allow the lifted sum to vanish. This card
answers that question in part: an infinite family does, and the
censuses of parts 3 and 4 list every instance in their ranges.
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 excludes three unit changes with positive gaps only at convergent pairs]];
$(7,11)$ is not one. The cycle through $-17$ is classical.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library
cards were searched for `84997`, `(11,18)`, `(14,23)`,
`lifted sum`, `further formal`, `difference in the proof`,
`formal lists`, `formal cycle`, `can vanish`, `may vanish`,
`vanishing lift`, `repeated state`, `three changes`, `three unit`,
`seven unit`, the gap list `0,2,1,3,1,2,3,2,0,3,1`, the state
sequences `25,19,29` and `4,13,5`, and `8+3n`. The hits at
$(11,18)$ and $84997$ concern other words at that pair, such as the
literal word of L12296. No page states a vanishing $M$ for a list
of unit displacements. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the proof from the
definitions and clause (i) of L15013 and ran the censuses. A second
reader checked the proof of part 1 by hand and recomputed part 2 and
both censuses with separate code. No review under
`docs/verification.md` is filed.

**Dependency roles.** Tier 0
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013]]
supplies the definitions of $B_t$, the marks, $M$ and $q$ in which
the statement is written. Its clause (i), that
$|D|/\gcd(|D|,M)=Q$ with $Q=q$ at $\nu=1$, reduces the censuses of
parts 3 and 4 to the lists with $q=1$. Beyond the direct sweep
described in the evidence, those two parts rest on this unreviewed
tier 0 clause. Parts 1 and 2 and the returns of the companions are
direct computations and use only the definitions. Clause (ii) of
L15013 serves only the remark on cycles above, not the statement.

## How to verify

Read the [proof](_proof.md): the floors at the pairs
$(8+3n,13+5n)$, the coefficients, the nine-term sum that vanishes,
the orbit of $8$ and the shift that gives the companions. Then run
the [exact census](evidence/_index.md), which also sweeps every gap
of every list directly for $k\le10$, at $(11,18)$ and for three
changes with $5\le k\le16$.

## Roadmap

- [x] Find formal lists of unit displacements with $M=0$ at the
  largest gap, at infinitely many pairs.
- [ ] Classify the lists with a vanishing $M$. Every instance found
  contains a repeated formal state, so a classification may start
  from the formal loops of the shortcut map.
- [ ] Decide whether three unit changes can give $M=0$ at some
  $k>30$, or for a fixed number of changes once $k$ is large.
