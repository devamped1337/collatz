---
name: theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_proof
desc: |
  A tangent to the count exponent prices a prefix ending
  at a record. Count the possible sites at that cut, then
  use strict arrivals and the cycle through one to match
  the bound. Doubling turns the loss rate into a sign test.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_proof

***

For [[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_index|L15858]] we use the two
estimates of [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
at zero slope. For prescribed classes we also use
[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
with its rational Subspace Theorem premise. Logs are binary.

## 1. Counting up to a record

Write $x_i=T^i x$, $D_i=i-\theta J_i(x)$. Induction gives
$$
  2^{D_i}x_i=x+\tfrac13\sum_{\substack{l<i\\x_l\ {\rm odd}}}2^{D_l}.
                                                                  \tag{5}
$$
For $0<p\le1/2$ put
$$
 A=-\log(1-p),\qquad B=-\log(3p(1-p)^{\theta-1}).
$$
Then $0<A\le1$ and $B\ge0$, with $A=1$ and $B=0$
only at $1/2$.
Indeed $p(1-p)^{\theta-1}$ increases up to $1/\theta$.
The tangent to $f$ at $p$ is $A(1-\theta v)+Bv$ at $v$.

Fix $r\le H$, $k=J_r$ and the site $x_r$. The number of
starts with these data and $D_r=\max_{0\le i\le r}D_i$ is
at most
$$
                         2^{A D_r+B k+o(H)} .                   \tag{6}
$$
In inverse order the height after $i$ steps is
$D_r-D_{r-i}\ge0$. Thus the penalty exponent in
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, proof (7)]]
vanishes. Each word has weight
$(3p)^k(1-p)^{r-k}=2^{-A D_r-Bk}$. This proves (6)
uniformly in the data and the tangent parameter.
For bounded $r$ use at most $2^r$ words, so the uniform
$o(r)$ at large $r$ can be replaced by $o(H)$ throughout.

For lower bounds take any positive odd target $y$ prime
to three, duration $r$, and count $k$ with $k/r$ in a
fixed compact subinterval of $(0,p_*)$, where $p_*$
is the positive zero of $f$. We use at least
$2^{r f(k/r)+o(r)}$ arrivals supplied by
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, proof (8)]]
with constant profile and slope zero, uniformly in $y$.
By (5) all starts satisfy $x\le 2^r3^{-k}y$.

To prescribe $x\equiv w\bmod q$ with $q$ odd and
$\log q=o(r)$, use arrivals from $z$ with duration $r-1$,
count $k-1$, and
$$
                  2z\equiv3w+1\pmod{3q}.
$$
This specifies a class prime to three. Apply L14505 (2)
at exponent zero and modulus $3q$, allowing gap bound $r$.
Its range includes the adjusted frequencies since
$p_*<1/\theta$ by $h(1/\theta)<1$. Each such $z$ gives
a distinct positive odd $x=(2z-1)/3$ in the required class,
with $Tx=z$. The cost in the exponent is $o(r)$ since
$f$ is Lipschitz on a slightly enlarged compact interval.
More precisely, for any fixed $\xi>0$ the lower bound in
L14505 gives log count at least
$$
             r f(k/r)-\xi r-\log(3q)-O(1)                       \tag{7}
$$
when $3q\le2^{c_\xi(r-1)}$ for some $c_\xi>0$ and large
$r$. We use no strictness at the added step.

## 2. The two rates

For either event in (1) positivity and $Tz\le2z$ on
odd inputs imply
$$
             1\le x_H\le 2^{2J_H-H}x\le 2^{L-a}.
$$
This excludes $L<a$. First suppose $L\ge D$ and choose
$p=j/H$. If $D_i$ reaches $L$ by date $H$, take the
first such $r$. Then $L\le D_r\le L+1$ and (5) gives
$x_r\le1+H/3$. With $k=J_r\le j$, (6) gives a log count
at most $A L+Bj+o(H)$. Here and below there are only
$(H+1)^2$ possible date and count pairs. The desired
bound follows from
$$
 L-H(1-h(p))= A L+Bj+(1-A)(L-D).                               \tag{8}
$$

Otherwise take a maximum date $r$ of $D_i$ through $H$.
Now $D_r\ge D_H\ge D$ and $D_r<L$. There are at most
$2^{L-D_r}+H/3$ possible sites by (5). Summing (6)
therefore gives log count at most
$$
            L-(1-A)D_r+B k+o(H)\le L-(1-A)D+Bj+o(H).
$$
For equality take all odd $y\le2^{L-D}$ prime to three.
There are $\gg 2^{L-D}$ such targets, including the
target $1$ at equality. The families in Section 1 at duration $H$
and count $j$ are disjoint and their starts are at most
$X$. This gives the matching lower bound for the exact
count and hence also the inequality event.

Suppose next that $a\le L\le D$. The first $r$ reaching
$L$ exists since $D_H\ge D$. Again $x_r\le1+H/3$.
The remaining odd count is at most $j-k$, so
$$
  1\le x_H\le2^{2(j-k)-(H-r)}x_r,\qquad
  r-2k\ge a-O(\log H),\qquad k\le k_*+O(\log H).               \tag{9}
$$
The last inequality uses $D_r\le L+1$. If $k_*/H$ is
bounded below by a positive constant, use $p=k_*/r_*$
in (6). This parameter stays in a compact subset of
$(0,1/2)$ since $k_*\le j$ and $a$ is bounded below by
a positive multiple of $H$. We obtain
$$
             \log C\le A L+B k_*+o(H)=r_* f(p)+o(H).
$$
For the reverse inequality choose $k=\lfloor k_*\rfloor$
and $r=a+2k$ for the construction in Section 1 with
$y=1$. These starts satisfy $x\le2^{r-\theta k}\le X$.
The last $H-r=2(j-k)$ steps add exactly $j-k$ odds on
the cycle $1,2$. Rounding changes the exponent by $O(1)$.
In both ranges the construction in a class applies when
$L\ge a+\epsilon H$ since the duration is then comparable
to $H$ and the frequency stays bounded away from zero.

Along any sequence with $k_*/H\to0$, (9) and (6) at
each fixed small $p>0$ give $\log C\le A H+o(H)$.
Let $p$ decrease to zero. Also $r_* f(k_*/r_*)=o(H)$.
The unrestricted start $2^a$ halves to one in $a$ steps
and has exactly $j$ odd departures by $H$. These two
cases cover every subsequence after further extraction,
which proves uniformity down to $L=a$.

## 3. First visits

For $t=\tau\le H$ the date $t$ is a record since (5)
gives $2^{D_t}\ge2^{D_i}x_i$ for $i\le t$. Also
$$
  D_t=\log x+\sum_{\substack{i<t\\x_i\ {\rm odd}}}
                     \log(1+1/(3x_i))\le L+O(\log H)
$$
by multiplying the step factors and summing reciprocals
of distinct positive integers. At $L\ge D+\epsilon H$,
(6) at $t$ with $p=j/H$ thus saves $(1-A)(L-D)$ up to
$o(H)$ in (8). This is a positive linear saving.

For $a+\epsilon H\le L\le D$ use $p=k_*/r_*$, so $B$
is bounded below by a positive constant. If
$t<r_*-\delta H$, the cycle after $t$ uses at least
$(H-t)/2$ odd departures, so
$J_t\le j-(H-t)/2<k_*-\delta H/2$. Applying (6)
at $t$ gives another linear saving. At the first record
$r$ reaching $L$, the same comparison with (1) excludes
$k<k_*-\eta H$ outside a set of exponentially small
conditional probability for every fixed $\eta>0$.
On the remainder,
$$
                |r-r_*|\le\theta\eta H+O(\log H)
$$
by (9) and $D_r=L+O(1)$.

Put $s=\min(\tau,H)$. If $s>r$, let $w$ count odd
departures on $[r,s)$. Positivity at $s$ gives
$2w\ge s-r-O(\log H)$. Every odd site there is at least
three and has multiplier at most $5/3$ in place of two.
Positivity at $H$ now gives
$$
 \begin{aligned}
  \log(6/5)\,w
    &\le 2(j-k)-(H-r)+O(\log H)\\
    &=(2-\theta)(k_*-k)+O(\log H).
 \end{aligned}
$$
Thus $s-r\le O(\eta H)+O(\log H)$. Take $\eta$ small
enough for the required tolerance. When $D-L\ge\epsilon H$
the gap $H-r_*=2(D-L)/(2-\theta)$ is linear. Applying
the truncated result with a smaller tolerance than this
gap divided by $H$ excludes $\tau>H$ as well. All the
upper counts are unrestricted, so the same savings hold
against the lower bounds in each allowed class.

## 4. Losses

Before an odd departure at $x_i$ with $J_i=k$ one has
$U^k(x)=2^{i-k}x_i$. Indeed $U$ commutes with doubling,
so each intervening halving can be restored as one more
factor of two. This follows by induction from removing
the initial powers of two. Consequently $(2/3)^k U^k(x)$
equals $2^{D_i}x_i$ there. It increases by $2^{D_i}/3$
at that odd step, by (5), and starts at $x$.

For each loss let $i$ be the unique crossing departure.
Then $J_i<m$, $2^{D_i}x_i\le X_b$ and
$i\le\log X_b+\theta J_i<n+1$. At a maximum date $r$
of $D$ through $i$, every increment from $r$ to the
crossing inclusive is at most $2^{D_r}/3$. Hence
$$
 X_b 2^{-D_r}-(n+1)\le x_r\le X_b 2^{-D_r},
 \qquad D_r\le\log X_b .
$$
Thus only polynomially many data $(r,J_r,x_r)$ occur.
Use (6) with $H=n$, $p=m/n$, and $J_r\le m$ to get
$$
              \log L_b\le A\log X_b+Bm+o(n)=n f(p)+o(n).
$$

Choose $(l,d)$ according to the table and set
$r=n-l$, $k=m-d$.
$$
 \begin{array}{c|c|c}
 \rho &(l,d)& X_b3^k/2^r\\ \hline
 [1,9/8) &(5,3)&32\rho/27\\
 [9/8,3/2)&(3,2)&8\rho/9\\
 [3/2,2)&(1,1)&2\rho/3
 \end{array}
$$
Each quotient lies in $[1,4/3)$. Every arrival at one
with these counts therefore crosses at this departure.
Since $k<m$ it is a loss. Section 1 gives the matching
log count $n f(p)+o(n)$, including in any one prescribed
class under the indicated hypothesis. This proves (3)
for any nonempty selection by using the unrestricted
upper bound. The total before removing starts has log
$\log X_b+o(n)$ even in the selection, by counting
one progression and using $\log q=o(n)$. This gives
the stated proportion.

## 5. Signs

By doubling, even losses at $b$ correspond bijectively
to all losses at $b-1$ under the doubling rule on classes.
Thus $L_b\ge L_{b-1}$ and
$$
       \Phi_b=2L_{b-1}-L_b+E_b,\qquad |E_b|\le |S_b|.
$$
Indeed $E_b$ is the initial odd minus even count through
$X_b$ in the selection, whose terms alternate on each
odd-modulus progression. Take $q=1$ without restrictions.

By (3) the mean of the nonnegative log increments on
$b_0<b\le b_1$ tends to $\bar A$, since the log counts
at the ends are $m F(u)+o(m)$ and $m F(v)+o(m)$.
As $F'(w)=\log(1+1/w)$ we have $0<\bar A<1$.
At most a fraction $\bar A/(1-\delta)+o(1)$ of the
increments exceed $1-\delta$. The rest satisfy (4)
because $F(u)>0$ makes $q=o(L_{b_0})$. Now let $\delta$
decrease to zero. A failed run of length at least a
fixed positive multiple of $m$ along a subsequence
would contain a fixed nondegenerate subinterval in the
scaled coordinate $b/m$ along a further subsequence.
Applying (4) on that interval is a contradiction.

Finally fix $u,v,\delta$. For $q\le2^{cm}$ the lower
estimate (7) at $b_0$ gives log count at least
$m(F(u)-(1+u)\xi-c)-O(1)$ for $\xi>0$ fixed and $c$
sufficiently small. The unrestricted upper bound at
$b_1$ still applies. First choose $\xi$ and then $c$
so that $(1+u)\xi+c<(v-u)(1-\delta-\bar A)$ and
$(1+u)\xi+2c<F(u)$. The mean increment stays strictly
below $1-\delta$ by a fixed amount, and $q=o(L_{b_0})$
still holds. This proves the last assertion.
