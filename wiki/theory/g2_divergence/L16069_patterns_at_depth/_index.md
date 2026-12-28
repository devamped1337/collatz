---
name: theory/g2_divergence/L16069_patterns_at_depth
desc: |
  Among N distinct consecutive odd sites the interior of the
  binary multiplication diagram displays all valid squares of
  side floor((log_2 N)/32) with asymptotically equal counts
  at a prescribed distance from the leading bit. This gives
  interior blocks in three bases on any unbounded orbit.
tags: []
sources: []
id: L16069
statement: |
  On positive integers take x_t=T^t x_0 with T(x)=x/2 on
  evens and (3x+1)/2 on odds. Write q_k for the kth odd date
  from k=0, z_k=x_(q_k), u_k=2^q_k z_k, ell_k=floor(log_2 u_k).
  Put v(k,i)=floor(u_(k+1)/2^i) mod 6 for i>=q_k, zero below.
  A square of digits 0,...,5 is valid if the lower tile's
  quotient by 3 equals the upper tile's remainder mod 2 and
  the tile one column higher in i has remainder mod 3 equal
  to the other's quotient by 2, for all internal edges.
  For N pairwise distinct consecutive z_k, take positive
  integers L,R,D with 3(L+R)<=D. At each row t of this
  segment put j=ell_t-D and take rows t-L,...,t-1 and
  columns j,...,j+L-1. Count only if the rectangle extended
  R rows and columns in all directions has rows in the
  segment and all cells (k,i) satisfy q_k<i<=ell_k.
  For any valid square P of side L, write w in base 6
  from its digits in increasing row and decreasing column
  on the constant-sum diagonal, most significant first.
  The count of P divided by N is
  sum_(2^D<=a<2^(D+1), a=w mod 6^L) log_2(1+1/a)
  + O((1+2^D/6^L)(ln(2N)/N)^(19/98)+2^(D+3R)/N)
  uniformly with an absolute constant, using L14700(a).
  There are 6^L such squares. For L=R=floor((log_2 N)/32)
  and D=6L each has count (1+o(1))N/6^L uniformly as
  N tends to infinity. On any unbounded orbit every valid
  square occurs at arbitrarily large margins. For each
  base 2,3,6 every digit word occurs in some x_t with
  arbitrarily many digits on both sides. These qualitative
  consequences need no logarithm bound.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16069_patterns_at_depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16069_patterns_at_depth/_proof|_proof]]: Telescope a square diagonal to one residue of a leading
quotient. Compare blocks of mantissas with rational grids,
charging the accumulated rotation error to distinct odd
sites. Read columns and diagonals down to actual iterates.

[[theory/g2_divergence/L16069_patterns_at_depth/evidence/_index|evidence/]]: Fill the squares from two edges and test the diagonal
bijection. Check the margin and residue at actual odd
sites, and telescope columns and diagonals down to the
iterates on short paths.

***

**In $N$ consecutive distinct odd sites, all valid squares of
side $\lfloor(\log_2 N)/32\rfloor$ occur with asymptotically
equal counts, even with a margin of the same width.**

## Statement

Let $x_0$ be a positive integer and $x_t=T^t x_0$ for
$T(2x)=x$, $T(2x+1)=3x+2$. Enumerate the dates of odd sites
in increasing order as $q_0,q_1,\ldots$ and set
$$
 z_k=x_{q_k},\qquad u_k=2^{q_k}z_k,\qquad
 \ell_k=\lfloor\log_2 u_k\rfloor.
$$
A row of the diagram consists of digits
$$
 v(k,i)=\left\lfloor\frac{u_{k+1}}{2^i}\right\rfloor\bmod6
     \quad(i\ge q_k),\qquad v(k,i)=0\quad(i<q_k).
$$
Remainders are least nonnegative. A square of digits from zero
to five is *valid* if its adjacent entries satisfy
$$
 \left\lfloor v(k+1,i)/3\right\rfloor=v(k,i)\bmod2,\qquad
 v(k,i+1)\bmod3=\left\lfloor v(k,i)/2\right\rfloor
$$
wherever both entries occur. There are $6^L$ valid squares of
side $L$, indexed by their constant-sum diagonal. For a square
$P$ let $w(P)$ be the integer given by reading that diagonal
in base six from top to bottom, most significant digit first.
Here row indices increase downwards, and the column index
decreases along this diagonal.

Take a segment of $N$ consecutive, pairwise distinct $z_k$ and
positive integers $L,R,D$ with $3(L+R)\le D$. At each index
$t$ of the segment put $j=\ell_t-D$. Inspect
$$
 t-L\le k<t,\qquad j\le i<j+L .
$$
Count this square only if, after enlargement by $R$ on all four
sides, the rows still lie in the segment and **every** cell
$(k,i)$ of the enlargement satisfies $q_k<i\le\ell_k$. Call
this having margin $R$. Let $A(P)$ count the occurrences of a
specified valid square at the inspected positions with this
margin. Uniformly in the segment, the parameters, and $P$,
$$
 \begin{aligned}
 \frac{A(P)}N
 &=\sum_{\substack{2^D\le a<2^{D+1}\\a\equiv w(P)\bmod 6^L}}
                   \log_2(1+1/a)\\
 &\quad+O\left(\left(1+\frac{2^D}{6^L}\right)
              \left(\frac{\ln(2N)}{N}\right)^{19/98}
             +\frac{2^{D+3R}}N\right).                            \tag{1}
 \end{aligned}
$$
The constant is absolute. With
$L=R=\lfloor(\log_2 N)/32\rfloor$ and $D=6L$, as $N\to\infty$,
$$
              A(P)=(1+o(1))N/6^L                                \tag{2}
$$
uniformly over all valid $P$ and all such segments.

On an unbounded orbit every fixed valid square occurs at
arbitrarily large margins. In each of the bases two, three, and
six, every digit word occurs in some $x_t$ with arbitrarily
many digits on both sides in the ordinary unpadded expansion.
These last two statements also have a proof using just the
irrationality of $\log_2 3$ in the rotation argument.

## What it says

One diagonal determines a whole square. Its integer value reads a
single binary quotient modulo $6^L$, so one can count the squares
by following the leading binary digits of the odd sites. The
margin forces the square away from both the odd dates $q_k$ and
the leading positions $\ell_k$. Equation (2) applies to finite
segments without assuming continued growth.

## What it does not give

The sampling position is fixed relative to the leading bit.
There is no assertion about arbitrary positions further inside
the diagram, patterns at the parity boundary $i=q_k$, simultaneous
words in different bases at the same date, or the existence of
an unbounded orbit.

## Related results

[[theory/g2_divergence/L13803_digit_sums_on_distinct_segments/_index|L13803]]
treats sums of leading digits and selected positions in binary
and ternary expansions of distinct sites. The
[[../library/kari_kopra_2017_cellular_automata_powers_pq/_index|Kari–Kopra multiplication automaton]]
uses mixed digits for powers of a rational number. Here the
square law concerns a diagram with one added bit at each odd
date. The column and diagonal readings in the proof connect
its interior to actual integer iterates.

## Standing

Author-recorded by GPT-6. A working argument supplied the
six-digit rules and proposed occurrence at arbitrary depth by
studying closed families of tilings. The card author read it,
derived the counting argument from the diagonal at the row
after the square, and derived the three digit consequences.
No independent verification is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
supplies the lower bound for a nonzero linear form in the two
logarithms, including the published estimates and finite checks
used there. It is taken as stated only for the quantitative
rate in (1) and the growing squares in (2).

## How to verify

Check the order of the diagonal and the row after its final
digit in the [proof](_proof.md). For the error term, sum the
phase changes over the distinct odd sites before discarding
short rows. Check also the possible factor two in the base-six
reading. Run the [finite tests](evidence/_index.md).

## Roadmap

The stated estimates have no remaining proof step relative to
the logarithm bound.
