---
name: theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_proof
desc: |
  Shift an equality of weighted heads to the first
  differing digit. Divisibility resets the carry.
  Three preceding blocks then force a nonzero term.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_proof

***

We prove [[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_index|part (c)]]
first. All logs are binary.

## 1. The three preceding blocks

Put $A=2^{a_d}$, $D=3^d$, $C=D-2^d$, $V=A/2^d$,
$U_i=2^{B_i}$ and $Y_i=U_i X_i$. The map on $x+1$
through odd steps is multiplication by $3/2$. Hence
$$
 A2^{b_i}X_{i+1}=DX_i+C,\qquad
 AY_{i+1}=DY_i+CU_i.                                            \tag{1}
$$
Since $4<D/A<8$,
$X_{i+1}+2<D(X_i+2)/(A2^{b_i})$. Thus
$Y_i<2^{3i+H}$, including $i=0$.

Write $P_0=X_0$ and let $P_t$ be the start of the $t$th
block back. For $1\le t\le3$ set
$$
 R_t=2^{a_{d-1}+b_{-t}},\qquad h_t=A/R_t\in\{1,2,4\}.
$$
Then $R_t P_{t-1}=(D/3)(P_t+1)-2^{d-1}$. To continue (1)
at these three earlier indices, put $L_0=1$, $K_0=0$ and
$$
 \begin{aligned}
 L_t&=h_tL_{t-1}/3, &
 U_{-t}&=h_tL_{t-1}/2-VK_{t-1},\\
 K_t&=L_t-U_{-t},&
 Y_{-t}&=L_tP_t+K_t .
 \end{aligned}
$$
Indeed $AY_{1-t}=DL_t(P_t+1)-2^dU_{-t}=DY_{-t}+CU_{-t}$.
The extended values have denominators dividing 54. Directly,
$$
 \begin{aligned}
 U_{-1}&=h_1/2,\\
 U_{-2}&=h_1(h_2+V)/6,\\
 U_{-3}&=h_1(h_2h_3+h_2 V+3V^2)/18 .
 \end{aligned}                                                  \tag{2}
$$
In particular $U_{-3}\asymp V^2\asymp2^{\gamma d}$ and
both earlier terms in this display are $O(V)$.

## 2. Digit lists and a single integer record

Subtract $\min f_i$ from all weights, so $0\le f_i\le F$.
Choose independent uniform digits $z_i$ in
$\{0,\ldots,2^m-1\}$ for $i\in S$, where $m=\lfloor bd\rfloor$.
For each possible first difference $l\in S$ put
$h=-\min_{i\ge l}e_{li}$, so $0\le h\le ud$ by $e_{ll}=0$.
Use one real row supported on $i\ge l$,
$$
 T_{li}=2^{h+f_l-f_i}\sum_{k=0}^{l-1}(A/D)^k U_{i-l+k},
$$
and three more rows, one for each $t=1,2,3$, supported on
$i\ge l+t$ with entries
$$
                  Q_{lti}=2^{f_l-f_i} U_{i-l-t}.
$$
Only selected indices are used. Since $U_{j+k}\le2^k U_j$
for nonnegative $j,k$ and $2A/D<1/2$, the first row has
Euclidean norm at most $2^{1+h+vd}$. Each of the other rows
has norm at most $2^{vd}$ by monotonicity of $U$ on
nonnegative indices.

Keep lists whose value on every row $R$ differs from its
mean by at most $d2^m\|R\|_2$. These include at least half
the lists for large $d$. Indeed each centered digit is
symmetric with absolute value below $2^{m-1}$. By
$\cosh x\le\exp(x^2/2)$ from the power series, independence
bounds the exponential moment of the centered row at real
parameter $s$ by $\exp(s^2 2^{2m}\|R\|_2^2/8)$. For a
nonzero row use $s=\pm4d/(2^m\|R\|_2)$ for the two tails.
The total failure probability is at most
$8(M+1)\exp(-2d^2)=o(1)$.

For every retained list record the nonnegative integer
$$
                   \sum_{i\in S}z_i 2^{F-f_i}Y_i .             \tag{3}
$$
The log of the number of possible records is at most
$H+3N+F+m+\log(N+1)+1$. If the record determines the
list, this is at least $m|S|-1$. Since $\log(N+1)\le d$
this proves (c), including the rounding loss in $m$.

## 3. Why the record determines the list

Suppose two retained lists agree on (3). Write $w$ for
their difference and $l$ for its first nonzero index.
Use the corresponding $h$ from Section 2. Form
$$
 Z_j=\sum_{i\ge l}w_i2^{h+f_l-f_i}Y_{i-j},\qquad
 S_j=\sum_{i\ge l}w_i2^{h+f_l-f_i}U_{i-j}
 \quad(0\le j\le l+3).
$$
All sums are over selected indices. By (3), $Z_0=0$.
For $1\le j\le l+3$, (1) gives
$$
                       D Z_j=A Z_{j-1}-C S_j.                  \tag{4}
$$
Through $j=l$ the summands are integers since
$B_{i-j}\ge B_{i-l}$. From $\gcd(C,D)=1$ it follows
inductively that $C\mid Z_j$ there. Unrolling (4) gives
$$
             Z_l/C=-\frac1D\sum_{k=0}^{l-1}(A/D)^k S_{l-k}
                   =-T_l w/D .
$$
The left side is integral. The absolute value of the right
side is at most $4d2^{(b+u+v-\alpha)d}=o(1)$ by the row
bounds and $u+b<2-\alpha$, $v+b<\gamma$. Thus $Z_l=0$.
No intermediate $Z_j$ had to vanish.

At $j=l+t$ for $1\le t\le3$, multiplying both $Z_j$ and
$S_j$ by $54\cdot2^3$ clears all denominators. Indeed,
for $i\ge l+t$ the exponent $B_{i-j}$ lost at most $t$
units from $B_{i-l}$. For $l\le i<l+t$ use $B_{i-l}\le2$
and the denominators in (2). The quantity $2^{-h}S_{l+t}$
is the sum of three parts,
$$
     w_l U_{-t} + Q_{lt}w
       +\sum_{l<i<l+t} w_i2^{f_l-f_i} U_{i-l-t}.               \tag{5}
$$
The middle term is $O(d2^{(v+b)d})$. The last sum is
empty under the spacing assumption. Otherwise the weights
are nondecreasing, so its at most two terms together cost
$O(2^{bd}V)$, since only indices $-1,-2$ occur.

If $Z_{l+t-1}=0$, (4) gives $D\mid54\cdot2^3 S_{l+t}$.
The absolute value of this multiple is
$O(d2^{(u+b+\gamma)d})=o(D)$, since $u+b<2-\alpha$.
Thus $S_{l+t}=Z_{l+t}=0$. Apply this at all three steps.
At the third, however, the first term of (5) has magnitude
at least $U_{-3}\gg2^{\gamma d}$, while the other two are
$o(2^{\gamma d})$ by $v+b<\gamma$ and $b<2-\alpha<\alpha-1$.
This contradiction proves injectivity.

## 4. Which indices to keep

For (a) choose fixed $\eta,b>0$ with $\eta<1/4$ and
$e+3\eta+b<2-\alpha$. Use $f_i=\lfloor\rho i\rfloor$.
Take centers at multiples of $Q=q\lceil d/q\rceil$ starting
at zero through $N-\lfloor\eta d\rfloor$ when $N\ge2Q$.
A positive difference of centers is bad if there is no
passing test within $\eta d$ of it. The intervals of
length $\eta d$ ending at distinct bad differences are
disjoint and each contains at least $1+\lfloor\eta d/q\rfloor$
failed tests, since $Q\ge d$ and $q\mid Q$. Hence there
are at most $E/(1+\lfloor\eta d/q\rfloor)$ bad differences.

Join two centers if their difference is bad. The maximum
degree is at most twice this bound. Repeatedly keep a center
and discard it and its neighbors from further consideration.
Around each kept center use every index from the center
through $\lfloor\eta d\rfloor$ places to its right. These
intervals are disjoint. The resulting set satisfies
$$
 |S|\gg_\eta
 \frac{Nd}{Q(1+E/(1+\lfloor\eta d/q\rfloor))}
 \gg_\eta \frac{Nd}{d+q(E+1)},
$$
using $Q\le d+q$ and
$(d+q)/(1+\lfloor\eta d/q\rfloor)\ll_\eta q$.
For $N<2Q$ use just the interval from zero
through $\min(N,\lfloor\eta d\rfloor)$. This suffices since
$Nd/(d+q(E+1))\le\min(N,2d)$.

Every difference $i-l\ge0$ in $S$ is within $2\eta d$
of a passing test or zero. The discrepancy $B_j-\rho j$
changes by at most one per step, so
$|e_{li}|\le(e+2\eta)d+1$. Take $u=e+3\eta$ and
$v=u+1/2$. These work in (c) since $|S|\le2^d$ and
$2-\alpha+1/2<\gamma$. With $F\le N$ this proves (a).

For (b) keep every index in the first $\lfloor0.415d\rfloor+1$
positions of each piece, starting at its left endpoint,
and put $f_i=\lfloor i/2\rfloor$. Then $|S|\ge0.2075N$.
Every difference $i-l\ge0$ is within $0.415d$ of a
multiple of $2d$ in $[0,N]$. The discrepancy from half
the length is zero there and changes by $1/2$ per step.
Thus $|e_{li}|\le0.2075d+1$. Use
$$
 u=0.20751,\qquad v=0.70751,\qquad b=0.2075 .
$$
Indeed $1.58<\alpha<1.58499$ by integer powers, giving
both strict margins. By (c) the coefficient of $dN$ is
at least $0.2075^2=0.04305625$.

For a fixed start $x$ on the successive plateaus, the
earlier depths contain $M-1$ blocks in total. Applying the
growth bound of Section 1 at their respective depths gives
$H\le\log(x+2)+3(M-1)$. For large $d$ the preceding
plateau supplies the required three blocks. Substitution
gives both asserted consequences.

## 5. A limitation on the selected indices

Take the formal counts $B_j=\lfloor j^2/(2M)\rfloor$
through $M$. Their increments are bits. If (c) applies,
then $-ud\le e_{li}\le vd$ and for any $l<i<j$ in $S$,
$$
 \frac{(i-l)(j-i)}M
 \le B_{j-l}-B_{i-l}-B_{j-i}+1
 =e_{lj}-e_{li}-e_{ij}+1\le(v+2u)d+1.
$$
Taking the first, middle and last indices gives
$|S|=O_{u,v}(\sqrt{Md})$. Thus $d|S|=o(M)$ in this
example. The inequality of (c) alone cannot exclude all
words at entry height of order $M$.
