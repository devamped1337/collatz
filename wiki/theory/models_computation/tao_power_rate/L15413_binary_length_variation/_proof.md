---
name: theory/models_computation/tao_power_rate/L15413_binary_length_variation/_proof
desc: |
  Count odd departures in the integer update. Bound the
  transient and an incomplete lap by harmonic sums. Separate
  pairs already in counted agreement before taking moments.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15413_binary_length_variation/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|the binary length variation law]].
We use the family and count comparisons of L15410, component
positivity from L15411 and the arrival law of L15412.

## 1. The integer update

Put $A_t=2^tT^ty$. At an even shortcut step $A_t$ is unchanged.
At an odd step $v_2(A_t)=t$ and $A_{t+1}=3A_t+2^t$.
Every positive orbit has infinitely many odd departures since
an even run can only halve a positive integer finitely often.
Thus whenever $J_t(y)=j$,
$$
 \mathcal R^j(y)=2^tT^ty
       =3^j y\prod_z\left(1+\frac1{3z}\right),
$$
where the product uses the first $j$ odd departures $z$ with
multiplicities. Indeed, at the odd departure from $z$ the
multiplier of $A_t$ is $3+1/z$. The identity includes initial
halvings and every date during a run of constant count.

In particular $F_j$ is the sum of $\log(1+1/(3z))$ over those
departures and $0\le F_j\le 2\gamma j$. Also
$\mathcal R(2^t z)=2^t\mathcal R(z)$. Hence for any $t$ and
$j\ge J_t(y)$,
$$
     \mathcal R^j(y)
         =2^t\mathcal R^{j-J_t(y)}(T^t y).
$$
Two starts agreeing in site and count at $t$ therefore have
identical updated integers for every such $j$.

On a cycle the log increments of $T$ sum to zero. The $p_C$
steps contribute $-p_C$ from halvings and $\theta q_C$
from the factors of three. Thus the mean correction per odd
departure is $p_C/q_C-\theta=2\gamma a_C$. It is positive,
equal to $2\gamma$ on the cycle of one. Every other cycle
has odd sites at least three, hence mean correction at most
$\log(10/9)$. This proves the asserted separation of slopes.

## 2. A profile on both rows

Let $r(y)$ be the odd count at first entrance into a shortcut
cycle, infinity on escape. For every positive start $y$ and
every integer $j\ge0$,
$$
    F_j(y)=2\gamma a_{C(y)}(j-r(y))_++O(\log(2+j)),
$$
with zero main term on escape and an absolute implied
constant. To see this, let $H_s=\sum_{z=1}^s1/z$ including
$H_0=0$. Any $s$ distinct odd departures have total
correction at most $H_s/(3\ln 2)$. This handles the part
before cycle entry. Every subsequent complete lap contributes
exactly its mean times $q_C$. For a final incomplete lap with
$s<q_C$ odd departures the actual correction is $O(H_s)$.
The assigned mean times $s$ is $O(sH_{q_C}/q_C)=O(H_s)$
since the averages of the harmonic sums decrease. This also
covers $s=0$. No bound on the possible periods or on growth
along an escaping orbit is needed.

In the two conditioned family experiments, [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]] gives
$r(y_i)=j_i^*+o_{\Pr}(W)$ on the cyclic part, in the sense
that the probability of a cyclic component and an error
above $\epsilon W$ tends to zero. On the escaping part
$a_{C_i}=0$. The positive part is 1-Lipschitz, so the last
display yields
$$
 \max_{i=+,-}\ \sup_{0\le j\le AN}
 \big|F_j(y_i)-2\gamma a_{C_i}(j-j_i^*)_+\big|=o_{\Pr}(W)
$$
for every fixed $A>0$. The probability inputs for integer
starts here and below use the finite-place rational Subspace
Theorem at infinity, $2$ and $3$ through the family comparison.

On any fixed compact interval of $u$ the indices $j(u)$ in
the statement are eventually nonnegative and at most $N$
since $|WB_X|\le l=o(N)$. We have
$$
 \frac{j(u)-j_i^*}{W}
    =u-\frac{b_i-B_X/2}{\gamma}+O(1/W).
$$
The joint endpoint law of L15412 gives
$(b_\pm-B_X/2)\Rightarrow(G(1)\pm R_*)/2$ with the component
labels. Projection to the two positive parts is continuous
in the uniform norm on the compact interval. Interpolating
instead of rounding changes the scaled corrections by at
most $1/W$ since each step adds at most $2\gamma$. This
proves the transition law, including the option of zero
centering in the smaller range.

## 3. Which pairs contribute

For two rows the mean range constant of [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] is $L(k)$.
For clarity, on fair bits the signed count difference is a
martingale because the next parity on each row is fair given
the common low bits already read. Indeed either current site
is an affine function of the unread input with odd slope.
The mean absolute gap cannot decrease. The first $v_2(k)$
parities agree since each common step removes exactly one
factor of two from the difference of the sites. The next
parities differ, making the absolute count gap one. This
proves $L(k)\ge1$, and finiteness follows from the family
result.

The integer family law with $t=m$ gives
$$
 \Pr(\tau>m)\sim\Pr(\tau=\infty)
                 \sim\frac{2L(k)}{\sqrt{\pi N}}.
$$
In particular $m<\tau<\infty$ costs $o(L(k)/\sqrt N)$.
Under either survival event the actual components have
asymptotic product law with masses $d_C,d_D$ in total
variation. The two conditional experiments differ in total
variation by $o(1)$. Thus Section 2 applies under $\tau>m$
as well. For pairs it covers both original rows independently
of their order by count.

Use the [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|one-date count comparison]]
at $m$. Each count is within $O_A(B^{-A})$ in total variation
of a fair binomial with parameters $m,1/2$ for every fixed
$A>0$. Consequently both counts differ from $m/2$ by at
most $B^{0.51}$ except on probability smaller than every
inverse power of $B$. Indeed the binomial tail for either
row is at most $2\exp(-2B^{1.02}/m)$. The two counts need
no independence. The estimate remains negligible after
conditioning on survival because $L(k)\ge1$.

Thus on survival $j_i^*/N=1/2+o_{\Pr}(1)$ on both rows.
Let $I=[\alpha_0,\alpha_1]\subset(1/2,\infty)$. For
$y=x,x+k$ we have $\log y=B+O(1)=\gamma N+O(1)$ and
$$
   \mathcal L_j(y)=
       \lfloor\log y+\theta j+F_j(y)\rfloor.
$$
Apply Section 2 with $A>\alpha_1$. Dividing by $N$, for
$j=\lfloor\alpha N\rfloor$ uniformly on $I$ this gives
$$
 \mathcal L_j(y)/N
    =\gamma+\theta\alpha+
       2\gamma(\alpha-1/2)a_{C(y)}+o_{\Pr}(1).
$$

## 4. The whole-sample error and the mean

On **every** pair, Section 1 gives
$$
    |\Delta_j|/N\le
       \frac{1+\log(1+k/X)+2\gamma j}{N}.
$$
The bound is uniform on $I$ for large $X$. The map
$z\mapsto z^p$ is uniformly continuous on bounded nonnegative
intervals for each $p>0$, also when $p<1$. By Section 3, on
$\tau=\infty$ the supremum error in the statement tends to
zero in probability and is bounded. Its conditional mean
therefore tends to zero. Multiplication by the survival
probability gives cost $o(L(k)/\sqrt N)$. The same bound
for the total contribution of $m<\tau<\infty$ follows from
its probability alone.

On $\tau\le m$ the two lengths agree exactly as soon as
$j$ is at least the common count at $m$, by Section 1.
With $\alpha_0>1/2$, even $\lfloor\alpha_0N\rfloor$ exceeds
$m/2+B^{0.51}$ for all large $N$. Hence this last part has
cost smaller than every inverse power of $B$ by the count
bound in Section 3. This proves the claimed mean of the
supremum error.

Finally at fixed $\alpha$ take expectations using the product
law on $\tau=\infty$. With $c_\alpha=2\gamma(\alpha-1/2)$,
$$
 \frac{\mathbb E|\Delta_j|^p}{N^p}
   =\Pr(\tau=\infty)
       \left(c_\alpha^p\sum_{C,D}d_Cd_D|a_C-a_D|^p+o(1)\right)
      +o(L(k)/\sqrt N).
$$
Substitution gives the announced constant. At $\alpha=1$
we have $j=N$ and $c_\alpha=\gamma$. Taking $p=1/2$, $k=1$
proves the unscaled formula.

Under full convergence the sum is zero. Any other component
has a slope strictly below one by Section 1. By [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]]
both that component and the component of one have positive
natural densities. Their two ordered cross terms alone
then give a strictly positive sum, for every $p>0$. This
proves the equivalence and the stated growth on failure.
