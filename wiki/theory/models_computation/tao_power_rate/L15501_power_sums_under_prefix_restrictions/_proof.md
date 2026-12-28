---
name: theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_proof
desc: |
  A binary comparison pays for the order of the moment
  by increasing the cost of relative entropy. Apply it
  to successive blocks and weight the classes by their
  contributions to the power sum.
tags: []
sources: []
created: 2026-12-26T08:56:36Z
updated: 2026-12-26T08:56:36Z
---

# theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_proof

***

For [[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_index|L15501]]
put $a=1-c$, $t=1-1/q$, and $r=|2p-1|$. We use the
[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof|binary subtraction and the choice of lengths in L15471]].
We first change the inequality used at each bit.

## 1. The order in the bit inequality

Use natural logarithms in this section. For a bit $X$
write $I(X)$ for its relative entropy from the fair bit.
With $x=|1-2\Pr(X=1)|$ this is
$$
 d(x)=\frac{(1+x)\ln(1+x)+(1-x)\ln(1-x)}2,
$$
using $0\ln0=0$. For $B$ a bit independent of $X$, let
$D(B\Vert p)$ be its relative entropy from the bit of
bias $p$. We claim
$$
              I(X\oplus B)\le t^{-1}D(B\Vert p)+a I(X).
 \tag{3}
$$

The deficit $I$ is the supremum of the mean of a test
function with entries $\pm z-\ln\cosh z$, in either order,
$z\ge0$. Indeed these are all log densities of positive
bit laws against the fair bit. Subtracting their mean from
$I$ gives the divergence from the test law, whose infimum
is zero. Write $g_i$ for the mean of a test on $X\oplus i$.
Its two values are $\pm xz-\ln\cosh z$. By nonnegativity
of divergence from the law proportional to
$((1-p)e^{tg_0},p e^{tg_1})$,
$$
 \begin{aligned}
 \mathbb E g_B-t^{-1}D(B\Vert p)
 &\le t^{-1}\ln\bigl((1-p)e^{tg_0}+p e^{tg_1}\bigr)\\
 &\le t^{-1}\ln\bigl(\cosh(txz)+r\sinh(txz)\bigr)-\ln\cosh z.
 \end{aligned}
$$
By monotonicity of cosh and convexity of sinh on the
positive axis, the last logarithm with coefficient $1/t$
has argument at most $\cosh(tz)+rx\sinh(tz)$. This is
the mean product of $(1+rx,1-rx)$ and $(e^{tz},e^{-tz})$
on two equally weighted points. Apply Hölder's inequality
with exponents $q,1/t$. The second factor cancels
$\ln\cosh z$ after taking logs and dividing by $t$.
The resulting upper bound is $F_q(rx)$ where
$$
             F_q(u)=\frac1{q-1}
                    \ln\frac{(1+u)^q+(1-u)^q}{2}.
$$
For $0\le u<1$ put $v=\tanh((q-1)\operatorname{arctanh}u)$.
Differentiating and using $\tanh w\le w$ for $w\ge0$ gives
$$
             F_q'(u)=\frac q{q-1}\frac v{1+uv}
                     \le q\operatorname{arctanh}u=q d'(u).
$$
Both functions vanish at zero. The series
$d(x)=\sum_{j\ge1}x^{2j}/(2j(2j-1))$ follows by integrating
$d'$ and holds at one by continuity and monotone convergence.
Thus $F_q(rx)\le qd(rx)\le qr^2d(x)\le a d(x)$ by (1).
Take the supremum over tests. This proves (3), which also
holds in bits by division by $\ln 2$.

## 2. The score on pieces

Use bits henceforth. For any law on words of one count
as in the statement, set
$$
 R_W=[P(W)]_{3^k},\qquad
 S(W)=H(W)-\alpha n+t(cn-H(R_W)).
$$
Brackets give the least nonnegative residue. Let $\beta$
be the supremum of limiting upper rates $S(W)/n$ over
sequences with any sublinear discrepancy allowance at
the fixed $p$. The rates are bounded. Choose a sequence
with rate tending to $\beta$ by diagonal selection, taking
the relative discrepancy to zero. Fix the counts at a
grid of spacing $\lfloor\sqrt n\rfloor$ and at the end.
The list costs $o(n)$ bits. On average conditioning loses
at most this much word entropy and can only decrease the
record entropy. A choice with at least the mean score
therefore still has rate tending to $\beta$.

For a cut on the grid write $W=BC$ with counts $k_B,k_C$.
Since $P(W)=3^{k_C}P(B)+2^{|B|}P(C)$, $R_W$ gives $R_C$
and, given $C$, determines $R_B$. Thus
$$
 H(R_W)\ge H(R_C)+H(R_B)-I(B;C),\qquad
 S(W)\le S(B)+S(C)-(1-t)I(B;C),
 \tag{4}
$$
where $I(B;C)$ denotes mutual information. For any fixed
number of grid pieces of lengths at least a positive
fraction of $n$, the marginal laws on the pieces have
sublinear discrepancy at those lengths. Each limiting
upper rate is at most $\beta$. Iterating (4), the sum of
the piece entropies minus the whole word entropy is
$o(n)$ since $1-t>0$. Each piece $B$ has
$S(B)=\beta |B|+o(n)$ and mutual information $o(n)$ with
all the other pieces together.

## 3. Deficits at the cuts

Let $Z_B$ denote the representative in $[0,2^d)$ with
forward word $B$ of length $d$. For such a piece, a
$d$-bit integer $U$, and side information $G$, suppose
$I(B;U,G)=o(n)$. Use (3) in the subtraction argument of
L15471, Section 2. It gives
$$
 \begin{aligned}
 d-H([Z_B-U]_{2^d}\mid G)
 &\le \frac{\alpha d-H(B)}{t}\\
 &\quad +a(d-H(U\mid G))+o(n).
 \end{aligned}
 \tag{5}
$$
Indeed the two input prefixes determine the borrow and
the flip of the next parity. Substitution of the product
of the two next-bit laws given their own pasts, with $G$
on the integer side, has summed divergence $I(B;U,G)$
and hence costs $o(n)$ output entropy as in that proof.
The bit divergences from bias $p$ sum to
$-k_B\log p-(d-k_B)\log(1-p)-H(B)=\alpha d-H(B)+o(n)$.
There is no clipping condition on $p$ in (3).

For a prefix of length $j$ write $E_j=cj-H(R_{W_{[0,j)}})$.
Choose a grid point $m=an+o(n)$ and start at $j=m$.
Take $d=a(n-j)+o(n)$ by rounding $j+d$ to the grid.
Use a fixed number of steps $j\mapsto j+d$. The successive
lengths are proportional to $n$, with $d'=cd+o(n)$ for
the next length. Put
$$
 X_j=[Z_W]_{2^j},\quad Y_j=T^j X_j,\quad
 G_j=\lfloor X_j/2^m\rfloor,\quad
 A_j=j-m-H(G_j),\quad g_j=E_j-A_j.
$$
The binary identities of L15471, Section 3, apply at
these cuts. In detail $H(Y_j)=H(R_{W_{[0,j)}})+O(1)$
since $Y_j$ has at most two lifts from its trit residue
for large $n$. Also
$$
                 d-H([Y_j]_{2^d}\mid G_j)=g_j+o(n).
 \tag{6}
$$
Indeed the scale $2^{m-j}3^{K_j}=2^{d+o(n)}$ divides
$Y_j$ into intervals indexed by $G_j$, up to additive
error $2^{o(n)}$ from the affine numerator. Hence $Y_j$
determines $G_j$ within two, while $G_j$ and the low
$d$ bits leave $o(n)$ bits of uncertainty in $Y_j$.
This gives (6) by the entropy chain rule.

Set $B=W_{[j,j+d)}$. By L15471, equation (9), the bits
appended to $G_j$ in $G_{j+d}$ give
$[3^{-K_j}(Z_B-Y_j)]_{2^d}$. The count $K_j$ is fixed,
so the odd multiplier preserves conditional entropy.
The inputs $[Y_j]_{2^d},G_j$ are functions of the prefix
and have mutual information $o(n)$ with $B$. Equations
(5) and (6) now give
$$
 A_{j+d}-A_j\le(\alpha d-H(B))/t+a g_j+o(n).
$$
Both the prefix of length $j$ and the one of length
$j+d$ have score $\beta$ times their length up to $o(n)$.
The longer one's entropy exceeds the shorter one's by
$H(B)+o(n)$. Subtracting scores gives
$$
              t(E_{j+d}-E_j)=\beta d+\alpha d-H(B)+o(n).
$$
Therefore $g_{j+d}\ge c g_j+\beta d/t+o(n)$. By (6),
$g_j/d$ lies in $[0,1]$ up to $o(1)$. At each step this
ratio increases by at least $\beta/(tc)+o(1)$. Taking
$n$ to infinity with an arbitrary fixed number of steps
forces $\beta\le0$.

## 4. Weighting classes

The empty family is immediate. Otherwise put
$Z=\sum_v N_v^q$ and give each word in class $v$
probability $N_v^{q-1}/Z$. Its class has probability
$N_v^q/Z$, so
$$
             q\bigl(H(W)-tH(R_W)\bigr)=\log Z.
$$
The score bound proves (2), uniformly since any sequence
violating it for prescribed $u_n$ was allowed in the
supremum. Divide by $3^k=2^{cn+o(n)}$ and apply Markov's
inequality for the asserted fraction. Conversely convexity
gives $Z\ge|\mathcal A|^q/(3^k)^{q-1}$, proving sharpness
under the size hypothesis.

For the stated example, cut into blocks of length
$\lfloor\min(\sqrt n,u_n-1)\rfloor$ and a shorter remainder,
for all sufficiently large $n$. Prescribe counts at each cut
by rounding $pj$ to the nearest integer, including the chosen
final count. Every arrangement within each block has error
at most the block length plus one half. The block counts
are feasible since $0<p<1$. In full blocks of length $d$
the prescribed fraction $v$ tends uniformly to $p$. The
number of arrangements lies between $2^{dH_2(v)}/(d+1)$
and $2^{dH_2(v)}$ because $dv$ is a mode for the binomial
law of bias $v$. The remainder costs $o(n)$ sites.
Multiplying the lower bounds and using the upper bound at
the full count gives $\log|\mathcal A|=\alpha n+o(n)$.
