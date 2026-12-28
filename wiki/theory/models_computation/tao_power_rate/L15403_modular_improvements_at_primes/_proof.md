---
name: theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/_proof
desc: |
  A walk ceiling selects candidate prefix classes before
  comparing the two laws. Two nearby moduli then bound
  the mass on which matched records can give different
  improvement decisions.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/_proof

***

We prove the conditional count and record statements of
[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/_index|L15403]]. The [earlier comparison](peaks.md)
has a different prime hypothesis and uses no integer
improvement estimates.

## 1. Prefix scale

Use $V=\log_2 B$, $B=q+1$, $c=1/200$, $\epsilon=1/100000$.
Fix $0<\eta_0<\epsilon/10$, take $1\le k\le\eta_0 V$,
and fix an odd residue $a\bmod 2^k$. By the parity bijection
in [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof|Section 1 of the class proof]]
the first $k$ bits are prescribed. Write
$$
  C_i(x)=2^{2J_i(x)-i},\quad P=\sum_{i<k}C_i(a),\quad
  r=P/C_k(a),\quad Y=B/P,\quad
  E=\min\left(1,\frac{1+\log_2^+r}{\sqrt V}\right),\quad
  S=2^{-k}YE.
$$
Then $1\le P<2^k$ since $C_i\le2^i$, and $r\ge1/2$
since $C_k\le2C_{k-1}$. In particular $S\ge B^{1-2\eta_0}/\sqrt V$.

We use the integer assumptions (I) on the card. Here is
one sufficient condition for them. On a slightly wider
range $k\le\eta_1 V$ with $\eta_0<\eta_1<\epsilon/10$ suppose
there is a uniform relative formula
$$
  N_I(q,a,k)\sim 2^{-k}Y\,d(a,k)
     \operatorname{erf}\left(\frac{h(a,k)}{\sqrt w}\right),
 \qquad
  w=\log_2\left(\frac{B\,3^{J_k(a)}}{2^kP}\right),               \tag{1}
$$
where $d(a,k)\asymp1$, $h(a,k)\asymp1+\log_2^+r$, both
positive and independent of $q$. Indeed $w\asymp V$ and
$\operatorname{erf}(z)=\frac{2}{\sqrt\pi}\int_0^z e^{-t^2}\,dt$
is comparable to $\min(z,1)$ for $z\ge0$. At fixed
$0<\lambda<1/10$, round $(1\pm\lambda)B$ to nearest even
integers $B_\pm=q_\pm+1$. Then $w$ changes by $O(1)$.
By concavity and the value at zero, multiplying the
positive argument of the error function by $1+o(1)$ changes
its value by a factor $1+o(1)$ uniformly. Thus (1) gives
$N_I\asymp S$ and $N_I(q_\pm,a,k)/N_I(q,a,k)=1\pm\lambda+o(1)$.
The extra range covers the lower dilation. This verifies
the sufficiency of (1) without assuming its specific factors
in the rest of the proof.

## 2. Candidate classes in dyadic intervals

For a start $x\ge3$ with first visit to one at $H<\infty$,
put $x_i=T^i x$ and
$$
  b_i=\begin{cases}x_i-1&x_i\text{ odd},\\3x_i&x_i\text{ even},\end{cases}
  \qquad e_i=5/2-C_{i+1}/C_i,\qquad
  F_x(B')=C_H/B'+\sum_{i<H}\frac{2e_i C_i}{B'+b_i}.
$$
Use [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]
at $q,q_-,q_+$. Strict improvement is possible only on
visitors, exactly when $B'$ exceeds the unique root
$\rho(x)$ of $xF_x(\rho(x))=1$, provided $x\le B'-1$.
For an improvement at any of the three moduli,
$$
 \begin{aligned}
 H&<9V,\\
 3\max_{i\le H}x_i\le3x\max_{i\le H} C_i
 &\le x\left(1+\frac32\sum_{i<H} C_i\right)
             \le\rho(x)<B_+ .                                   \tag{2}
 \end{aligned}
$$
Since $T^i x\ge2^{-i}x$, an improving $x>2^k$ has $H>k$
and hence $x<2B_+/(3P)<Y$. Smaller starts also lie
below $Y$ for large $B$.

Write $u=\lfloor\epsilon V/4\rfloor$. Consider intervals
$$
       X<x\le 2X,\qquad X=2^{-j-1}Y,\quad
                        0\le j\le\lfloor V/4\rfloor .
$$
Here $X\gg B^{3/4-\eta_0}$, so $u\le\epsilon\log_2 X$
and $x>2^u$. Any visitor has $H>u$. Among the $2^{u-k}$
refinements of the given class modulo $2^u$ keep only those
satisfying
$$
          \max_{k\le i\le u}(D_i-D_k)\le\log_2 r+j+2.             \tag{3}
$$
By (2) these include every improving start at all three
moduli. Indeed $C_i/C_k<B_+/(3xC_k)\le 2^{j+2}r$.
For equal weights on the refinements the $u-k$ further
bits are fair by the parity bijection. Reflection as in
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof|Section 4 of the class proof]]
bounds the retained proportion by $O((j+1)E)$, since
$u-k\gg V$.

Count integers with weight one and primes with weight
$(\ln p)/2$. In one retained refinement each mass is
$(1+o(1))X/2^u$, uniformly. For primes this follows from
(D) of [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]], discarding higher
powers at cost $O(\sqrt X\ln^2 X)$, negligible even in
one class. In particular the total retained mass in
interval $j$ is $O((j+1)2^{-j}S)$ under either weighting.
A possible change of the endpoints by $O(1)$ throughout
one interval costs only $O(\ln B)$ in total. Beyond the
last interval all starts of the original class cost at
most $O((1+2^{-k}YB^{-1/4})\ln B)=o(S)$, even with a
weight $\ln B$ on each one. Thus outside the first $J$
intervals, either improving mass is
$$
                 O((J+1)2^{-J} S)+o(S).                          \tag{4}
$$
Here $J$ is fixed before $B$ grows. The same estimate
applies to primes with constant weight $(\ln Y)/2$ since
$\ln p\asymp\ln Y$ throughout the displayed intervals.

## 3. Stability on a matched pair

On each retained refinement of the first $J$ intervals
use the joint comparison of L15402 with one row and $K=1$.
Include the requested partition, refined to mesh at most
$X^{1-c/10}$. The total number of pieces per interval
is $O(B^{c/10}+X^{c/10})\le X^{c/5}$ for large $B$.
Widen both requested strips by $\lceil10\log_2 V\rceil$,
still giving widths $o(\sqrt{\log_2 X})$. Wider strips
determine the original ones by trimming.

On this interval normalized prime weights $(\ln p)/2$
differ from uniform prime probabilities by $o(1)$ in total
variation. Couple the normalized records by matching the
minimum of the two probabilities at each record and pairing
the remainders arbitrarily. Match the original masses up to
the smaller total. Lost and failed mass together are
$o_J(S)$ after summing over the retained classes, by
Section 2 and the uniform comparison. On successful pairs
$x,x'$ the start ratio is $1+O(X^{-c/10})$.

If either improves at any of the three moduli, both lie
below $q_-$ for large $B$ by $x<2B_+/(3P)$ for the
improving member and the ratio bound. Both are visitors
with the same $H<9V$, $J_H$ and
$$
             C_*=\max_{i\le H} C_i\ll_J P,
$$
by the matched record and (2). For all real
$(1-2\lambda)B\le B'\le(1+2\lambda)B$ we claim
$$
           xF_x(B')=(1+o_J(1))\,x' F_{x'}(B').                  \tag{5}
$$
For $i<u$ the common prefix gives the same positive-slope
affine map with nonnegative offset, so the two sites have
ratio $1+O(X^{-c/10})$. Hence the same holds for the
denominators $B'+b_i$, including when one subtracts one
at odd sites.

For $u\le i\le H$ write $\theta=\log_2 3$ and
$\gamma=1-\theta/2$. Iterating the shortcut on a visitor gives
$$
 x_i=x\,2^{-\gamma i}C_i^{\theta/2}
              \prod_{\substack{l<i\\x_l\ {\rm odd}}}
                         (1+1/(3x_l)).
$$
The sites before first arrival are distinct. The logarithm
of the product is at most $\sum_{l=1}^{H}1/(3l)$, so both
paths satisfy
$$
       \frac{x_i}B\ll_J V^{1/3}2^{-\gamma i}P^{\theta/2-1}
                                                   =o_J(1).
$$
Thus the later denominators are $(1+o_J(1))B'$ on both
paths. The early denominators are $O(B')$ by (2) for the
improving member and the ratio estimate for its mate.
At the common maximum a summand gives at least a fixed
multiple of $C_*/B'$ since $2e_i$ is one or four, and
the final summand has coefficient one. All terms outside
the widened upper strip cost at most $4(H+1)V^{-10}C_*/B'$
in either sum. The remaining numerators agree term by
term by the scores, bits and final count. This proves (5).

## 4. Removing the two dilations

The logarithmic derivative satisfies
$$
          -\frac{B' F'_x(B')}{F_x(B')}\ge\frac12
                     \qquad(B'\ge\rho(x)).
$$
Indeed it is a positive weighted average of one and
$B'/(B'+b_i)$, and $\rho(x)\ge3\max_{i\le H}x_i$ by
L14438. Write $x$ for the integer and $p$ for the prime
on a successful pair. Improvement of $x$ at $q_-$ gives
$xF_x(B)\le\sqrt{B_-/B}$, which stays below one by a
fixed amount at fixed $\lambda$. By (5) this implies
improvement of $p$ at $q$. Likewise improvement of $p$
at $q$ implies improvement of $x$ at $q_+$. These
implications are automatic if neither member improves at
any of the moduli.

An improving label remains improving at all larger odd
moduli. Thus every mismatch of the two flags at $q$ on
successful pairs uses integer mass from the difference
between the two dilated sets. For any event $F$ in the
requested record, the absolute difference of its two
improving masses at $q$ is at most
$$
 N_I(q_+,a,k)-N_I(q_-,a,k)
                 +O((J+1)2^{-J}S)+o_J(S)
$$
by (4) and the discarded mass in Section 3. Divide by
$N_I(q,a,k)$ and use (I), taking first the upper limit
as $q$ grows, then $J\to\infty$, then $\lambda\downarrow0$.
This proves the relative comparison with logarithmic
weights, including the total masses.

For the first $J$ intervals $\ln p/\ln Y=1+o_J(1)$
uniformly. The two choices of weight there therefore
differ by $o_J(S)$ in total improving mass. Apply (4)
to both weights on the remaining starts and send $J$ to
infinity. This gives the unweighted prime formula as well
as conditional total variation after normalization. For
either child use $P_{k+1}=P+C_k\le3P$. The logarithms
of parent and child scales differ by $O(1)$ while
$\ln Y\asymp V$. Taking ratios proves the relative
comparison of both child proportions.
