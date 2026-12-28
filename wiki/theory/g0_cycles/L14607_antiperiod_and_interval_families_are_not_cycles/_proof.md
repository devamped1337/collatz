---
name: theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/_proof
desc: |
  A cycle word of any of the three families is the word of a nontrivial
  cycle, so L13628(1a) gives K >= 12276 and minimum at least 2^24, and
  clause (c) of L14600 gives the logarithmic bound at the counts each
  card uses. The three conditional exclusions then apply.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/_proof

***

This is the proof of
[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/_index|L14607]].
It uses the statements of
[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|L11669]],
[[theory/g0_cycles/L11673_complementary_interval_exclusion/_index|L11673]],
[[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_index|L11674]]
and
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668]],
clause (1a) of
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
and clause (c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]].
Logarithms are natural.

## Common facts

Let $w$ be a positive word with $K$ letters and total $A$ that is the
exponent word of a positive integer cycle $x_0,\dots,x_{K-1}$ of
$2^{e_i}x_{i+1}=3x_i+1$. Multiplying around the cycle gives

$$\frac{2^A}{3^K}=\prod_i\Bigl(1+\frac1{3x_i}\Bigr),$$

so $A\ln2-K\ln3>0$, and $A\le2K$ with equality only when every $x_i$
is $1$, which is the trivial cycle with every exponent $2$. Every
word below contains a letter other than $2$, so the cycle is
nontrivial. Its points are odd, so they form a nontrivial cycle of
the shortcut map $T$, whose odd points are the $x_i$.

By L13628(1a), every $x<2^{24}$ reaches $1$ under $T$, so the
minimum of the cycle is at least $2^{24}>330750$; and the number of
odd points in one least period, the primitive period $K_0$ of $w$,
satisfies $K_0\ge12276\ge1636$.

## Clause (a)

Let $UV$ be a word of the single-loop family, with half counts
$t=u+v+w+14$ and $R=2u+v+w+28$, and suppose it is a cycle word. It
contains the letter $5$. Its counts are $(2t,2R)$, and
$2^{2R}-3^{2t}=(2^R-3^t)(2^R+3^t)>0$ by the common facts, so
$H=2^R-3^t>0$ and $\Lambda=R\ln2-t\ln3>0$. By L11668, $UV$ is
primitive of period $2t$, so $2t=K_0\ge12276$ and $t\ge6138\ge200$.
Clause (c) of L14600 at $(n,K)=(R,t)$, with $t\ge14\ge4$, gives
$\Lambda>R^{-13.3}$.

The consequence sentence of L11669 has two inputs, and both hold.
The first is the logarithmic estimate $\Lambda\ge R^{-13.3}$ for
every member of the family with $H>0$: every member has
$t\ge14\ge4$, so clause (c) of L14600 at $(R,t)$ gives it. The second
is the floor $K\ge1636$ on the primitive period of every nontrivial
ordinary cycle, which L13628(1a) gives with $12276$ in place of
$1636$. So no word of the family is an ordinary positive cycle word,
against the supposition. The member $UV$ at hand also meets both
hypotheses of the main implication of L11669, $t\ge200$ and
$\Lambda\ge R^{-13.3}$, which give $q(UV)>1$.

## Clause (b)

Let $W$ be a word of the three-block family, with $K=2(s+p)$ letters
and total $A=3s+5p$, and suppose it is the word of a positive integer
cycle. The labels $v_j=jp\bmod(s+p)$ run over every residue, since
$\gcd(p,s+p)=1$, so the label $0\in[0,c)$ occurs and $W$ contains the
letter $1$. By the common facts the cycle is a nontrivial positive
ordinary source with $\Lambda=A\ln2-K\ln3>0$. Clause (c) of L14600 at
$(n,K)=(A,K)$ gives $\Lambda>A^{-13.3}$. The primitive period of the
source satisfies $K_0\ge12276\ge1636$; and $K\ge K_0$, so the floor
holds also for the displayed length $K$.

So the source has the floor $K\ge1636$ and the bound
$\Lambda\ge A^{-13.3}$, and L11673 says that $W$ is not its word. The
supposition fails.

## Clause (c)

Let $UV$ be a word of the twisted family, with half counts
$t=6+12s+16p$ and $R=11+21s+25p$, and suppose it is a cycle word. It
contains the letter $5$, so as in clause (a), $H=2^R-3^t>0$ and
$\Lambda=R\ln2-t\ln3>0$, and by L11668 the period is $2t$, so
$2t\ge12276$ and $t\ge6138\ge818$. Clause (c) of L14600 at $(R,t)$
gives $\Lambda>R^{-13.3}$.

For the slope, the product over the $2t$ points, each at least
$330750$, gives $2^{2R}\le(3+1/330750)^{2t}$, so
$R/t\le\log_2(3+1/330750)<8/5$, the last by
$(3\cdot330750+1)^5<2^8\cdot330750^5$, an exact integer comparison
that the evidence checks; it holds since
$(1+1/992250)^5<1+10^{-5}<256/243$.

So $R/t<8/5$, $t\ge818$ and $\Lambda\ge R^{-13.3}$, and the main
implication of L11674 says that ordinary admission is impossible.
The consequence sentence of L11674 reaches the same end from its
three inputs, the logarithmic bound for every member (every member
has $t\ge34$), the minimum $330750$ and the floor $1636$, all of
which hold.

## The route through L13505(b)

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
gives $\Lambda>2^{-53}K^{-25/6}$ for all positive $n,K$ with
$n\ln2>K\ln3$. At the counts used above, $n>\tfrac{79}{50}K$ and
$K\ge29$, so, as in the proof of L14605, this exceeds $n^{-13.3}$:
$(R,t)$ in clauses (a) and (c), with $t\ge6138$, and $(A,K)$ in clause
(b), with $K\ge12276$. This route rests on Dusart's published bound
and Khinchin's Theorems 13 and 19.

## Clause (b) and rising blocks

This section shows which members of clause (b) the lemma
`lem_rising_cycles` in `paper/parts/p05_non_reaching_orbits/rising_blocks.tex`
already excludes. That lemma says that the shortcut parity word of every
positive integer cycle other than $\{1,2\}$ has a rising block, a
segment of $h$ steps with $J$ odd steps and $3^J>3\cdot2^h$.

Put $\lambda=\log_32$ and give a segment the score $J-\lambda h$; the
segment is rising exactly when its score exceeds $1$. An exponent $e$
reads $10^{e-1}$ in the parity word, so the blocks are $B_0=110$,
$B_1=101$ and $B_2=10100$. A single one scores $1-\lambda$, each of
$B_0,B_1$ scores $\beta=2-3\lambda$, and $B_2$ scores $2-5\lambda$.
We use $5/8<\lambda<2/3$, since $3^5<2^8$ and $3^2>2^3$.
In particular $\beta>0$.

*Runs.* Write $n=s+p$. Since $\gcd(p,n)=1$, the labels $v_j$ run once
over the residues modulo $n$. A label $v<s$ is followed by $v+p<n$, and
a label $v\ge s$ by $v+p-n<p$. When $p>s$ there can be
consecutive $B_2$ blocks. Their intervening run is empty and
scores zero. Otherwise the blocks between consecutive
$B_2$ form a run with labels $u,u+p,u+2p,\dots$ below $s$, where
$0\le u<\min(p,s)$: first a $B_0$ for each label below $c$, then a $B_1$
for each label in $[c,s)$. With $a$ and $b$ the numbers of $B_0$ and
$B_1$ in the run, $a\le\lceil c/p\rceil$, $b\le\lceil(s-c)/p\rceil$ and
$a+b\le\lceil s/p\rceil$. The first and last are equalities at $u=0$,
which starts a run since label $s$ precedes label $0$, and the second
is an equality at $u=c\bmod p$.

*Members with a rising block.* If $c>3p$, the run at $u=0$ begins with
four blocks $B_0$; the first three and the prefix $11$ of the fourth
read $11011011011$, with $h=11$, $J=8$ and $3^8=6561>6144=3\cdot2^{11}$.
If $s-c>3p$, the run at $u=c\bmod p$ has four consecutive $B_1$; the
last bit of the first, the next three blocks and the first bit of the
following block, which is $B_1$ or $B_2$, read the same word. If
$s>5p$, the run at $u=0$ has six blocks; they and the first bit of the
next block give $h=19$, $J=13$ and
$3^{13}=1594323>1572864=3\cdot2^{19}$.

*Members without one.* Let $c\le3p$, $s-c\le3p$ and $s\le5p$, so that
every run has $a\le3$, $b\le3$ and $a+b\le5$. The suffixes of $B_0$
other than the whole block, and all suffixes of $B_2$, have negative
score; the best suffix of $B_1$ is its last bit, of score $1-\lambda$.
The best prefix is $11$, of score $2-2\lambda$, for $B_0$, and the first
bit for $B_1$ and $B_2$. A $B_1$ is followed only by $B_1$ or $B_2$.

Take a segment that contains no whole $B_2$. It lies in one block, of
score at most $2-2\lambda<1$, or it is a suffix of a block, whole blocks
of one run, and a prefix of a block. Its score is then at most the
largest of $(1-\lambda)+2\beta+(1-\lambda)=6-8\lambda$, when it starts at
the last bit of a $B_1$; $2\beta+(2-2\lambda)=6-8\lambda$, when it ends
in the prefix $11$ of a $B_0$; and $5\beta+(1-\lambda)=11-16\lambda$
otherwise. Each is below $1$, and $6-8\lambda$ is the largest. If such a segment ends where a $B_2$
begins, its score is at most
$\max((1-\lambda)+2\beta,5\beta)=5-7\lambda$, and a whole run scores at
most $5\beta=10-15\lambda$.

A segment that contains whole blocks $B_2$ splits at them as
$P_0B_2P_1B_2\cdots B_2P_k$ with $k\ge1$, where no $P_i$ contains a
whole $B_2$. Each $P_i$ with $0<i<k$ is a whole run, and
$P_iB_2$ scores at most $12-20\lambda<0$. So the score is at most
$(5-7\lambda)+(2-5\lambda)+(6-8\lambda)=13-20\lambda<1$.

So these words have no rising block, and by the lemma none is the word
of a positive integer cycle: the word contains the letter $1$, so its
cycle is not $\{1,2\}$. The lemma uses no estimate for linear forms in
logarithms. The members of clause (b) that need L14600 here are those
with $c>3p$, $s-c>3p$ or $s>5p$.

## Remarks

[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550]]
also gives the floors the cards need, with $K_0\ge8192$ and minimum
above $4687852$, by an exact computation that uses no other claim; it
could replace L13628(1a) here.

The loop order of (c) uses $j=0,\dots,s+p-1$ as in the
[[research/g0_cycles/nonaffine_words/rotation_eliminants/twisted_source|twisted construction]].
The evidence program also tests small words starting the loop list
at $j=1$. That list with the same outer blocks need not be a
rotation of the word in (c).

Only the positive side of the gap is used, since every positive
$3x+1$ cycle has $\Lambda>0$. Positive cycles of $3x-1$ are outside
the claim.
