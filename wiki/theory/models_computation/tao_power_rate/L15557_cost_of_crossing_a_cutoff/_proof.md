---
name: theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_proof
desc: |
  A logarithmic average of a signed current puts equal weight on
  the two parities. A truncated logarithm determines that weight.
  Test the cutoff error by a component sign times a height sign,
  and use coalescence to handle short translates.
tags: []
sources: []
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_index|L15557]]. First we compute
the signed sum over crossings. We use L14135 only for translations
and the positive currents of L15556 only for the upper bound.

## 1. Parity masses

Let $w$ be any real current satisfying (1) of the card with
finitely supported divergence $a$. Write $A=\sum_y a(y)$.
Hölder gives $\sum_{X<x\le2X}|w(x)|=O(1)$ and (1) gives
$$
 \sum_{x\le Y}\frac{|xw(x)|^p}x=O(1+\ln Y).
$$
For every $|F|\le1$,
$$
 \sum_{x\le Y} w(x)\big(F(x)-F(Tx)\big)=O(1).
$$
Indeed, testing $a$ against $F1_{x\le Y}$ gives this sum up to
terms with $Y/2\le x\le2Y$, since $x/2\le Tx\le2x$.

Take $F(x)=(-1)^x$. Applying the estimate with $F\circ T^i$
replaces $F$ in $\sum_{x\le Y} w(x) F(x)$ by
$F_k=k^{-1}\sum_{i=0}^{k-1}F\circ T^i$ at cost $O(k)$. For
fixed $k$, $F_k$ has period $2^k$. Under the uniform law on that
period the signs are independent and fair. In fact adding $2^i$
preserves the first $i$ parities and changes the next site by
$3^h$ for $h$ odd steps among them, lifting each word both ways.

Let $q=p/(p-1)$. The sum of $|F_k(x)|^q/x$ through $Y$ divided
by $\ln Y$ tends to the period mean of $|F_k|^q$ by partial
summation. This mean tends to zero with $k$, since $|F_k|\le1$
and its mean square is $1/k$. By Hölder with weight $1/x$,
first letting $Y$ and then $k$ tend to infinity gives
$$
                 \sum_{x\le Y}w(x)(-1)^x=o(\ln Y).
$$

Testing $a$ against $(\ln(Y/x))_+$ gives
$$
 A\ln Y=\sum_{x\le Y}w(x)\ln(Tx/x)+O(1).
$$
The error uses finite support of $a$ and the same boundary band,
since $|\ln(Tx/x)|\le\ln2$. The increment is $-\ln2$ on evens
and $\ln(3/2)+O(1/x)$ on odds, with summable weighted error
by the octave bound. Its parity mean is $-\kappa$. Hence
$$
 \frac1{\ln Y}\sum_{\substack{x\le Y\\x\equiv r\bmod 2}}w(x)
       \longrightarrow -\frac A{2\kappa}\qquad(r=0,1).            \tag{2}
$$

## 2. Crossing either way

Write $u_X(x)=1_{x\le X}$ and
$D_X(x)=|u_X(Tx)-u_X(x)|$. Integrating $D_X(x)$ over all
$X\ge1$ with measure $dX/X$ gives $|\ln(Tx/x)|$.
On stopping the integral at $Y$ we may instead sum full lengths
for $x\le Y$ at cost $O(1)$ in the weighted sum, again by the
boundary band. The absolute increments have parity mean
$\tfrac12\ln3$. Thus (2) gives
$$
 \frac1{\ln Y}\int_1^Y\sum_x w(x)D_X(x)\frac{dX}X
       \longrightarrow -\frac{A\ln3}{2\kappa}.                  \tag{3}
$$

Suppose the starts are separated. Let $c$ be one on the
component of $m$ and minus one elsewhere. In the deleted
example use $c=2\,1_{\{\text{visits five}\}}-1$, counting a
visit at time zero. This function is constant across every
arrow used by $j$. Thus $w=jc$ satisfies (1) and has divergence
$bc$ of total $A=2$. For $X$ above the support of $b$,
$$
 R_X(y)=\sum_{Tx=y}j(x)\big(u_X(y)-u_X(x)\big).
$$
With $\phi_X(y)=c(y)(2u_X(y)-1)$, extended by zero off the
positive integers, this gives
$$
               \langle R_X,\phi_X\rangle=\sum_x w(x)D_X(x).
$$
The limit in (3) is negative. Its absolute value gives the
claimed lower bound when $H_X=1$.

## 3. Translating the residual

Here $R_X$ is supported in $[X/3,3X]$ for large $X$.
The crossing tails lie between $X/2$ and $2X$ and each image
has at most two parents. Thus (1) gives
$\sum_y|X R_X(y)|^p=O(X)$. Uniformly for integers $0\le h<H_X$,
$\phi_X(y+h)$ differs from $\phi_X(y)$ at $o(X)$ sites in the
band. The height sign costs at most $H_X$ sites. For the
component sign take $k=\lfloor(\log_2 X)/2\rfloor$ and split
the band into complete blocks of $2^k$ sites and a remainder.
For $h>0$ apply
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with $m=k$, $d=0$, $I=h$ on each complete block. The fraction
not meeting by step $k$ is at most
$$
                O\left(\frac{1+\sqrt{\ln(2+h)}}{\sqrt k}\right)
                    =o(1).
$$
Both paths stay above $X/(3\cdot2^k)$ or at that value, hence
above five for large $X$. Even in the deletion a meeting then
forces equal signs. At $h=0$ there is no change.

Hölder gives $o(1)$ for the change in pairing at each shift,
uniformly. Averaging gives $\langle S_X-R_X,\phi_X\rangle=o(1)$.
The logarithmic average of this error also vanishes. On bounded
ranges the residual norm bounds the pairings regardless of the
shift lengths. This proves the lower bound for every allowed $H$.

## 4. Attainment

For connected starts send a unit along a finite path, using
negative signs against the arrows. Its residual eventually
vanishes. For separated starts use the difference of the two
nonnegative currents $J_z$ from the
[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_proof|strict arrival construction of L15556]],
with the finite path corrections there. For each such current
$\partial J_z=-\delta_z$. Its residual norm is at most
$\sum_x J_z(x)D_X(x)$ for large $X$. Formula (3) with $A=-1$
gives logarithmic average $\ln3/(2\kappa)$ for this upper
bound. Finite corrections eventually contribute nothing.
The triangle inequality and first-norm contraction under
averaging give the matching upper limit.

Finally $\langle R_X,c\rangle=-2$ at every cutoff for any
current in the separated case, since the truncated divergence
pairs to zero with $c$. The
[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse|sparse current of L15556]] gives
$\limsup_X\|R_X\|_1\le2$. Thus its norm tends to two, strictly
below the price under (1).
