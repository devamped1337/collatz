---
name: theory/g2_divergence/L16069_patterns_at_depth/_proof
desc: |
  Telescope a square diagonal to one residue of a leading
  quotient. Compare blocks of mantissas with rational grids,
  charging the accumulated rotation error to distinct odd
  sites. Read columns and diagonals down to actual iterates.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16069_patterns_at_depth/_proof

***

For [[theory/g2_divergence/L16069_patterns_at_depth/_index|L16069]] the
only quantitative input is L14700(a) in Section 2. Write
$H(k,i)=\lfloor u_k/2^i\rfloor$ for $i\ge0$.

## 1. The diagram

A positive site reaches an odd site after finitely many
halvings. Between the odd dates the shortcut rule gives
$$
 u_{k+1}=3u_k+2^{q_k},\qquad
 x_a=u_{k+1}/2^a\quad(q_k<a\le q_{k+1}).
$$
In particular $\ell_{k+1}-\ell_k$ is one or two.

For $i\ge q_k$ let
$$
 b(k,i)=H(k,i)\bmod2,\qquad
 c(k,i)=H(k+1,i)-3H(k,i).
$$
Writing $u_k=2^i H(k,i)+r$ gives
$c(k,i)=\lfloor(3r+2^{q_k})/2^i\rfloor$.
At $i=q_k$ this is one. For $i>q_k$ the remainder is at
most $2^i-2^{q_k}$, so the carry is between zero and two.
Consequently
$$
 \begin{aligned}
 v(k,i)&=3b(k,i)+c(k,i)\\
       &=H(k+1,i)-6H(k,i+1)\\
       &=2c(k,i+1)+b(k+1,i).
 \end{aligned}                                                     \tag{3}
$$
In the last line $b(k+1,i)$ means the binary bit even if
$i<q_{k+1}$, in which case it is zero. The middle expression
lies between zero and five by the first line, so agrees with
the definition. This proves both matchings inside any counted
square. At $i=q_k$ the value is four and the carry one breaks
the match with the zero just below this column index.

For an abstract square the constant-sum diagonal is free.
On successively higher sums use
$$
 v(k,i)=3(v(k-1,i)\bmod2)+\lfloor v(k,i-1)/2\rfloor .
$$
On successively lower sums use
$$
 v(k,i)=2(v(k,i+1)\bmod3)+\lfloor v(k+1,i)/3\rfloor .
$$
In either triangle both neighbors used are in the preceding
layer. Each rule imposes the two matchings to that layer,
and all internal edges are covered. This gives exactly $6^L$
valid squares.

For the square at $t,j$ in the statement, multiply (3) in
row $k$ and column $i=j+t-1-k$ by $6^{i-j}$ and sum from
$k=t-L$ to $t-1$. The diagonal value is
$$
 w=H(t,j)-6^L H(t-L,j+L).
$$
Thus, writing $\theta_t=\{\log_2 z_t\}=\{\log_2 u_t\}$,
$$
           w=\lfloor 2^{D+\theta_t}\rfloor\bmod 6^L.             \tag{4}
$$
The use of row $t$ after the square makes (4) exact.

## 2. Counting the leading quotients

Put $\alpha=\log_2 3$. Modulo one the phases satisfy
$$
 \theta_{t+1}=\theta_t+\alpha+\epsilon_t,\qquad
 \epsilon_t=\log_2(1+1/(3z_t)).
$$
On the segment, $\sum_t\epsilon_t\ll\ln(2N)$ since its $N$
positive integers $z_t$ are distinct. We claim that for every
interval on the circle the fraction of phases falling in it
differs from its length by
$$
                         O((\ln(2N)/N)^{19/98}).                   \tag{5}
$$

Take $B=\lfloor(N/\ln(2N))^{79/98}\rfloor$. By putting the
$B+1$ points $\{i\alpha\}$ for $0\le i\le B$ into $B$ equal
intervals and reducing the resulting fraction, find coprime
$a,b$ with $1\le b\le B$ and $|b\alpha-a|\le1/B$.
By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]],
$$
 2^{-53} b^{-79/19}<|b\ln3-a\ln2|\le(\ln2)/B ,
$$
so $b\gg B^{19/79}$.

In any full block of $b$ consecutive phases replace the steps
by $a/b$, starting at the actual first phase. The resulting
grid has one point per spacing $1/b$. The original points lie
within circle distance $1/B+E$ of their grid points, where $E$
is the sum of $\epsilon_t$ on the block. Only grid points in
that distance of an endpoint can change membership. Thus the
count differs from $b$ times the interval length by
$O(1+b/B+bE)$, including the rounding of the grid count.
Use disjoint full blocks and leave at most $b$ terms over.
The fractional error is
$$
 O\left(\frac1b+\frac1B+\frac{b\ln(2N)}N\right),
$$
which gives (5). Even without L14700(a), this tends to zero:
$\alpha$ is irrational by unique factorization, so any such
$b$ must tend to infinity as $B\to\infty$.

For $2^D\le a<2^{D+1}$ the phase interval giving the quotient
$a$ in (4) has length $\log_2(1+1/a)$. There are at most
$1+2^D/6^L$ such intervals in one residue class. Summing (5)
gives the first error term in (1), before imposing the margin.

## 3. Discarding boundary positions

Discard indices $t$ unless $t-L-R$ and $t+R$ are in the
segment, at a cost of at most $L+2R$ indices. The upper edge
of the enlarged square is below the leading bit in every
row, since
$$
 \ell_{t-L-R}\ge\ell_t-2(L+R)\ge j+L+R .
$$
For the lower edge it suffices that
$z_{t+R}\ge2^{D+3R+1}$. Indeed
$$
 q_{t+R}=\ell_{t+R}-\lfloor\log_2 z_{t+R}\rfloor
 \le\ell_t+2R-D-3R-1=j-R-1.
$$
All earlier odd dates are smaller. By distinctness fewer than
$2^{D+3R+1}$ indices fail this sufficient test. Together these
costs are $O(2^{D+3R})$, proving (1).

The main term in (1) differs from $6^{-L}$ by at most
$\log_2(1+2^{-D})$. In fact the positive weights decrease
and sum to one. In each prefix of consecutive integers the
number in one residue class differs from its share by at most
one, so partial summation gives the bound. Multiplying the
errors by $6^L$, for $R=L$, $D=6L$ they are
$$
 O\left((6/64)^L+
          2^{6L}(\ln(2N)/N)^{19/98}
           +6^L 2^{9L}/N\right).
$$
At $L=\lfloor(\log_2 N)/32\rfloor$ all tend to zero, since
$6/32<19/98$ and $6\cdot2^9<2^{32}$. This proves (2).

## 4. Interior words on an unbounded orbit

A repeated site would force eventual periodicity, so an
unbounded positive orbit has distinct odd sites. For any
fixed $L,R$ take $D=3(L+R)$. Every diagonal has positive
limiting frequency by (4) and the qualitative interval
estimate of Section 2, since $2^D\ge6^L$. Section 3 discards
only boundedly many indices for these parameters. This
proves arbitrary margins independently of the quantitative
logarithm bound.

We finish by relating the readings to ordinary expansions.
In any base we may ask for a longer word that has a leading
nonzero marker and as many padding digits around the desired
word as needed. The marker ensures that the desired digits
are present before any leading zeros are removed.

**Binary.** The quotients $\lfloor v/3\rfloor$ along a row
in decreasing column order are bits of $u_k$ by (3).
Any prescribed string of these quotients can form the top
edge of a valid square: specify also the incoming remainders
modulo three at the lowest column index, then fill by
$3b+c$ in increasing row and column order. At an occurrence
all columns exceed $q_k$, so the bits survive division by
$2^{q_k}$ in $z_k$.

**Ternary.** By the same filling rule we can specify the
remainders modulo three in the column of lowest index $i$.
Read downwards. Let $a$ be the last row with $q_a<i$.
The column in the square ends at or before this row. Since
$q_a<i\le q_{a+1}$, we have $H(a+1,i)=x_i$, and
$$
 x_i=3^{a+1}H(0,i)+\sum_{k=0}^a3^{a-k}c(k,i).
$$
These are consecutive trits of an iterate. The strict
inequality defining $a$ is important at an odd date.

**Base six.** Follow a prescribed diagonal of sum $n=k+i$
downwards. Let $a$ be the last row with $q_a+a\le n$ and
put $j=n-a$. Then $q_a\le j\le q_{a+1}$, and (3) gives
$$
 H(a+1,j)=6^{a+1}H(0,n+1)+\sum_{k=0}^a6^{a-k}v(k,n-k).
$$
The left side is $x_j$ if $j>q_a$, but $2x_{j+1}$ if
$j=q_a$. For a desired word of length $m$ and value $w$,
prescribe on the diagonal both that word and the $m+1$
digits of $2w$ padded with leading zeros. Include a leading
one above both, and more than the requested number of spare
digits above and below both. In the second case, if the
$2w$ block begins at weight $6^b$, write
$$
 2x_{j+1}=A6^{b+m+1}+2w6^b+B,\qquad 0\le B<6^b .
$$
After halving, the high term is divisible by $6^{b+m}$ and
the low term is less than $6^b$, giving exactly $w$ there.
Halving loses at most one leading digit. In the first case
the original $w$ block already works. This proves the three
digit assertions.
