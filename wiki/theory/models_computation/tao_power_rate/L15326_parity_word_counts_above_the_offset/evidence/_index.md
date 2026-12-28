---
name: theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence
desc: |
  Exact tests of the parity words on intervals, of the two
  binomial counts and their closed forms, of the block count of
  starts that stay above themselves against brute force, of the
  count of arrivals by date, and of the cycles at
  q = 2^n - 3^j for j next to n/log_2 3.
tags: []
sources: []
created: 2026-12-26T02:02:54Z
updated: 2026-12-26T02:02:54Z
---

# theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence

[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|..]]

[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/main.py --quick
~~~

The full mode takes several seconds in the repository
environment and the quick mode about two seconds. Both use exact
integer arithmetic and no input files. Each mode prints 21
checks.

The program tests the finite facts that the proof adds to those
of L15324. Every inequality with a real exponent is tested in a
stronger form between integers: $0.9499$ stands for $1-\eta_0$
where a smaller exponent makes the test stronger, and $0.9501$
where a larger one does.

**Parity words.** For
$q=\pm1,\pm5,\pm7,11,-13,25,-35,1319,-6487$, every $L\le10$ and
the four intervals of $2^L$ consecutive integers that start at
$1$, $2^L$, $1234$ and $-5000$ (the first six offsets and
$L\le8$ in quick mode), the program checks that the $2^L$ starts
have $2^L$ distinct parity words of length $L$. Full mode covers
528 intervals, quick mode 216. On each interval it counts the
starts that pass the tilted test $D_L\le0$ at $a=1/32$, which in
integers is $3^{32J_L}\ge2^{31L}$, and the starts that pass the
growth test $(3\cdot2^L+q^+)^{J_L}\ge2^{L(J_L+1)}$. Both counts
equal the sums of binomial coefficients $B_{1/32}(L)$ and
$G_q(L)$ of Lemmas 2.2 and 6.1 of the proof.

**Constants.** The program evaluates the integer inequalities
of (1.2) of the proof: $3^{41}<2^{65}$ and $2^{84}<3^{53}$; the
two inequalities that say $H(53/84)>0.9499$ and
$H(41/65)<0.9501$; $53^2<3\cdot31^2$ and
$53^{159}<3^{84}31^{159}$; $193^{1000}<2^{949}100^{1000}$; and
the arithmetic behind the constants $1.1$, $2.1$, $1.12$ and
$2.4$. It checks $901^{10000}\le2^{28497}125^{10000}$, so that
$901/125$ is below $2^{3(1-\eta_0)}$. With that rational it
checks $B_{1/32}(L)\le2^{(1-\eta_0+1/64)L}$ for $L<80$ and
$L=100,150,200,300$ ($L<48$ in quick mode), and
$G_q(L)\le2^{(1-\eta_0)L}(1+q^+/(3\cdot2^L))^{L/3}$ for the same
$L$ and five values of $q$ from $-1$ to $8\cdot2^L+1$: 420 cases
in full mode, 240 in quick mode.

**Blocks.** For the same offsets and every $L\le13$ ($L\le11$ in
quick mode) the program finds by brute force the starts
$y\in[2^L,2^{L+1})$ with $T_q^iy\ge y$ for $0\le i\le L$: 10,158
starts in full mode, 1,689 in quick mode. For each it checks
$2^Ly^J\le(3y+q^+)^J$ with $J=J_L(y)$, which is the bound
$R_L\le(1+q^+/(3y))^J$, and the growth test. It checks that
their number $v_q(L)$ is at most $G_q(L)$. Following each orbit
until it falls below its start or repeats, it finds the starts
that never fall below themselves: 279 below $2^{14}$ in full
mode, 25 below $2^{12}$ in quick mode. It checks the bounds
behind Proposition 6.2 block by block:
$v_q(L)\le2^{(1-\eta_0)L}$ for $q<0$, and
$v_q(L)\le1.12\cdot2^{(1-\eta_0)L}$ for $q>0$ once $L\ge1$ and
$2^L\ge Lq$ (127 blocks in full mode, 60 in quick mode).
It checks statements 1 and 2 of Proposition 6.2 at
$M=2^{L+1}-1$ for each $L$; for the positive offsets of the test
the term in $q$ exceeds the count throughout this range, so
only the block form tests statement 2. For every odd $q<200000$
($20000$ in quick mode) it checks that the least $L\ge1$ with
$2^L\ge Lq$ has $2^L\le2q(1+\lfloor2\log_2q\rfloor)$.

**Arrivals.** For $q=1,-1,5,-7,11,-13,25$, the targets
$y=1,5,13,22,77,-3,-40$ and every date $r\le16$ (two offsets and
$r\le12$ in quick mode) the program lists all integers $z$ with
$T_q^rz=y$ from the backward tree: 24,873 starts in full mode,
2,131 in quick mode. It checks the affine identity for each,
that their parity words of length $r$ are distinct, and that at
most $B_{1/32}(r)$ of them have $D_r\le0$. This is Lemma 2.3.
Then, for every $z<2^{13}$ ($2^{11}$ in quick mode), it follows
the orbit while $D_i(z)\le0$ and records each positive site $y$
at its first date $r$: 216,208 pairs in full mode, 15,329 in
quick mode. For every target it checks that at most
$B_{1/32}(r)$ starts arrive at the date $r$, that at most
$B_{1/32}(L)$ starts of $[2^L,2^{L+1})$ arrive at a date
$r\ge L$, and that at most $\sum_{r<L}B_{1/32}(r)$ arrive at a
date $r<L$. These are the two counts in the proof of Lemma 5.2.

**Cycles.** For $8\le n\le16$ ($n\le12$ in quick mode),
$j=\lfloor n/\log_23\rfloor$ and both types $(n,j)$ and
$(n,j+1)$ the program builds $c_w$ for every word. It checks
$T_qc_w=c_{\rho w}$ at $q=2^n-3^j$ and $q=2^n-3^{j+1}$, that
every $c_w$ is at least $3^{j-1}$ and $3^j$ respectively, and
for each cycle the product identity over a period, that the
least member is below $2j\,3^{j-1}$, respectively at most
$(j+1)3^j$, and that it never falls below itself. Full mode
covers 2,077 cycles, quick mode 250. It checks the counts of
Lemma 8.2: at least $\binom nj/n$ cycles of weight $j$ and
$\binom n{j+1}/n$ of weight $j+1$,
$\binom nj(n+1)\ge2^{0.9501n}$, $3\binom n{j+1}\ge\binom nj$,
$2j\ge n$ and $3^j<2^n<3^{j+1}$. For $n=8$, $65$ and $485$ it
checks $c\,(2^n-3^j)\le3^{j-1}$ with $c=6$, $28$ and $300$,
three instances of Lemma 8.4.

The program does not test the record cells, the residue
estimate, the strip estimate, the constant $C$ of clauses (a)
and (b), or any statement for all $L$, all $n$ or all $q$.
