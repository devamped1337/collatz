---
name: theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_proof
desc: |
  Inside endpoints control the whole window from below.
  Use irrational rotation to count the choices of integer
  levels at visible dates, and positive compositions to
  fill the omitted intervals.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_proof

***

The [claim](_index.md) uses only elementary estimates.
Write $\log=\log_2$, $\theta=\log 3$, $p=\theta-1$,
$d=\log(R/2)$, and $F(d)=d-(1-p)(d-p)_+$.

## 1. An inside endpoint controls a window

Call date $j$ inside when $c j^A\le y_j\le Rc j^A$. Use
$$
 L=\lceil\log_3(2Rc(2N)^A)\rceil
   = (A/\theta)\log N+O(1).
$$
Consider windows $i,\ldots,i+L$ in $[N,2N]$ with both
endpoints inside and at most $uL$ outside dates. Their
$L$-tuples of positive exponents $e_j=v_2(3y_j+1)$
are distinct. Indeed write $H_t=\sum_{s=0}^{t-1}e_{i+s}$.
Iteration gives
$$
 2^{H_L}y_{i+L}=3^L y_i+\sum_{s=0}^{L-1}3^{L-1-s}2^{H_s}.
$$
The tuple fixes the endpoint modulo $3^L$. As the endpoint
lies strictly between zero and $3^L$, repetition would
repeat a site.

The inequality $y_{j+1}+1\le(3/2)(y_j+1)$ and the final
endpoint give
$y_j+1\ge(2/3)^L cN^A\gg N^{A/\theta}$ throughout.
Thus even if some sites are below the moving band,
the sum of log corrections is $O(L N^{-A/\theta})$.
Approximate $\log(y_i/(c i^A))$ by a multiple $z$ of
$L^{-2}$ within $L^{-2}$. There are $O(L^2)$ choices.
Since the moving denominator costs $O(L/N)$, we have
uniformly for $0\le t\le L$
$$
 \log\frac{y_{i+t}}{c(i+t)^A}
       =z+t\theta-H_t+O(L^{-2}). \tag{1}
$$

## 2. Counting the visible levels

Fix $z$ and the mask of outside dates. Put
$m_t=\lfloor z+t\theta\rfloor$, $v_t=z+t\theta-m_t$,
and $h_t=m_t-H_t$. At inside dates (1) places the
integer $h_t$ in $[-1,2]$. Outside the boundary
neighborhoods of $0,1,d$ of a sufficiently large constant
times $L^{-2}$, only $0,1$ are possible, and $1$ requires
$v_t<d$. These assertions follow by comparing $v_t+h_t$
with the endpoints $0,1+d$.

Every fixed arc contains its length times $L$ plus $o(L)$
of the phases $v_t$, uniformly in $z$. Indeed $\theta$ is
irrational by unique factorization. For arbitrarily large
$q$ some coprime $a,q$ satisfy $|\theta-a/q|<1/q^2$.
To see this, among $Q+1$ phases $j\theta\bmod1$, two
lie in one of $Q$ equal intervals. Their difference gives
an error below $1/(qQ)$ before reducing the fraction.
Reduced denominators are unbounded by irrationality.
In each string of $q$ phases the points lie within $1/q$
of a translated uniform grid, point by point. The frequency
error is $O(1/q+q/L)$. First take $L$ large, then $q$
large. In particular the boundary neighborhoods contain
$o(L)$ dates by enclosing them in arbitrarily short fixed
arcs.

Before imposing the mask there are at most $dL+o(L)$
ordinary binary choices. Whenever $v_t<d-p$, both
$t,t+1$ are eligible and $m_{t+1}-m_t=1$ since
$v_t+p<d\le1$. These pairs are disjoint since
$d-p\le1-p<p$. Omitting the last date as a starting
date and the pairs touching a boundary neighborhood
leaves $(d-p)_+L+o(L)$ pairs. If both dates are inside,
the choice $(0,1)$ for $(h_t,h_{t+1})$ would give
$e_{i+t}=0$. If at least one date is outside, there are
at most two choices for the visible part. So in either
case there are at most three choices per pair. Allowing
four per exceptional inside date, the number of assignments
on all inside dates is at most
$$
 2^{dL+o(L)}(3/4)^{(d-p)_+L}
       =2^{F(d)L+o(L)}. \tag{2}
$$

## 3. Filling the outside runs

Adjacent inside levels determine the intervening exponent.
For a maximal run of $\ell\ge1$ outside dates surrounded
by inside dates $r,s$ in window coordinates, the sum of
$\ell+1=s-r$ exponents is fixed. Indeed
$$
 H_s-H_r=m_s-m_r+h_r-h_s\le 2(\ell+1)+1
$$
unless an endpoint is exceptional, in which case the
bound increases by at most two. Positive compositions
of the ordinary total have at most
$\binom{2\ell+2}{\ell}\le4^\ell$ choices. The ratio for
successive $\ell$ is $(2\ell+4)(2\ell+3)/((\ell+1)(\ell+3))\le4$
and the first value is four. Each extra unit costs at most
a factor two by the binomial ratio. Only $o(L)$ runs touch
exceptional endpoints.

The endpoints of the whole window are inside, so all omitted
dates are covered by these runs. There are at most
$2^{L H_2(u)}$ masks, since there are at most $L$ available
dates and every mask with at most $uL$ marks has probability
at least $u^{uL}(1-u)^{(1-u)L}$ under independent marking
with probability $u$. Combining with (2) and the grid gives
at most
$$
 2^{L(F(d)+2u+H_2(u)+o(1))}=o(N)
$$
windows of the specified kind, by distinctness of the tuples
and the strict hypothesis.

Write $B$ for the number of outside dates in $[N,2N]$.
At most $2B$ windows have an outside endpoint, and at most
$B(L+1)/(uL)$ have more than $uL$ outside dates by counting
incidences. Thus
$$
 N-L+1\le o(N)+2B+B(L+1)/(uL).
$$
Dividing by $N$ and taking the lower limit proves the result.
All errors are uniform over the trajectory for fixed
$A,c,R,u$.

## 4. Quadratic bands and a test word

Take $A=2$, $R=19/5$, $u=1/2000$. We have
$1.584<\theta<1.585$ from $3^{125}>2^{198}$,
$3^{200}<2^{317}$, and $p<d<.926$ by $19/10>3/2$
and $(19/10)^{500}<2^{463}$. Thus
$$
 F(d)=p(1+d-p)<.585(1+.926-.585)
$$
by monotonicity on these intervals. Also
$H_2(u)\le u(\log(1/u)+1/\ln 2)<12.5u$ by
$\ln(1+x)\le x$ and $\ln2>2/3$ (the first term
of the odd series at $1/3$). Hence
$F(d)+H_2(u)+2u<.792<\theta/2$. This gives $1/2002$.

Now set $E_j=\lfloor j\theta-2\log(1+j/10)\rfloor$
for integers $j\ge0$. The derivative of the expression
inside the floor lies between one and two, so
$e_j=E_{j+1}-E_j$ lies in $\{1,2\}$. With
$R_j=3^j/2^{E_j}$ one has
$$
 (1+j/10)^2\le R_j<2(1+j/10)^2,\qquad
 y_j=R_j\left(Y+\frac13\sum_{t<j}R_t^{-1}\right)
$$
for the exact real recurrence starting at any $Y>0$.
Thus $\sum_{j\ge0}1/y_j\le11/Y$ by integral comparison.
If $Y$ were an odd positive integer realizing the full
word, these sites would escape and hence be distinct.
For $C=(Y+\frac13\sum_{t\ge0}R_t^{-1})/100$ we have
$.9C\le y_j/j^2\le2.1C$ eventually. This contradicts
the quadratic bound with $c=.9C$.

On the other hand, for any $n\ge1$ the congruence
$$
 3^n Y+\sum_{i=0}^{n-1}3^{n-1-i}2^{E_i}
      \equiv 2^{E_n}\pmod{2^{E_n+1}}
$$
defines one residue class. For $0\le j<n$, reduce
modulo $2^{E_j+1}$. Terms after $i=j$ vanish and
the term at $j$ is an odd multiple of $2^{E_j}$.
Canceling the odd factor $3^{n-j}$ in the earlier
part gives the same terminal congruence at $j$, including
oddness at zero. Thus all intermediate sites are odd
integers for every positive $Y$ in the class, so their
valuations are exact. The classes are nested and their
moduli tend to infinity, giving a single two-adic start.
