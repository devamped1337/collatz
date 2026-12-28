---
name: theory/g0_cycles/L15438_odd_cycle_visits_above_three/_proof
desc: |
  Control signed three-word sums by separating roots on the
  reduced period grid. A partial test handles close pairs.
  Decoding residues instead of indices bounds the state
  denominator in terms of the full least odd period.
tags: []
sources: []
created: 2026-12-26T08:01:10Z
updated: 2026-12-26T08:29:22Z
---

# theory/g0_cycles/L15438_odd_cycle_visits_above_three/_proof

***

Use the notation and logarithm hypothesis of
[L15438](_index.md). A long stay gives many shifts, each
with a short binary record. The
[record construction](records.md) proves (1)–(8), including
a necessary root comparison for equal sums. The
[signed sum bound](signed_sums.md) proves (9)–(12), which
control how many records can pass this comparison. All
logarithms are binary. The
[interval checks](evidence/_index.md) cover the strict
numerical bounds in this proof.

## Constants for the three-word argument

Use $D,p,\theta,n_0,d_0,l_0,Q$ from (4). In each row let
$\rho,\tau,\delta$ be as follows, using exact decimals. In the
last row $D=\log(27/16)$ is a limit.

| Limiting $R$ | $\rho$ | $\tau$ | $\delta$ |
| ---: | ---: | ---: | ---: |
| 3 | 0.120 | 0.0107745 | 0.1573864 |
| 3.05 | 0.138 | 0.0135600 | 0.1714920 |
| 3.1034 | 0.162 | 0.0174898 | 0.1878855 |
| 3.125 | 0.173 | 0.0192106 | 0.1949419 |
| 3.127 | 0.174 | 0.0193494 | 0.1956082 |
| 3.12704 | 0.174 | 0.0193442 | 0.1956216 |
| $27/8$ | 0.500 | 0.0417060 | 0.3000836 |

Set
$$
 F=e n_0-\gamma d_0-l_0 Z,\qquad B=l_0 h,\qquad T_0=2n_0/3 .
$$
The parameters satisfy the strict inequality for $\delta$ in
(9) with margin above $10^{-7}$. Each row has
$$
 \max(F/2,(F+B)/3)<A<T_0,\qquad Q<0.432.                          \tag{13}
$$
Here $A$ is the stated decimal upper bound. For example at
$R=3.12704$ both terms in the maximum are below $0.19545273$.
All numerical comparisons below use these displayed parameters.

Take a sequence of stays as in (4), with $\alpha=1+t$.
Thus $(F_N,B_N)/\log M\to\alpha(F,B)$. If the shifts all have
distinct residues modulo $u$ and $\sigma+3r<1$ then they have
the $B_3$ property. Cancel common shifts in an equal sum. A
remaining root would give a product $\gg u^{-3}$ by (8), contrary
to (7). Hence in this case
$$
                        \sigma<\alpha A .                        \tag{14}
$$

## Discarding close pairs

Suppose $\sigma<r$ and $\sigma+r<1$. For the close-pair
bound (15) assume in addition that
$$
 \lambda=\min\{\sigma,(1+\sigma-3r)/2\}>0.
$$
For small fixed $\xi>0$ discard pairs of indices whose roots are
closer than $\epsilon_M=M^{-(1-\sigma-r)/2+\xi}$. By (8) at most
$O(1+u\epsilon_M)$ choices are bad for each first index. Their
conditional probability is at most $M^{-\lambda+\xi+o(1)}$.

For a triple $x,y,z$ with no bad pair, the signed word sum
$x+y-z$ determines the indices up to a swap. Compare
$x+y+z'=x'+y'+z$ at the root of $z$ in (7). If $z'\ne z$, the
product is $\gg\epsilon_M^2/u$ and $M^{\sigma-1}$ is of smaller
order, impossible. After cancelling $z'=z$, an unmatched primed
root would have one opposite distance at least $\epsilon_M/2$
and the other $\gg1/u$. If one more term cancels, a single
distance $\gg1/u$ suffices. Both cases again contradict (7).

For any $0<v<\min(1,\lambda/(\alpha A))$, choose $\xi$ small
enough for (11) to apply by (13). Use $L_0=2$, divide by
$3\log M$, and let $v$ approach the upper endpoint. We obtain
$$
 \sigma\le\alpha A+\alpha(T_0-A)
                       (1-\lambda/(\alpha A))_+.                 \tag{15}
$$
Here and below $x_+=\max(x,0)$. Independently of the sign
of $\lambda$, we have $\sigma\le\alpha T_0$ whenever
$\sigma<r$ and $\sigma+r<1$. Indeed use
three separated intervals in (8). There are
$M^{3\sigma+o(1)}$ choices and at most $4^N$ word sums.

## Integer cycles

Write $C=3.86$. Suppose there are stays in blocks of $u$ sites
longer than $\max(M,u^C)^A$ for arbitrarily large $K$. Pass to
a sequence with $r=\lim\log_M u\in[0,\infty]$. We can take
$L=\lfloor M^\sigma\rfloor$ consecutive sites in the stay for
each fixed $0<\sigma<\max(1,Cr)A$, subject to $\sigma<1$.
Here $\alpha=1$.

If $r\le1/C$, take $\sigma=A$ itself. This fits by the assumed
violation, and $L\le u$ gives distinct shift residues even
when $r=A$. Since $A+3/C<1$, (14) is impossible.

If $1/C<r\le0.40$, take $\sigma$ up to $CrA$ from below in
(15). All rows satisfy
$$
 0.70<CA<0.86,\qquad CA>(T_0-A)(3-CA)/(2A).
$$
Thus $\sigma<r$ and $\sigma+r<1$, and the limiting $\lambda$
is positive since $1-(3-CA)0.40>0$. At $r=1/C$ the limiting
left and right sides of (15) both equal $A$ by $A+3/C<1$.
Beyond it, the left side has slope $CA$. The right side is
the maximum of three affine functions of $r$ with slopes
$0,-C(T_0-A)$ and $(T_0-A)(3-CA)/(2A)$, all strictly smaller.
This excludes the range.

For $0.40\le r\le0.63$ take $T_0<\sigma<\min(0.32,CrA)$.
This is possible by $T_0<\min(0.32,0.40CA)$. The separated
interval bound excludes this stay since $\sigma+r<1$.
For $r\ge0.63$, including infinity, take $\sigma=0.433$.
This is below $0.63CA$ and above $Q$, contradicting (5).
This proves the length bound uniformly.

For the first six rows (2) bounds the length by $O(u^{gA})$,
and $1-gA>\eta$. If $j$ visits are above the band, the other
sites form at most $j+1$ runs. Hence
$u\le j+O((j+1)u^{gA})$, giving $j>u^\eta$ eventually.
For a whole cycle in the last band $u=K$ by the crossing
argument. Then $K\le\max(M,K^C)^A$ and $CA<1$ imply
$M\ge K^{1/A}>K^{4.5281}$. For two different such periods
$K<K'$ the reduced means differ, so (2) gives
$1/(KK')\le |a/K-a'/K'|\ll K^{-4.5281}$.
This yields the spacing assertion and at most $O(\log\log Y)$
distinct such periods through $Y$.

## The reduced denominator of the sites

Fix a row among the first six. Suppose arbitrarily large least
periods have odd spread at most $R$ and $q\le K^b$. Distinct
numerators give $K\le RMq$, so $M\to\infty$. Pass to limits
$$
 s=\lim\log_M K,\qquad r=\lim\log_M u,\qquad t=\lim\log_M q.
$$
By (2), with $r_0=1/g$,
$$
 r_0\le r\le s\le1/(1-b),\qquad t\le bs .
$$
As $\alpha Q\le Q/(1-b)<1$, (5) applied with any
$0<\sigma<\min(s,1)$ gives
$$
 s\le\alpha Q,\qquad s\le s_c=Q/(1-bQ)<0.431.
$$
Using $\alpha\le1+bs_c$ gives $\alpha A<0.213$ and
$\alpha T_0<0.287$ in every row. Sending $\sigma$ to $r$ from
below in the separated interval bound gives $r<0.287$.
If $r>0.213$ then $\lambda$ tends to
$\min(r,0.5-r)>0.213$ in the same limit. Equation (15) would
give $r\le\alpha A<0.213$. Therefore $r\le0.213$.

Now let $\sigma$ approach $\min(s,0.32)$ from below. This may
use a stay longer than $u$. Since $\sigma+3r<1$, (7) and
(8) imply that in equal three-term sums each root has an
opposite root from the same residue modulo $u$. Only coverage
is needed. Discard pairs of equal residues. Each fixed first
index has at most $1+L/u$ bad partners, so the probability is
at most $M^{-\min(\sigma,r)+o(1)}$.

For three distinct residues in $x+y-z$, a second representation
gives $x+y+z'=x'+y'+z$. The residue of $z$ must occur at $z'$.
The two positive residues must therefore occur at $x',y'$ up
to exchange. Once their indices are chosen the negative word
is determined, and the injectivity used for (5) identifies its
index. Thus $L_0=2(1+L/u)^2$ suffices in (11).

Take $v$ up to $\min(1,\min(\sigma,r)/(\alpha A))$ from below,
then $\sigma$ up to $\min(s,0.32)$. The extra term
$\log L_0/\log M$ tends to $2(\min(s,0.32)-r)$. Equation (11)
and (13) now give
$$
 \begin{aligned}
 \min(s,0.32)
 &\le 3A\alpha-2r+(2n_0-3A)(\alpha-r/A)_+\\
 &\le f(s)=3A(1+bs)-2r_0+(2n_0-3A)(1+bs-r_0/A)_+ .
 \end{aligned}                                                   \tag{16}
$$
In each row $f(s_c)<0.263$ and both slopes are nonnegative and
at most $2n_0b<0.29$. Thus $s<0.32$. Also $(g+b)A<1$, so the
positive part vanishes at $r_0$ and $f(r_0)<r_0$. Hence
$f(s)<s$ for every $s\ge r_0$, contradicting (16).

## Visits on rational cycles

The block conclusion with $q\le M^\nu$ is different from the
full-period denominator bound. Fix a row among the first six.
Also allow fixed $2<R<3$ with
$$
               A=0.18175485\log(R/2)/p.
$$
Below three, $D'<p$ eventually. Then no pairs are marked and
(4) holds with $d_0=0$ and $l_0=n_0=D/\theta$. Use the first
row of signed parameters. All rates $F,B,Q,T_0$ scale from the
first row by $D/p$, as does $A$. The forward argument giving
(7) still holds. In fact a nonzero departure would need an
unforced phase at least $p$ at the very next date.

In each case put $A'=(1+\nu)A$ and fix
$\nu\ge0$ and $0<\xi<1-gA'$. Suppose some blocks have at
most $u^\xi$ visits above $RM$ for arbitrarily large $K$.
The condition $q\le M^\nu$ implies $M\to\infty$ since bounded
$M$ would leave only finitely many possible minima. Thus
$u\to\infty$ by (2). Pass to limits
$t=\lim\log_M q\le\nu$, $r=\lim\log_M u\ge1/g$, allowing
infinite $r$. The runs between visits include one of length
$\gg u^{1-\xi}$. This allows every fixed
$0<\sigma<\min(1,gA'r)$ in the construction, since
$1-\xi>gA'$.

For $r\le0.266$, use $\sigma=A'$. This also fits when
$r=1/g$ by the strict bound $1-\xi>gA'$. We have
$\sigma+3r<1/g+3\cdot0.266<1$ and distinct residues, so
(14) gives $\sigma<(1+t)A\le A'$, impossible.

In every row
$$
        (2l_0+d_0\log 10)/3<0.265gA,\qquad Q<0.40gA.
$$
For $0.266\le r\le0.60$ use $\sigma=0.265gA'<0.265$.
Then $\sigma<r$ and $\sigma+r<1$. Three separated phase
intervals give injective sums by (7) and (8). A single
bit allows four sums. A marked pair allows at most ten,
the number of multisets of three among its three symbols.
Hence $3\sigma\le(1+t)(2l_0+d_0\log 10)$, a contradiction.
For $r\ge0.60$ use $\sigma=0.40gA'<0.40$ and (5), giving
$\sigma\le(1+t)Q$, also impossible.
