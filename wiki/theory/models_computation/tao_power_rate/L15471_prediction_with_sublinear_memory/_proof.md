---
name: theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof
desc: |
  Select a law with common entropy rates on large pieces.
  Subtraction of two binary integers transports an entropy
  deficit between successive pieces. The available number
  of high bits determines the next length.
tags: []
sources: []
created: 2026-12-26T08:47:35Z
updated: 2026-12-26T08:47:35Z
---

# theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof

***

For [[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_index|L15471]]
we use the notation of the statement. Only finite
probability laws enter the entropy estimates. First we
obtain the same limiting rates on the pieces of a word.
Then the ordinary integer with that parity word gives
a sequence of cuts at which the rates can be compared.

## 1. Rates on intervals

Fix $0<t<1$. Consider all limiting triples
$$
 (h,r,l)=\lim\frac1n\bigl(H(W),H(R_W),-\mathbb E\log Q(W)\bigr)
$$
along lengths tending to infinity, allowing any sequences
of laws and predictors in the statement with arbitrary
sublinear bounds $u_n,v_n$. This last freedom lets us
pass to shorter pieces. The set is nonempty by taking
$K_j=\lfloor pj\rfloor$ and fair predictions. It is bounded
since $1-b>0$, and closed by diagonal selection with both
$u_n/n$ and $v_n/n$ tending to zero. Also $r\le c$ because
$R_W$ takes at most $3^k$ values.

Maximize $h-l+t(c-r)$ over this compact set. Among its
maximizers choose a triple $z=(h,r,l)$ of largest Euclidean
norm. Take a sequence realizing it. We use the following
consequence of the choice. Suppose bounded triples are
averaged at each length, all their subsequential limits are
attainable, and the averages tend to $z$. Then their weight
outside any fixed neighborhood of $z$ tends to zero.
Indeed a limiting distribution on the compact box is
supported on attainable triples and has mean $z$. Its
average score is maximal, so all its mass is on maximizers.
Its mean squared norm is therefore at most $\|z\|^2$.
Its variance is zero.

Take a grid of spacing $s_n=o(n)$ such that
$v_n+\log(n+1)=o(s_n)$, including the two endpoints.
Reveal at each grid point the cumulative count and the
entering state. The list costs $o(n)$ bits. Conditioning on
it changes each of the two entropies on average by $o(n)$
and preserves the mean log loss. Every conditional law
still obeys the same bounds. By the preceding argument
we may fix a list at each length so the triples still
tend to $z$. Henceforth work under these conditioned laws.
On a grid interval $J$ use its own word $W_J$, record
$R_{W_J}$, and predictor $Q_J$ starting from the prescribed
state with dates shifted accordingly.

For a split $W=BC$ with prescribed counts $k_B,k_C$,
$$
                 P(BC)=3^{k_C}P(B)+2^{|B|}P(C).
$$
The low $k_C$ trits of $R_W$ determine $R_C$ since two is
a unit. Given $C$, $R_W$ and $R_B$ determine one another.
Consequently
$$
 H(R_W)\ge H(R_C)+H(R_B\mid C)
          \ge H(R_C)+H(R_B)-I(B;C).
$$
For a partition into a fixed number of grid intervals let
$$
 M=\sum_J H(W_J)-H(W),\qquad
 N=\sum_J H(R_{W_J})-H(R_W).
$$
The chain rule and repeated splitting give $N\le M$, $M\ge0$.
The loss in score, the sum of the interval scores weighted
by length minus the whole score, is
$(M-tN)/n\ge(1-t)M/n$. Here the log losses add exactly.

Take any such partitions with all lengths bounded below
by a positive fraction of $n$. Interval limits are attainable
since the discrepancy on each piece is at most $2u_n$ and
the entering state is fixed. No limiting score exceeds the
maximum. Hence the loss tends to zero, giving $M=o(n)$
and then $N=o(n)$ since $t>0$. The weighted average triple
thus tends to $z$. By the choice of $z$ each piece has
$$
 H(W_J)=h|J|+o(n),\quad H(R_{W_J})=r|J|+o(n),\quad
 -\mathbb E\log Q_J(W_J)=l|J|+o(n).
 \tag{4}
$$
Its mutual information with all the other pieces together
is at most $M=o(n)$.

## 2. Subtracting binary integers

For a bit $A$ put $\delta(A)=1-H(A)$. Write $D$ for
relative entropy in bits and $\nu_q$ for the bit law of
bias $q$. For independent bits $A,V$ and $1-b\le q\le b$,
$$
        \delta(A\oplus V)\le D(A\Vert\nu_q)+a\delta(V).
 \tag{5}
$$
Indeed for any real function $f$ on two points and law
$\nu$ positive on both,
$\mathbb E f(A)-D(A\Vert\nu)\le\log\mathbb E_\nu 2^f$.
This follows by nonnegativity of divergence from the law
proportional to $2^f\nu$, with equality for that law.
In particular $\delta(A)$ is the supremum of
$\mathbb E f(A)$ over $2^{f(0)}+2^{f(1)}=2$, using limits
at zero probabilities.

For such $f$ set $g_i=\mathbb E f(i\oplus V)$. Jensen's
inequality gives $(2^{g_0}+2^{g_1})/2\le1$. Also
$g_i\le\delta(V)$. The law $\nu_q$ mixes the fair bit
and a point mass, with weight $w=|2q-1|$ on the latter.
Thus
$$
 \mathbb E f(A\oplus V)-D(A\Vert\nu_q)
 \le\log\mathbb E_{\nu_q}2^g
 \le\log(1-w+w2^{\delta(V)})
 \le\delta(V)\log(1+w).
$$
The last inequality uses the chord of this convex function
on $[0,1]$. Since $\log(1+w)\le\log(2b)=a$, taking the
supremum proves (5).

Let $Z_B$ be the unique representative in $[0,2^d)$
having a prescribed forward word $B$ of length $d$.
Indeed adding $2^i$ to a start preserves the first $i$
parities and changes its image at date $i$ by $3^{K_i}$,
an odd integer. Thus at every step one choice of the next
low bit gives the required next parity, allowing $T(0)=0$.

For random $B$, an integer $0\le U<2^d$, and finite side
information $G$, assume $d\asymp n$ and $I(B;U,G)=o(n)$.
Use a predictor $Q_B$ with fixed entering state. Then
$$
 \begin{aligned}
 d-H([Z_B-U]_{2^d}\mid G)
 &\le -\mathbb E\log Q_B(B)-H(B)\\
 &\quad +a\bigl(d-H(U\mid G)\bigr)+o(n).
 \end{aligned}
 \tag{6}
$$
In the entropy chain for the output, condition also on the
two input prefixes, reading $U$ from its low end. These
prefixes determine the past output, the borrow, and the
flip between the next parity and the next bit of $Z_B$.
The next output bit is therefore the xor of the two next
input bits up to a known flip.

Compare their joint law given both prefixes and $G$ with
the product of the parity law given its own prefix and
the integer bit law given its low prefix and $G$. The sum
of the mean divergences from these products equals
$$
 H(B)+H(U\mid G)-H(B,U\mid G)=I(B;U,G).
$$
Hence substitution costs $o(n)$ in summed output entropies.
Indeed on the compact space of pairs of four-point laws
the divergence is lower semicontinuous and vanishes only
on the diagonal. It has a positive lower bound where the
xor entropies differ by any fixed positive amount. Their
total weight is $o(n)$ and the difference there is at
most one. Elsewhere it is at most the fixed tolerance,
which can be taken arbitrarily small. Lower semicontinuity follows termwise from that
of $x\log x-x\log y$ with the usual conventions at zero.

Apply (5) to the products. The bias $q$ is determined by
the parity prefix. The sum of the first terms is exactly
the log loss minus $H(B)$ by the chain rule. The second
terms give $a(d-H(U\mid G))$. This proves (6). When
$B$ is independent of $(U,G)$ there is no error term.

## 3. Choice of the next length

For $X=Z_W$ let $X_j=[X]_{2^j}$, $Y_j=T^j X_j$, and
$P_j=P(W_{[0,j)})$. Write $k_j=K_j(W)$, fixed at grid
cuts. By the shortcut recurrence,
$$
 Y_j=2^{-j}(3^{k_j} X_j+P_j),\qquad
                0\le 2^{-j}P_j\le 2^{o(n)}.
 \tag{7}
$$
Indeed a one at $i<j$ contributes
$2^{i-j}3^{k_j-k_{i+1}}\le2^{-a(j-i)+o(n)}$ by (1).
At a grid cut of positive limiting proportion, the trit
record of this prefix gives $Y_j$ modulo $3^{k_j}$ and
conversely. As $0\le Y_j<3^{k_j}+2^{o(n)}$, it has at
most two lifts for large $n$. By (4),
$H(Y_j)=rj+o(n)$.

Choose a grid point $m=an+o(n)$. For $m\le j<n$ on the
grid put
$$
 G_j=\lfloor X_j/2^m\rfloor,\qquad
 E_j=j-m-H(G_j),\qquad
 \Delta=c-r,\qquad g_j=\Delta j-E_j.
$$
Start at $j=m$. At each step take length
$$
 d=d_*+o(n),\qquad d_*=m-j+\theta k_j,\qquad
                       d=a(n-j)+o(n),
$$
rounding $j+d$ to the grid. For each fixed number of
steps all lengths and residual lengths are positive
fractions of $n$ in the limit. Indeed the remaining
length $n-j$ is multiplied by $c$ up to $o(n)$, so the
next length satisfies $d'=cd+o(n)$.

Given $G_j$, equation (7) places $Y_j$ between
$2^{d_*}G_j$ and $2^{d_*}(G_j+1)+2^{o(n)}$. Thus giving
its residue modulo $2^d$ leaves at most $2^{o(n)}$
possible lifts. Conversely, $Y_j/2^{d_*}$ gives $G_j$
within two for large $n$. It follows that
$$
 \begin{aligned}
 H([Y_j]_{2^d}\mid G_j)
       &=H(Y_j)-H(G_j)+o(n)\\
       &=d-g_j+o(n),\qquad -o(n)\le g_j\le d+o(n).
 \end{aligned}
 \tag{8}
$$

Now set $B=W_{[j,j+d)}$. Write $X_{j+d}=X_j+2^j u$
with $0\le u<2^d$. Its image at time $j$ is
$Y_j+3^{k_j}u$ and has next parities $B$. Therefore
$$
 u=[3^{-k_j}(Z_B-Y_j)]_{2^d},\qquad
 G_{j+d}=G_j+2^{j-m}u.
 \tag{9}
$$
The odd multiplier permutes the residues. By Section 1,
$B$ has mutual information $o(n)$ with $(Y_j,G_j)$, both
functions of the prefix. Apply (6) to $U=[Y_j]_{2^d}$
and $G=G_j$. Equations (4), (8), and (9) give
$$
 E_{j+d}-E_j=d-H(u\mid G_j)
             \le(l-h)d+a g_j+o(n).
$$
Consequently
$$
 \frac{g_{j+d}}{d'}\ge
       \frac{g_j}{d}+\frac{\Delta-l+h}{c}+o(1).
$$
All these ratios lie in $[0,1]$ up to $o(1)$ by (8).
For any fixed number of steps take $n$ to infinity
first. A positive increment would give a contradiction
after sufficiently many fixed steps. Thus $\Delta\le l-h$.

The maximal score is at most $-(1-t)\Delta\le0$. Every
attainable triple thus has nonpositive score for each
$0<t<1$. Take $t$ to one. Since $R_W$ is determined by
$W$, this proves (2). Failure of uniformity for prescribed
sublinear bounds would give a sequence with a limiting
triple of positive score at $t=1$.

## 4. Class masses, counts, and dimension

Restrict to one nonempty class at fixed count under (1),
and give its words probabilities proportional to $Q(W)$.
Then $H(W\mid R_W)+\mathbb E\log Q(W)$ is the logarithm
of the class mass. This proves the mass estimate.

An inverse word read from $y$ reverses a forward word $W$.
If its one positions counted from one are $S_i$, the state
at inverse time $j$ with $J_j$ ones so far is
$$
 2^j3^{-J_j}\left(y-\sum_{i=1}^{J_j}3^{i-1}2^{-S_i}\right).
$$
The remaining summands are divisible by $3^{J_j}$ in
$\mathbb Z_3$. Consequently integrality of the last state
implies integrality throughout, and the condition is
$R_W=[2^n y]_{3^k}$. Reversal increases the discrepancy
bound by at most a factor of two. With a constant $q$ each
word has log probability
$n(p\log q+(1-p)\log(1-q))+o(n)$. Use the minimizing $q$
in the mass estimate and sum over at most $n+1$ counts.

For any $\epsilon>0$ there is a fixed $\delta>0$ such
that the count with allowance $\delta n$ is at most
$2^{n(F(p)+\epsilon)}$ for all sufficiently large $n$.
Otherwise choose increasing violating lengths with
$\delta\to0$, contradicting the sublinear estimate.
Each infinite word of frequency $p$ satisfies this
allowance eventually, by bounding finitely many early
errors and using $|K_j-pj|\le\delta j$ thereafter.
Group words by a starting depth for the allowance.
At every larger depth $n$ each group has a cover by the
counted cylinders of diameter at most $2^{-n}$. This
bounds the dimension of each group by $F(p)+\epsilon$.
Take the countable union and let $\epsilon$ decrease to
zero.

The minimizing $q$ is the closest point of $[1-b,b]$ to
$p$ by differentiation. The function $p3^p$ is strictly
increasing from zero to infinity on the positive axis,
and $p>b$ is equivalent to $p>p_0$. Then $q=b$ gives
$F(p)=(1-p)\log(b/(1-b))$. Its difference from $H_2(p)-c$
is $D(\nu_p\Vert\nu_b)>0$. Further, $1/2<b<p$ gives
$$
 F(p)<(1-b)\log\frac b{1-b}=H_2(b)-c<1-c.
$$
For comparison, at a fixed count and record, (7) at
$j=n$ gives at most two values of $Y_n$. For each value,
$X$ lies in an interval of length at most
$2^{n-\theta k+o(n)}$. Counting the integers alone gives
the exponent $1-c$.
