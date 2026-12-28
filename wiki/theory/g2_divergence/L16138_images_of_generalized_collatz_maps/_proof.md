---
name: theory/g2_divergence/L16138_images_of_generalized_collatz_maps/_proof
desc: |
  Count words by their product of multipliers. Restart on
  a smaller interval after each window. For a matching
  exceptional set choose types with growth just above one
  and bound both ends of the affine correction separately.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16138_images_of_generalized_collatz_maps/_proof

***

We prove [[theory/g2_divergence/L16138_images_of_generalized_collatz_maps/_index|L16138]]. Write
$b=\max_i |b_i|$ and $a_{\max}=\max_i a_i$.

## The estimate for one window

For $n\ge1$ let $d_j=f^j(n)\bmod m$ and
$A_j=\prod_{i<j}a_{d_i}$, with $A_0=1$. Iteration gives
$$
 f^r(n)=\frac{A_r n+B_r}{m^r},\qquad
 B_r=\sum_{j=0}^{r-1} b_{d_j}m^j\frac{A_r}{A_{j+1}} .           \tag{5}
$$
Indeed at the next step the old numerator is multiplied
by the current multiplier and the new term is $b_{d_r}m^r$.
In particular $|B_r|\le b A_r(m^r-1)/(m-1)$ since
$A_{j+1}\ge1$. For $n<m^{r+1}$ this implies $f^r(n)<\kappa A_r$.

The first $r$ digits give a bijection from residues modulo
$m^r$ to words of length $r$. For $r=0$ this is immediate.
Given the first $r$ digits, adding $m^r$ preserves them
by induction and changes $f^r(n)$ by $A_r$. This is a unit
modulo $m$, so the $m$ lifts of the residue give all
different next digits. No primality of $m$ is required.

For $X\ge m$ take $r=\lfloor\log_m X\rfloor$.
Each word occurs for at most $m$ integers in $1\le n\le X$.
For any $W>0$, $t\ge0$, write $G(X,W)$ for the set of these
integers with $f^r(n)\ge W$. They all satisfy $A_r>W/\kappa$.
Summing $(\kappa A_r/W)^t$ over the words with multiplicity
at most $m$ gives
$$
 \#G(X,W)
 \le m(\kappa/W)^t\left(\sum_i a_i^t\right)^r
 \le m\kappa^t (X/W)^t X^{\Lambda(t)}.                           \tag{6}
$$
The last inequality uses $\Lambda(t)+t\ge0$.

## Images at a fixed time

For any integer $u\ge0$, split the starts at time $r$.
Those outside $G(X,W)$ have become positive integers below
$W$. Thus for $W\ge1$,
$$
               I_{r+u}(X)\le I_u(W)+\#G(X,W).                  \tag{7}
$$
Set $X_0=X$, $X_{i+1}=X_i^{1-\delta}$ and let $J$ be the
first index with $X_J<m$. For $i<J$ put
$r_i=\lfloor\log_m X_i\rfloor$. We have
$$
 \sum_{i<J}r_i\le\frac{\log_m X}{\delta},\qquad
 J\le 1+\frac{\ln(\log_m X)}{-\ln(1-\delta)}
   \le 1+\frac{\ln(\log_m X)}{\delta},
$$
since $\log_m X_i=(1-\delta)^i\log_m X$.
Apply (7) successively with $X_i,W=X_{i+1}$ at a total time
$\sum_{i<J}r_i$. The final interval contributes fewer than
$m$ values. Each exceptional set contributes at most
$m\kappa^t X_i^{\Lambda(t)+\delta t}$ by (6). By hypothesis
the power is nonnegative, so each term is at most the
corresponding expression at $X$. The image size never
increases with time since $f$ is a function. This proves (1).

For (2) put $d=1/(C\log_2m)$. If $d\ge1$ then
$\Lambda(t)+dt=\log_m(\sum_i a_i^t)+(d-1)t\ge1$, with
equality at zero. The trivial image bound suffices.
Otherwise fix $d<\delta<1$. For $X=2^j$ the time
$\lfloor Cj\rfloor$ eventually meets the threshold in (1).
For each $t$ with $\Lambda(t)+\delta t\ge0$ this yields
$\alpha_C\le\Lambda(t)+\delta t$, since the prefactor grows
at most logarithmically in $j$. If the power is negative
at some $t$, continuity from its value one at zero gives
an earlier parameter at which the power is zero. Apply (1)
there. Thus for every $t$ we may bound $\alpha_C$ by
$\max(0,\Lambda(t)+\delta t)$. Let $\delta$ decrease to
$d$ and then take the infimum over $t$. Finally let
$C\to\infty$ at each fixed $t$ and optimize again.

## Distinct visits

Use $W=X/2$ in (6). In a segment of distinct values, at
most $r$ indices lack an $r$-step successor inside the
segment. Among the others with $x_i\le X$, the exceptional
values belong to $G(X,X/2)$ and the rest have distinct
successors below $X/2$. Therefore
$$
 N(X)\le N(X/2)+m(2\kappa)^t X^{\Lambda(t)}+\log_m X
                       \qquad (X\ge m).                         \tag{8}
$$
On a forward invariant set with injective restriction, the
map $f^r$ itself is injective there and the successor always
exists, so the last term can be omitted. The set of values
of a nonrepeating infinite orbit has this property, as does
the union of all cycles since distinct cycles are disjoint.

While $X2^{-j}\ge m$ apply (8) with this argument. There
are at most $\log_2 X+1$ applications. For $\Lambda(t)>0$
the powers sum to at most $X^{\Lambda(t)}/(1-2^{-\Lambda(t)})$.
Below $m$ the count is less than $m$. This proves (3),
also for $1\le X<m$. By continuity from $\Lambda(0)=1$
there are positive values of $\Lambda(t)$ arbitrarily
close to $\max(0,s_*)$ whenever the infimum is nonpositive.
For positive infimum use the definition of infimum.
This proves the uniform exponent statement since the
logarithmic term grows more slowly than any positive power.

## The extremal multiplier count

Put $w_i(t)=a_i^t/\sum_j a_j^t$. Then
$$
 \Lambda'(t)=\sum_i w_i(t)\log_m a_i-1,\qquad
 \Lambda''(t)=(\ln m)\operatorname{Var}_{w(t)}(\log_m a_i).
$$
Thus convexity gives $s_*<1$ exactly when the derivative
at zero is negative, equivalently $\prod_i a_i<m^m$.
If $a_{\max}<m$, then
$\Lambda(t)\le1+t(\log_m a_{\max}-1)\to-\infty$.
Suppose now that $\prod_i a_i<m^m$ and $a_{\max}>m$.
The multipliers are not all equal, so the second derivative
is strictly positive. The term of maximal multiplier implies
$\Lambda(t)\to+\infty$. Hence a unique $t_*>0$ minimizes
$\Lambda$, and $\Lambda'(t_*)=0$.
The upper bound of (4) follows from (6) at $t_*$ and
$W=X/\lambda$.

Fix $t>t_*$. Then $w=w(t)$ satisfies
$\sum_i w_i\log_m a_i=1+\eta$ with $\eta>0$.
For each $k$ take integer counts $k_i=k w_i+O(1)$ of
sum $k$, by rounding down and distributing the remainder.
All words of this composition have
$\log_m A_k=k(1+\eta)+O(1)$. Each selects exactly one
integer $m^k\le n<2m^k$, hence $n\le X=m^{k+1}-1$.

We must check that negative corrections cannot cancel the
large output. With $h=\lfloor\sqrt k\rfloor$, split the
sum in (5) at $k-h$. In the earlier terms use
$A_{j+1}\ge1$. In the last $h$ terms use
$A_k/A_{j+1}\le a_{\max}^h$. Summing the two geometric
progressions gives
$$
 \frac{|B_k|}{m^k A_k}
 \le\frac{b}{m-1}
          \left(m^{-h}+\frac{a_{\max}^h}{A_k}\right)=o(1).
$$
Consequently $f^k(n)\ge(1-o(1))A_k>X/\lambda$ for all
sufficiently large $k$, uniformly over these words.
Their number is
$$
 \frac{k!}{\prod_i k_i!}
      =m^{kH_m(w)+o(k)},\qquad H_m(w)=-\sum_i w_i\log_m w_i,
$$
by Stirling's formula. Hence the lower limit of the
exponent in (4) is at least $H_m(w(t))$. Now
$H_m(w(t))=\Lambda(t)-t\Lambda'(t)\to s_*$ as
$t\downarrow t_*$. This proves (4).

For the binary multipliers $1,3$ the zero derivative
condition makes the weight of three equal to $\log_3 2$,
giving the asserted entropy. Multipliers $1,5$ have product
above four, so the minimum is one. For fixed positive odd
denominator $d$, halving an even numerator preserves that
denominator and the odd numerator update is $(3n+d)/2$.
This proves the stated interpretation without any reduction
of fractions.
