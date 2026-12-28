---
name: theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence
desc: |
  Exact tests of the cycle of every word for all types with
  n at most 13, of both signs of q, of the bound on the least
  odd member, of the counting lemmas, and of the counts of
  cycles by height for n from 6 to 20 at j = floor(n/2).
tags: []
sources: []
created: 2026-12-26T00:16:00Z
updated: 2026-12-26T00:34:06Z
---

# theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence

[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|..]]

[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/main.py --quick
~~~

The full mode takes about two seconds and the quick mode under
one in the repository environment. Both use exact integer
arithmetic and no input files.

**Clause (a).** For every type $(n,j)$ with $1\le j\le n\le13$
($n\le10$ in quick mode) and every word $w$ with $j$ ones, 16,369
words in full mode, the program checks that $q=2^n-3^j$ is odd
and prime to $3$, that $c_w>0$, that $c_w$ has the parity of
$w_0$, that $T_qc_w=c_{\rho w}$, that the first $n$ sites have
the parities of $w$ and that the orbit closes after $n$ steps.
It checks that $w\mapsto c_w$ is one-to-one on each type and
that $T_{-q}(-c_w)=-c_{\rho w}$. Forty of the types have $q<0$.
It then checks that the cycles are the rotation classes: the
length of the cycle of $c_w$ is the number of distinct rotations
of $w$, its members are the $c_v$ of the rotations, and the
number of cycles equals the number of classes, which is at least
$\binom nj/n$. The cycles $\{5,7,10\}$ of $T_{-1}$, $\{1,4,2\}$
and those through $19$ and $23$ of $T_5$, and
$\{5,19,40,20,10\}$ and $\{7,22,11,28,14\}$ of $T_{23}$ are found
from their words.

**Clause (b).** For every type with $2j\le n\le14$ ($n\le11$ in
quick mode) and every word, it checks the product
$\prod(3x+q)=2^n\prod x$ over the odd sites of one period,
raised to the number of periods in $n$ steps, and that the least
odd site is at most $q$.

**The counting lemmas.** For $2\le n\le16$ ($12$ in quick mode)
and $j=\lfloor n/2\rfloor$ it compares the sum of $c_w$ over all
words with the closed double sum of Lemma 3.1, and the number of
words that begin with $r$ zeros with $\binom{n-r}j$. For
$n\le160$ ($80$ in quick mode) it checks in integers that the
closed sum is at most $\binom njj2^{n-1}$, also at
$j=\lceil n/2\rceil$ for $n\le60$, that
$\binom{n-r}jn^r\le\binom nj(n-j)^r$ for every $r\le n-j$, that
$4n\binom nj^2\ge4^n$ and $(n+1)\binom nj\ge2^n$, and that
$2^{n-1}\le q<2^n$ for $n\ge5$.

**Clause (c).** For $6\le n\le20$ ($16$ in quick mode),
$j=\lfloor n/2\rfloor$ and $\omega=6$ it enumerates all words,
walks every cycle of $T_q$ once and records its length, least
and greatest member. With $r$ the least integer such that
$2^r\ge6n$ it checks: Markov's bound on the words with
$c_w>6n^22^n$; the bound $n\binom{n-r}j$ on the words with $r$
cyclically consecutive zeros; that a word without such a run has
every member of its cycle at least $2^{n-r}$; the bound
$n2^{\lfloor n/2\rfloor}$ on the words in cycles shorter than
$n$; that at least half of the words have their whole cycle in
$[2^{n-r},6n^22^n]$, where $2^{n-r}>2^n/(12n)$; the bound
$X/(24n^{5/2})$ of the card; the stated lower bound for the
cycles of length exactly $n$ in that range, with
$2^{\lfloor n/2\rfloor}$ in place of $2^{n/2}$; that there are at
least $\binom nj/n$ cycles; and that every cycle has its least
member at most $q$. At $n=20$ there are 9,252 cycles, of which
9,225 have length $20$ and lie in the range.

The program does not test any statement for all $n$, and it does
not test clause (d), which is a deduction from (b) and (c).
