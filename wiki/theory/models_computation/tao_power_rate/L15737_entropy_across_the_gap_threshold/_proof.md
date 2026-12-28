---
name: theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_proof
desc: |
  Compare the output laws from distinct next letters.
  A uniform unit makes the mean cross term nonpositive.
  The resulting gain gives a quadratic decrease even at
  the threshold.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_proof

***

For [[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_index|L15737]]
we use Shannon entropy, elementary estimates on gap sums,
and arithmetic modulo powers of three. Write $\log=\log_2$,
$\theta=\log 3$, and $D(P\Vert Q)$ for relative entropy
in bits. Use $I$ for mutual information.

## 1. A multiplier at one precision

Let $X,Y,C$ be mutually independent modulo $3^k$, with
$C$ a unit. Number the trits from one, low end first.
Suppose
$$
 H(Y_i\mid Y_{<i})\le\theta-d\qquad(1\le i\le k),
 \qquad 0<d\le1.
$$
This bounds each conditional entropy averaged over the
past. Set $Z=Y+CX$. For one integer $1\le b\le k$ we
will prove, with absolute $c_0,C_0>0$,
$$
 H(Z\mid C)-H(Y)=I(X;Z\mid C)
 \ge c_0 d\big(H(X)-C_0(b+k\varepsilon_b)\big).             \tag{1}
$$
Use either of two hypotheses.

* If $C\bmod 3^b$ is uniform on the units, take
  $\varepsilon_b=2^{-b}$ for all $b$.
* If the largest mass modulo $3^b$ is at most $K3^{-b}$,
  take $\varepsilon_b=2^{-db/16}$ for $b$ sufficiently
  large in terms of $K,d$.

At a prefix $X_{<i}=u$ of positive probability write
$p_a=\Pr(X_i=a\mid u)$ and $L_i(u)=I(X_i;Z\mid u,C)$,
where the latter averages over $C$. Ignore children
with zero probability. The chain rule gives
$I(X;Z\mid C)=\sum_i\mathbb E L_i(X_{<i})$.

Given $u,C$, the low output $Z_{<i}$ gives exactly
$Y_{<i}$. The digit at $i$ mixes the three cyclic shifts
of the conditional noise distribution $q$ with weights
$p_a$ in some order. Its entropy increase is the mean
relative entropy to the mixture. This is at least a
constant times the mean squared Euclidean distance to
the mixture, by convexity of $x\ln x$ with second
derivative at least one on $(0,1]$. The latter mean
square is half the expected squared distance of two
independently sampled shifts. Distinct shifts have squared distance
$3\|q-\mathbf u\|_2^2$ for $\mathbf u$ uniform, and
$\theta-H(q)\le(3/\ln 2)\|q-\mathbf u\|_2^2$ by
$\ln x\le x-1$. Averaging gives
$$
 L_i(u)\gg d\left(1-\sum_a p_a^2\right).                    \tag{2}
$$

Suppose at least $b$ trits remain including $i$. At a
child $ua$ with $p=p_a<1$, put
$$
 J_a=\mathbb E\left[\sum_{j=i+1}^{i+b-1} L_j(X_{<j})
                   \ \middle|\ X_{\le i}=ua\right].
$$
Given $C,Y_{<i}$ and the prefix $u$, call the laws of
the output block from $i$ through $i+b-1$ conditional on
$X_i=a$ and on $X_i\ne a$ respectively $q_a,q_*$. Then
$$
 \mathbb E H(q_a)\le b(\theta-d)+J_a.                       \tag{3}
$$
Indeed giving the remaining $b-1$ input trits in the
block leaves a translated noise block with known carry.
Its mean entropy is at most $b(\theta-d)$. The information
lost by this conditioning is at most $J_a$ by the chain
rule and data processing, since the full output and
$u,C$ give both the block and the low noise.

Write $B=3^b$. The two hypotheses in (1) give respectively
$$
 \mathbb E\langle q_a,q_*\rangle\le 1/B
 \qquad\text{or}\qquad
 \mathbb E\langle q_a,q_*\rangle\le K/B.                     \tag{4}
$$
Use the same low noise twice and take two conditionally
independent continuations. Independently draw the two
inputs from their respective conditional laws. Equality
of the two output blocks means
$$
 C(X-X')/3^{i-1}=(Y'-Y)/3^{i-1}\pmod B
$$
since the earlier output agrees. The coefficient of $C$
is a unit. These draws are independent of $C$, so the
largest mass gives the second bound. For the first, the
required residue can be a unit only when the two noise
letters differ. This has probability at most $2/3$ given
their common past. Multiplying by $3/(2B)$ gives $1/B$.

## 2. The cost of an unlikely letter

Set $Q=pq_a+(1-p)q_*$. The term for $a$ in $L_i(u)$ is
at least $p\,\mathbb E D(q_a\Vert Q)$ by retaining the
block and the lower noise. For $J_a<db/2$ we show
$$
 \mathbb E D(q_a\Vert Q)\gg d\log(1/p)                       \tag{5}
$$
on the following ranges.

**Uniform unit, $1/B\le p\le1/2$.** With natural logs
put $\ell(x,z)=x\ln(x/z)-x+z$, with the usual limiting
values at zero. For $0\le x\le B$, $y\ge0$ and
$z=px+(1-p)y$ there are absolute $a_0,c_1>0$ with
$$
 \ell(x,z)+a_0(x-1)(y-1)
 \ge c_1\frac{\ln(1/p)}{\ln B}\ell(x,1).                     \tag{6}
$$
For $x\le16$, $y\le32$ use the second derivative bound
$$
 \ell(x,z)\ge\frac{(x-z)^2}{2\max(x,z)}
            \ge\frac{(x-y)^2}{256}
$$
when the denominator is positive. Also
$2(x-1)(y-1)\ge(x-1)^2-(x-y)^2$ and
$\ell(x,1)\le(x-1)^2$. These also handle $x=y=0$.
For $x\le16$, $y>32$ we have $z-x\ge y/4$, so
$\ell(x,z)\ge y/32$ and the cross term costs at most
$a_0y$. Take $a_0$ sufficiently small.

For $x>16$ it suffices to gain a constant times $x\ln R$
where $R=\min(x,1/p)$, since $\ell(x,1)\le x\ln x$.
If $y\le2$ then $z/x\le5/8$ and $z/x\le3/R$. Hence
$\ell(x,z)/x$ is bounded below both by a positive
constant and by $\ln R-\ln3-1$. The cross term is at
least $-a_0x$. If $y>2$ it is at least $a_0xy/4$, enough
for $y\ge\ln R$ or $\ln R\le4$. Otherwise
$z/x\le(1+\ln R)/R$, so
$\ell(x,z)/x\ge\ln R-\ln(1+\ln R)-1\ge(\ln R)/4$.

Take $x=Bq_a(w)$ and $y=Bq_*(w)$. Average first over
uniform $w$ and then over $C,Y_{<i}$. The mean product
$(x-1)(y-1)$ is $B\mathbb E\langle q_a,q_*\rangle-1\le0$
by (4). Thus (6) gives in bits
$$
 \mathbb E D(q_a\Vert Q)\ge
 c_1\frac{\log(1/p)}{b\theta}(b\theta-\mathbb E H(q_a)).
$$
By (3) the last factor is at least $db/2$, proving (5).

**Bounded masses, $2^{-db/8}\le p\le1/16$.** Keep
$C,Y_{<i}$ with the output block $w$ and test
$Bq_a(w)\ge2^{db/4}$. Under the child the mean log of
the left side is at least $db/2$ by (3) and its maximum
is at most $b\theta$. Hence the test has probability
$v\ge d/(4\theta)$. Under the other children together
its probability is at most $K2^{-db/4}$ by (4). Under
the mixture it is at most $2pv$ for large enough $b$.
The relative entropy on this binary test is at least
$v(\log(1/(2p))-\log e)$, using
$(1-v)\log(1-v)\ge-v\log e$. This proves (5) since
$p\le1/16$.

**Disjoint accounting.** Read $X$ until fewer than $b$
trits remain. At each visited prefix read one letter.
If its probability is in the range for (5) but
$J_a\ge db/2$, skip the next $b-1$ positions. Otherwise
continue at the next position.

Sum the costs $\log(1/p_a)$ of all sampled letters, whose
expected sum is $H(X)$. Above the chosen range the mean
cost at a visit is $O(L_i(u)/d)$ by (2), since
$p\log(1/p)\ll p(1-p)$ there. Below the range it is
$O(\varepsilon_b)$ by $b3^{-b}\ll2^{-b}$ in the uniform
case and $p\log(1/p)\ll\sqrt p$ otherwise. Within the
range, (5) pays for all letters without a skip at mean
cost $O(L_i(u)/d)$. At a skip the initiating letter
costs at most $b\theta$, and the skipped letters have
conditional mean cost at most $b\theta$. Their combined
cost is thus $O(J_a/d)$ in conditional expectation.

A visit is decided before the next trit. A skip is
decided before the skipped trits. By conditional
expectation the charges to $J_a$ therefore use the
$L_j$ on the skipped positions alone. They are disjoint
from visits and from each other. The final unread suffix
costs at most $b\theta$ in expectation by the same
prefix property. Summing proves (1).

## 3. Three independent pieces

Take independent gaps under (a) or (b). Put
$H_*=\min(h,\theta)$, $\alpha=(h-\theta)_+$,
$\beta=(\theta-h)_+$, and
$$
 W_j=jH_*-H(A_j),\quad v_j=W_j-W_{j-1},\quad w_j=W_j/j
 \quad(j\ge1),\qquad W_0=0 .
$$
Given $G_1$, the map $a\mapsto2^{-G_1}(1+3a)$ injects
the fresh record of length $j-1$ into the record at
length $j$. Consequently
$$
 H(D_j\mid A_{j-1})=H(A_j)-H(A_{j-1})=I(G_1;A_j).
$$
This is nondecreasing by nesting and at most $H_*$.
Hence $v_j$ and its running average $w_j$ are
nonnegative and nonincreasing, $v_j\le w_j$, and
$H(G_1\mid A_j)=\alpha+v_j$.

Split into $m,t,k$ consecutive gaps where
$t=\lceil\sqrt m\rceil$, $k=Dm$ for a large fixed
integer $D$, and take
$b=\lfloor(\log m)/(8\theta)\rfloor$ for large $m$.
Use single and double primes for the middle and final
pieces, restarting their sums at zero. Put
$$
 u=[Y_m]_{3^{m+t}},\qquad U=(u,S_m),\qquad
 X=\left[\frac{2^{S_m}(Y_m-u)}{3^{m+t}}\right]_{3^k},
 \qquad C=[2^{S'_t}]_{3^k}.
$$
We claim
$$
 H(X\mid U)\ge \alpha m+W_m-t\theta-O(\log m).              \tag{7}
$$
Beyond $A_m$, giving $U$ costs at most $t\theta+O(\log m)$
bits by the geometric entropy bound at mean $\mathbb E S_m$.
Giving $X$ too determines the positive integer
$M_m=2^{S_m}Y_m$ modulo $3^{m+t+k}$. On $S_m\le k$,
$M_m<2^{S_m}3^m<3^{m+t+k}$. The odd numerators satisfy
$M_1=1$ and $M_i-3^{i-1}=2^{G_i}M_{i-1}$ for $i>1$.
Repeated binary valuations give the gaps through $G_2$
in reverse order, and the duration supplies $G_1$.
The exceptional branch is known given $U$. Its expected
cost is at most $\mathbb E[S_m\,1_{S_m>k}]$ by counting
compositions. This is exponentially small by the common
exponential moment for sufficiently large $D$. Subtract
the costs from $mh-H(A_m)$ to get (7).

Write $L=A_{m+t}$ and $R=(A_{m+t+k}-L)/3^{m+t}$.
Given $U$ and the middle list $V$, both $L$ and
$$
 d_0=(u+3^m2^{-S_m}Y'_t-L)/3^{m+t}
$$
are known, the latter integral at three. Splitting the
series gives
$$
 2^{S_m+S'_t}(R-d_0)\equiv CX+A''_k\pmod {3^k}.              \tag{8}
$$
The left side permutes the possible values of $R$.
Given $U$, the variables $X,V,A''_k$ are independent.
The law on the right given $U,V$ depends on $V$ only
through $C$. Thus
$$
 \begin{aligned}
 W_{m+t}+W_k-W_{m+t+k}
 &=H(R\mid L)-H(A_k)\\
 &\ge H(R\mid U,V)-H(A_k)\\
 &=I(X;CX+A''_k\mid U,C).
 \end{aligned}                                             \tag{9}
$$
At each $U$ the multiplier is still averaged. Every
noise digit through $k$ has conditional entropy at most
$\theta-\beta-v_k$ by monotonicity.

## 4. The low digits of the multiplier

The order of two modulo $3^b$ is $q=2\cdot3^{b-1}$.
Indeed $v_3(4^{3^j}-1)=1+j$ by cubing, and the order
modulo three is two. Thus the exponent classes modulo
$q$ parametrize all units bijectively.

Suppose two fixed atoms at distance $l$ have probabilities
at least $a>0$. For $\phi(v)=\mathbb E\exp(2\pi i vG_1)$,
squaring its modulus and retaining the two ordered pairs
of these atoms in $1-|\phi(v)|^2$ gives
$|\phi(v)|\le\exp(-c\|lv\|^2)$, with distance to the
nearest integer and $c$ depending on $a$. Among
$j=0,\ldots,q-1$ there are at most $l$ with $q\mid lj$.
At all other frequencies $j/q$, $|\phi(j/q)|^t$ is at
most $\exp(-ct/q^2)$. As $3^b\le m^{1/8}$, Fourier
inversion gives a maximum mass $O(3^{-b})$.

For (a) one can assume two such atoms, since constant
gaps give zero uncertainty. Take $d=\min(1,\delta)$
using a fixed lower bound $\delta$ on $\theta-h$.
Equations (1), (7), and (9) give
$$
 W_{m+t}+W_k-W_{m+t+k}
       \ge c_2 d W_m-O(m^{1-d/256}).                         \tag{10}
$$
Indeed $k2^{-db/16}\ll m^{1-d/(128\theta)}$ and the
cost of the middle piece is $O(\sqrt m)$.

In (b) take the atoms at one and two. Now only $j=0$
is exceptional, so the variation distance to uniform
on the units modulo $3^b$ is at most
$q\exp(-ct/q^2)\ll\exp(-c' m^{1/4})$. Replace the low
digits by a uniform unit, keeping the conditional law of
higher digits wherever defined and extending it arbitrarily
elsewhere. The information in (9) is an average over $C$
of numbers between zero and $k\theta$, so the replacement
costs $O(k\exp(-c' m^{1/4}))$. In (1) take
$d=\min(1,\beta+v_k)\ge(\beta+v_k)/\theta$.
For $d=0$ use nonnegative information. Equations (7)
and (9) now give
$$
 W_{m+t}+W_k-W_{m+t+k}
 \ge c_3(\beta+v_k)(\alpha m+W_m)-O(m^{1-\rho}),             \tag{11}
$$
where $\rho=1/20$ works since $k2^{-b}\ll m^{1-1/(8\theta)}$.

## 5. Iteration

Put $B=D+1$. In both cases $W_{Bm}\le W_{m+t+k}$,
$W_k\le D W_m$, and $W_{m+t}\le W_m+\theta t$.
Thus (10) gives
$$
 w_{Bm}\le(1-c_4d)w_m+O(m^{-d/256}).
$$
Take $0<\eta<d/256$ with $0<1-c_4 d<B^{-\eta}$,
decreasing $c_4$ if needed. Summing the geometric
recursion at powers of $B$ and using monotonicity
between them gives $w_n\ll n^{-\eta}$. This proves
(a) since $v_n\le w_n$.

For (b) put $\Delta=|h-\theta|$. If $v_k\ge w_m/2$,
then $(\beta+v_k)(\alpha+w_m)\ge w_m(w_m+\Delta)/2$
as $\alpha\beta=0$. Otherwise each of the last $m$
increments up to $Bm$ is at most $w_m/2$, so
$W_{Bm}\le D W_m+mw_m/2$. Since $\Delta+w_m$ is
bounded, both alternatives give by (11)
$$
 w_{Bm}\le w_m-c_5w_m(w_m+\Delta)+O(m^{-\rho}).
$$
First drop $\Delta$. If $w_{B^j}>1/j$ for large $j$,
the error is bounded by half the quadratic decrease
throughout the last half of these iterations, since
$w$ is nonincreasing. Then $1/w$ increases by at least
$c_5/2$ on each of these steps. Thus $w_{B^j}\ll1/j$
in either case. Next use just the linear decrease from
$\lfloor j/2\rfloor$ to $j$, with $c_5$ small enough
that $1-c_5\Delta\ge0$. Summing the errors gives
$$
 w_{B^j}\ll j^{-1}\exp(-c_5\Delta j/2)+B^{-\rho j/2}.
$$
Interpolate by monotonicity. Since $\Delta$ is bounded,
this gives $v_n\le w_n\ll E(n)$ for sufficiently small
$c>0$, proving (b).

## 6. Conditioning on the duration

Let $P$ be the uniform composition law and $Q$ the
independent geometric law at $p=n/s$. Then
$P=Q(\,\cdot\mid S_n=s)$. Write $q_j(x)=Q(S_j=x)$.
For $j\ge1$,
$$
 q_j(x)=\binom{x-1}{j-1}p^j(1-p)^{x-j}\quad (x\ge j),
 \qquad
 \max_x q_j(x)=\frac{p(1+O(1/j))}{\sqrt{2\pi j(1-p)}}.
$$
Indeed the consecutive ratio is $(1-p)x/(x-j+1)$,
so a mode is within bounded distance of $j/p$.
Stirling's formula there gives the estimate, also
valid for $q_n(s)$ in place of the maximum at $j=n$.
All constants are uniform in the prescribed interval.

Put $l=\lfloor\sqrt i\rfloor$. The likelihood ratio
on the first $l$ gaps is at most
$\max q_{n-l}/q_n(s)\le1+O(l/n)$ for large $n$.
By nonnegativity of relative entropy we can bound
$H_s(G_1\mid A_i)$ above by the mean cost under $P$
of using the $Q$ posterior given $A_l$. This cost
is nonnegative and depends only on those $l$ gaps.
Therefore
$$
 H_s(G_1\mid A_i)
 \le (1+O(l/n))H_Q(G_1\mid A_l)
 \le \alpha+O(E(i)) .                                       \tag{12}
$$
Here decrease $c$ by at least a factor of two from
(b), with $c\Delta\le1/8$, to absorb both errors.

We next bound the cost of giving the **whole** previous
list when predicting one part. Write
$$
 d_i=h-H_s(G_i\mid G_1,\ldots,G_{i-1}),\qquad
 R_j=\sum_{i=1}^j d_i .
$$
Each $d_i$ is nonnegative by the geometric entropy
bound at the fixed marginal mean $1/p$. They are
nondecreasing by exchangeability and conditioning.
Since the cross entropy of each part against its
geometric law is $h$, $R_j$ is the relative entropy
of the first $j$ gaps under $P$ against $Q$.
For $1\le r\le n$ put $T=s-S_{n-r}$ with $S_0=0$.
The prefix likelihood gives
$$
 R_{n-r}=\mathbb E_P\log q_r(T)-\log q_n(s)
          =\tfrac12\log(n/r)+O(1).                          \tag{13}
$$
For the upper bound use the maximum estimate. The lower
bound is immediate for $r>n/2$ by nonnegativity. For
$r\le n/2$ the last $r$ parts under $P$ have density at
most $\max q_{n-r}/q_n(s)=O(1)$ relative to $Q$. Thus
the law of $T$ has bounded relative entropy against
$q_r$ and $\mathbb E_P(T-r/p)^2=O(r)$. Its entropy is
at most $\tfrac12\log r+O(1)$ by comparison with masses
proportional to $\exp(-(x-r/p)^2/r)$ on the integers,
whose normalizing sum is $O(\sqrt r)$. Adding the
relative entropy yields the same upper bound on
$\mathbb E_P[-\log q_r(T)]$. This proves (13).

For $r=n-i+1\ge2$, let $u=\lfloor r/2\rfloor$.
Monotonicity and (13) give
$$
 (r-u)d_i\le R_{n-u}-R_{n-r}=O(1).
$$
Thus $d_i=O(1/r)$, including $r=1$ by boundedness of $h$.
Consequently $h-O(1/r)\le H_s(G_i\mid A_{i-1})\le h$.

Finally, giving $G_1$ undoes its affine action on $A_i$.
By exchangeability the remaining conditional entropy
is $H_s(A_{i-1}\mid G_i)$. The chain rule therefore gives
$$
 H_s(D_i\mid A_{i-1})+H_s(G_1\mid A_i)
       =H_s(G_i\mid A_{i-1}).                              \tag{14}
$$
Subtract (12) for the lower bound on the trit entropy.
Subtract the trit bound $\theta$ and use nonnegativity
for the lower bound on the first-gap entropy. The trit
entropy is at most both $h$ and $\theta$. Sum its bounds
using $\sum_{i\le n}E(i)\ll nE(n)$ and $\ln(2n)\ll nE(n)$,
which follow by splitting at $\sqrt n$ and using
$c\Delta\le1/8$. This proves (c).
