---
name: theory/g0_cycles/L16192_response_gap_on_integer_cycles/_proof
desc: |
  Cyclic delay products give the response ratio. Distinct short words
  on integer laps force a gap from the mechanical limit.
tags: []
sources: []
created: 2026-12-27T11:46:56Z
updated: 2026-12-27T11:49:13Z
---

# theory/g0_cycles/L16192_response_gap_on_integer_cycles/_proof

***

For [[theory/g0_cycles/L16192_response_gap_on_integer_cycles/_index|L16192]]
we use the notation and estimates (1), (5) and (19) of
[[theory/g0_cycles/L16191_spread_from_eight_sums/_proof|L16191]]. Section
references outside this proof refer to that page. We count primitive
positive laps up to rotation.

**Acoustics.** Put $m_i=3^{w_i}/2$ and let $K$ invert the cyclic operator
$u_i-\sqrt{m_{i-1}}u_{i-1}$. Write $P_i,Q_i$ for its squared row and
column norms respectively, each divided by the total squared norm of all
entries. Along any sequence of nontrivial positive integer laps with
$S\to\infty$, put $C=2/(\sqrt3\ln3)$. We prove
$$
 \limsup\sum_i\sqrt{P_iQ_i}\le (C+0.003)^{-1}<C^{-1}-0.0026.        \tag{2}
$$
Mechanical positive rational ceiling laps attain $C^{-1}$ in the limit
along a sequence. Equation (1) gives a ratio of squared row norms greater
than $3.98$ on every nontrivial integer lap, by the slightly stronger
logarithmic bound and the floor in §8.

## 5. Delay and Green energy

For a real reflection coefficient $r\ne1$ and a unit delay the map
$w\mapsto e^{it}(w-r)/(1-rw)$ sends the first-order expansion
$1+iut+O(t^2)$ to one with derivative parameter $1+(1+r)u/(1-r)$. Thus
$r=-1/3,1/5$ yield the two factors $m_i$. Write $\mathcal D_i=4x_i+2$ to
distinguish this delay from the integer $D$. The exact recurrence is
$\mathcal D_{i+1}=1+m_i\mathcal D_i$. A single integral delay forces $q=1$
since $q$ is odd.

Write $R=3^p/2^S=e^{-\Lambda}$ and let $v_{ij}$ be the product of $m_l$ on
the forward arc $j\to i$ of length less than $S$. The weighted shift in
$I-K^{-1}$ has $S$th power $\sqrt R I$, so the finite geometric sum gives
$$
 K_{ij}=\sqrt{v_{ij}}/(1-\sqrt R),\qquad
 \sum_j v_{ij}=(1-R)\mathcal D_i.
$$
The second formula follows by iterating the delay recurrence. The ratio of
the largest and smallest squared row norms is therefore
$(\max x_i+1/2)/(\min x_i+1/2)$, greater than $3.98$ on nontrivial integer
laps by §3. Also
$m_i=(\mathcal D_{i+1}/\mathcal D_i)(1-1/\mathcal D_{i+1})$. The full
product of the parenthetical factors is $R$, so $v_{ij}$ lies between
$R\mathcal D_i/\mathcal D_j$ and $\mathcal D_i/\mathcal D_j$. Hence
$P_i=\mathcal D_i/\sum\mathcal D$ and $Q_i$ lies within factors $R,R^{-1}$
of $\mathcal D_i^{-1}/\sum\mathcal D^{-1}$. Set
$$
 \mathcal A=\sqrt{(\sum \mathcal D_i)(\sum 1/\mathcal D_i)}/S,\qquad
 c_0=\tfrac12\ln((\sum\mathcal D_i)/(\sum1/\mathcal D_i)).
$$
Then
$$
 \mathcal A=S^{-1}\sum_i\cosh(\ln\mathcal D_i-c_0),\qquad
 e^{-\Lambda/2}/\mathcal A\le\sum_i\sqrt{P_iQ_i}\le e^{\Lambda/2}/\mathcal A.  \tag{10}
$$

To prove (2), take a subsequence of nontrivial integer laps along which
the overlap approaches its upper limit. A zero limit already suffices.
Otherwise (10) bounds $\mathcal A$ since $\Lambda\to0$ by §8. From the
full product,
$\Lambda=\sum -\ln(1-1/\mathcal D_i)\le2\sum1/\mathcal D_i$ by
integration. Hence
$\sum\mathcal D_i\le2\mathcal A^2 S^2/\Lambda=O(S^{6.47})$ by §9. Take
$$
 k=\lceil5.47\lg S+2\lg\lg S\rceil .
$$
All but $O(S/(\lg S)^2)$ sites have $x_i<2^k$ by the total bound. Keep
these $M=(1-o(1))S$ sites. Their outgoing $k$-bit words are distinct since
agreement would force a label difference divisible by $2^k$ by §2. Each
excluded site removes only its own starting window.

Write $L=\ln3$, $\alpha=\ln2/L$, $y_i=(\ln\mathcal D_i-c_0)/L$. Iteration
gives
$$
 y_{i+t}=y_i-t\alpha+J_{it}+e_{it},\quad
 J_{it}=\sum_{r<t,\ r\ge0}w_{i+r},\quad 0\le e_{it}\le\Lambda/L
$$
for $0\le t\le k<S$. Round the fractional part of $y_i$ down to $u_i$ on
the grid of mesh $1/k$. Put $j_t=\lfloor y_i\rfloor+J_{it}$. The tuple
$(u_i,j_0,\ldots,j_k)$ determines the word. Give it cost
$$
 V_i=\sum_{t=0}^k\cosh(L(u_i-t\alpha+j_t)).
$$
Since $\cosh(v+w)\le e^{|w|}\cosh v$, the retained average is at most
$e^{L/k+\Lambda}(S/M)(k+1)\mathcal A$ by cyclic counting. With $b=21$ put
$Z(v)=\sum_{j\in\mathbb Z}\exp[-b\cosh(L(v+j))]$. This positive periodic
function is continuous by uniform geometric tail bounds on $[0,1]$ using
$\cosh t\ge1+t^2/2$. Summing weights over all tuples, dropping the step
restrictions, gives
$$
 M\exp[-b e^{L/k+\Lambda}(S/M)(k+1)\mathcal A]
 \le\sum_{\rm kept}e^{-bV_i}\le k\max_u\prod_{t=0}^k Z(u-t\alpha).
$$
The first inequality follows by $e^x\ge1+x$ at centered exponents.

Apply the uniform rotation estimate of §3 with irrational $\alpha$ to
$\ln Z$. Taking logarithms gives

$$
 b\liminf\mathcal A\ge (\ln2)/5.47-\int_{-1/2}^{1/2}\ln Z(v)\,dv .
$$
The central summand contributes $-b C$ to the integral of its log since
$2\sinh(L/2)/L=C$. Factor it out and use $1+\sum a_j\le\prod(1+a_j)$ for
nonnegative $a_j$. For $j=1$ the cosh difference is
$2\sinh(L/2)\sinh(L(v+1/2))\ge1.268(v+1/2)$, and $j=-1$ is symmetric. Thus
their total correction is at most
$$
 \frac{2}{1.268 b}\int_0^\infty \ln(1+e^{-t})\,dt
 <\frac{1.66}{1.268 b}.
$$
Integrating the geometric series truncated after nine terms for $1/(1+x)$
bounds $\ln(1+x)$ above by the odd truncation through $x^9/9$ on $[0,1]$.
The resulting integral is at most $\sum_{j=1}^9(-1)^{j+1}/j^2<0.83$. For
$|j|\ge2$ the difference is at least $L^2|j|(|j|-1)/2\ge |j|-1$ by the
even power series. Their total log correction is below
$2/(2^{21}-1)<10^{-5}$. Consequently
$$
 \liminf\mathcal A-C\ \ge\
 \frac{(\ln2)/5.47-1.66/(1.268\cdot21)-10^{-5}}{21}>0.003 .
$$
Use $C<1.06$ and (10) to get (2).

For sharp comparison take coprime upper convergents $S/p$ to $\lambda$, so
$\eta\to0^+$ by §9. Use the mechanical word
$w_i=\lfloor(i+1)p/S\rfloor-\lfloor ip/S\rfloor$, primitive by
coprimality. If $f_i=\{ip/S\}$, the length-$t$ product ending at $i$
equals $e^{-\Lambda t/S}3^{f_{i-t}-f_i}$ by telescoping. Its sum in
$0\le t<S$ gives $(1-R)\mathcal D_i$ between $R\,3^{-f_i}\sum_j3^{f_j}$
and $3^{-f_i}\sum_j3^{f_j}$. The phases form a full grid. Therefore
$\mathcal A$ tends to $(\int_0^1 3^v\,dv\int_0^1 3^{-v}\,dv)^{1/2}=C$.
These are rational returns by §2, eventually with all labels above one by
(5), and (10) gives the stated overlap limit.
