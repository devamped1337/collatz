---
name: theory/g2_divergence/L16228_doubling_the_stopped_column_order/_proof
desc: |
  Project the last column and count nonsingular Hankel
  squares by a predictor on their complementary intervals.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16228_doubling_the_stopped_column_order/_proof

[[theory/g2_divergence/L16228_doubling_the_stopped_column_order/_index|..]]

***

## Projection and shift

Every finite digit word is realized in one class modulo
the corresponding power of eight. Specifying a terminal
seven after a legal prefix gives triangular spanning rows
and proves finiteness. As in L15359, $a_m(n)$ is the
largest order of vanishing at zero of a nonzero linear
combination of the series
$\sum_{s\ge0}v_{s+2}(n+i)X^s$, $0\le i<m$. The coefficients
annihilating a row prefix are exactly its right kernel.

Write $L=n+m$. Projection gives the bounds of r0c0y
$$
 g_1(L-1)\le g_m(n)\le g_{m+1}(n-1)\quad(n\ge1)
$$
with the first inequality valid at zero as well. The
minimum on a diagonal is $g_1(L-1)$ and the maximum
is $g_L(0)$. Moreover, setting $g_0(n)=0$,
$$
 g_m(n)=g_1(L-1)
       \quad\Longleftrightarrow\quad g_{m-1}(n)<g_1(L-1).
$$
Indeed the last column is zero up to the first row hitting
it, and that row contributes just one dimension.
Also $g_m(n)\le f(g_m(n+1))$ since every nonzero row
in the latter test comes from a legal first digit and
its image supplies the same row at $n$.

## A finite string of singular squares

Fix $d\ge0$. In a binary string put $D_r(j)=\det(v(j+i+l))_{0\le i,l<r}$
over $\mathbb F_2$, with $D_0=1$. If all the squares of
order $d+1$ are singular on a string of length at least
$2d+1$, deleting at most $d$ letters at each end leaves
a string satisfying a recurrence of order at most $d$.
Order zero means the zero string.

Induct from $d=0$. The determinant identity
$$
 D_d(j)D_d(j+2)-D_d(j+1)^2=D_{d+1}(j)D_{d-1}(j+2)
$$
for $d\ge1$ follows by eliminating the common central
minor in the four corner minors. This is a polynomial
identity: verify it with independent entries and invertible
center by the two-by-two Schur complement, then specialize
and reduce modulo two. If an interior $D_d$ is nonzero,
both neighbors are nonzero, so all are. Solve for the
coefficients predicting the next bit linearly from $d$
bits on the first $d$ rows. The next determinant of
order $d+1$ is zero, so the same coefficients work one
row farther. Uniqueness in each overlapping invertible
square continues the recurrence to the end. Otherwise
remove the two end letters and apply induction.

A single rule using $2d$ preceding letters can predict
every such recurrence after its first $2d$ letters. In
fact the difference of two candidate continuations is
annihilated by the product of their monic recurrence
polynomials, of degree at most $2d$. Agreement on $2d$
letters implies agreement on the next. Use an arbitrary
answer when no recurrence fits. Thus a run of $l$ consecutive
zeros of $D_{d+1}$ gives a central interval of $l$ letters,
beginning $d$ places later, with at most $2d$ mistakes.

An infinite surviving sequence cannot be eventually
periodic: two identical infinite tails would force equal
starts by the residue bijection at every precision, whereas
$f$ increases strictly on the orbit. The prediction rule
therefore makes infinitely many errors, since a finite
memory with no more errors produces an eventually periodic
tail. This proves that $D_{d+1}$ is nonzero arbitrarily late
without an external input.

## The least later one

Let $B(s)=\min_{n\ge s}g_1(n)$. We claim
$$
 B(s+d)\le\min_{n\ge s}g_{d+1}(n)\le f^d(B(s+d)).
$$
The first inequality is projection. For the second take
$x=B(s+d)$. If the stopped row has a last one at $t$,
then $t\ge s+d$. At $n=t-d$ the square of order $d+1$
has ones on its antidiagonal and zeros beyond. Otherwise
the orbit is infinite and we have just found a nonsingular
square at some $n\ge s$. In both cases the rows are
supplied by $x,f(x),\ldots,f^d(x)$ by legality before
the last contributing digit. This proves the claim.

Put $\alpha=\log_2(9/8)$, $\beta=1/5-\alpha>0$, and
$r=2^{5\beta}$. If $a_6(n)\ge2a_1(n)$ eventually,
$$
 2B(s)-2\le f^5(B(s+5))\le(9/8)^5 B(s+5)
$$
for large $s$. Hence
$B(s+5)-C\ge r(B(s)-C)$, $C=r/(r-1)=65536/6487$.
For $s\ge3$, $B(s)\ge E(3)=57>C$, so
$\log_2 B(s)\ge\beta s-O(1)$.

If $x$ survives $N$ steps with a last digit one at
$k<N$ among them, then $x\ge B(k)$, while the trailing
zeros give $8^{N-k-1}\mid f^{k+1}(x)\le(9/8)^{k+1}x$.
Thus $\log_2 x$ is at least both $\beta(k+1)-O(1)$ and
$3N-(3+\alpha)(k+1)$. Elimination gives the coefficient
$3\beta/(3+\alpha+\beta)=15\beta/16$ in the statement.
With no one, $8^N\mid x$ directly.

## Frequency on an infinite path

Take the least infinite survivor $x$. Its digits are the
complements of the path digits for $h=x-1$ since
$8f(x)=9x-(x\bmod8)$. A rule on one sequence gives a
rule on the other by complementing inputs and outputs.
Use L15090 with fixed memory $2d$ and fixed $h$. If $J$
squares of order $d+1$ are nonsingular at dates below $N$,
the prediction rule makes at most $(2d+1)(J+1)$ errors
among the first $N$ bits. Indeed the at most $J+1$ runs of
singular squares cost at most $2d$ each on their central
intervals, the $J$ other positions cost one each, and
the first $2d$ bits are unscored. Thus $J/\ln N\to\infty$.
Every smaller start has a finite stopped row, so
$g_1(n)\ge x$ eventually. The shifted square gives
$g_{d+1}(n)\le f^d(x)$ at each nonsingular date.
For $d=5$ use $(9/8)^5x<2x-2$ at $x\ge57$.

## Finite diagonals

For $L\le16$ compute the first twenty columns exactly.
At each date $j<20$ retain all $x$ with $2\le x<2^{2j+7}$
surviving $j$ steps, by listing their residue classes.
Every list contains a terminal seven. Thus a missing row
with last one in column $j$ is preceded by terminal rows
at all dates through $j$. Those rows already span it,
including after projection. Insert the retained rows in
order of $x$, always eliminating at the leftmost remaining
one from column $n$ onward. A prefix of $m$ columns has
full rank exactly when the first $m$ pivots are present.
This gives the short comparisons and both displayed rows.

The second enumeration through 40 columns splits each
binary prefix of length $j$ in half and adds the two
lists of partial sums of $8^i9^{-1-i}$ modulo $8^j$.
Take each partial sum in $[0,8^j)$. To recover a residue
below $\min(8^j,2^{2j+7})$ subtract either zero or $8^j$.
Include all lifts under the cap and check the same
terminal rows. Pivoting from the right for each $L\le40$
gives the simultaneous thresholds for all suffixes
ending at $L-1$, hence the diagonal and omitted-order
checks. For the sample comparison put $m+d\le10$ and
$n+m+d\le40$, removing the order at $(17,10)$.

For $17\le L\le86$, write $U_L$ for an upper bound on
$g_L(0)$. Use the shifts $f^i(E(j))$, $0\le i\le j$,
$1\le j\le86$, and the thirteen extra starts in the
verifier. It suffices that these span by $U_L$. This
step requires no claim of completeness of the list.
We use the minima $E(j)=M_j+1$ from the L16223 enumeration.

A failure with three extra columns would give a last-column
one at $t=L+2$ from a start at most $2U_L-3$.
The test $E(t)>2U_L-3$, using $E(87)>4^{86}+1$ also
at $t=88$, suffices except at $L=25,27,57,59,66$.
There $2U_L-3\le4^t+1$, exactly one start survives
$t$ steps through that cutoff $4^t+1$, and its digit
at $t$ is neither one nor seven. This rules out every
remaining failure. With additional columns, projection
preserves the lower bound.
