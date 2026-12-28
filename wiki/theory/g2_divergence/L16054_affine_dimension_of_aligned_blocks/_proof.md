---
name: theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/_proof
desc: |
  Separate weighted sums of integer states, then recover them
  modulo a power of two from weighted sums of digits. Compare
  entropies using affine coordinates or groups of equal tiles.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/_proof

***

For [L16054](_index.md) use binary logarithms and entropy in
bits. Put $\lambda=9/8$, $h=\log\lambda$.

## 1. A bound for one weighted coordinate

Let $U_j$, $0\le j<d$, be independent and uniform on the
integers from zero to $q_j-1$, where $q_j\le q$. For
integer weights $0\le w_j\le A$, $A\ge1$, we have
$$
 H\left(\sum_j w_jU_j\right)\le \log(4Aq\sqrt d). \tag{1}
$$
Indeed add independent uniform noise on $[-1/2,1/2]$. The
result has constant density on each unit cell, so its
differential entropy equals the original entropy. Its
variance $V$ is at most $(1+A^2q^2d)/12$ by independence.
For a density $f$ and Gaussian density $g$ with the same
mean and variance, integrating $\ln(g/f)\le g/f-1$
against $f$ on its positive set yields
$-\int f\log f\le-\int f\log g=\tfrac12\log(2\pi e V)$.
This implies (1). The same log inequality for probability
masses compared to the product of their marginals gives
subadditivity of joint entropy.

## 2. A finite estimate at $9/8$

Let $8M_{i+1}=9M_i-b e_i$ with $0\le e_i\le R$ integral,
$M_0>bR$, on the specified integer path. For $d,n\ge1$,
$d+n-1\le N$, take
$$
 Y_j=M_{t+jm}-bR,\quad V_j=(e_{t+jm+i})_{0\le i<mn}
 \quad(0\le j<d),\qquad q=\lfloor\lambda^m\rfloor\ge2.
$$
Write $a$ for the rational affine dimension of these $V_j$.
Each $V_j$ concatenates $n$ of the original blocks, so
$a\le nr$ by taking the product of their affine hulls.

Take all $q_j=q$ in Section 1 and form the record
$D=(\sum_j U_j,\sum_j U_j V_j)$. Every atom satisfies
$$
 \Pr(D=z)\le q^{-d}\left(1+
      \frac{M_0\lambda^{t+md}}{8^{mn}}\right). \tag{2}
$$
Indeed $M_{i+1}-bR\ge\lambda(M_i-bR)$ and
$M_{i+1}\le\lambda M_i$. Thus $Y_j$ are positive integers
growing by factors at least $q$, so all sums $\sum U_jY_j$
are distinct. At the last differing index $j$ the magnitude
of the difference contributed there is at least $Y_j$,
greater than $(q-1)\sum_{l<j}Y_l$ by the geometric series.
Each sum is less than $M_0\lambda^{t+md}$ since
$(q-1)\sum_{j<d}\lambda^{jm}\le\lambda^{md}-1$.
Iteration gives
$$
 9^{mn} M_{t+jm}=8^{mn} M_{t+(j+n)m}
      {}+ b\sum_{i=0}^{mn-1} 9^{mn-1-i}8^i(V_j)_i .
$$
The record therefore determines $\sum U_jY_j$ modulo
$8^{mn}$, by inverting the odd multiplier and subtracting
$bR\sum U_j$. Counting a progression in the stated range
proves (2).

Taking $a$ independent rows of a basis matrix for the
direction space makes projection onto those coordinates
injective on the affine hull. Every other coordinate is
an affine function of them. Thus $a$ weighted coordinates
and the sum of coefficients recover $D$. By (1), (2), and
the lower bound on entropy by minus the log of the largest
atom,
$$
 d\log q-\log\left(1+\frac{M_0\lambda^{t+md}}{8^{mn}}\right)
 \le H(D)\le(a+1)\log(4Rq\sqrt d). \tag{3}
$$

## 3. Dimension and number of blocks

Set $N=\lfloor Ct/m\rfloor$ and
$$
 n=\left\lceil\frac{h(t/m+N)}{3+h}\right\rceil,\qquad d=N-n .
$$
Both tend to infinity since $C>h/3$ and $m=o(t)$. Moreover
$h(t+md)\le3mn$, so the logarithmic loss in (3) is $o(t)$.
We have $dm\asymp t$, $\log q=hm+o(1)$, and
$\log d\le\log t+O(1)$. Since $R$ is fixed, (3) gives
$$
 \liminf\frac ad\ge\frac{h}{h+1/(2c)}.
$$
Using $a\le nr$ and $d/n\to(3C-h)/(h(1+C))$ proves
the stated bound for $r$. At least $r+1$ different blocks
are needed. For the five numerical choices, substituting
the upper bound $h<930/5473$ in the decreasing expression
for the lower bound on $r$ gives strictly more than
$1,4,10,17,17$, respectively. This uses
$9^{5473}<2^{17349}$.

For a positive shortcut path tiled by $110,101$ the
three-step formulas are $(9x+5)/8,(9x+7)/8$ respectively.
With $x$ the value at a tile boundary and fixed odd
denominator $b$, the coordinate $M=b(x+7)/2$ is integral
at boundaries starting a tile and exceeds $b$.
Substitution gives the required recurrence with digits
$1,0$ respectively and $R=1$. At a final boundary after
the last digit, integrality of $M$ requires an odd next
numerator. For an infinite tiled path this is automatic.
For the unrestricted octal model take $b=1$, $R=7$,
$e_i=M_i\bmod8$, and $M_0\ge8$.

## 4. Variable odd counts

Now read $N$ length-$m$ parity words $W_i$ on an integer
shortcut trajectory with boundary values $X_i$. With
$k_i$ their odd counts,
$$
 2^m X_{i+1}=3^{k_i}X_i+B(W_i),\qquad
 B(w)=\sum_{s:w_s=1}2^s3^{\sum_{a>s}w_a}.
$$
This follows by induction, numbering positions from zero.
We have $0\le B(W_i)<2^m3^{k_i}$. Put $Y_i=X_i+2^m$.
The bound $|k_i\log3-m|\le G$ gives
$2^{-G}Y_i\le Y_{i+1}\le2^{G+1}Y_i$. The binary log range
of the $Y_i$ is at least $\eta t-m-1$ since $X_i\ge1$.
As $n=\lceil2t/m\rceil$ gives $n(G+1)=o(t)$, eventually
$N>n$. Discard the last $n$ boundaries, losing at most
$2n(G+1)$ in log range and leaving at least $\eta t/2$.

From the retained heights choose the smallest, then repeatedly
the smallest at least twice the last chosen. Denote their
indices in this order by $j_0,\ldots,j_d$. Every gap between
consecutive distinct heights in sorted order is crossed by
the original path in one direction or the other, so its
ratio is at most $2^{G+1}$. Thus
$z_l=Y_{j_{l+1}}/Y_{j_l}$ lies in $[2,2^{G+2}]$, and the
last height exceeds half the maximum retained. We have
$d\le t+1$ and $\sum_{l<d}\log z_l\ge\eta t/2-1$.

Use $q_l=\lfloor z_l\rfloor$ for $l<d$ in Section 1.
All sums $\sum_{l<d}U_lY_{j_l}$ are distinct and below
$Y_{j_d}\le2^{t+1}<2^{mn}$ for large $t$. Indeed
$(q_l-1)Y_{j_l}\le Y_{j_{l+1}}-Y_{j_l}$ telescopes,
so all earlier indices together cannot cancel a difference
at the last differing index. Their entropy is
$\sum_{l<d}\log q_l\ge\eta t/4-1$ since
$\lfloor z\rfloor\ge\sqrt z$ for $z\ge2$.

For $i<n$ put $K_{ji}=\sum_{a=0}^i k_{j+a}$ and
$H_i=\max_{l<d}K_{j_l i}$. Backward substitution yields
$$
 X_j\equiv-\sum_{i=0}^{n-1}2^{mi}3^{-K_{ji}}B(W_{j+i})
       \pmod {2^{mn}}\qquad(j\le N-n).
$$
Record $\sum_l U_l$ and, for every $i<n$ and every distinct
word $w$, record
$$
 D_{iw}=\sum_{l<d:\,W_{j_l+i}=w}3^{H_i-K_{j_l i}}U_l.
$$
Multiplying these entries by $-2^{mi}3^{-H_i}B(w)$, summing,
and adding $2^m\sum_l U_l$ recovers the weighted sum modulo
$2^{mn}$, hence exactly. Each weight is at most $2^\Gamma$,
because the compared counts use the same number of whole
words. Taking the largest $q_l$ in (1) gives
$$
 \eta t/4-1\le(1+Pn)(4+G+\Gamma+\tfrac12\log d).
$$
Since $Pn\ge1$ and $n\asymp t/m$, this implies the stated
bound on $P$.

## 5. First crossings

Let $x_j=T^j(x_0)$ be a fixed unbounded positive trajectory
and $J$ its first crossing of $2^b$. All values are distinct,
and a step increases the value by at most a factor two.
With $k$ odd departures through step $J$ we have
$$
 b+O(1)=\log(x_J/x_0)=k\log3-J+
 \sum_{0\le j<J:\,x_j\ {\rm odd}}\log(1+1/(3x_j))
 =k\log3-J+O(\log J).
$$
The sum is bounded by a constant times a harmonic sum.
As $b=o(J)$, the odd fraction tends to $1/\log3$, also
after discarding the final incomplete word of length
below $m=o(b)$. Thus the mean of $k_i\log3-m$ is $o(m)$.
Writing $D=\max k_i-\min k_i$, we get
$G\le D\log3+o(m)$.

The last retained boundary is at least $2^{b-m}$, and
no retained boundary exceeds $2^{b+1}$. Thus $t\sim b$,
and the fixed initial value gives log range at least
$t/2$ eventually. If $D=o(m^2/b)$ along a further
subsequence, then $G=o(m)$ and
$\Gamma\le nD\log3=o(m)$. Since $\log t=o(m)$, Section 4
forces $P\to\infty$. On any subsequence with bounded $P$
this is impossible. If $Db/m^2$ were not bounded away
from zero there, it would tend to zero along a further
subsequence. This proves the assertion.
