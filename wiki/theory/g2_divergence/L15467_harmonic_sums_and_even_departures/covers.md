---
name: theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers
desc: |
  Two polynomial constructions bound a cover of the even dates.
  Summing windows gives a bound for moving starts. The shell
  estimate of L13719 gives a stronger coefficient.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers

***

## A local estimate

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
In $[0,n)$ let $R_n(x;d)$ be the largest number of even
departure dates with pairwise distances at least the
positive integer $d$. This equals the least number of
intervals of $d$ consecutive integers covering those dates.
Indeed take the first remaining date, cover it and the next
$d-1$ dates and repeat. The chosen dates require distinct
intervals in any cover.

Put $\theta=\log_2 3$, $\gamma=\theta-1$. For integer
$Q\ge8$ let
$$
 B=2\theta/Q,\qquad r_Q=(\gamma+B)/(2\gamma+B),
 \qquad \eta_Q=1-\theta r_Q.
$$
Thus $\eta_Q\ge\eta_8>0$. For $Q=30$ one can instead use
$$
 \eta_*=\frac{\gamma(1-\gamma-2B)}{1-3B}>\eta_{30}.
$$
With $0<\eta<\eta_Q$, or $0<\eta<\eta_*$ at $Q=30$, we prove
$$
 \log_2(x+1)\le\eta n\quad\Longrightarrow\quad
       n\ll_{Q,\eta} d(K+1)Q^K
 \tag{1}
$$
for every cover by $K$ such intervals.

Assume along a sequence that $A=n/(d(K+1)Q^K)\to\infty$.
Set $m_0=\lfloor\sqrt A\rfloor$. For one date $s$ in each
used interval find $m$ with $m_0\le m\le m_0Q^K$ such that
all $ms/n$ are within $1/Q$ of integers. Place the vectors
of fractional parts for multipliers $im_0$, $0\le i\le Q^K$,
in boxes of side $1/Q$ and take a difference. With no dates
use $m=m_0$.

Write $h=n/m$, $w_j=(2/3)^{\lfloor hj\rfloor}$. Then
$h\ge d(K+1)\sqrt A$ and $Kd+\log_2(m+1)=o(h)$.
The even dates in increasing order satisfy
$$
 s_i=\lfloor h l_i\rfloor+r_i,\quad 0\le l_i\le m,\quad
 |r_i|\le R=\lceil h/Q+d+1\rceil,\quad 0\le i<e\le Kd.
$$
In the coordinate $T^jx+1$, an odd step multiplies by $3/2$
and an even step takes $y$ to $(y+1)/2$. Iterating gives
$$
 x+1+\sum_{i<e}3^i(2/3)^{s_i}
      =2^n3^{e-n}(T^n x+1).
$$
Define
$$
 Z=6^R(x+1),\qquad
 S(X)=\sum_{i<e}6^R3^i(2/3)^{r_i} w_{l_i}X^{l_i},
 \qquad V=Z+S(1).
$$
Thus $V\ge1$ and $v_2(V)\ge n$, with valuations on
rationals. In the basis $w_jX^j$ the coefficients of $S$
are nonnegative integers. Their sum is at most
$2^{(B+o(1))h}$ since
$2^{R+r_i}3^{R-r_i+i}\le3^{2R+i}$. For products,
$2w_iw_j/w_{i+j}$ is two or three. For three factors
the corresponding quotient has denominator dividing four.
These statements follow by adding the floors.

### A linear polynomial in the value

For $\eta<\eta_Q$ choose
$$
 r_Q<r<(1-\eta)/\theta,\qquad
             (1-r)B/(2r-1)<u<\gamma.
$$
Let $D=\lfloor rm\rfloor$ and form
$P=2\sum_{j=0}^D c_j w_jX^j$ with integer digits from
zero through $\lfloor2^{uh}\rfloor$. The coefficients of
$PS$ in our basis are integral and at most $2^{(u+B+o(1))h}$.
Since $ru>(1-r)(u+B)$, two choices agree in degrees
$D+1,\ldots,m-1$ of $PS$. Indeed there are $D+1$ free
digits against $m-D-1$ outputs and $m\to\infty$.
Subtract them and keep the notation $P$ for the difference.

Write $P_0=(PS)_{\le D}$ for truncation in $X$. If the
first nonzero digit of $P$ has index $j$ then $|P(1)|\ge w_j$
for large $h$. The sum of higher terms divided by $w_j$
is $O(2^{(u-\gamma)h})$ by a geometric series. Moreover
$$
 |(PS-P_0)(1)|/w_j
 \le 2^{(u+B+o(1))h-\gamma(m-j)h+O(1)}=o(1)
$$
because the tail begins at $m$ and $m-j\ge(1-r)m$.
Consequently
$$
 ZP(1)+P_0(1)=VP(1)-(PS-P_0)(1)\ne0.
$$
Multiplying by $3^{\lfloor hD\rfloor}$ gives an integer
by the left expression. The right expression makes it
divisible by $2^n$ since $\lfloor hm\rfloor=n$. Its
absolute value is at most $2^{(\theta r+\eta)n+O(h)+o(n)}$
by the left expression, impossible since $h=o(n)$.
This proves the first version of (1).

### A quadratic polynomial at an integer start

Now let $Q=30$, $\eta<\eta_*$. Pass to a subsequence
with $\log_2(x+1)/n\to\lambda$. By the first version we
may assume $\eta_{30}\le\lambda\le\eta$. We then have
$Z,V=2^{(\lambda+o(1))n}$, using $S(1)\le2^{O(h)}$.

Choose $0<u<\gamma$ and $0<t<r=t+\ell<1$ so that
$$
 \gamma\ell<\lambda,\qquad \theta\ell<\gamma,\qquad
 \theta r+2\lambda<1+t,\qquad
 ru+\ell(u+B)>(1-\ell)(u+2B).
 \tag{2}
$$
First take $u=\gamma$, $\ell=\lambda/\gamma$ and
$t=1+2B/\gamma-(3+3B/\gamma)\ell$. The last inequality
is then equality. The size margin is
$$
 1+t-\theta r-2\lambda
    =1-\gamma-2B-(1-3B)\lambda/\gamma>0.
$$
On $[\eta_{30},\eta_*]$ the endpoint bounds give
$.24<\ell<.30$, $.30<t<.51$, $r<.75$, $\theta\ell<\gamma$.
Decrease $u,\ell$ slightly and increase $t$ enough to
make the last inequality strict, keeping the other margins.
The [arithmetic check](evidence/main.py) encloses these
constants by rational bounds.

Put $D=\lfloor rm\rfloor$, $T_1=\lfloor tm\rfloor$.
Independently choose
$$
 P_2=4\sum_{j=0}^D c_j w_jX^j,\qquad
 L=4\sum_{j=T_1}^D d_j w_jX^j
$$
with integer digits from zero through $\lfloor2^{uh}\rfloor$
and $\lfloor2^{(u+B)h}\rfloor$ respectively. Form
$$
 \begin{aligned}
 P_1&=L-(2P_2S)_{<T_1},&
 P_0&=-(P_1S+P_2S^2)_{\le D},\\
 G_1&=P_1+2P_2S,& G_0&=P_0+P_1S+P_2S^2 .
 \end{aligned}
$$

The factor four clears every basis product, including
those truncated before the last multiplication. All the
resulting coefficients are integers in the weighted basis.
For $P_i$ and $G_i$ the sum of their absolute values is
at most $2^{(u+(2-i)B+o(1))h}$. Each multiplication by
$S$ costs at most $(3/2)2^{(B+o(1))h}$ in this norm.
The orders in $X$ of $G_1,G_0$ are at least $T_1,D+1$.

The coefficients of $G_0$ from degree $D+1$ through
$m+T_1-1$ take at most
$2^{((1-\ell)(u+2B)+o(1))n}$ joint values. There are
$2^{(ru+\ell(u+B)+o(1))n}$ digit choices. By (2) a
nonzero difference gives order at least $m+T_1$ in $G_0$.
Keep the symbols for those differences. Then
$$
 \begin{aligned}
 F&=P_0(1)-ZP_1(1)+Z^2P_2(1)\\
  &=G_0(1)-VG_1(1)+V^2P_2(1).
 \end{aligned}
$$
The second expression shows $v_2(F)\ge n+\lfloor hT_1\rfloor$.
By the first, $3^{\lfloor hD\rfloor}F$ is an integer of
absolute value at most $2^{(\theta r+2\lambda+o(1))n}$.
Hence $F=0$.

If $P_2\ne0$, the leading digit gives $|P_2(1)|\ge w_D$
as before. Then $|V^2P_2(1)|\ge2^{(2\lambda-\gamma r+o(1))n}$.
The other terms in the second expression are bounded by
$2^{(\lambda-\gamma t+o(1))n}$ and
$2^{(-\gamma(1+t)+o(1))n}$. Both exponents are strictly
smaller by (2), contradicting $F=0$.

Otherwise $G_1=L\ne0$. If $J$ is its last nonzero index,
$3^{\lfloor hJ\rfloor}L(1)$ consists of a nonzero digit
times a power of two and terms divisible by $3^{\lfloor h\rfloor}$.
That digit cannot be divisible by this power of three since
$u+B<\theta$. Thus $3^{\lfloor hD\rfloor}L(1)$ is a
nonzero integer divisible by $2^{\lfloor hT_1\rfloor}$.
It follows that $|L(1)|\ge2^{(t-\theta r+o(1))n}$.
The exponent exceeds $-\gamma(1+t)$ by $\gamma-\theta\ell>0$,
contradicting $VL(1)=G_0(1)$. This proves (1).

## Moving the start

Assume $H=\log_2(n/d)\to\infty$ and write
$L=\max(0,\log_2(\log_2(x+1)/d))$. It suffices to take
$L\le H$. First an elementary argument gives
$$
 R_n(x;d)\ge .04802(H^2-L^2)-O(H\log(H+2)).
 \tag{3}
$$
Use (1) at $Q=30$. Since
$1/(2\log_2(30)\log_2(1+\gamma/\eta_*))>.04802$,
fix $\eta<\eta_*$ and $\lambda>1+\gamma/\eta$ close
enough to keep $1/(2\log_2(30)\log_2\lambda)>.04802$.
Take $a_j=\lceil A d2^L\lambda^j\rceil$ for $j\ge0$
with $A$ a sufficiently large constant. In the windows
$[a_j,a_{j+1}-d)$ with $a_{j+1}\le n$, the lengths
$n_j$ are comparable to $a_j$. We have
$$
 \log_2(T^{a_j}x+1)
 \le\log_2(x+1)+\gamma a_j\le\eta n_j.
$$
Here each step increases the shifted value by at most
a factor $3/2$. Greedy choices in distinct windows are
separated by at least $d$. By (1) each window contributes
at least
$$
 \frac{\log_2(n_j/d)}{\log_2(30)}-O(\log(H+2))
$$
dates. Indeed this holds directly if the count exceeds
$H$, and otherwise the factor $K+1$ costs $O(\log(H+2))$
in the logarithm. Summing
$\log_2(n_j/d)=L+j\log_2\lambda+O(1)$ over
$(H-L)/\log_2\lambda+O(1)$ windows proves (3).

## Restricting the rounded shells

We now get (3) with $.04824224714425$. We use the shell
inequality in the
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof|proof of L13719(a)]]
before its averaging over shells. Here are the input and
the parameters used.

For $v\ge2$, let $q=2/3$, $K=\lfloor\log_{3/2}v\rfloor$,
$a_j=\operatorname{round}(q^{K-j}v)$, and take the defects
$0\le j<K$ with $2a_{j+1}\ne3a_j$. Put $D=.29882$ and
$P=2+\log_2(K/(1+\Delta))$. Consider a shell of length
$N$ starting at $DN+O(1)$ in $[0,K)$, with defects covered
by intervals of diameter $\Delta$. For one covered defect
per used interval write $y_i$ for its distance from the left
end divided by $N$. At fixed sufficiently small positive
slack in L13719(a), there is a bounded nonnegative function
$W$ on $[0,1]$ such that
$$
 \sum_i W(y_i)\ge\ln(N/(1+\Delta))-O(\ln P),
 \qquad I=\int_0^1\frac{W(y)}{D+y}\,dy,\qquad
 \frac{(\ln2)^2}{2I}>.04824224714425.
 \tag{4}
$$
We use this only for $P\to\infty$ and
$N/(1+\Delta)\gg P^{20}$. These ranges allow the initial
multiplier $\lceil P^6\rceil$ and stride $>(1+\Delta)P^8$
in that proof. In particular $\ln K=O(P+\ln(1+\Delta))$
is negligible against the stride. Assign each defect to the first interval
that contains it and take the first assigned defect in
the shell as representative for each used interval.

Here $W=\ln(1/\mu)$ for the maximum kernel mean in that
proof. It has bounded variation even extended by zero
outside $[0,1]$. The radius has finitely many monotone
pieces and $\mu$ is monotone in the radius and bounded
away from zero. The strict numerical inequality at zero
slack persists when fixing small slack. Indeed the constant
part of the radius stays fixed, and on the varying parts
the finitely many thresholds affect at most a null set in
the limit. Apply bounded convergence. This uses the
numerical certificate of L13719(a).

For the shortcut path let $E_t$ count the even dates before
$t$ and put
$$
 w_t=3^{E_t}(T^tx+1),\qquad v=w_n,\qquad J=K-n.
$$
Since $qw_{t+1}-w_t=3^{E_t}$ at even inputs and zero
otherwise,
$$
 q^{n-t}v-w_t=\sum_{\substack{t\le i<n\\T^ix\ {\rm even}}}
                   3^{E_i}q^{i-t}.
 \tag{5}
$$
The exponents in the sum are distinct and less than
$E_n$. Hence $0\le J\ll\log_2(x+1)+E_n$. Set
$h=\lceil\log_{3/2}(3^{E_n})\rceil$. If $[t,t+h]$
contains no even date before $n$, the error in (5) at
$t,t+1$ is at most $q^h(3^{E_n}-1)/2<1/2$. Thus
$a_{J+t}=w_t$ and $a_{J+t+1}=w_{t+1}$, so $J+t$
is free of defects. Consequently the defects on $[J,K)$
have a cover of size $R=R_n(x;d)$ by intervals of diameter
$\Delta=d-1+h$, extending the original cover to the left
and shifting by $J$.

We may suppose $R\le H^2$, so that
$E_n\le dR$, $1+\Delta\ll d(H+1)^2$,
$J\ll d(2^L+H^2)$, $n\le K\ll n$, and
$P=H+O(\log(H+2))$. Integrate (4) in $dm/m$ over real
$m$ from
$$
 m_0=\max((J+2)/D,(1+\Delta)(H+2)^{20})
       \quad\text{to}\quad m_1=(K-2)/(1+D).
$$
Use shells starting at $\lceil Dm\rceil$ of length
$\lfloor m\rfloor$. These lie in $[J,K)$ and meet the
size restriction. Since
$$
 \log_2(m_1/(1+\Delta))=H+O(\log(H+2)),\qquad
 0\le\log_2(m_0/(1+\Delta))\le L+O(\log(H+2)),
$$
the integral of the right side of (4) is at least
$$
 \tfrac12(\ln2)^2(H^2-L^2)-O(H\log(H+2)).
$$
An empty integration range makes this lower bound trivial
after enlarging the implied constant.

For any of the $R$ intervals fix one defect $j$ in it,
discarding unused intervals. When this interval meets a
shell in a defect, the chosen phase differs from $j/m-D$
by $O(\epsilon)$, $\epsilon=(1+\Delta)/m_0$. A fixed
$j=0$ cannot contribute. For $j>0$ put $y=j/m-D$ and
integrate the supremum of $W$ within $O(\epsilon)$ of $y$.
The resulting integral in $dy/(D+y)$ is at most
$I+O(\epsilon)$. Indeed its support lies within
$O(\epsilon)$ of $[0,1]$, and the integral of the local
oscillation is at most the window length times total
variation, up to an absolute factor. This follows by
integrating the variation measure of each window. The
left side of (4) thus integrates to at most $RI+O(1)$.
This proves (3) with the larger coefficient, uniformly
in the moving start.

## Harmonic weight

Write $C$ for either coefficient in (3). On
$\log_2(x+1)\le2dH^3$ we have $L=O(\log(H+2))$, so
$R_n(x;d)\ge CH^2-O(H\log(H+2))$. The total reciprocal
weight of these starts is $O(dH^3)$.

Fix $z>0$. For the remaining starts below $2^n$, include
all dyadic intervals $[2^j,2^{j+1})$ with $dH^3\le j<n$.
Count even dates only at $0,d,2d,\ldots<j$. These are
separated by $d$, and the parity period bounds the
contribution of each interval to
$\sum_x e^{-2zR_n(x;d)}/x$ by
$$
 \left(\frac{1+e^{-2z}}2\right)^{\lceil j/d\rceil}.
$$
This sums to $O_z(d e^{-c_z H^3})$ for some $c_z>0$.
The endpoint $2^n$ costs at most $2^{-n}$. Hence
$$
 d^{-1}\sum_{x=1}^{2^n} e^{-2zR_n(x;d)}/x
 \le \exp\{-2zCH^2+O_z(H\log(H+2))\}.
$$
At $d=1$ the count is $E_n$ and $D_n=n-2E_n$, giving
the asserted bound on $G_n(z)$.
