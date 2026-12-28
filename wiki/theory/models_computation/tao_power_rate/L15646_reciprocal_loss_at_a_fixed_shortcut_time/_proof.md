---
name: theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_proof
desc: |
  Split at the first shortcut step. A comparison modulo
  three and a telescoping loss bound give a summable
  error over times, counts, and sites. Sum on either
  fixed time or fixed count and evaluate the remaining
  signed sum by the product law on escape.
tags: []
sources: []
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]].
We use the class comparison of L13897, the weak limit
on escaping components of L14316, and the criterion
for equality on all odd sites of L13797.

## 1. Splitting the first departure

Write $y=T^n x$ and $j=J_n(x)$. At an even $y$ we have
$Z_{n+1}=Z_n$. At an odd $y$,
$$
 Z_{n+1}=Z_n\left(1+\frac1{3y}\right),\qquad
 W_n(x)=\frac1{Z_n(x)(3y+1)}=\frac{3^j}{2^n}w(y).
$$
In particular $Z_n$ increases weakly from $x$ and
$$
 0\le W_n(x)\le\frac{2^n3^{-J_n(x)}}{3x^2},\qquad
 D'_n=\sum_{j,y}w(y)R_{n,j}(y)<\infty.                         \tag{7}
$$
Throughout the proof sums over endpoints $y$ use positive
odd sites unless specified otherwise.

The even predecessor of any positive $v$ is $2v$.
The odd predecessor exists precisely for $v\equiv2\bmod3$
and then equals $(2v-1)/3$. The heights at step $n+1$
from these predecessors are respectively $2Z_n(v)$ and
$2Z_n(v)/3$. Hence their combined reciprocal losses
at step $n+1$ are $(1+\chi(v)/2)W_n(v)$. Summation gives
(2). Keeping the count and endpoint, the even branch
uses count $j$, and the odd branch uses count $j-1$
from $v$. Thus
$$
 w(y)M_{n+1,j}(y)=\frac12
     \sum_{\substack{T^n v=y\\J_n(v)=j-1}}\chi(v)W_n(v).       \tag{8}
$$

For (1) start at $n=0$. The same split, now at a common
cutoff $X$ on starts, gives
$$
 \sum_{x\le X}\frac1{Z_1(x)}
 =\frac12\sum_{v\le X/2}\frac1v
     +\frac12\sum_{v\le(3X+1)/2}\frac{1+\chi(v)}v .
$$
Subtract this from $\sum_{x\le X}1/x$ and let $X$ tend
to infinity. The harmonic terms without the mask give
$-\tfrac12\ln((1/2)(3/2))=c$. The series with the mask
converges in increasing order since $\chi$ has period three
and mean zero. This proves (1) at zero. Subtracting
$\sum_v\chi(v)W_n(v)$ from the signed series at $n$
gives the signed series at $n+1$ in the same order.
Use (2) and absolute convergence in (7) to finish induction.

## 2. Summing the errors over all three indices

In $2^l\le v<2^{l+1}$ group by $(T^l v,J_l(v))$.
By the joint law in
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]],
for every $A>0$ the groups $G$ satisfy
$$
   \sum_G\left|\sum_{v\in G}\chi(v)\right|
          \ll_A 2^l(1+l)^{-A}.                               \tag{9}
$$
Use the progression of step one, interval length $2^l$,
time $l$, and modulus three. This modulus is in the
permitted range for all sufficiently large $l$. Enlarge
the constant for the finitely many smaller $l$.

For $n\ge l$ all members of a group have the same
count, endpoint, and $W_n$. At a representative $v$,
$$
                 \sum_{n\ge l} W_n(v)\le1/Z_l(v)\le2^{-l}.
$$
Thus this block contributes $O_A((1+l)^{-A})$ in (8)
even on summing the absolute values over counts,
endpoints, and $n\ge l$.

For $0\le n<l$ bound the terms before grouping by (7).
Over a complete block the mean of $3^{-J_n}$ is $(2/3)^n$.
Indeed the first $n$ parities are in bijection with residues
modulo $2^n$. Adding $2^i$ preserves the first $i$ parities
and adds the odd integer $3^{J_i}$ at step $i$, giving
the two opposite next bits at the two lifts. The block
therefore costs $O(2^{-l}(4/3)^n)$ at this $n$ and
$O((2/3)^l)$ in total. At $n=0$ in (3) only $M_{0,0}=1$
contributes and $\sum_y w(y)$ is finite. This proves (3).
More precisely, for every $A>0$ the part of (8) with
$v\ge2^L$, separated into blocks before taking absolute
values, costs $O_A((1+L)^{-A})$ over all three indices.
Use (9) with the exponent increased by two.
Summing (8) over $j,y$ also gives
$\sum_{n\ge0}|D'_{n+1}-D'_n|<\infty$.

## 3. The mass of the finite heights

Let $\mathcal E$ be the set of escaping starts.
Every other start eventually cycles, so $Q=\infty$
there. Indeed each lap has an odd step and multiplies
the height by a fixed factor greater than one.
On $\mathcal E$ put
$$
 q(x)=\prod_{i\ge0,\ T^i x\ {\rm odd}}
             \frac{3T^i x}{3T^i x+1}=\frac{x}{Q(x)}.
$$
The identity follows from the first display of the proof,
taking $1/\infty=0$. The set $\mathcal E$ is a union
of components under meeting at possibly unequal times.
By the weak convergence assertion of
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]],
$$
 \frac1Y\sum_{\substack{x\le Y\\x\in\mathcal E}}\delta_{q(x)}
               \ \Longrightarrow\ \mu_{\mathcal E}.
$$
The joint limit on adjoining the coordinate $x/Y$ is the
product with Lebesgue measure on $[0,1]$. For a continuous
test on $q$, restricting to $x/Y\le t$ multiplies the
limiting integral by $t$ by applying the same result at
$tY$ for $0<t\le1$. Taking differences and approximating
a joint continuous test by steps in the new coordinate
proves the assertion. The diagonal $x/Y=q$ has zero
limiting measure. Since $Q(x)\ge x$, testing $x/Y\le q(x)$
gives
$$
 \kappa=\lim_{Y\to\infty}\frac{\#\{x:Q(x)\le Y\}}Y
                     =\int q\,d\mu_{\mathcal E}(q).           \tag{10}
$$

The signed series in (1) tends, as $n\to\infty$, to
$\sum_x\chi(x)/Q(x)$. In fact its tail at $x\ge2^L$
is uniformly $O_A((1+L)^{-A})$. This holds at time
zero by the period of $\chi$, and the sum of absolute
changes of the tail is bounded by the estimate after
(9) applied to (8). To check the limiting sum in
increasing order, note that $Q$ is determined by the
labels of (9), with
$Q(x)=2^l3^{-J_l(x)}Q(T^l x)$. Therefore on each block
the sum of $\chi(x)Q(x)^{-s}$ is $O_A((1+l)^{-A})$
uniformly for real $s\ge1$. The same holds for partial
blocks. For a prefix of length at least $2^{l/2}$ use
L13897 at that length and the same time $l$, and for
shorter prefixes bound each term by $2^{1-l}$.
It follows that
$$
 \lim_{n\to\infty}\sum_x\frac{\chi(x)}{Z_n(x)}
       =\sum_x\frac{\chi(x)}{Q(x)}
       =\lim_{s\downarrow1}\sum_x\frac{\chi(x)}{Q(x)^s}.       \tag{11}
$$

For real $s>1$ put $F(s)=\sum_x Q(x)^{-s}$.
The even and odd predecessors now give
$$
 F(s)=2^{-s}F(s)+(3/2)^s\sum_{v\equiv2\bmod3} Q(v)^{-s},
 \qquad
 \sum_x\frac{\chi(x)}{Q(x)^s}=
       \left(3^{1-s}(2^s-1)-1\right)F(s).
$$
All sums here converge absolutely. By (10),
$(s-1)F(s)\to\kappa$. Indeed integrate the counting
function against $sY^{-s-1}\,dY$ from one to infinity.
The portion up to any fixed cutoff is bounded as
$s\downarrow1$, and beyond a sufficiently large cutoff
the count divided by $Y$ differs from $\kappa$ by
arbitrarily little. The multiplier vanishes at one
with derivative $2\ln2-\ln3=2c$. By (1) and (11),
$D'_n\to c(1-\kappa)$.

## 4. Summing at a fixed count

Use $R_j^{\rm tr}(y)$ for the ternary row on the card.
The odd-return gaps give
$$
 \sum_{n\ge0}R_{n,j}(y)=2R_j^{\rm tr}(y).                      \tag{12}
$$
To see this, go backwards from $y$ through the $j$
complete gaps between odd sites. Each gap $g$ sends
the current odd $z$ to $(2^g z-1)/3$ when integral.
That predecessor is positive and odd. After $i$ gaps
in backward order it is
$$
 \frac{2^{H_i}}{3^i}
        \left(y-\sum_{b=1}^i 3^{b-1}2^{-H_b}\right).
$$
Thus the congruence at $j$ is necessary and sufficient
for all the inverse steps. Its reduction modulo $3^i$
gives each earlier congruence. The initial run of
halvings from the positive start has any length $e\ge0$,
giving $n=H_j+e$ and weight $3^j2^{-H_j-e}$.
These data recover the full path even when a site is
visited repeatedly. Summing in $e$ gives the factor two.
At $j=0$ this argument just counts runs of halvings.

With $R_{-1}^{\rm tr}=0$, (12) gives
$$
     \sum_{n\ge0}M_{n,j}(y)=
            R_j^{\rm tr}(y)-R_{j-1}^{\rm tr}(y).
$$
By (3), for every fixed odd $y$ there is absolute convergence
on the left even on summing over $j$. Hence
$R(y)=\lim_j R_j^{\rm tr}(y)=\sum_{n,j}M_{n,j}(y)$ and
$\sum_y w(y)R(y)<\infty$. In particular this is the
ordinary positive odd-site value, with no exceptional
set of ternary arguments.

## 5. Summing at a fixed time

Convolution in the count gives exactly
$$
 R_{n,j}(y)=\sum_{i=0}^n\sum_k
                b_{n-i}(j-k) M_{i,k}(y).                    \tag{13}
$$
Indeed use $b_1(0)=b_1(1)=1/2$ in the definition of $M$
and iterate. For fixed $i,k$,
$$
 \sum_j|b_{n-i}(j-k)-b_n(j)|\to0.
$$
This follows by writing $b_n=b_{n-i}*b_i$ and comparing
the finitely many shifts. By unimodality the first norm
of a unit shift difference is twice the maximum binomial
mass, which tends to zero. Put $b_m=0$ for $m<0$.
The error for each $i,k$ is bounded by two. Equation (3)
permits dominated convergence after multiplying by
$w(y)|M_{i,k}(y)|$, proving (5). Together with (7) this
identifies the other limit in (4). Apply the equality
criterion in
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797, sampling on all positive odds]]
to see that this limit is $c$ exactly when no positive
integer escapes. Every positive start reaches an odd site.

## 6. A local bound below the critical odd fraction

Fix $1/2<\beta<\beta'<\log_3 2$. The part with
$k\le\beta'i$ in row $M_{i,k}$ satisfies
$$
 \sum_{k\le\beta'i,y}w(y)|M_{i,k}(y)|
                 \ll_A(1+i)^{-A}\qquad(A>0).                  \tag{14}
$$
For $i\ge1$ use (8) with cutoff $L=\lfloor\epsilon i\rfloor$,
where $2^\epsilon3^{\beta'}<2$. At $v\ge2^L$ use the
tail estimate after (9). Below the cutoff there are at most
$2^L$ possible $v$, each entering at most one pair $k,y$
and contributing at most $3^{k-1}2^{1-i}$ since
$W_{i-1}\le1/Z_{i-1}$ and $|\chi|/2\le1$. This proves (14).

For $\beta/\beta'<\delta<1$ the terms of (13) with
$i>\delta n$ and $j\le\beta n$ require $k\le j<\beta'i$.
Their contribution in (6) vanishes by (14). For the rest
$\sqrt n\,b_{n-i}$ is bounded uniformly in terms of $\delta$,
by the central binomial bound. At each fixed $i,k$,
$$
 \sqrt n\sup_j|b_{n-i}(j-k)-b_n(j)|\to0 .
$$
Indeed the unit shift difference of $b_m$ is $O(1/m)$
uniformly. By Fourier inversion it is bounded by
$$
 \frac1{2\pi}\int_{-\pi}^\pi
     2|\sin(t/2)|\,|\cos(t/2)|^m\,dt=\frac4{\pi(m+1)} .
$$
Compare the same finitely many shifts as in Section 5.
The comparison term $\sqrt n\,b_n$ is bounded also for
the omitted $i>\delta n$, whose mass tends to zero by
(3). Dominated convergence with (3) proves (6).
