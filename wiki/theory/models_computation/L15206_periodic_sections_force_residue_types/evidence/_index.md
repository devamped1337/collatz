---
name: theory/models_computation/L15206_periodic_sections_force_residue_types/evidence
desc: |
  Exact union-find checks of the two clauses on named and sampled
  maps, complete for periodic functions of each tested period, with
  finite windows for eventual periodicity. Also checks the set V of
  the proof, the residue types of the named maps and the two
  examples that need exact invariance and positivity.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15206_periodic_sections_force_residue_types/evidence

[[theory/models_computation/L15206_periodic_sections_force_residue_types/_index|..]]

[[theory/models_computation/L15206_periodic_sections_force_residue_types/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15206_periodic_sections_force_residue_types/evidence/main.py
~~~

Allow a few minutes. With `--quick` the run takes under a minute; it
uses fewer maps and moduli and smaller ranges, listed below in
parentheses. The program uses Python integers and the
repository checker. Sampled maps come from fixed seeds. The fifteen
named maps are the thirteen maps of the card's table, type
$(3,4,(-1,1))$ and type $(3,5,(1,2))$.

**How the checks can fail.** Each check of a clause computes, by
union-find, a partition that the hypotheses of the clause impose, and
compares it with the partition the clause predicts. For periodic
functions of a fixed modulus the computation joins every relation
there is, so a prediction that is too coarse or too fine fails. The
other checks of the clauses, on integer windows or for $n$ below a
bound, join only some of the relations that the hypotheses impose, so
their classes are at least as fine as the true ones. There a
prediction that is too coarse always fails, which tests the direct
statements that $f$ is constant on the predicted classes. A
prediction that is too fine fails there only when the relations
joined include a missing one; it is excluded by the check for a fixed
modulus and by the converse in (a). Replacing the conductor by 1, or
dropping either generator of the group of residue types, turns checks
red.

**Clause (a), periodic functions.** For the named maps and sampled
maps with $m=2,\dots,5$ and $a<30$, 120 maps in all (40), and every
modulus $q\le60$ ($q\le30$), the finest partition of $\mathbb Z/q$
on whose classes a $q$-periodic function is invariant equals the
pull-back of the residue types modulo $\gcd(q,\gamma^*)$. For
$q$-periodic functions this test is complete: invariance is exactly
the list of relations between residues that the union-find joins.
These are 7200 cases (1200).

**Clause (a), eventual hypotheses.** For the named maps and
$q=5,12,23,46$ ($q=5,23$), joining $x$ with $g(x)$ for every multiple
of $m$ and every other $x\ge5m$, and $x$ with $x+q$ for $x\ge40$, on
the integers up to 60,000 (20,000) gives the predicted classes on
$1,\dots,60$.

**Clause (b).** On the integers up to 100,000 (30,000), joining $x$
with $g(x)$ for every $x$, and $x$ with $x+mP$ only for non-multiples
of $m$ from 40 on, gives on $1,\dots,60$ the classes of
$n\bmod\gcd(P,\gamma^*)$ under $G$. The maps are the named ones,
eleven more of type $(2,a,c)$ with $a\le17$, and fourteen (four)
sampled positive maps with $m=2,\dots,5$ and $a<12$. For the eleven
the classes $c_rm^k$ modulo $a$ are not exactly the units, because $c$
shares a factor with $a$ or because the powers of 2 miss some units.
The periods are $P=1,3,4,5,6,7,14,15,21,23$ ($P=5,6,14$), so that $P$
often shares factors with $a$ and $m$. These are 400 cases (90).

For type $(2,a,c)$ with $a\in\{3,5,7,9,11,13,15,21\}$, eight odd
values of $c$ with $t_1\ge1$, and every $p<106$ ($p<50$) prime to
$2a$, the relations $f(2n+1)=f(\mathrm{odd}(an+t_1))$ on
$\mathbb Z/p$ for $n<20{,}000$ ($n<4000$), where $\mathrm{odd}$ is the
odd part, give the classes of $n\bmod\gcd(p,c)$ under
multiplication by 2 and $a$. This is the case of a section that is
periodic from $n=0$.

**The set $V$.** For the maps used for clause (b) and integers below
400, $V$ is closed under multiplication by $m$ and holds $g(x)$ for
every $x$ that is not a multiple of $m$, and every $y\in V$ has some
$\ell$ and $r$ with $a\mid m^\ell y-c_r$, for which
$g\bigl((m^\ell y-c_r)/a\bigr)=m^{\ell-1}y$.

**Conductors and types.** The conductor and the sizes of the residue
types of each named map are pinned, and the type of 1 under $3x+23$
is the set of nonzero squares modulo 23. On 1500 sampled maps
$\gamma$ divides the number $\Delta$ of Matthews that the card
compares it with, and for $m=2$ both equal $|c|$. For type
$(3,5,(1,2))$, $\gamma=1$ and $\Delta=2$.

**The examples.** Below $10^6$ ($10^5$), the set $\{3\cdot2^k\}$
fails $f(g(x))=f(x)$ under $3x+1$ only at $x=3$, satisfies every
relation with $g(x)\ge1$ for type $(2,3,-11)$, and has 3 as its only
odd member.

**What is not checked.** The clauses are statements about all
moduli, all eventual periods and all maps. The program tests finite
samples, and on the integers only a window of 60 starting values. The
proof does not use the program.
