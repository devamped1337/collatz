---
name: theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_proof
desc: |
  Sum first visits at one ballot height by integrating
  the killed walk recursion. Recover the phase by adding
  laps. A uniform lower bound for arrivals at outside
  parents gives a contribution per record and per date.
tags: []
sources: []
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_index|L15654]]. All logs are binary except
$\ln$. Write $Q_t(y)=y3^{J_t(y)}/(2^t T^t y)$, the product
of $3z/(3z+1)$ over the odd departures.

## 1. Which sites can contribute

A strict return of length $p$ has an even first and an odd
last departure. Put $x=2y$ and $w=T^{p-2}y$. Equivalently
$M_{p-2}(y)=D_{p-2}(y)=0$ and $w$ is odd. Then
$$
           x2^{g-\gamma p}=2^g(3w/2)Q_{p-2}(y).               \tag{4}
$$
For $p\ge4$ the last departure of this middle word is odd,
so $w\equiv2\bmod3$ and $w\ge5$. The path to this site
avoids one. If its departures were distinct,
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] would give $Q_{p-2}>20/29$, contrary to (4)
and the cutoff. Hence $w$ is on an extra cycle and the
middle word has visited $w$ before its end.

Use $r=r_w(y)$ for the first visit, including date zero,
and $q=Q_r(y)$. Suppress the cycle subscripts on $P,m,
\Delta,\delta,\lambda,b$. Then $p-2=r+\ell P$ with
$\ell\ge1$, and the necessary and sufficient ballot conditions
on this decomposition are
$$
          M_r(y)=0,\qquad -D_r(y)=\ell\Delta,\qquad
          R_C(w)=0.                                           \tag{5}
$$
Indeed a last full lap checks $R_C(w)=0$, and all earlier
laps end at smaller heights since $\Delta>0$. Conversely
these conditions and odd $w$ reconstruct the strict return.
Call the odd $w$ with $R_C(w)=0$ records. By
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 §§1,6]] there are $\Delta\gg P$ records
per extra cycle, and $0<b<1$ is bounded away from one.
Equation (4) now reads
$$
 x2^{g-\gamma p}=k_\ell(q),\qquad
 k_\ell(q)=2^g(3w/2)q\,2^{-\ell\lambda}.                       \tag{6}
$$
The reverse product before the first visit satisfies
$20/29<q\le1$ by L13889. The same estimate on a lap gives
$0<\lambda<\log(29/20)<1$.

## 2. Reciprocal mass at one height

For fixed record $w$ let $\mathcal C_h$ place mass $1/y$
at $Q_r(y)$ for each visitor $y$ with $M_r(y)=0$ and
$D_r(y)=-h$. We claim that
$$
 \sup_{h\ge0}\|\mathcal C_h\|<\infty,\qquad
 \mathcal C_h\ \Longrightarrow\ 2\gamma\ln2\,\mu_w
                             \quad(h\to\infty).               \tag{7}
$$
Here $\mu_w$ is the first-visit product law of [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
We give the argument with the product retained.

Fix a bounded Lipschitz function $\varphi$ on $[0,1]$.
For integer allowance $k\ge0$ put
$$
 \begin{aligned}
 f_k(y)&=[r<\infty,\ M_r(y)\le k,\ k-D_r(y)=h]\,\varphi(Q_r(y)),\\
 F_k(B)&=2^{-B}\sum_{1\le y\le2^B} f_k(y),\\
 e_k(B)&=F_k(B)-\tfrac12 F_{k+1}(B-1)-\tfrac12 F_{k-1}(B+\theta-1).
 \end{aligned}
$$
Use zero on a miss and $F_{-1}=0$. At most one allowance
contributes per start. Thus $\sum_k|e_k(B)|$ is bounded
on bounded intervals and zero below $1-\theta$. It admits
an integrable majorant independent of $h$.

To see this for large $B$, split the inputs by their first
step. The exceptional input $w$ costs $O_\varphi(2^{-B})$.
An odd step changes the product by $O(1/y)$, costing
$O_\varphi((1+B)2^{-B})$ after averaging. The images of odd
inputs are the class $2\bmod3$ through $2^{B'}+1/2$ with
$B'=B+\theta-1$. Discard a possible last point at cost
$O_\varphi(2^{-B})$. To remove the class restriction take
$d=\lfloor B'/2\rfloor$. At most $2^d$ inputs visit $w$
before date $d$, since each site has at most two parents.
Ignore earlier visits and use the first visit at or after $d$,
keeping the full barrier. Drop the first $d$ product factors
in the test. For inputs above $2^{3B'/4}$ every departure
there exceeds $2^{B'/4}$ by the halving bound. Together these
changes cost $O_\varphi((1+B')2^{-B'/4})$ in normalized
first norm, with or without the class restriction. The
modified vector is a function of $(D_d,M_d,T^d)$ of first
norm at most $\|\varphi\|_\infty$. The class estimate
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] therefore gives an additional
$O_{\varphi,A}(B^{-A})$ for every $A$. This proves domination.

Let $k_i$ be the simple symmetric walk from zero, killed at
its first $-1$ at time $\tau$. Iterating the definition of
$e_k$ gives
$$
 F_0(B)=\sum_{i\ge0}\mathbb E\big[
    [i<\tau]e_{k_i}(B-\gamma i-\theta k_i/2)\big].             \tag{8}
$$
The remainder is zero once $B-\gamma i<0$.
The expected number of visits to each $k\ge0$ is two.
Indeed the chance of reaching it before killing is $1/(k+1)$
and after a hit the chance of killing before returning is
$1/(2(k+1))$ by gambler's ruin. For the upward step use
return probability one by sending the upper boundary to
infinity. Translating the integral in $B$ for each term,
the sum of integrals of absolute values is bounded by
$2\int\sum_k |e_k(B)|\,dB$. Hence
$$
           \int\varphi\,d\mathcal C_h
             =2\ln2\int_{\mathbb R}\sum_k e_k(B)\,dB.          \tag{9}
$$
First use $\varphi=1$ and nonnegative integration on the
left of (8), with
$\int_{\log y}^\infty2^{-B}\,dB=1/(y\ln2)$.
This proves the uniform mass bound and justifies the same
calculation for arbitrary $\varphi$.

For fixed $B$ and large $h$ every visitor through $2^B$
contributes once, at $k=h+D_r(y)\ge M_r(y)$, and
$F_0(B)$ tends to zero. Let $A(B)$ be the normalized sum
of $\varphi(Q_r)$ over all visitors through $2^B$.
The limiting integrand on the right of (9) is
$$
                   A(B)-\tfrac12 A(B-1)-\tfrac12 A(B+\theta-1).
$$
Integrate through an upper limit tending to infinity.
Only two boundary integrals remain, with signed lengths
$1/2$ and $-(\theta-1)/2$, and
$A(B)\to\int\varphi\,d\mu_w$ by L14158. Domination proves
(7) for Lipschitz tests, hence for continuous tests by
uniform approximation.

## 3. Adding the laps

Since $x=2y$, the part of $S(g)$ at record $w$ is exactly
$$
 S_w(g)=\frac12\sum_{\ell\ge0}\int
       k_\ell(q)[k_\ell(q)\le1]\,d\mathcal C_{\ell\Delta}(q).  \tag{10}
$$
This follows from (5) and (6). The parity of $p$ is automatic
from the zero excess, and $\ell=0$ is excluded by the
cutoff since $q>20/29$. There is no double counting since
the date and start determine the record and its first visit.
Each series is finite by (7) and geometric decay.

For fixed $w$ and increasing $g$ only indices above
$(g+\log(3w/2)+\log(20/29))/\lambda$ can contribute.
The tail above $(g+\log(3w/2))/\lambda+K$ is $O_w(2^{-K\lambda})$
by (7). For the bounded number of intermediate indices,
replace each measure by its limit in (7). This costs $o(1)$
at fixed $K$, since on any subsequence we can extract
convergent fractional phases and the moving thresholds
are null for the atomless limit. Summing the resulting
geometric series gives
$$
                 S_w(g)=H_w(-g+1-\theta)+o(1).
$$
Indeed the first surviving exponent is the remainder
$\{-g-\log(3wq/2)\}_\lambda$. This proves the finite-list
assertion with mean $\sum_C\Delta_C\gamma d_C/\lambda_C$
by [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652 (1)]]. The nonconstancy even on open
intervals follows from [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 (15)]] applied to
the finite sum with a common phase translation. With no
extra cycles §1 already gives $S(g)=0$.

## 4. A uniform lower bound for arrivals under the barrier

We need a bound uniform in growing cycles. For any fixed
$A,D>0$, integer $t,j$ and $H=t-2j$ with
$H\to\infty$, $H\le A\sqrt t$, and any positive integer $v\le H^D$
prime to three, we have
$$
 \#\{y\ge1:T^t y=v,\ J_t(y)=j,\ M_t(y)=0\}
             \gg_{A,D} \frac{2^t}{3^j}\frac H{t^{3/2}}.         \tag{11}
$$
The cutoff $v2^t/3^j$ contains every such $y$ by the product
identity. Normalize by this cutoff. At remaining duration
$r$ and allowance $k$ the log size is
$$
                     W=\log v+\gamma r+\theta(H-k)/2.
$$
Apply the killed walk recursion of [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 §2]]
for this exact target and count. Stop at $r=s=\lfloor H/4\rfloor$
or at first failure of $\gamma r/2\le W\le r$.
The initial state satisfies these inequalities for large $H$.
For expanded states $r-1\ge\lfloor(W+\theta-1)/2\rfloor$,
so [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] applies. The total error after
multiplication by $t^{3/2}$ is $O_B(H^{-B})$ for every $B$.
Indeed for $r\ge t/2$ the errors cost at most $O_R(t^{1-R})$
before scaling. For $s<r<t/2$ the scaled probability of
reaching $k$ is $O(k+1)$ by reflection, and the expanded
nodes have $k=O_D(r)$ since $H=O(r)$. Thus the remaining
scaled error is $O_R(\sum_{r>s} r^{2-R})$ at arbitrary
large $R$. All discarded terminal contributions are nonnegative.

At $r=s$ retain each integer $n$ with $|s-2n|\le\sqrt s$,
taking $k=H+2n-s$. Then $k\sim H$, $k\equiv t-s\bmod2$
and $W=\log v+s-\theta n=\gamma s+o(s)$.
The killed walk probability at this $k$ without the spatial
restriction is $\gg_A H/t^{3/2}$ by reflection and Stirling.
The restriction costs $o(H/t^{3/2})$. Indeed $i$ steps
earlier in reverse the size is $W+S_i$ with independent
fair decreases $1,1-\theta$ in the unconditioned word.
A violation would require a deviation of at least $c(s+i)$
from the mean of $S_i$. Its probability is $O(e^{-c'(s+i)})$.
For $i\le(t-s)/2$ multiply this by the earlier killed bound
$O((k+i+1)t^{-3/2})$ conditional on the reversed word and
then sum. For larger $i$ the exponential bound alone suffices.

The remaining $s$ steps require $J_s=n$ and terminal site
$v$, with no additional barrier since $k>s$. All such
starts are within $2^W=v2^s/3^n$. The lower bound of
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]] applies uniformly because $|s-2n|\ll\sqrt n$.
Even its size-restricted arrivals give a normalized count
$\gg1/(v\sqrt s)$. There are $\gg\sqrt s$ choices of $n$.
Together these give $\gg_A H/(vt^{3/2})$, absorbing the
error since $v\le H^D$. Undo the normalization to get (11).

## 5. A contribution from each record

We use the parent construction in [[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof|L14207 §3]],
giving the details with the height and cutoff constraints.
For each odd $u$ on the extra cycle choose
$v_u=(2^j u-1)/3$ with $1\le j\le6$, prime to three and
off the cycle. Of the three integral choices one is
divisible by three by the order of two modulo nine, and
at most one lies on the cycle. Each is odd with next odd
site $u$ after $j$ departures. Keep only the $u$ through
$C b^{-60}$, where $C$ is a sufficiently large absolute
constant. Then
$$
                  \sum_{\rm kept}1/v_u\gg\lambda.               \tag{12}
$$
Indeed $v_u\asymp u$ and $\sum_{u\ {\rm odd}}1/u\gg\lambda$
by the lap product. By [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150, elementary bound]]
on one lap, partial summation gives reciprocal tail
$O((Cb^{-60})^{-\eta})$ with $\eta>1/20$. This can be
made a small fraction of $\lambda=\gamma bP$ uniformly.

Fix a record $w$ and write $D_w=(g+\log(3w/2))/b$.
For each retained $u$ use its parent with duration $j$,
the proper arc from $u$ to $w$ of length $d<P$ with $a$
odd departures, and then $\ell$ laps. Choose the integers
$\ell$ by
$$
      g+\log(3w/2)\le(\ell-K)\lambda\le g+\log(3w/2)+1          \tag{13}
$$
with a large fixed positive integer $K$. There are
$\gg1/\lambda$ choices since $\lambda<1$. The prefix
to $v_u$ required for $p-2$ steps ending at zero excess has
length $t$, odd count $n$ and height $H$ given by
$$
 \begin{aligned}
 t&=p-2-j-d-\ell P,\qquad n=(p-2)/2-1-a-\ell m,\\
 H&=t-2n=(2-j)+(2a-d)+\ell\Delta .
 \end{aligned}                                                 \tag{14}
$$
The record property gives $2a-d\ge0$. Since
$\Delta\gg P$, $P=\lambda/(\gamma b)$ and $0<\lambda<1$,
we have $H\asymp D_w$ and $p-t\ll D_w$ for fixed large
$K$. In the lower bound for $H$ we may take
$H\ge c D_w+K-4$ with absolute $c>0$, using $\Delta\ge1$.
Thus $K$ can be chosen once so that $H>6$ exceeds the
threshold for (11) with $A=1,D=62$ and
$v_u\ll C b^{-60}$ satisfies $v_u\le H^{62}$ uniformly.
For the last assertion use $D_w\ge 1/b$ and increase $K$
on the remaining bounded range of $1/b$.

Whenever $p$ is even and $p\ge K_1 D_w^2$ for a sufficiently
large absolute $K_1$, we get $t\ge p/2$, $H\le\sqrt t$
and $n\ge0$. Apply (11) with $j$ there replaced by $n$.
Every prefix counted there followed by these prescribed
steps satisfies the barrier. The first $j\le6$ steps
after the prefix cannot exhaust the allowance, and from
$u$ onward no partial excess exceeds the terminal excess
by the record property. Thus $x=2y$ gives a strict return.

The odd departures of $y$ through the end of the proper arc,
excluding the endpoint, are distinct and greater than one.
The path to the outside parent cannot have repeated, and
its last odd departure off the cycle is $v_u$. Thus by
L13889 and (13),
$$
 \frac{x}{2^{\gamma p-g}}
    =2^g(3w/2)Q_{p-2-\ell P}(y)\,2^{-\ell\lambda}
                       \in(2^{-K-2},1].                       \tag{15}
$$
In particular the prefix cutoff $v_u2^t/3^n$ is at least
$2^{-K-3}2^{\gamma p-g}$ since (11) gives a positive count.
Consequently each choice contributes
$\gg 2^{\gamma p-g} D_w/(p^{3/2}v_u)$ starts.
There is no duplication. At fixed $p$ the site at date
$p-1$ determines $w$. The last odd departure outside its
cycle determines $v_u$, its position, the next odd site $u$
and then $\ell$.

Summing over (13) and using (12), the normalized contribution
of $w$ to that date is
$$
                  \gg D_w p^{-3/2}\qquad(p\ge K_1D_w^2).       \tag{16}
$$
All constants are absolute. Summing over even $p$ between
$K_1 D_w^2$ and $2K_1 D_w^2$ gives $\gg1$. Since
$\Delta\gg P$, summing first over any finite list proves
the uniform lower bound for $S(g)$ and the infinite-list
alternative.

Finally take $g=0$ and keep only cycles with
$\log(2Y_C)/b_C\le c_1\sqrt p$ for a small absolute $c_1$.
Equation (16) then applies to every record on them, all
with the same relative interval by (15). If $o$ is the least
odd site of one such cycle, its distinct records number
$\gg P$ and are at least $o$. At least half of them are
also $\gg P$. Hence their sum of $\log(3w/2)$ is
$\gg P\log(Po)$. The factor at $o$ in the lap product gives
$\lambda\gg1/o$, so $1/b\ll Po$. Substitution into (16)
proves the claimed single-date lower bound.
