---
name: theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence
desc: |
  Exact tests of the constants, of the complete lists of record
  sites for thirteen pairs of an offset and a target with their
  sizes and classes, of the covering by record cells, of the
  multiplicity of strict visits, of the labels of both signs and
  the gates, of the scaling by a common factor, and of the
  predecessors of a head.
tags: []
sources: []
created: 2026-12-26T07:09:05Z
updated: 2026-12-26T08:34:49Z
---

# theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence

[[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_index|..]]

[[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/main.py --quick
~~~

The full mode takes about half a minute in the repository
environment and the quick mode about ten seconds. Both use exact
integer arithmetic and no input files. The full mode prints 23
checks and the quick mode 22. Every comparison with a power
$2^{t/16}$ or $2^{i/32}$ is made between powers of integers.

**Constants.** The program evaluates the integer inequalities
(2.1) to (2.6) of the proof. For $i\le4000$ it finds the least
$j$ with $2^i3^{-j}\le2^{i/32}$ and checks $5j\ge3i$, and it
checks that the first two values are $1$ and $2$ at $i=1,2$. For
$b\le300$ it counts the words of length $b$ with at least $3b/5$
letters $1$ and checks that the fifth power of the count is at
most $29^b$. These are the facts behind step 3 of Proposition
7.1.

**Record sites.** For the thirteen pairs $(q,\eta)$
$$
 (5,1),\ (5,7),\ (-5,1),\ (7,1),\ (7,5),\ (-7,1),\ (-7,5),\
 (11,1),\ (-11,1),\ (-11,-1),\ (13,5),\ (-13,1),\ (-17,-1)
$$
(seven of them in quick mode) the program lists
$Z^\circ_q(\eta)$ completely. It takes every member of
$S^+_q(\eta)$ in $(64|q|,128|q|]$ and every slow member above
$128|q|$ and below $144^2q^2/|\eta|$, the bound of Lemma 4.3. A
slow $z$ above $128|q|$ has its first two sites odd, so the
search runs over one class modulo $4$. The lists hold 3,237
record sites in full mode and 821 in quick mode. For each the
program checks the facts of Lemma 4.3: the stop time $h$ is at
most the arrival time $t$, $z<144|q|2^{h/32}$,
$2^{t/16}|\eta|<z$ and $z|\eta|<144^2q^2$. It checks the class
$3^Jz\equiv2^t\eta\bmod|q|$ of step 1 of Proposition 7.1. For
$z\in[2^b|q|,2^{b+1}|q|)$ with $b\ge8$ it checks $h\ge b$ and
that at least $3b/5$ of the first $b$ sites are odd, as in step
3. It prints the pairs with no record site prime to $3$; the
only one is $(-11,-1)$, where the only gate that reaches $-1$
strictly is $3$.

**Covering and multiplicity.** For each pair and every start up
to $2^{14}$ ($2^{12}$ in quick mode) the program finds the
strict record lows of $2^{t/16}|T_q^tx|$ and keeps the starts
that reach $\eta$ strictly. For each of them above $128|q|$,
80,905 starts in full mode and 5,430 in quick mode, it follows
the orbit to its stop, takes the site $z$ at the first maximum
of the tilted multiplier, and checks that $z$ is in the list
(Lemma 5.2) and that $2\cdot3^Jx\ge2^\tau z$, the width (3.1).
For every start it counts the listed record sites that the start
reaches strictly, checks that there are at most three and that
all after the first are below $128|q|$ (Lemma 6.1). The largest
number found is $3$. The two lists in Lemma 6.1 give equality
at $q=-1$ and $q=1$ for target $1$. The program checks their
strict visits at the indicated starts, counting the visited
record sites prime to $3$. For the starts up to $512$ it checks that
every site before the arrival reaches $\eta$ strictly at the
remaining time, which is item 1 of (1.6).

In full mode the program prints, for the twelve pairs with a
record site prime to $3$, the number of starts up to $2^{14}$ in
$S^+_q(\eta)$ divided by $2^{14}$ times the sum of $1/z$ over
$Z_q(\eta)$. The values lie between $1.67$ and $2.37$. The check
that they lie between $1$ and $4$ concerns this range only. The
proof gives no numerical value for its two constants.

**Labels of both signs.** For
$q=\pm5,\pm7,\pm11,\pm13,-17,-23,25,-35$ and every start up to
$2^{13}$ ($2^{11}$ in quick mode) the program computes the
label. It checks that the label is fixed by the label, that $1$
and $-1$ are fixed, that no other strict record site of the
start is fixed, and that $2^t\Lambda(x)\equiv3^Jx\bmod|q|$.
These are items 1 to 3 of (1.7) and the congruence (1.1). For a
start with a negative label $-w$ it checks $q<0$ and
$2\,(3w)^{16}<|q|^{16}$, that the last positive site is a gate,
and that the gate reaches $-w$ strictly; when no gate prime to
$3$ does, it checks that every such start is $2^j$ times a gate
divisible by $3$. These are the items of Proposition 8.1. The
negative labels found are $-1$ at $q=-11,-13,-17,-23,-35$. The
program checks that for $q=-1,-5,-7,-11,-13$ no gate prime to
$3$ reaches a negative site strictly and that at $q=-17$ the
gate $5$ reaches $-1$ at time $1$.

**Common factors.** For $(q,g,\eta)$ equal to $(35,5,1)$,
$(-35,7,1)$, $(55,11,1)$, $(-25,5,-1)$ and $(35,7,11)$ the
program lists the slow members of $S^+_q(g\eta)$ in
$(64|q|,2^{11}|q|]$ and those of $S^+_{q/g}(\eta)$ in
$(64|q/g|,2^{11}|q/g|]$, with $2^9$ in quick mode, and checks
that the first list is $g$ times the second. This is item 3 of
Section 9 on a truncated range.

**Predecessors.** For $(q,y)$ equal to $(5,1)$, $(-5,1)$,
$(7,1)$, $(-7,1)$, $(-11,1)$, $(13,1)$, $(-17,1)$ and $(5,19)$
the program checks that $y$ is a head and that a start up to
$2^{12}$ ($2^{10}$ in quick mode) reaches $y$ exactly when its
label is positive and reaches $y$. This is Lemma 11.1 for
positive $y$.

The program does not test the record estimate taken from the
proof of L15324, the count taken from L15327, the label law, the
number of classes in step 1 of Proposition 7.1, the sums of
clause (e), any density or any limit.
