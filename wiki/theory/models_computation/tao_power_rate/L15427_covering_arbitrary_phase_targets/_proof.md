---
name: theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_proof
desc: |
  Predict a longest run satisfying the target tolerances.
  Charge overlapping predictions to disjoint marks in each
  parity class. Reverse a finite orbit to cover the line,
  then estimate deletions, high moments and walk endpoints.
tags: []
sources: []
created: 2026-12-26T07:59:36Z
updated: 2026-12-26T08:01:05Z
---

# theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_index|L15427]].
For the finite cover call $i$ a mark of $x$ when
$\|\beta^i x-a_i\|\ge\epsilon$.

## Predicting a point

Send one of a bounded number of closed intervals of diameter at most
$\rho$ covering the initial unit interval. Always break ties by a
fixed rule. At each stage the receiver knows a date $j$ and a closed
interval $I_j$ of diameter at most $\rho\beta^{-j}$ containing $x$.
Stop if $j=N$. Choose the largest $m\in[j,N]$ for which some
$y\in I_j$ satisfies
$$
             \|\beta^i y-a_i\|\le\epsilon\qquad(j\le i<m).
$$
Take the least such $y$, which exists by compactness. Both choices
depend only on known data.

If there is a first $t\in[j,m)$ with $\beta^t|x-y|\ge\rho$, then
$\rho\le\beta^t|x-y|\le\beta\rho$, by the diameter bound or the
preceding date. Thus $t$ is a mark, since $\beta\rho<1/2$ and
$\rho>2\epsilon$. Send this case and $h=m-t$. Intersect $I_j$ with
the interval of radius $\beta\rho\beta^{-t}$ about $y$, subdivide
into a bounded number of equal closed pieces of diameter at most
$\rho\beta^{-t-1}$ and send one containing $x$. Resume there at $t+1$.

Otherwise $|x-y|\le\beta\rho\beta^{-m}$, including $m=j$. If $m<N$,
maximality requires some mark in $[j,m]$, since without one $x$
would work through $m$. Send this case and a piece by the same rule
at $m$, then resume at $m+1$. For $m=N$ just signal termination and
use the interval of radius $\beta\rho\beta^{-N}$ about $y$.

Each nonterminal stage uses at least one distinct mark. The final
interval always has length at most $\beta^{-N}$. It remains to bound
the total number of bits describing the positive integers $h$.

## Overlapping predictions

Let $D_L$ be the first-case dates $t$ with $h\ge L$. We show
$$
                    |D_L|\ll\frac K{1+F(L)}.                   \tag{2}
$$
Each predictor $y_t$ meets the tolerances throughout $[t,t+L)$.
Since $\beta^t|x-y_t|\in I$, this stretch contains at least $F(L)$
marks, by the triangle inequality modulo one.

Split $D_L$ by parity. In either class charge the marks in
$[t,t+L)$ only up to but excluding the next date $t'$ of the class,
using the full interval if there is no overlap. In case of overlap
$t'-t\ge2$ gives
$$
 \rho(1-\beta^{-1})\le\beta^t|y_t-y_{t'}|\le 2\beta\rho .
$$
Thus at least $F(L)$ dates $i\in[t,t+L)$ satisfy
$\|\beta^i(y_t-y_{t'})\|\ge\delta$. None is at or after $t'$, where
both predictors meet the same tolerances. For $i<t'-C_0$ we have
$|\beta^i(x-y_{t'})|\le\beta\rho\beta^{-C_0}\le\epsilon$ for fixed
large $C_0$. Therefore all but at most $C_0$ of the separated dates
are marks. Since $t$ itself is a mark, the charge is at least
$\max(1,F(L)-C_0)\gg1+F(L)$ and the charged intervals are disjoint
within each class. This proves (2).

Send the binary length of $h$ in unary followed by its binary digits.
This is prefix-free and costs $O(1+\ln h)$ bits. Sum (2) at powers
of two. The total bit bound, including the bounded choices at the
other steps, proves the finite cover by counting all descriptions.

## The contracting direction

Assume (1) of the statement. First use zero targets and threshold
$\epsilon$. For $|z|\ge1$ write $n=\lfloor\log_\beta|z|\rfloor$
and $u=\beta^{-n}|z|\in[1,\beta)$. If at most $K$ dates satisfy
$\|\lambda^i z\|\ge\epsilon$, reversal gives at most $K$ marks among
$u\beta^j$ for $0\le j\le n$. Some uniformly bounded integer $l\ge1$
satisfies $u\beta^{-l}\in I$, since the endpoint ratio exceeds
$\beta$. Hence $F(n+1)\le K+l$, allowing the initial $l$ extra
dates and using $\delta>\epsilon$.

The summands of (1) are nonincreasing. Summing from half the last
dyadic index through that index gives $F(n)/\ln n\to\infty$.
So there are at most $\exp(O(1+K))$ possible $n$. For each, apply
the finite cover with $N=n+1$ and zero targets to the bounded range
of $u$ and scale back by $\beta^n$. Including both signs and the
bounded interval $|z|<1$ proves the whole-line bound at zero targets
and threshold $\epsilon$.

For arbitrary targets and threshold $\epsilon/2$, subtract one
member of the set if nonempty. Every difference has at most $2K$
marks at zero targets and threshold $\epsilon$. Translate the
preceding cover. Each unit interval contains at most two points of
a one-separated set. Summing the covers over $K$ with weights
$\exp(-AK)$ proves the integral and discrete bounds.

## Deletions and high moments

Take the grid $(\epsilon/2)\mathbb Z$. At a grid point with $k$
marks at threshold $\epsilon$ for zero targets, losing at least
half of them has probability at most $2^kp^{k/2}$ by a union bound.
The zero-target cover just proved counts at most $\exp(C(1+k))$
such grid points, since each unit interval contains $O_\epsilon(1)$
of them. Choose $2e^C\sqrt p<1$. Summing over $k\ge1$ shows almost
surely only finitely many failures, since their expected number
is finite. Each $z$ lies within $\epsilon/4$ of a grid point.
Every original $2\epsilon$ mark gives a grid mark. Every retained
grid mark gives an $\epsilon/2$ mark at $z$. This proves deletion
with the stronger lower bound of half the grid count.

For algebraic $\beta$ as in the statement choose $\delta$ at most
the distance threshold of [[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|L15426]].
There $F(L)\gg B(L)$, so (1) holds by comparison with
$\sum_{r\ge2}(\ln r)/r^2$. Conditional on the retained dates, each
digit costs a factor at most
$\sqrt{1-4\eta^2\sin^2(\pi r\lambda^i\xi)}$ by the two ordered atom
pairs. Thus for $z=r\xi$ at all sufficiently large $|z|$, the Fourier
modulus is at most $\exp(-c_1 k)$, with $k$ the nearest grid count,
for some fixed $c_1>0$. This uses convergence of the finite products
by bounded convergence. Taking $m$ so large that $(m-1)c_1>C$,
the first $m-1$ powers have bounded integral and one-separated sum
on these cells by the grid count. Each scaled cell has bounded
length and contains a bounded number of separated points.

For the last power, reverse the first $1+\lfloor\log_\beta|z|\rfloor$
dates as before. L15426 at amplitude $1\le u<\beta$ counts
$\gg B(\ln |z|)$ marks at threshold $2\epsilon$ because
$2\epsilon<\delta$. Deletion gives the remaining exponential factor
uniformly on $|\xi|>T$ at all large $T$. This proves both tail
bounds. The integrable transform $\widehat\mu^m$ gives a bounded
continuous density for the convolution by Fourier inversion. One
can see this by convolving with centered Gaussians of variance
tending to zero. Their transforms tend boundedly to one, so the
inverse integrals converge uniformly, and the smoothed laws converge
weakly to the convolution.

## Counting walk endpoints

Set $\beta=A/D$, so $M=A>\beta$. Take $\delta$ as above.
For a walk ending at $z=x_n$ put $x_i=0$ for $i<0$,
$a_{-1}=D x_0$ and $a_i=0$ for $i<-1$. Iterating backwards gives
for every $j\ge0$
$$
          \lambda^j z=x_{n-j}+\frac1A\sum_{0\le l<j}
                                  \lambda^l a_{n-j+l}.         \tag{3}
$$
For each nonzero integer $a$ choose an integer $h(a)\ge1$ with
$$
 \lambda^{h(a)/2}|a|/A<\epsilon(1-\sqrt\lambda),
 \qquad h(a)\ll_{A,D}\ln(1+|a|).
$$
The logarithms suffice since $\delta$ can be fixed in terms of
$A,D$ alone. In (3) the correction $a_i$ enters when
$j=n-i$, with exponent $l=0$. Its exponent then increases by one
at each date. Outside the first $h(a_i)$ dates of its contribution,
its magnitude after division by $A$ is bounded by
$\epsilon(1-\sqrt\lambda)\lambda^{l/2}$. Thus outside the union
of those short intervals over nonzero corrections, the geometric
sum in (3) has magnitude strictly below $\epsilon$. The union
costs $O_{A,D}(1+K)$ dates including the initial-value term.
The zero-target cover at threshold $\epsilon$ counts all possible
integers $z$ since each unit interval contains at most two.

In the $3/2$ example the given correction count implies cost
$O(1+K)$. For the reverse inequality every integer
$1\le z\le(3/2)^K$ is an endpoint. From $z\ge2$ repeatedly take
$\lfloor 2z/3\rfloor$. This stays positive until reaching one
in at most $K$ steps, since the values decrease by a factor at most
$2/3$. Read the path forwards, with corrections in $\{0,1,2\}$.
