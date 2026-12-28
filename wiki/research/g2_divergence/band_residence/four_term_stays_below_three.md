---
name: research/g2_divergence/band_residence/four_term_stays_below_three
title: Four-term sums for odd stays below ratio three
desc: |
  A research report on consecutive odd sites in a band of any
  fixed ratio below three and above two, and in a band shrinking
  away from three by X^(-0.0045). The stay estimate allows
  repetitions. It assumes Wu and Wang's logarithm estimate.
tags: []
sources:
- Qiang Wu and Lihong Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1
created: 2026-12-26T08:11:25Z
updated: 2026-12-26T08:29:14Z
---

# Four-term sums for odd stays below ratio three

***

**Four-term sums give a bound on the length of an odd path in
a band approaching ratio three from below.** Repeated visits
to one value count separately.

## Statement and standing

For a positive odd integer let $S(y)=(3y+1)/2^{v_2(3y+1)}$.
A stay consists of consecutive $S$-values, counting both ends.
Write $\log=\log_2$, $\theta=\log 3$, $p=\theta-1$, $c=1-p$,
$g=5.1165$, and $H_4=3-\tfrac38\log 6$.
Assume for integers $a,b$ of sufficiently large height
$H=\max(|a|,|b|)$ that
$$
                |a\ln2-b\ln3|\ge H^{-4.1163051-0.0001}.
$$

- Fix $2<R<3$ and $\epsilon>0$. For all sufficiently large
  real $X$, every stay in $[X,RX]$ has at most
  $X^{H_4\log(R/2)/(4\theta)+\epsilon}$ sites.
- For all sufficiently large real $X$, every stay in
  $[X,(3-X^{-0.0045})X]$ has fewer than $X^{0.192}$ sites.

This is a research report of a separate argument by an Astra
mathematical writer. The Astra page author read the entire proof
and supplies the details below. A separate Astra mathematical reader,
independent of the writer and page author, checked the full
argument against the source and recomputed the numerical
margins. There is no verification record and no tier. The estimate is the zero constant term case
of [[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1, p. 266]]
with the displayed slack. The page author checked the printed
statement and assumes its proof.

The phase construction and the use of primes follow
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]].
That claim gives a smaller exponent for fixed ratios below
$2048/729$. The four-term calculation here uses a shorter
backward argument and covers a wider interval of ratios.

## Choices and rotation counts

Take $a$ nearest to $b\theta$ for $b\ge1$. The assumption,
$H\le2b$, and $4.1164051<g-1$ give
$$
                \|b\theta\|\gg b^{-(g-1)}
$$
with distance to the nearest integer. Irrationality covers the
finite exceptions. In any block of $m$ consecutive multiples
of $\theta$ the proportion in an arc of the unit circle differs
from the arc length by $O(m^{-1/g})$. Indeed take a reduced
approximation $a/d$ with $d\le H=\lfloor m^{1-1/g}\rfloor$,
$|d\theta-a|\le 1/H$ by the pigeonhole principle. Then
$d\gg H^{1/(g-1)}$. Blocks of $d$ points differ by at most
$1/d$ pointwise from a translated grid. Counting complete
blocks and the remainder gives error $O(1/d+d/m)$.

Put $D=\log(R/2)$, using $R=3-X^{-0.0045}$ in the second
case, and $D_*=\lim D$. For the fixed band choose $\kappa=0$
and
$$
 \frac{H_4D_*}{4\theta}<\sigma<
 \min\left(\frac{H_4D_*}{4\theta}+\epsilon,1/g\right).
$$
In the second case take $\kappa=0.0045$, $\sigma=0.192$.
In both cases
$$
 4(\sigma-\kappa)>H_4D_*/\theta,\qquad
 g\sigma+3\kappa<1,\qquad g\kappa<\sigma .
$$
Indeed $1.5849625<\theta<1.5849626$ gives
$H_4p/(4\theta)<3/16$ by using the lower
bound on $\theta$ in $H_4$ and the upper bound in $1-1/\theta$.
In the second case $\sigma-\kappa=3/16$ and $5.1165\cdot0.192+3\cdot0.0045=0.995868$.
For the logarithm bounds, at $x=2,3$ put $z=(x-1)/(x+1)$
and sum $2\sum_{j=0}^{23} z^{2j+1}/(2j+1)$. Its error below
$\ln x$ lies between zero and $2z^{49}/(49(1-z^2))$.

## Binary records

Suppose for arbitrarily large $X$ there are
$L=\lfloor X^\sigma\rfloor$ consecutive sites $y_0,\ldots,y_{L-1}$
in the band. Put $W=X^{-\kappa}/\log X$, $z=\log(y_0/X)$,
$G_j=\sum_{i<j}v_2(3y_i+1)$. Then
$$
 \log(y_j/X)=z+j\theta-G_j+\epsilon_j,\qquad
 0\le\epsilon_j\le L/(3X\ln2)=o(W).
$$
Fix $B$ such that every block of $B$ rotation phases meets
$I=[0.70,0.71]$, possible by the discrepancy bound. Fix four
distinct primes $b>4(4^B-3^B)$ and let $P$ be their maximum.
Use all integer shifts
$$
 0\le h\le L/(1000P),\qquad p_h=\lfloor h\theta\rfloor,\qquad
 v_h=h\theta-p_h\in[0,W],\qquad x_h=2^{v_h}.
$$
Each of the four intervals
$[2iW/8,(2i+1)W/8]$ for $i=0,1,2,3$ contains $\gg LW$
such phases, since $L^{-1/g}=o(W)$.

For $0\le t\le3L/4$ put
$$
 m_t=\lfloor z+t\theta+2PW\rfloor,\quad
 w_t=z+t\theta+2PW-m_t,\qquad f_t=m_{t+1}-m_t.
$$
Use $f_t$ where both dates are present. Then $f_t=1$ below $c$,
$2$ otherwise, and $w_t$ advances by $p$ modulo one. For $b=1$
or a chosen prime define
$$
 A_{t,h}^{(b)}=2^{1+G_{t+bh}-bp_h-m_t},\quad
 Y_{t,h}^{(b)}=A_{t,h}^{(b)}y_{t+bh}
          =X2^{1+w_t-2PW+bv_h+\epsilon_{t+bh}} .
$$
For large $X$, $D'=D+2PW<p$, since the gap $p-D$ is fixed
or at least $X^{-\kappa}/(3\ln2)$. The exponent of $Y/X$
lies in $[1-2PW,2)$, so the exponent of $A$ is an integer
strictly between $-1$ and $2$. Thus $A$ is one or two.
At forced dates $w_t>D'$ it must be two. The recurrence is
$$
          2^{f_t}Y^{(b)}_{t+1,h}=3Y^{(b)}_{t,h}+A^{(b)}_{t,h}.
$$
At $b=1$ omit the superscript. In the $\lceil\log_3(128X)\rceil$
dates immediately before $t_0=\lfloor2L/3\rfloor$ record
$A_{t,h}-1$ at every unforced date. The number of recorded
bits is $N=(D_*/\theta+o(1))\log X$ by discrepancy.

## Backward propagation

Consider two quadruples of shifts with equal sums of recorded
words over the integers. Write $a_h$ for the differences of
multiplicities and $U_t^{(b)},V_t^{(b)}$ for the corresponding
signed sums of $Y^{(b)}$ and $A^{(b)}$. They satisfy the same
recurrence, with $|U_t^{(b)}|\le16X$, $|V_t^{(b)}|\le4$,
and $V_t^{(b)}=0$ at forced dates. Over the recording window
$V_t=0$, so $3^{\lceil\log_3(128X)\rceil}\mid U_{t_0}$,
giving $U_{t_0}=0$.

If $U_{t+1}=0$ but $U_t\ne0$, then $U_t=\pm1$ and date $t$
is unforced. For $t\ge2$ date $t-1$ must also be unforced,
or $3\mid U_t$. Two successive unforced dates require
a wrap since $D'<p$. Thus $f_{t-1}=2$ and
$w_t=w_{t-1}-c$. Three consecutive unforced dates are
impossible since $2c>p$. Hence $V_{t-2}=0$ and $3\mid U_{t-1}$.
Now $3U_{t-1}=4U_t-V_{t-1}$ has magnitude at most eight and
is divisible by nine, so $U_{t-1}=0$. Resuming at this zero
shows $U_t=0$ at every forced date between $2$ and $t_0$.

## Four powers

Write $F_j=2^{G_j}y_j$, let $T$ shift a sequence by one
and put $\mathcal A=\sum_h a_h2^{-p_h}T^h$. Then
$U_t=2^{1-m_t}(\mathcal A F)_t$. Select dates
$L/3\le t\le L/2$ with $w_t\in I$. At each selected date
$(\mathcal A^b F)_t=0$ for every chosen prime. Indeed each
evaluation of $\mathcal A F$ in $\mathcal A^{b-1}(\mathcal A F)$
is shifted by at most $L/1000$ dates and $PW$ in phase. Hence
it is still at a forced date between $2$ and $t_0$.

For consecutive selected dates $t,t+r$ we have $1\le r\le B$.
Apply $\mathcal A^b$ to $F_{j+r}-3^r F_j$ at $j=t$. The result
vanishes. Reducing modulo $b$ is valid since the coefficients
have only powers of two as denominators. Taking the $b$-th
power of a sum of commuting shifts in characteristic $b$,
then multiplying by $2^{1-m_t}$, gives
$$
 \begin{aligned}
 0&\equiv 2^{m_{t+r}-m_t}U_{t+r}^{(b)}-3^rU_t^{(b)}\\
  &=\sum_{j=0}^{r-1} 3^{r-1-j}2^{m_{t+j}-m_t}V_{t+j}^{(b)}
                                                        \pmod b .
 \end{aligned}
$$
The last integer has magnitude at most $4(4^r-3^r)<b$, so
it vanishes. Iterate from the first selected date to the last.
Their difference is at least $L/6-O(B)$, and three to this
power divides the last $U^{(b)}$. Thus that value is zero.
Dividing by $X2^{1+w_t-2PW}$ gives
$$
                     \left|\sum_h a_h x_h^b\right|\ll L/X
$$
for each of the four primes.

On one side of the equality let $s_j$ be the elementary
symmetric functions of the four numbers $x_h-1$. The four
power sums of $x_h$ are polynomial functions of these $s_j$.
Their derivative at the origin has entries
$(-1)^{j-1}j\binom bj$ by Newton's identities. Indeed the
power sum of order $j$ of the shifted roots has linear part
$(-1)^{j-1}js_j$ for $1\le j\le4$, and zero linear part
thereafter. A relation between the columns would give a
polynomial of degree at most four vanishing at zero and the
four primes. The derivative is invertible. As both vectors
of coefficients tend to zero the inverse has bounded
derivative nearby. Hence the corresponding coefficients of
the two monic root polynomials differ by $O(L/X)$.

Select one shift independently from each of the four phase
intervals. The sum of the four words determines all the shifts.
Indeed, if there is a different quadruple in the same product
of intervals giving the same sum, evaluate the opposite monic
polynomial at a mismatched shifted root. Three distances are
$\gg W$. The product bound $O(L/X)$ leaves the fourth
distance $O(L/(XW^3))=o(L^{-(g-1)})$, since $g\sigma+3\kappa<1$.
But for different shifts $h,h'$ this distance is at least
$(\ln2)\|(h-h')\theta\|\gg L^{-(g-1)}$.

## Entropy of four bits

The sum of four independent bits of arbitrary biases has entropy
at most $H_4$ bits. Let $v$ be the mean bias. For $0<v<1$ put
$$
         G(j)=-\log\left(\binom4jv^j(1-v)^{4-j}\right).
$$
Relative entropy bounds the actual entropy by the expectation
of $G$ at the sum. At fixed sum of two biases the coefficient
of their product in this expectation is an average of second
differences of $G$, nonnegative by log-concavity of $\binom4j$.
Replacing the largest and smallest biases by their average
therefore increases the bound weakly. Iterating gives common
bias $v$ in the limit, since the sum of squared deviations from
$v$ decreases by half the squared range at every step.

Thus the binomial entropy at $v$ is an upper bound. With
$z=v(1-v)$ and $H_2(v)=-v\log v-(1-v)\log(1-v)$ it equals
$$
              4H_2(v)-8z+(16-6\log6)z^2 .
$$
Its derivative is positive on $(0,1/2)$. Indeed
$\log((1-v)/v)\ge2(1-2v)/\ln2$ and $16-6\log6>0$.
Symmetry gives the maximum $H_4$ at $v=1/2$. The degenerate
biases have zero entropy.

Choose the four shifts independently and uniformly in their
intervals. By injectivity the entropy of the word sum is at
least $4(\sigma-\kappa+o(1))\log X$. But subadditivity and
the bit bound give at most $NH_4$, contradicting the choice
of $\sigma$. This proves the stated estimates subject to the
logarithm hypothesis.

## Limits

There is no claim at the exact ratio three, no effective
starting height and no conclusion about the direction of exit.
A path could leave the band upwards. These local bounds do
not exclude escape or cycles of unrestricted spread.
