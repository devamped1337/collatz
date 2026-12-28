---
name: theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence
desc: |
  Exact counts of the residue classes on which n and n+|d| merge, the
  invariant residue sets for small d, the exceptional chains and their
  loss sums, the steps for 3x-1, and block sums of losses for its three
  basins at both steps.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence

[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_index|..]]

[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence/main.py
~~~

Allow half a minute. With `--quick` the ranges are shorter and the run
takes a few seconds. The checks use Python integers and fractions. No
floating point enters.

**Merged classes, for (a).** For $d=1,-1,3,5,-5,7,9,23,-25$ and
$t=6,10,14,16$ the program runs every residue $r$ modulo $2^t$ and
counts those for which $r$ and $r+|d|$ have equal $t$-th iterates and
equal odd counts. The counts are 18, 351, 6130 and 25241 for every
$d$, as display (1) of the
[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_proof|proof]]
requires, and a merged class stays merged at the later times. At
distance 1 no class has merged by $t=10$ for $d=5,7,23$. The quick run
stops at $t=10$.

**Integers.** For $d=-1,5,7,23$ every start of a table is followed to
its cycle, and no label is guessed. For the integers $n$ from
$2^{10}|d|$ on, in a stated range, that lie in a class merged by time
10, the lower bound (3) of the proof holds, the two endpoints agree
and $n$ and $n+|d|$ have the same basin. Other pairs in the range have
different basins exactly for those $d$ with more known cycles than
residue types.

**Residue sets, for (b).** For $d=5,-5,7,-7,11,13$ all $2^{|d|}$ sets
of residues are tested. Those that give an invariant set are exactly
the sets stable under 2 and 3, and none of these has a loss at step
$d$ or $-d$. For $d=\pm23$, 25 and 35 the types are counted and each
is invariant. The multiples of $d$ fail to be invariant for $d=3$ and
$d=9$, so (a) needs $d$ prime to 3 in its second sentence.

**Multiples of $d$.** The scaling
$g_d(|d|m)=|d|\,g_{\pm1}(m)$, with the sign of $d$, is checked for
seven $d$. The losses of 5 and 7 times each basin of $3x-1$, at steps
$\pm5$ and $\pm7$, are compared in fractions with those of the basin
itself at steps $\pm1$. The basins of $3x-1$ serve here because no
proper invariant set of $3x+1$ is known.

**Exceptional chains, for (c).** For every $d$ prime to 6 with
$|d|\le61$ the odd multiples $u$ of 3 with $3u<-d$ exist exactly when
$d\le-11$, and 3 is one of them then. For each negative such $d$ and
every $x$ below 30000 (3000 in the quick run) the program checks that
each chain $\{u2^k\}$ and their union $X_d$ are invariant, and that
$x$ outside $X_d$ reaches a member prime to 6 by halving, at most one
odd step with a positive value, and halving, as Section 3 of the
proof argues. The chain of 3 is not invariant for $d=-1,-5,-7$. For
every $d\le-11$ in the range the sum of $1/n$ over the losses among
the first 40 members of the chain of 3 equals, in fractions, its
limit minus the tail $2/(3\cdot2^{40})$, the limit is at most $2/3$,
and for $d=-11$ it is $2/3$ at step 11 and $1/3$ at step $-11$. For
$d=-11,-13,-25,-29,-61$ the multiples of $|d|$ and the other integers,
each with $X_d$ added and with $X_d$ removed, are invariant, and every
loss $n$ at either step lies in $X_d$ or has $2n+t$ odd in $X_d$, as
the proof of the converse in (c) requires.

**$3x-1$, for (d).** The program checks the three cycles, that every
start through 600000 reaches one of them (60000 in the quick run),
that the basins are invariant, that $(3u-1)/2$ is prime to 3 for odd
$u$, and that a start below 5000 whose orbit visits a target below 60
prime to 3 has the basin of that target.

**Block sums.** For each basin of $3x-1$ and $12\le h\le16$ the sum of
$1/n$ over the losses in $[2^h,2^{h+1})$ is strictly between $1/10$ and
$13/100$ at step 1 and strictly between $3/50$ and $2/25$ at step
$-1$. Each $2^{64}/n$ is rounded down for the lower bound and up for
the upper bound. The quick run stops at $h=13$.

**Not checked.** The almost sure merging, the density statements and
the divergence of the full sums are limits, and no finite run tests
them. The four cited claims are inputs that the program does not
test; in particular the lower density that L14213 gives to the
predecessors of a target is not sampled.
