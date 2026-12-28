---
name: theory/models_computation/L15574_joint_norm_bound_for_mahler_floors
desc: |
  Inputs from any interval of length X have O(X^0.473610)
  distinct floors after Mahler's test through floor(847h/625),
  with h=ceil(log_2 X).
  One norm controls sums over lists of block values and
  their differences.
tags: []
sources: []
id: L15574
statement: |
  Let I be any real interval of length X>=2. Put h=ceil(log_2 X)
  and N=floor(847h/625). The number of distinct floors of
  positive reals xi in I with fractional part of xi (3/2)^i
  strictly below 1/2 for every integer 0<=i<=N is O(X^0.473610).
  If the tests hold for every integer i>=0 the same bound
  counts the reals themselves. The implied constants are
  uniform in I and ineffective. The reciprocals of all positive
  reals passing every test, with zero adjoined, have upper box
  dimension at most 473610/1473610, strictly below 0.321395.
  [map: powers of 3/2]
status: proved
tier: 0
depends_on:
  - L15362
  - L15363
created: 2026-12-26T19:28:31Z
updated: 2026-12-26T19:28:31Z
---

# theory/models_computation/L15574_joint_norm_bound_for_mahler_floors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_proof|_proof]]: Estimate a fourth moment by pairing lists twice on each
of two sides. Combine the resulting six box norms in
one calculation with eight ternary digits.

[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/_index|evidence/]]: Check the pair weights, sample finite groups, and the exponent
arithmetic. The full check also verifies the ternary transfer
inequality on 47,632,860 entries.

***

**For inputs in an interval of length $X\ge2$, only
$O(X^{0.473610})$ starting floors pass Mahler's test
through about $1.3552\log_2 X$ steps.**

## Statement

Let $I$ be a real interval of length $X\ge2$. Write
$h=\lceil\log_2 X\rceil$ and $N=\lfloor847h/625\rfloor$.
Count the distinct values of $\lfloor\xi\rfloor$ for
positive $\xi\in I$ satisfying
$$
 \{\xi(3/2)^i\}<1/2\qquad(0\le i\le N),
$$
where braces denote fractional part and $i$ is integral.
The count is $O(X^{0.473610})$.

Let $Z$ be the positive reals passing the test for all
integers $i\ge0$. Then
$$
 \#(Z\cap I)\ll X^{0.473610},\qquad
 \overline{\dim}_{\rm B}(\{0\}\cup\{1/\xi:\xi\in Z\})
 \le \frac{473610}{1473610}<0.321395 .
$$
The constants are uniform in the interval and ineffective.

## What it says

A word of length $n$ fixes the starting floor modulo $2^n$.
On the interval in question we see only a small part of
that period. To bound the number of words falling there,
the proof counts equal sums of pairs of block contributions.
If two lists agree on enough blocks, separation forces agreement
everywhere. Their differences have a related property. Applying
the counting argument to both lists and differences leads to
six sums of products of weights. A single norm combines these
sums before the calculation modulo powers of three.

## What it does not give

A finite test can admit a whole interval of real numbers
for one floor. The infinite test admits at most one per
floor. The upper bound leaves open whether any such floor
exists.

## What was on file and what is new

[[theory/models_computation/L14479_mahler_three_halves_count/_index|L14479]]
gives $0.498914$ through $\lceil h/(1-(\log_2 3)/6)\rceil$.
[[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
gives $0.485938$ through $h+\lfloor5h(\log_2 3)/21\rfloor$.
Both use the finite-place rational Subspace Theorem.
[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363(a)]]
gives $0.483463$ at the latter deadline with a direct
separation proof. The deadline here is at most both of
those for every $h$, since $\log_2 3>19/12$ by $3^{12}>2^{19}$.
Thus the bound applies to both finite counts as well.
We retain the last block estimate of L15363(a) and replace
the estimate for the other three groups of blocks.

**The search behind "new".** The comparison covers the project
ledger and the linked proofs for the strict words, their
pair sums, and Mahler counts, with the other proposed ledger
entries available on 2026-12-26. It makes no claim about
priority outside the project.

## Standing

Proved at tier 0, recorded by Plasma AI. The counting
parameters, linked box construction, and numerical witnesses
come from a supplied working text. A separate reader reported
a reconstruction of the estimates and a second integer
calculation. Independence from the writer and the card author
is unestablished. The card author derived the two successive
pair estimates, their combination, the quotient and transfer
bounds, and the count at the stated deadline. The numerical
inequality uses the full transfer check. There is no formal
proof or independent verification record for this card.

**Dependency roles.** At tier 0,
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(a,b,d)]]
gives the coding and the strict language. Part (d) supplies
the terminal fourth moment bound, including the passage
from exact sums to congruences. Only the
[[theory/models_computation/L15363_two_confined_power_counts/separation|separation lemma (S) of L15363]]
at tier 0 is needed from that proof. It applies with
$(p,q)=(3,2)$ and a fixed number of disjoint blocks.
The earlier numerical estimates and the separate Subspace
Theorem hypothesis in the comparison are unused.

## How to verify

Read the [[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_proof|proof]],
including the order of summation in the pair estimates and
the reversal of signs when exchanging two pairs. Check the
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/_index|arithmetic and the full transfer inequality]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/main.py
~~~

The
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|terminal graph comparison]]
has its own replay.

## Roadmap

The argument allows the blocks to be chosen independently
before testing their combined phase. Their shared boundaries
still impose restrictions. A further saving there would
improve the count. To settle
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's existence question]]
one needs to exclude persistence at a single positive floor.
