---
name: theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/_proof
desc: |
  Retain the lattice correction in the full-period mean.
  Iterate the digit estimate to logarithmically many scales.
  Count surviving paths that reach the stopping strip early
  and use their remaining duration to truncate the loss.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/_proof

***

For [[theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/_index|L15877]] we use the notation of the
statement. Use binary logs except $\ln$. We take the
tilted head estimates and the stopped walk in
[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_proof|L15876, Sections 1–5]] and sharpen the
class comparison for rare stops.

## 1. The two reference calculations

For $1\le x\le X$, integrality and the slope on negative
inputs give
$$
 1\le |T^p(-x)|\le 2^{B-\gamma p+\theta D_p(-x)/2}.
$$
Thus $D_p(-x)\ge-b$, which gives $f_b(K_p(-x))=0$ even
if the barrier has never been crossed.

A complete parity period gives the simple symmetric walk
$h_i=-D_i$ with killing at $-1$. Define
$P_p(h)=2^{-p}\binom p{(p-h)/2}$ with invalid indices
zero, and let $k$ be the least integer strictly above
$b$ of the same parity as $p$. Reflection gives the mass
$P_p(h)-P_p(h+2)$ at each surviving height $h\ge0$.
Summing with weight $(h-b)_+$ telescopes to
$$
 F_p^b=(k-b)P_p(k)+2\sum_{j\ge1}P_p(k+2j).                    \tag{3}
$$
Write $\phi$ for the standard normal density and $v=b/\sqrt p$.
Since $b=A\sqrt N/c+O(1)$ and $p=N-A\sqrt N$,
$v^2=A^2/c^2+o(1)$. Hence $\phi(v)/\sqrt p\asymp1/U$.
Through $h\le\sqrt p\ln p$ Stirling gives, on the
nonnegative lattice in (3),
$$
 P_p(h)=\frac{2}{\sqrt p}\phi(h/\sqrt p)
            \big(1+O((1+\ln^4 p)/p)\big).
$$
Beyond this range the binomial and Gaussian tails cost
$o(1/U)$ since $A=o(\ln N)$. The sum of Gaussian terms
in the main range is $O(\phi(v))$ by monotonicity and
integration, so the relative error above costs $o(1/U)$
in absolute value.

For the sum beginning at $k+2$ the midpoint cells of
width $2/\sqrt p$ begin at $(k+1)/\sqrt p$. Integration
of the second-order Taylor remainder on each cell bounds
the total error by
$$
 O\left(p^{-1}\int_v^\infty|\phi''(u)|\,du\right)
                =O((1+v)\phi(v)/p)=o(1/U).
$$
The resulting doubled integral from $(k+1)/\sqrt p$
equals $2\int_v^\infty\phi-2(k+1-b)\phi(v)/\sqrt p+o(1/U)$.
Adding the first term in (3) leaves
$-2\phi(v)/\sqrt p=-\sqrt{2/\pi}/U+o(1/U)$ as the correction.
This proves the second line of (1). The Gaussian tail is
comparable to $\phi(v)/(1+v)$ by integration, so
$UF_p^b\asymp S$ since $S\to\infty$.

## 2. Comparing only up to the earlier date

Use a fair walk $h_i$ from zero, death time $\tau$ at
$-1$, and put
$$
 L=N^{1/10},\quad w_i=B-\gamma i-\theta h_i/2,\qquad
 \sigma=\min\{i:w_i\le L\}.
$$
Write $\mathcal E=\{\sigma<\tau,\ \sigma\le p\}$ and on
this event set $h=h_\sigma$, $w=w_\sigma$, $s=p-\sigma$.
Then $L-1<w\le L$ and exactly
$$
 h-b=s/c-2w/\theta.                                          \tag{4}
$$
If $p<\sigma$ on a surviving path then $h_p<b$ and the
payoff vanishes.

For $E_Y f=Y^{-1}\sum_{1\le y\le Y}f(y)$ and
$G_{s,h}=(1+h-D_s)[M_s\le h]$ we claim
$$
 L_p^b=\mathbb E\left[\mathbf1_{\mathcal E}
          E_{2^w}f_b(G_{s,h})\right]+o(1/U).                  \tag{5}
$$
The full-period mean has the same representation exactly
with independent fair increments after the stop in place
of the interval average. For the actual starts use the
split in L15876, Section 4, stopping also at $p$.
The payoff vanishes on killing and is $O(N)$.

At an odd branch from date $i$ before stopping put
$w'=w_i+\theta-1$, $r=\lfloor w'/2\rfloor$, and $j=p-i-1$.
If $j<r$, the residual test depends only on the parity
word of length $j$. Every block of $3\cdot2^j$ consecutive
inputs contains that full distribution in each class
modulo three. The incomplete block therefore costs
$O(N2^{-w'/2})$. If $j\ge r$, the triple at $r$ determines
the test. For this case we need more than arbitrary fixed
inverse powers in the class bound.

In [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856, Section 2, following (9)]]
the nonincreasing sequence $a_j=I_{j+1}(j)$ of digit
information satisfies $a_{12v}\ll a_v\ln(2v)/v$ and
$a_j\le1$. For $j$ large iterate down
$v_i=\lfloor j/12^i\rfloor$ through the last $i$ with
$v_i\ge2$. Indeed $a_{v_{i-1}}\le a_{12v_i}$.
Summing $-\ln v_i=-\ln j+i\ln12+O(1)$ and the errors
$O(1+\ln\ln j)$ gives
$$
 a_j\le \exp\left(-\frac{(\ln j)^2}{2\ln12}
                         +O(\ln j\,\ln\ln j)\right).
$$
The digit error there is at most $\sqrt{2a_j}$. Section 3
sums it over odd counts between $r/4$ and $r$, adding
exponentially small errors in $r$. Since $w'\ge L$ and
$w'=O(N)$, even after multiplying by $O(N)$ for the payoff
and $O(N)$ for the number of steps the error is
$O(\exp(-c_0(\ln N)^2))$ for some $c_0>0$. This is
$o(1/U)$, as are all incomplete blocks and half-unit
rounding errors. This proves (5).

## 3. The mass of early stops

We need absolute bounds and a limit,
$$
 U\Pr(\mathcal E)\to\sqrt{2/\pi},\quad
 U\mathbb E[\mathbf1_{\mathcal E}(1+s/S)]\ll1,\quad
 U\Pr(\mathcal E,\ s\ge S)\gg1.                              \tag{6}
$$
For bounded $A$ pass to a convergent subsequence with
limit $a$. Use L15876 (10) in its proof at $u=h/\sqrt N$.
On $\sigma<\tau$ the signed difference $p-\sigma$ equals
$c h-A\sqrt N+O(L+1)$, so the event cuts at $u>a/c$
up to a null boundary. The scaled mass before multiplying
by $\exp(a^2/(2c^2))$ is $\sqrt{2/\pi}\exp(-a^2/(2c^2))$.
For $s\ge S$ use $u>(a+1/(1+a))/c$. The extra exponent
is bounded since $(a+1/(1+a))^2-a^2\le3$. For the first
moment, in the limiting integral change variables to
$q=u^2-(a/c)^2$. The excess $(1+a)(cu-a)$ is bounded by
a constant times $\sqrt q+q$, uniformly in $a\ge0$, and
the scaled density in $q$ is proportional to $e^{-q/2}$.
This makes the bound absolute.

Suppose now $A\to\infty$. Use $n=N-\lceil N^{7/10}\rceil$.
As in L15876, Section 4, off probability
$O(\exp(-c_1N^{1/5}))$ there is no stop before $n$ and
$|h_i-h_n|\le N^{9/20}$ for $n\le i\le N$. This error
is negligible even after scaling by $U(1+N/S)$. Put
$$
 x=A(c h_n/\sqrt N-A).
$$
On these good paths $\mathcal E$ requires $\tau>n$ and
$x\ge-o(1)$. Conversely $\tau>n$ and $x$ above a suitable
vanishing positive cutoff suffice, since then the height
stays positive through $N$ and the stop occurs by $N$.
In fact $|p-\sigma-(c h_n-A\sqrt N)|=O(N^{9/20}+L+1)$
at such stops. Consequently
$$
 s/S=(1+1/A)x+o(1).
$$

The scaled mass $U\Pr(\tau>n,\ x\in dx)$ on $x\ge0$
converges with first moment to
$\sqrt{2/\pi}\,c^{-2}e^{-x/c^2}\,dx$. To see this use
the reflection formula L15876 (11) in its proof. On
bounded intervals of $x$ the height divided by $\sqrt N$
is $(A+x/A)/c$. Stirling gives the unrestricted binomial
mass $(2/\sqrt N)\phi((A+x/A)/c)(1+o(1))$ as
$A^2(N-n)/N=o(1)$. The reflected factor is asymptotic
to $2(A+x/A)/(c\sqrt N)$ and the mesh is $2cA/\sqrt N$.
Multiplying and dividing by this mesh gives the density
above, with negligible mass on any shrinking interval
about zero, including its negative side. On $x\ge0$
the scaled mass per mesh is $O((1+x)e^{-x/c^2})$ since
$$
 P_n(h)\ll n^{-1/2}e^{-h^2/(2n)},\qquad n\le N.
$$
For $h\le n/2$ this bound follows by Stirling and the
quadratic lower bound on the binomial rate function.
Above $n/2$ its strict excess over the quadratic absorbs
the polynomial factor. Thus the tail is integrable with
first moment, allowing replacement of $(1+1/A)x$ by $x$
on compact sets and then exhaustion. This proves (6).
The bounded and divergent cases suffice by subsequences.

## 4. The remaining payoff

For any fixed $C_2$ the part of either mean with
$s\le C_2 L$ costs $o(1/U)$. At each such date the strip
$L-1<w\le L$ admits boundedly many heights and
$h=A\sqrt N/c+O_{C_2}(L+1)$ by (4). Since $\sigma\sim N$
and $\sigma\le N$, reflection and the Gaussian estimate
give mass $O_{C_2}((1+A)N^{-1}e^{-A^2/(2c^2)})$ per date
and height. The exponent perturbation is $o(1)$ as
$A L/\sqrt N=o(1)$. Each payoff is at most $(h-b)_++s$,
so the scaled total cost is $O_{C_2}((1+A)L^2/\sqrt N)$.
The discarded scaled probability also tends to zero.

For $s>C_2 L$, take the first tilted minimum after the
first odd departure as in L15876, Section 2. For every
$y\le2^w$ set $z=Z'(y)$, $h'=h-D_{\ell'}(y)$,
$s'=s-\ell'(y)$. By (4) and $\ell'=O(1+L)$, choosing the
absolute $C_2$ sufficiently large ensures no killing before
$\ell'$, $s'\ge s/2$, and
$$
 s/(2c)\le h-b,\ h'-b\le2s/c
$$
where both quantities satisfy both bounds. The conditional
fair mean is $h-b+O(s^2e^{-c_3s})$ for some $c_3>0$.
Indeed a fluctuation of size at least $s/(4c)$ is needed
for killing or clipping, and otherwise the payoff agrees
with the unrestricted linear one of mean $h-b$. Use a
union bound on the binomial tails. By (6) the error
costs $o(1/U)$. Moving the subtracted $h-b$ into the
interval average costs at most $O(N2^{-L})$.

For the actual payoff we have exactly
$$
 f_b(G_{s,h}(y))-(h-b)=-D_{\ell'}(y)+\Delta_b,\qquad
 \Delta_b=f_b(G_{s',h'}(z))-(h'-b).
$$
On survival $-\Delta_b=\min(D_{s'}(z),h'-b)$, and on
killing it is $h'-b$. Thus $\Delta_b\le\log z$. By
L15876 (5) in its proof, for absolute $a_1,C_4>0$,
$$
 a_1\min(s,R(z))-C_4\log z\le-\Delta_b
                       \le C_4\min(s,1+R(z)).                 \tag{7}
$$
Indeed for the lower bound use $s'\ge s/2$ and the lower
bound on $h'-b$. For the upper bound use the upper bound
on $h'-b$, and that killing at a visiting head requires
$h'<1+R(z)$.

At a fixed miss (7) gives uniform divergence of $\Delta_b$
to $-\infty$. On visiting heads $|\Delta_b|\le1+R(z)$
by the bound on absolute excess and the killing condition.
At each fixed visiting head the path eventually has time
and allowance to reach one without clipping its final score.
Then $\Delta_b=d(z)-[T^s y=2]$ exactly. When the mean
delay is finite, use L15876 (6) in its proof to truncate
heads in this test, then restore the full interval for
the phase average as in its Section 5. That average tends
to $1/2$ for either parity of $s$. When the mean delay
is infinite, use the upper bound $d(z)$ on each retained
visit, divergence on fixed misses, and $\log z$ off the
list. The prefix mean tends to $D_*$ in both cases by
L15876 (7) in its proof. Thus the inner difference tends
uniformly to $\bar d-1/2$, allowing $-\infty$. Equations
(5) and (6) prove the first line of (1).

Finally the logarithmic cost and prefix mean contribute
$O(1)$ after scaling by $U$. For the lower bound retain
the nonnegative term of (7) just on $s\ge S$ and use
the last bound in (6). The per-head lower estimate in
L15876 holds up to $2^{L-1}/C_1$ and its omitted delay
tail costs $O(S2^{-\eta(L-1)})$ by the polynomial head
tail there. For the upper bound use the per-head upper
estimate and $\min(s,R)\le(1+s/S)\min(S,R)$ with (6).
This gives (2). A relative lower bound as in the
statement would imply $W(S)/S\to0$ since $UF_p^b\asymp S$.
A single positive miss would give positive limiting head
mass on misses by L15876, contradicting this conclusion.
