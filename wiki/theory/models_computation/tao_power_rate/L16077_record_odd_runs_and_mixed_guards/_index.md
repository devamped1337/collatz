---
name: theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards
desc: |
  When the top of an initial odd run exceeds all heights
  attained from smaller starts, the start supplies a ternary
  residue for which a long odd prefix excludes mergers with
  smaller sources at bounded incoming odd count. The incoming
  even count is unrestricted. The residues include units.
tags: []
sources: []
id: L16077
statement: |
  Use T(2a)=a, T(2a+1)=3a+2 on nonnegative integers.
  Take an integer b>=0, e=v_2(b+1), with T^e(b)>T^i(x)
  for all integers 0<=x<b and i>=0. For t>=0 take the
  formal t-fold odd branch followed by any finite word in
  E(y)=2y and V(y)=(2y-1)/3, including the empty word.
  If at b all inverse values are 3-integral, the resulting
  affine F has F(b)>=b and slope at least one, with equality
  of the slope only for the identity. For integers t,R>=0
  and n>=max(1,b) with n=-1 mod 2^t and n=b mod 3^R, every
  integer m>0 reaching T^t(n) in any number of steps with
  at most t+R odd departures satisfies m>=n. Thus each
  finite catalogue of fixed forward and inverse words misses
  arbitrarily large positive starts at every prescribed
  pair of precisions around (-1,b) for strict descent.
  The b below 20000 satisfying the hypothesis are exactly
  0, 1, 3, 7, 15, 255. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_proof|_proof]]: Descend to the first integral inverse value from a
formal odd run. A record height prevents every further
inverse from reaching a smaller start. Transfer the
bound using the slope and a ternary congruence.

[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence/_index|evidence/]]: Compute the complete list of record starts below 20000.
Check parallel inverse paths on dyadic rationals and
positive integers and replay a merger outside the list.

***

**A record height reached in the initial odd run gives a
ternary residue where even an unlimited number of incoming
halvings cannot yield a smaller source.**

## Statement

Use $T(2a)=a$ and $T(2a+1)=3a+2$ on the nonnegative
integers, continuing at one. For $b\ge0$ integral let
$e=v_2(b+1)$ and suppose
$$
           T^i(x)<T^e(b)\qquad(0\le x<b,\ i\ge0)             \tag{1}
$$
for all integer $x,i$ in that range. Below $20000$ the
complete list of such $b$ is $0,1,3,7,15,255$.

For the forward branch $O(x)=(3x+1)/2$ and inverse
letters $E(y)=2y$, $V(y)=(2y-1)/3$, take $F$ to be $O^t$
followed by any finite inverse word, with $t\ge0$. Both
parts may be empty. Evaluate this formal composition at
$b$, even when $t>e$. If every intermediate inverse value,
including the endpoint, has denominator prime to three,
then $F(b)\ge b$. The slope of $F$ is at least one and a
slope of one forces $F$ to be the identity.

Take integers $t,R\ge0$ and positive $n\ge b$ satisfying
$$
               n\equiv-1\pmod {2^t},\qquad
               n\equiv b\pmod {3^R}.
$$
If $m>0$ is integral and $T^s(m)=T^t(n)$ with $s\ge0$
and at most $t+R$ odd departures from $m$ in those $s$
steps, then $m\ge n$. There is no restriction on the
number of even departures.

## What it says

A fixed word certificate follows a literal forward parity
word from $n$, then reverses a literal path from a proposed
smaller positive integer. For every finite list of these
certificates and every pair of precisions $J,R\ge0$, there
are arbitrarily large $n\equiv-1\bmod 2^J$ with
$n\equiv b\bmod 3^R$ for which none works. The obstruction
occurs even for $b=1,7$, both units modulo three.

## What it does not give

Condition (1) is sufficient. It need not be tested to
apply other merger obstructions. The bound leaves open
methods that use larger forward clocks or pay for extra
incoming odd steps. The pair $(-1,b)$ specifies two
residue conditions and need not describe an integer orbit.

## What was on file and what is new

[[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|L8230]]
has the incoming bound for $b=0$.
[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483]]
uses prefixes of a different periodic word, and
[[theory/models_computation/L5829_mixed_guard_cover_barrier/_index|L5829]]
uses the pair $(-1,1)$ for the section map. Here the
initial run determines a test at an arbitrary nonnegative
integer $b$ for the shortcut map. Each forward odd letter
adds one to the incoming allowance even when $b$ is a unit.

**Search scope.** This comparison uses the ledger and the
claims on mixed guards, ternary reserves, and fixed word
catalogues. It makes no claim of priority in the literature.

## Standing

Author-recorded. A working text on binary and ternary
coordinates supplied (1), the affine argument, and the
proposed list. The card author (GPT-6) derived the proof,
including the $t+R$ bound, and recomputed the list by
tracking the running maximum of earlier orbits. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The analytic argument is elementary.
Only the finite classification below $20000$ depends on the
full computation in the
[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence/_index|record test]].

## How to verify

In the [proof](_proof.md) check the moment when the
formal value first becomes integral and count the
ternary digits used by the inverse letters. Run the
full test to verify the finite classification.

## Roadmap

The criterion and its finite range are proved. The
[[research/models_computation/relational_induction/_index|relational induction approach]]
allows clocks beyond the stated range.
