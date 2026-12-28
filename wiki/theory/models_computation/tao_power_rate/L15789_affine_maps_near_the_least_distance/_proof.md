---
name: theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_proof
desc: |
  Locate offsets by their own heights. A short distance
  forces some words to use few moves. On a common word,
  read the real and ternary coordinates backwards through
  the intervals of equal counts and parities.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_index|statement]].
We allow $\xi$ bounded by any fixed positive constant
throughout the proof. For $s>0$ put
$$
 \lambda_s=d^2/s,\quad B_s=\lambda_s+\ln d,\quad
 P(s)=\frac{e^{-\lambda_s}}{\sqrt{\pi\lambda_s}},
 \qquad G(s)=\frac{dP(s)}{2\lambda_s}.
$$
Thus $G(n)=\xi$, $\lambda=\lambda_n$, $B=B_n$.
The function $G$ increases from zero to infinity.
Write $L=L(d,r)$.
Taking natural logs gives
$$
 \lambda+\tfrac32\ln\lambda
      =\ln d-\ln(2\sqrt\pi\,\xi).
                                                               \tag{3}
$$
In particular $\lambda\ge(1-o(1))\ln d$. We use
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_index|L15788]]
at integer dates $s$ with
$(\ln d)/10\le\lambda_s\le d^{1/3-\eta/2}$.
All error terms allow the indicated variation of
$\xi,h,b$. Fix $0<a<1$ until the final comparison.
Set $n_\pm=n(1\pm a/\lambda)$. Since $\lambda/n=o(1)$,
$$
 G(n_\pm+O(1))=(e^{\pm a}+o(1))\xi.                          \tag{4}
$$

## 1. Location and the cost remaining at the deadline

Let $b_r$ be the least nonnegative integer with $3^{b_r}r$
integral and set
$$
 N(r)=\max\{\gamma^{-1}\log_2\max(1,|r|),2b_r\}.
$$
By L15788(c), every $r$ with $N(r)\le t=\lfloor n_-\rfloor$
satisfies $L-d-\kappa\le(1+o(1))G(t)<\xi$. With the two
cutoffs we can take the entire grid of step
$3^{-\min(b,\lfloor t/2\rfloor)}$ in the symmetric interval
of radius $2^{\min(h,\gamma t)}$. Its binary log size is
$\min(h,\gamma t)+\theta\min(b,t/2)+O(1)$. For the
unit interval take the same grid in $[0,1)$.

Conversely, consider any $r$ with $L\le d+\kappa+\xi$.
Take $t_0=\lfloor4d^2/\ln d\rfloor$. If $N(r)\ge2t_0$,
the far estimate of L15788(d) gives
$$
 L-d\gg t_0^{1/4}P(t_0)\asymp d^{1/4}(\ln d)^{-3/4},
$$
which diverges. If $4n\le N(r)<2t_0$, then
$s=\lceil N(r)\rceil$ has
$(1/8-o(1))\ln d\le\lambda_s\le\lambda/4$. The edge
estimate of L15788(d) gives
$$
 L-d-\kappa\gg (s/\lambda_s)^{1/4}P(s)
               \asymp\frac{\sqrt d}{\lambda_s}e^{-\lambda_s}.
$$
Divided by $\xi$ the right side dominates
$\sqrt{\lambda/d}\exp(3\lambda/4)$, which also diverges.
Hence $N(r)<4n$, so there are only finitely many candidates.

Group them by the integer $s=\lceil\max(n,N(r))\rceil$.
In this group use the common date $m=s+\lceil C d\rceil$.
The constant $C$ is fixed sufficiently large below.
If $s=\lceil n\rceil$, then $P(s)\ll\xi\lambda/d$.
Otherwise the edge estimate just used gives
$P(s)\ll\xi(\lambda_s/s)^{1/4}\ll\xi\sqrt{\lambda/d}$.
We have $P(m)\sim P(s)$ since
$\lambda_m-\lambda_s=O_C(\lambda^2/d)=o(1)$.
By the one-sided residual estimate in
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof|L15788, proof (14)]],
with fixed large $K$ and then $C$ sufficiently large,
$$
 \begin{split}
 L-L_m&\ge\kappa-O_K(P(m)+m e^{-K B_m}),\\
 L_m-d&\le(1+o(1))\xi.
 \end{split}                                                   \tag{5}
$$
Here $m-N(r)\ge Cd$, $B_m\ge(1/4-o(1))B$ and (3)
allows the exponential error to be $o(\xi)$. Using the
largest deadline for all groups could lose the estimate
$P(m)=o(\xi)$. Since $L_m\ge d$ by the mean of the
signed gap, (5) puts every candidate at or above
$d+\kappa-o(\xi)$. For $r=0$ the error from $d+\kappa$
in L15788(a) is $O(e^{-c\sqrt d})=o(\xi)$ by (3) and
$\lambda\le d^{1/3-\eta}$. This explains the choice
of center without deciding the exact threshold.

## 2. Few active steps on a set of words

Write $V=3^d x+r$. A move changes the adjusted count gap
$D_t$. A hold at gap zero is idle. Let $Q_m$ count moves
and $A_m$ count all nonidle steps through date $m$,
meaning departures at $0\le t<m$. Given the first $t$
low bits of $x$, each next parity is a fixed bit plus
the same fresh bit modulo two, by the odd slopes of
the two prefix branches after division by $2^t$.
Hence a move is decided before the fresh bit, which
chooses the sign fairly on moves. Draw hold bits and
move signs from independent streams. With the hold
stream revealed, $Q_m$ is a bounded stopping time for
the walk $S$ of move signs started at zero, and
$D_m=d+S_{Q_m}$. Continue this walk with unused signs.

Take $q=\lfloor n_+/2\rfloor$. We need
$$
 2\mathbb E(-d-S_q)_+=(1+o(1))G(2q)
                      =(e^a+o(1))\xi.                         \tag{6}
$$
Indeed, for $1\le j\le d$ with $d+j\equiv q\bmod2$,
Stirling's formula gives
$$
 \Pr(S_q=-d-j)=\frac{2(1+o(1))}{\sqrt{2\pi q}}
      e^{-d^2/(2q)-dj/q-j^2/(2q)},
$$
uniformly since $d^4/q^3=O(\lambda^3/d^2)=o(1)$.
On this parity class the sum over positive $j$ of
$j e^{-dj/q}$ is asymptotic to $q^2/(2d^2)$ by a
geometric series. Cutting at $d$ costs a vanishing
fraction. The quadratic term costs a relative
$O(q/d^2)$ by the third geometric moment.
Beyond $d$ the actual contribution is at most
$O((d+q/d)e^{-2d^2/q})$ by integrating the fair
sign bound $\Pr(S_q\le-y)\le e^{-y^2/(2q)}$.
This proves (6).

The event $Q_m\ge q$ is known by sign $q$. On it the
expected contribution of $(-d-S_{Q_m})_+$ is at least
that of $(-d-S_q)_+$, by conditional optional sampling
at $\max(Q_m,q)$ for this convex function. Also
$2\mathbb E(-d-S_{Q_m})_+=L_m-d$ by the mean of the gap.
Subtract (5) from (6) and bound $(-d-S_q)_+$ by $q$.
Then
$$
 \Pr(Q_m<q,\ d+S_q<0)\gg_a \xi/n.                            \tag{7}
$$

By L15788, proof (7), outside probability $e^{-K B_m}$,
$$
 \begin{split}
 |Q_m-A_m/2|&\le H_{Q_m},\qquad
 H_j=C_1\left(d+\sum_{i<j}w(d+S_i)\right),\\
 w(g)&=\begin{cases}
 B_m & |g|\le C_1 B_m,\\
 \sqrt{B_m/|g|} & C_1 B_m<|g|\le C_1d,\\
 0 & \text{otherwise}.
 \end{cases}
 \end{split}                                                   \tag{8}
$$
Here $C_1$ depends on the fixed bounds. To use this
on (7), tilt the first $q$ signs to mean $-\delta=-d/q$.
On $S_q<-d$ the original density relative to this law
is at most
$$
 e^{-\rho d+q\ln\cosh\rho}\le e^{-d^2/(2q)}\ll_a e^{-\lambda},
 \qquad \rho=\operatorname{arctanh}\delta .
$$
The inequality follows by integrating
$\operatorname{arctanh}u\ge u$ from zero to $\delta$.
Continue with tilted signs. After a visit to a level,
the probability of stepping down and never returning
is $\delta$. Indeed the probability of returning from
one below is $(1-\delta)/(1+\delta)$ by solving the
two-boundary walk recurrence and sending the lower
boundary to minus infinity. Thus among the $O(d)$ levels
in (8), each has at most $C_2\delta^{-1}\ln d$ visits
through $q$ except at original cost $O_a(e^{-\lambda}d^{-10})$
on $S_q<-d$, by taking $C_2$ large.

The two failure probabilities are $o(\xi/n)$ by (3)
for large $K$. Since $\sum_g w(g)\ll B^2+\sqrt{Bd}$,
on the retained part of (7),
$$
 H_q\ll d+(B^2+\sqrt{Bd})(n/d)\ln d=o(n/\lambda).
$$
Indeed $B=O(\lambda)$ and $\lambda^3/d\le d^{-3\eta}$.
Each maximal nonempty idle run ends at a move from
zero or at the deadline. Its move index is a visit
to zero, with different indices for different runs.
For the number $k$ of such runs, monotonicity in (8)
therefore gives
$$
 A_m\le2q+2H_q\le n_++o(n/\lambda),\qquad
 k\ll(n/d)\ln d.                                               \tag{9}
$$

## 3. A common base word

For a parity word from $y$ write
$T^t y=3^{J_t(y)}2^{-t}y+U_y(t)$. Here $2^t U_y(t)$
is a nonnegative integer. Each row separately has fair
independent bits, so $\mathbb E U_y(t)=t/4$ by the
recursion for $T$. We can require, through date $m$,
$$
 \begin{split}
 U_x(t),U_V(t)&\le e^{C_3 B},\\
 |J_v(x)-J_u(x)-(v-u)/2|&\le C_3\sqrt{B(v-u)}
                    \quad(0\le u<v\le m).
 \end{split}                                                   \tag{10}
$$
Markov's inequality and the fair sign bound, summed over
all dates and intervals, cost $o(\xi/n)$ for fixed large
$C_3$, since $m\le5n$ for large $d$. We can choose $C_3$
independently of $C$ and take $C$ still larger.

After discarding unused signs, a probability at least
$\exp(-O_a(B))$ of base words witnesses (9) and (10) for
each candidate. Hence one base word in each nonempty
group works for at least this fraction of the group,
by averaging. It suffices to count the candidates it
serves, paying $O_a(B)$ extra bits. Partition them
further by the endpoints of all idle runs. This costs
$O((k+1)\log d)$ bits for given $k$, with $O(\log d)$
more to specify $k$ and $s$. All these costs and the
errors below fit within a constant times
$$
 E=d+(k+1)B+\sqrt{(k+1)n B}=o(n/\lambda).                      \tag{11}
$$
For instance the last term divided by $n/\lambda$ is
$O(\sqrt{\lambda^3(\ln d)/d}+\lambda\sqrt{B/n})$ by (9).
We use $A=A_m$ for the common number of active steps
in a part of this partition.

## 4. Three counts on the common word

Write $b_*=\min(b,\lfloor s/2\rfloor)$ and $r=z/3^{b_*}$
with $z$ integral. Then $|r|\le2^{\gamma s}$ and
$|z|\le2^s$ since $\gamma+\theta/2=1$.

**Both coordinates.** Record the parity of the second
row at each active step, using $A$ bits. At idle steps
its parity is that of the base word. A parity word fixes
its starting residue modulo $2^m$, by determining each
successive bit from the parity and the previous bits.
Thus $V-3^dx=r\bmod 2^m$ is known. This determines $z$
since $2^m>2^{s+1}$.

For the separate counts put $J(t)=J_t(x)$ and
$c_t=t-\theta(J(t)-d)$. On an idle run $[u,v)$ of
length $\ell$, $J_u(V)=J(u)-d$, so
$$
 I_u=T^uV-T^ux
     =2^{-c_u}r+U_V(u)-U_x(u)\in2^\ell\mathbb Z_2.              \tag{12}
$$
The divisibility holds because the next $\ell$ parities
agree. At the deadline (10) gives $c_m\ge\gamma s$
and $J(m)\ge b_*+d$ for $C$ large, since
$\sqrt{Bm}=O(d)$.

**Real coordinate.** Fix the fractional part of $r$.
The possible $I_u$ in (12) differ by elements of
$2^\ell\mathbb Z$. Indeed $2^u$ times any difference
is an integer since $J(u)-d\ge0$ and the shifts differ
by integers. Apply the divisibility in (12).

Work backwards with intervals of length $2^{c_t}$.
At $m$ a bounded number cover all possible $r$. Across
an idle run, one interval at $v$ permits only
$\exp(O(B))$ intervals at $u$. To see this, each
possible center $2^{c_u}I_u$ has uncertainty at most
$2^{c_u}\exp(O(B))$ by (10). The centers are spaced
by at least $2^{c_u+\ell}$ and $c_v\le c_u+\ell$.
This bounds both the number of possible centers per
interval and the number of intervals needed per center.
Across a complementary interval of length $\ell$,
subdivision costs at most
$\gamma\ell+O(1+\sqrt{B\ell})$ bits by (10).
The final intervals at zero have length $3^d$, costing
$O(d)$ more bits each to specify a point of the fixed
fractional part. Summing over at most $k+1$ complementary
intervals by Cauchy-Schwarz gives a log count at most
$\gamma A+O(E)$.

**Denominator coordinate.** Fix $\lfloor r\rfloor$. Read
$z$ modulo $3^{p_t}$ backwards, where
$$
 p_t=\min(b_*,\max(0,b_*+d-J(t))).
$$
We have $p_m=0$ and $p_0=b_*$. The final residue fixes
$r$ given its integer part. A complementary interval of
length $\ell$ costs at most
$\theta(\ell/2+O(\sqrt{B\ell}))$ bits by (10).

On an idle run put $w=3^{p_u}I_u/2^\ell$. This is an
integer. Indeed $2^u3^{p_u}I_u$ is integral by (12), and
(12) removes its binary denominator after division by
$2^\ell$. When $p_u>0$, $p_u=b_*+d-J(u)$ since
$J(u)\ge d$. Multiplying (12) by $2^u3^{p_u}$ gives
$$
 2^v w\equiv z\pmod{3^{p_u}},                                  \tag{13}
$$
also true for $p_u=0$. The known residue at $v$ thus
fixes $w\bmod 3^{p_v}$. With fixed integer part, $I_u$
ranges over an interval of length at most
$2^{-c_u}+2e^{C_3B}\le\exp(O(B))$, since
$-c_u\le-\gamma u+O(\sqrt{Bu})$. Hence there are at most
$$
 1+\exp(O(B))3^{p_u-p_v}2^{-\ell}\le\exp(O(B))
$$
choices for $w$. Here
$\theta(p_u-p_v)-\ell\le-\gamma\ell+O(\sqrt{B\ell})$.
Each choice fixes the next residue by (13).
The total log count at fixed integer part is at most
$\theta A/2+O(E)$.

## 5. Combining the cutoffs

Use the first bound alone, the second with $\theta b$
bits for the fractional part, and the third with
$h+O(1)$ bits for the integer part. Also count the
ambient grid directly. By (9) and (11) the log count
is at most
$$
 \min\{n_+,\ \gamma n_++\theta b,\ h+\theta n_+/2,\
                      h+\theta b\}+o(n/\lambda).
$$
Terms requiring an absent cutoff may be dropped. The
minimum equals $\min(h,\gamma n_+)+\theta\min(b,n_+/2)$.
For $[0,1)$ use the third bound with no integer cost.
In both cases replacing $n_+$ by $n$ costs at most
$a n/\lambda$, as does using $t$ in §1 up to rounding.
Take the uniform limit superior of the absolute error
divided by $n/\lambda$, then let $a$ decrease to zero.
This proves (1) and its unit interval counterpart.

For fixed $\xi>0$, (3) gives $\lambda\sim\ln d$ and
then $\lambda=\ln d-\tfrac32\ln\ln d-\ln(2\sqrt\pi\,\xi)+o(1)$.
With unrestricted offsets, integer offsets or the unit
interval, the error $o(n/\lambda)$ changes this denominator
by $o(1)$. This gives (2).
