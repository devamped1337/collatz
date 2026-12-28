---
name: theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof
desc: |
  Replace one ternary class while keeping the walk maximum,
  reverse the last steps before a spatial cutoff and sum over
  laps at the terminal site. The limiting first-visit product
  gives the phase. Short cycles and long transients are
  separated before taking the limit.
tags: []
sources: []
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]]. All logs are binary except $\ln$.
We prove the local formula with a uniform error in the sum
of absolute differences over sites.

## 1. Corrections and periods

Write
$$
 Q_s(y)=\prod_{\substack{0\le i<s\\ T^i y\ {\rm odd}}}
             \frac{3T^i y}{3T^i y+1},\qquad C_s(y)=-\log Q_s(y).
$$
Then
$$
 s-\theta J_s(y)=\log(y/T^s y)+C_s(y).                         \tag{4}
$$
On a segment of distinct departures $C_s$ is bounded by
an absolute $C_0$. Apply [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] up to the first visit to
one, after which at most two distinct departures remain.
Thus on a lap $0<\lambda_C\le C_0$. There is an odd site
on every cycle, and all sites on it are prime to three
since the image of an odd site and its successive halvings
are units modulo three. Other than on the cycle of one,
all odd sites are at least three. The lap identity gives
$$
 \frac1{\log(10/3)}\le\frac mP<\frac1\theta .
$$
In particular $\delta_C$ is bounded below by an absolute
positive constant on extra cycles, and
$b_C=1-\theta\delta_C/(2\gamma)$ is positive and bounded
away from one there. On the cycle of one $b_C=1,\delta_C=0$.
Splitting the path into an initial segment before cycle
entry, whole laps and a final arc gives, for $y$ in the basin,
$$
                     C_s(y)\le2C_0+\gamma b_Cs.                \tag{5}
$$

Here $-\xi=\gamma a\sqrt N+\theta h/2+O(1)\gg\sqrt N$.
For a start counted at date $p$, (4) requires $C_p(x)\ge-\xi$.
This forces a repeated departure, even without the constraint
on $M_p$, and places the endpoint on a cycle.

## 2. A stopped walk with the terminal site retained

Let $B=\log X$, $L=N^{1/10}$. Start a fair walk $k_i$ at zero
with increments $+1,-1$ corresponding to even and odd steps.
Set
$$
 W_i=B-\gamma i-\theta k_i/2,\qquad
 \sigma=\min\{i:W_i\le L\},\qquad
 \tau=\min\{i:k_i=-1\}.
$$
The decreases of $W$ are $1,1-\theta$. On $\sigma<\tau$
one has $B-L\le\sigma\le\lceil(B-L)/\gamma\rceil\le p$.
Write $p_0(t,H)=\Pr(\sigma=t<\tau,k_t=H)$. At a stopping
cell put $s=p-t$, $W=B-\gamma t-\theta H/2$ and $z=L-W$,
so $0\le z<1$. With $A_w$ the set on the card,
$$
 \frac{\# A_w}X
  =\sum_{t,H}p_0(t,H)2^{-W}
    \sum_{1\le y\le 2^W}
     [T^s y=w,\ H=h+D_s(y),\ M_s(y)\le H]+O_R(N^{-R})            \tag{6}
$$
for every $R>0$ in $\ell^1$ over $w$.

Indeed test all sites against any real function of absolute
value at most one. At a state $(i,k,W_i)$ before stopping
or killing, sum over current integers through $2^{W_i}$ with
weight $2^{-W_i}$. The remaining test keeps
$k=h+D_{p-i}$, $M_{p-i}\le k$ and weights the endpoint.
Even inputs give half the test at $(i+1,k+1,W_i-1)$.
Odd inputs contribute zero if $k=0$. Otherwise their images
are the class $2\bmod 3$ through $2^{W'}+1/2$ for
$W'=W_i+\theta-1$. Dropping a possible final point costs
$O(2^{-W_i})$. The new weight is $3/2$ times the normalized
weight at $W'$. We have
$$
 p-i-1\ge W_i/\gamma-O(1)\ge d=\lfloor W'/2\rfloor
$$
since $k\ge0$. The remaining test at allowance $k-1$ is a
function of $(D_d,M_d,T^d)$, including its endpoint weight.
By [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] replacing three times the class
indicator by one costs $O_R(W_i^{-R})$ for every $R$.
This gives half the test at $(i+1,k-1,W')$. The accumulated
error over $O(N)$ dates is smaller than any prescribed power
by increasing $R$, since $W_i>L$. The coefficients at each
date have total mass at most one. Choosing signs of the final
errors proves (6).

For any contributing $y$ we have
$$
 W=\xi+s-\theta J_s(y),\qquad
 \gamma s=\theta H/2+W-(B-\gamma p).                           \tag{7}
$$
In particular $H\equiv t\bmod 2$ follows from $h\equiv p$
and $H=h+D_s(y)$.

## 3. First crossing of the spatial cutoff

Write $p_q(K)=2^{-q}\binom q{(q+K)/2}$ with zero on
invalid indices. Reflection in $-1$ gives the mass at $K\ge0$
before killing as
$$
 p_q(K)-p_q(K+2)=p_q(K)\frac{2(K+1)}{q+K+2}.
$$
The binomial bound from Stirling and $t\gg N$ give
$$
 Np_0(t,H)\ll \frac{H+1}{\sqrt N}\exp(-cH^2/N)                 \tag{8}
$$
with absolute $c>0$ for large $N$. For partial sums $S_i$
of fair independent choices $1,1-\theta$ let
$\psi(z)=\Pr(S_i>z\text{ for every }i\ge1)$.
Uniformly at the strip and parity of (7) with
$t=N+O(\sqrt N)$ and $H/\sqrt N$ in a compact positive interval,
$$
 Np_0(t,H)=2\sqrt{2/\pi}\frac H{\sqrt N}
                  e^{-H^2/(2N)}\psi(z)+o(1).                 \tag{9}
$$
Reverse the last $d=\lfloor N^{1/5}\rfloor$ steps of the
path. The previous spatial sizes were strictly above $L$
exactly when the reversed sums exceed $z$. Discarding this
requirement beyond $d$ costs $O(e^{-c'd})$ in unscaled
probability even without the endpoint restriction, by the
positive drift and a sum of binomial tails. These last $d$
steps cannot cross the killing boundary from $H$. Given
the reversed word, the earlier path must survive to height
$K=H+O(d)$ at $q=t-d$. The displayed reflection formula
and Stirling give the factor in (9) before $\psi$ uniformly,
including the span two of the lattice. Averaging and using
the same exponential tail gives (9).

In addition
$$
                         \int_0^1\psi(z)\,dz=\gamma.           \tag{10}
$$
Indeed $I=\inf_{i\ge1}S_i$ is integrable by the binomial
tail and $I\le1$. Independence after the first step gives
$\mathbb E I=\gamma+\mathbb E\min(0,I)$, proving (10).

## 4. Control before taking limits

Every $y$ used in (6) satisfies $C_s(y)\ge-\xi$ by (4)
and (7), since $y\le2^W$. It therefore repeats and
$s\gg\sqrt N/b_C$ by (5). For sufficiently small $b_C$,
(7) implies $H\gg\sqrt N/b_C$ too, even after subtracting
the term $a\sqrt N$ from $s$. For each $y$ and periodic
endpoint $w$, the possible $s$ are spaced by $P$ and the
quantity $s-\theta J_s(y)$ increases by $\lambda_C$ per lap.
The strip of width one allows at most $1+1/\lambda_C$ values.
Across the cycle at most
$$
                  P(1+1/\lambda_C)\ll b_C^{-1}
$$
choices occur. Thus by (8) the contribution to $N$ times
the right side of (6) for one $y$ is at most
$$
                 O\big(2^{-L} b_C^{-1} e^{-c''/b_C^2}\big)    \tag{11}
$$
for sufficiently small $b_C$, and $O(2^{-L})$ in general.
Here $y\le2^L$, so all cycles with $b_C$ below a shrinking
cutoff cost uniformly little. The others at a fixed cutoff
are finite in number since $P=\lambda_C/(\gamma b_C)$ is
bounded and a word determines at most one periodic point.

For each remaining cycle retain a finite set of values of
the state at the first minimum of $2^{i/128}T^i y$.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] this removes an arbitrarily small fraction of
the $y\le2^L$ and hence arbitrarily little mass by (11).
The minimum is reached by date $128L$ since $T^i y\ge1$.
For these fixed states in the given basin the first visit
to $w$ is by date $O(L)$. Consequently
$$
 D_s(y)=\delta_C s+O(L),\qquad
 s=\frac{(\theta u/2+\gamma a)\sqrt N}{\gamma b_C}+O(L),
 \qquad H=v_C\sqrt N+O(L).                                    \tag{12}
$$
These follow by separating the initial path and laps in
$H=h+D_s(y)$ and using (7).

On an extra cycle, $s\gg\sqrt N$ and $\delta_C>0$, so the
last full lap dominates every preperiodic maximum for large
$N$. The exact condition $M_s(y)-D_s(y)\le h$ is therefore
$R_C(w)\le h$. On the cycle of one $M_s(y)-D_s(y)=O(L)$.
When $u$ stays away from zero, survival there is automatic,
as is $R_C(w)\le h$. Along any sequence on which $u\to0$,
the contribution of this cycle tends to zero by (8), (12)
and the finite number of choices per $y$ on this cycle.
Its proposed main term also vanishes. These cases suffice
by subsequence extraction for uniformity.

## 5. Integrating the phase

Fix one periodic $w$ and write $\lambda=\lambda_C$. At the
first visit from $y$ write $r=r_w(y)$ and $q=q_w(y)=Q_r(y)$.
For $s=r+jP$ we have
$$
 s-\theta J_s(y)=\log(y/(wq))+j\lambda .                       \tag{13}
$$
On the retained set every integer $j$ that puts (13) in the
strip in (7) is nonnegative for large $N$, since $r=O(L)$
and $-\xi\gg\sqrt N$. Conversely such a $j$ gives $s$ as in
(12), with $0<t=p-s<p$ and the requisite parity. For the
terms where $v_C$ is bounded away from zero we can use (9).

Put $x'=y/2^L$. After factoring out the Gaussian, height
and indicator from (9), the remaining factor in (6) at
scale $N$ is, to an arbitrarily small error,
$$
 2^{-L}\sum_{\substack{y\le2^L\\ y\ {\rm visits}\ w}}
 \sum_{\substack{0\le z<1\\
 z\equiv-\xi-\log x'+\log(wq)\bmod\lambda}}
             2^z\psi(z)[x'\le2^{-z}].                         \tag{14}
$$
The inner sum is bounded for this fixed $w$, so we restored
the omitted $y$ here. The truncation error tends to zero as
the finite set is enlarged after passing to the limit.

By [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] the joint measures of $(x',q)$ in (14) tend
weakly to $dx'\,d\mu_w(q)$, by applying the first-visit law
at every fixed fraction of the cutoff. Take a subsequence
on which $\xi$ converges modulo $\lambda$. The boundaries of
the strip and the countably many jumps of $\psi$ exclude
only countably many $x'$ for each $q$, apart from the null
axes. A tie $x'=2^{-z}$ requires $\xi-\log(wq)\equiv0$
at the limiting phase, a null set of $q$ by atomlessness.
Thus the bounded integrand, with phase as one more coordinate,
passes to the limit by weak convergence.

Substitute $r'=-\log x'$. Then $r'-z\ge0$ and
$r'-z\equiv\xi-\log(wq)\bmod\lambda$. The Jacobian reduces
the integral at each $q$ to
$$
 (\ln2)\int_0^1\psi(z)\,dz
       \sum_{j\ge0}2^{-\{\xi-\log(wq)\}_{\lambda}-j\lambda}.
$$
This gives $H_w(\xi)$ by (10), with continuity by the same
atomlessness. The argument applies on every subsequence.
For small $b_C$ the absolute sum of the proposed terms on
a cycle is $O(d_C b_C^{-2} e^{-c/b_C^2})$, using
$H_w\ll d_C/\lambda_C$ and $v_C\asymp1/b_C$. The densities
sum to at most one. With (11) this proves (2) in $\ell^1$.

## 6. Singularity and strict returns

The mean of $H_w$ over one period follows by integration.
It is bounded below by a positive constant for fixed $w$
since $d_C>0$ by L14158. For a fixed real phase $\zeta$,
write $r_j(q)=wq\,2^{-\zeta-j\lambda}$. Expanding the
geometric series gives
$$
 vH_w(\zeta+\log v)
    =\gamma\ln2\sum_{j\in\mathbb Z}
             \int r_j(q)[r_j(q)\le v]\,d\mu_w(q)
       \qquad(v>0).                                           \tag{15}
$$
The right side is the distribution function of an atomless
measure carried by countably many dilations of the null
product range of L14158. It tends to zero at $v=0$.
Consequently $H_w$ cannot be constant even on an open
interval, since (15) would have positive constant derivative
there. The same argument applies to any finite positive sum
of such functions with fixed phase translations.

For fixed $0<v\le1$ repeat (2) at $vX$ keeping $N,p,h$
unchanged. The log offset changes by the constant $\log v$.
This proves the claimed law of the start position along
phase-convergent subsequences in the interior. The uniform
tail in (2) at $v=1$ suffices for summing the positive
measures, which remain atomless and singular by countable
additivity.

Finally for a strict return of even length $p$ the first
and last departures are even and odd respectively. Write
$x=2y$ and require a weak ballot of length $p-2$ from $y$
ending at height zero at an odd $w$. This is equivalent to
strictness. Apply (2) with cutoff $X/2$, date $p-2$ and
$h=0$. The phase changes by $2\gamma-1=1-\theta$ and the
weight by $1/2$. The cycle of one has $v_C=0$ in this
application. On every other cycle the reverse condition
is $R_C(w)=0$. The running maximum on the two-sided
periodic path increases by one precisely after the odd
departures with $R_C(w)=0$. Its increase over a lap is
$\Delta_C$. This proves (3), including the number of terms.
The $O(N^{-1/2})$ change of $a$ costs $o(1)$ by the uniform
cycle tail and continuity for every fixed cycle.
