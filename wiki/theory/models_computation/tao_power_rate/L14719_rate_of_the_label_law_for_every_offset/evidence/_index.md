---
name: theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence
desc: |
  Exact tests of the constants, of the facts on steps, parity
  words and offsets, of the label, of the starts with few odd
  steps in an octave above the offset, of the image of the odd
  branch, and of each step of the averaging at small heights.
  A numerical table of the series D(h) and observed defects.
tags: []
sources: []
created: 2026-12-26T08:42:58Z
updated: 2026-12-26T08:42:58Z
---

# theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence

[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|..]]

[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/main.py --quick
~~~

The full mode takes a few seconds in the repository environment
and the quick mode about one second. Neither reads input files.
Both modes print 23 checks. Twenty-one use exact integer or
rational arithmetic, and every comparison with a power
$2^{t/16}$ is made between powers of integers. The two checks of
the series use floating point with a margin. Section and step
numbers below are those of the
[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_proof|proof]].

**Constants.** The program evaluates the integer inequalities of
1.4 and 1.5: $7^{100}3^{57}<6^{100}4^{57}$, $3^{76}<2^{125}$, and
$5^{1600}3^{912n}\le2^{1500n}$ at $n=69$ with $3^{912}<2^{1500}$.
It also checks that the last inequality fails at $n=68$.

**Steps, parity words and offsets.** For fourteen offsets
between $-35$ and $35$ and all nonzero $x$ with $|x|\le2^{11}$
($2^9$ in quick mode) it checks that no step reaches $0$, that
$|Tx|+Q\le2(|x|+Q)$, and that every parent of a site $z$ is $2z$
or $(2z-q)/3$. For $n\le10$ ($7$ in quick mode) and three
intervals of $2^n$ consecutive integers, two of them containing
$0$ and one random, it checks that the words of the first $n$
parities are all different. For random starts of both signs and
$n\le80$ ($40$ in quick mode) it checks the identity of 1.3 and
the two bounds for the offset $U$.

**The label.** For the same offsets and all nonzero $x$ with
$|x|\le2^{12}$ ($2^{10}$ in quick mode) it checks that every
label is an odd fixed point of the label, that the label
of $Tx$ is the label of $x$ off the fixed points, and, on the
lowest eighth of the range, that stepping to the first fixed
point gives the site of the earliest least tilted value. It
prints the number of positive fixed points found for each
offset.

**The octave step of Lemma 2.3.** For the eight offsets $1$,
$-1$, $5$, $-7$, $23$, $-35$, $1001$, $-12347$ and
$n\in\{69,70,96,150\}$ it draws parity words of length $n$, half
of them with the largest number of letters $1$ below $57n/100$.
For each it builds the residue modulo $2^n$ with that word and
takes starts of both signs with $2^{n+e}\le|x|<2^{n+e+1}$,
$2^{e-1}<Q\le2^e$. It checks the word, the bound
$|T^nx|<5Q\cdot3^J$, the inequality $2^{n/16}|T^nx|<|x|$, and
that the start is not a fixed point of the label. The full mode
tests 3,546 such starts and the quick mode 1,172.

**The odd branch.** For the fourteen offsets, $X=Q2^t\phi$ with
$1\le t\le8$ ($5$ in quick mode) and
$\phi\in\{1,4/3,17/10\}$, it checks that the odd starts up to
$N=\lfloor X\rfloor$ are mapped one to one onto the class of
$2q$ modulo $3$ in the interval of Step 3, that the image
differs from that class in $[1,\lfloor3X/2\rfloor]$ in at most
$Q/3+4$ members, and that $|3M-N'|<5/2$.

**The averaging at small heights.** For the eight offsets $1$,
$-1$, $5$, $-5$, $7$, $-11$, $-17$, $23$, $X=Q2^t\phi$ with
$2\le t\le8$ ($5$ in quick mode) and $\phi\in\{1,4/3\}$, the
program computes the exact label laws that occur in Proposition
3.1 with $g=\Lambda$ and $S=Q$. It checks the bound of Step 1 by
the number of fixed points up to $N$; the identity and the bound
of Step 2; the bound of Step 3 by the moved share; in Step 4,
that a start with no fixed site before the delay keeps its
label, and that the number of the other starts is at most the
sum in the proof; and that the defect of one step is at most the
sum of the five steps. The term of Step 5, which the residue sum
of L15322 (c) bounds, is computed and printed, not checked.

**Invariant sets and first sites.** For eight offsets and the
starts up to $2^{11}$ ($2^9$ in quick mode) it checks that a
start and its label enter the same cycle, and that the first
site in a finite set, and membership in $P^+(y)$ for
$y\in\{1,-1,5\}$, are unchanged by one step off the targets.

**The series.** With $\theta$ to sixty digits and the terms
$k\le70000$ ($8000$ in quick mode) the program evaluates $D(h)$
at $h=2^j$, $0\le j\le20$ ($16$ in quick mode). It checks that
some $k\le\lceil\sqrt{ah}\,\rceil$ has
$\|k\theta\|\le(ah)^{-1/2}$, with $a=\pi^2/(2\gamma^3)$, and that
a partial sum already gives
$D(h)\ge1/(e\lceil\sqrt{ah}\,\rceil)$. These are the two facts
behind $D(h)\gg h^{-1/2}$ in the proof of L14159.

**Observations.** The printed tables are not checks. In full
mode the largest defect of one step over the eight offsets falls
from about $0.17$ at $t=2$ to about $0.02$ at $t=8$, and the
term of Step 5 from about $0.47$ to about $0.06$. The table of
the series gives $D(h)$ between a partial sum and that sum plus
a bound for its tail. The bound for the tail uses the spacing
argument of the section "Size and concentration of the series"
of the proof of L14159. On the grid $D(h)\sqrt h$ lies between
$0.07$ and $0.46$.

The program does not test the residue sum of L15322 (c), the
renewal estimate, Lemma 2.3 as a count, any limit, or any rate.
