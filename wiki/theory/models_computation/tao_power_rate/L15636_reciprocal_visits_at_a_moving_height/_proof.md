---
name: theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/_proof
desc: |
  Integrate an exact recursion over log size. The occupation
  kernel becomes a first passage probability. On a common
  escaping tail the relevant heights differ by bounded shifts.
tags: []
sources: []
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/_index|L15636]].
Use
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1) for the trit comparison]],
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132 for visitor densities]]
and
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 for component masses]].
The argument integrating the walk is given here for arbitrary
targets. Compare the power case in
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_proof|L13857, sections 3 and 4]].

## A uniform summable error

Use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$. For fixed
$y\ge1$ write $t=t_y(x)$ for the first visit to $y$ from
$x$, starting at date zero and taking $t=\infty$ on a miss.
Use $D_i=2J_i-i$ with $J_i$ the number of odd departures
through date $i-1$, $M_i=\max_{0\le j\le i}D_j$,
$\theta=\log_2 3$ and $\gamma=1-\theta/2$.
For integer $a\ge0$ and initial allowance $r\ge0$ put
$$
 \begin{aligned}
 f_r(x)&=[t<\infty,\ M_t\le r,\ r-D_t=a],\\
 F_r(b)&=2^{-b}\sum_{1\le x\le2^b} f_r(x),\\
 e_r(b)&=F_r(b)-\tfrac12 F_{r+1}(b-1)
                       -\tfrac12 F_{r-1}(b+\theta-1),
 \end{aligned}
$$
where $b$ is real and $f_{-1}=F_{-1}=0$. At most one $r$
contributes per $x$. In particular $\sum_r|e_r(b)|\le2$
and it vanishes for $b<1-\theta$. For large $b$, uniformly
in $a,y$, we have for every $A>0$
$$
            \sum_{r\ge0}|e_r(b)|\ll_A b^{-A}+2^{-b/2}.         \tag{1}
$$

Off $x=y$ the test reduces on even and odd starts to
$f_{r+1}(Tx)$ and $f_{r-1}(Tx)$ respectively. The one
exception costs at most $2\cdot2^{-b}$ in first norm.
The odd images run through the class two modulo three up to
$2^{b'}+1/2$ where $b'=b+\theta-1$. Drop the possible last
point. The remaining normalization is half the normalized
sum through $2^{b'}$ with weight $3[x\equiv2\bmod3]$.
To drop this weight put $k=\lfloor b'/2\rfloor$.
On the new input forget all visits before $k$ but retain
the barrier through $k$. The modified vector of tests is
a function of $(D_k,M_k,T^k x)$ of first norm at most one.
Indeed the first visit from $k$ onward fixes the total excess
and thus the only possible allowance. The maxima on the two
segments decide whether it contributes. The fewer than $2^k$
starts visiting $y$ earlier, by the two-parent bound, cost
$O(2^{-b'/2})$ even after weighting. Apply L13856 (1) to
get (1).

## Integrated occupation

Let $h_i$ be fair simple walk from zero killed at its first
visit $\tau$ to $-1$. Iteration gives
$$
 F_0(b)=\sum_{i\ge0}\mathbb E
  \big[\mathbf 1_{i<\tau}e_{h_i}(b-\gamma i-\theta h_i/2)\big].           \tag{2}
$$
The remainder after $i>b/\gamma$ vanishes since all live
arguments of $F$ are then negative.

Write $G_r(u)$ for the sum of $\Pr(i<\tau,h_i=r)$ over
$i\ge0$ with $\gamma i+\theta r/2\le u$. Reverse a live
path from zero to $r$, append a downward step, translate
and change sign. This gives precisely a walk first reaching
$r+1$ at date $i+1$, with half the original probability.
Thus for finite $u$ and $m=\max(0,1+\lfloor(u-\theta r/2)/\gamma\rfloor)$,
reflection at $r+1$ gives, for unrestricted walk $S$,
$$
 G_r(u)=2\Pr(\max_{j\le m}S_j\ge r+1)
       =2\Pr(S_m\ge r+1)+2\Pr(S_m>r+1).                       \tag{3}
$$
It is bounded by two and has limit two at infinity by the
normal limit of the fair walk. More generally, for
$k\to\infty$, $r=k+O(1)$, $B/k^2\to v\in[0,\infty]$ and
fixed $b$,
$$
 G_r(B-b)\longrightarrow 2\mathcal F(v),\qquad
 \mathcal F(v)=2\Pr(Z\ge\sqrt{\gamma/v}),                     \tag{4}
$$
where $Z$ is standard normal and the endpoint values are
zero and one at zero and infinity. At $v=0$ use the variance
bound when $m=o(k^2)$. The formulas include $B=+\infty$.

For $B\ge0$ define
$$
 C_a(y,B)=\sum_{1\le x\le2^B} f_0(x)/x,\qquad
 I(B)=\sum_{1\le x\le2^B} f_0(x)(1/x-2^{-B}),
$$
with no cutoff and $2^{-B}=0$ at infinity. Integrating
(2) from $-\infty$ to $B$ gives
$$
 I(B)=(\ln2)\int_{\mathbb R}\sum_{r\ge0}
                       G_r(B-b)e_r(b)\,db.                    \tag{5}
$$
Indeed each start enters at $\log_2 x$. The absolute integral
on the right is bounded uniformly by (1) and $0\le G_r\le2$.
This justifies the exchanges even at $+\infty$ and proves
$\sup_{a,y}C_a(y,+\infty)<\infty$. For any $k>0$,
$$
                I(B)\le C_a(y,B)\le I(B+k)/(1-2^{-k}).        \tag{6}
$$

## Fixed targets

Suppose first $y$ is fixed and $a\to\infty$. For each fixed
start visiting $y$, eventually $r=a+D_t(x)$ is admissible
and positive. For fixed $b$, all nonzero coordinates of $e(b)$
thus have $r=a+O_{b,y}(1)$, since the three sums involve
only finitely many starts. With $A(b)$ the normalized count
of visitors through $2^b$, we obtain
$$
 \sum_{r\ge0}e_r(b)\longrightarrow
       A(b)-\tfrac12 A(b-1)-\tfrac12 A(b+\theta-1).            \tag{7}
$$
The missing coordinate $F_0(b-1)$ in the shifted sum
eventually vanishes.

If $B/a^2\to v$, (4) with $k=a$ and the integrable bound
(1) allow passage to the limit in (5). Integrating the right
side of (7) up to $U$ gives
$$
 \tfrac12\int_{U-1}^U A(b)\,db-\tfrac12\int_U^{U+\theta-1} A(b)\,db
          \longrightarrow \gamma d(y),                        \tag{8}
$$
where $d(y)$ is the visitor density in L14132. This uses
only its existence. Apply (6) with $k=a$, for which the
upper cutoff has the same limiting ratio. This gives
$C_a(y,B)\to\ln(4/3)d(y)\mathcal F(v)$. Continuity of
$\mathcal F$ and subsequences in $[0,\infty]$ make the
error uniform in $B$.

## Moving targets

Now let $y$ tend to infinity with arbitrary $a\ge0$ and
$B\in[0,\infty]$. We prove the uniform error by subsequences.
Each component $E$ of paths meeting at possibly different
dates has density $d_E$ given by its mass in L13778. These
densities sum to one. Each is positive, since the least
site on a tail after an odd step is an odd tilted minimum
prime to three. Choose a representative $o_E$ of each
escaping component, with ray $(T^i o_E)_{i\ge0}$.

After passing to a subsequence the components of the
targets are distinct or fixed. In distinct components each
fixed start eventually misses every target. Thus $e(b)$
eventually vanishes at every fixed $b$, and (5) at infinity
gives a limit of zero. The corresponding component masses
also tend to zero. The same argument gives zero on a fixed
periodic component or off the chosen ray in a fixed escaping
component. Every fixed start has a finite orbit or joins
that ray after finitely many steps.

It remains to take $y=T^i o_E$ with $i\to\infty$ on a
fixed escaping ray. Write
$$
       q_y=M_i(o_E)-D_i(o_E),\qquad k=a+D_i(o_E).
$$
On escape, $D_i(o_E)\to+\infty$ because
$T^i o_E\le 2^{D_i(o_E)} o_E$ and the sites are distinct.
For each fixed $x\in E$ the paths agree after fixed
initial segments. At all sufficiently late targets the
first visit from $x$ lies on the common tail and
$$
 D_{t_y(x)}(x)=D_i(o_E)+O_x(1),\qquad
 M_{t_y(x)}(x)-D_{t_y(x)}(x)=q_y.                              \tag{9}
$$
Indeed excesses differ by a fixed constant on the shared
part, which eventually supplies both running maxima.
Consequently the only possible allowance $a+D_{t_y(x)}(x)$
tends to infinity, and it contributes exactly when $a\ge q_y$.

Pass to a subsequence where this last indicator equals a
fixed $\lambda$ and $B/k^2\to v$. At fixed $b$ every nonzero
coordinate in (5) now has $r=k+O_{b,E}(1)$. Equation (7)
holds with $A(b)$ the normalized count of $E$ multiplied
by $\lambda$. Thus (4)–(8) give
$$
       C_a(y,B)\longrightarrow
                 \ln(4/3)\lambda d_E\mathcal F(v).
$$
Using $\max(1,k)$ in the prediction makes it defined even
for the early sites of other rays and has no effect here.
Since every sequence admits these subsequences, the error
tends to zero uniformly in $a,B$.

## Odd sites just before new records

Take $a=0$ and $B=+\infty$. The possible limits at infinity
are zero and $\ln(4/3)d_E$ on escaping components. All occur
even along odd targets. Multiples of three have only their
successive doubles as visitors, including themselves. On an
escaping ray the odd sites $y_j$ just before the first steps
reaching excess $j+1$, $j\ge0$, satisfy $q_{y_j}=0$.
This proves the limit-set assertion.

For clarity the parent interpretation uses the decreasing
map $P$ fixing odd $x$ and sending even $x$ to
$(3x+2^{v_2(x)})/4$. Let $p$ be its terminal and $F(z)=p(2z)$
on terminals. At allowance $h-D_i$ the integer represented
by a shortcut path from $x$ is $2^{h-D_i}T^i x$. A halving
preserves it and an allowed odd step applies $P$. The first
forbidden step departs from the odd terminal. A path with
no forbidden step fixes at a power $2^l$, $l\ge1$, since
nonfixed even representations decrease on odd steps.
Consequently at any odd $y$ in an escaping component
$$
       U(y)=\sum_{p(x)=y}1/x=C_0(y,+\infty).
$$
The visit is necessarily the first since $y$ is nonperiodic.
Also $p(2x)=F(p(x))$ because $P(2x)=2P(x)$ at even $x$.
Splitting off the odd input $y$ and halving the even inputs
gives
$$
 U(y)=1/y+\tfrac12\sum_{z\ {\rm odd},\ F(z)=y}U(z).            \tag{10}
$$
Powers greater than one cannot map to $y$. Each parent lies
in the same escaping component and satisfies $z\ge y/2$.

Starting at $o_E$ with allowance $j$ gives $y_j=p(2^j o_E)$.
Hence $F(y_{j-1})=y_j$ for $j\ge1$. An odd site on the chosen
ray has $q_y=0$ precisely when its departure makes a strict
new record. Thus among parents of $y_j$ only $y_{j-1}$
can have nonzero prediction for $C_0$. If $\mathcal S_j$
denotes the other parents, the uniform limit gives
$\sup_{z\in\mathcal S_j}U(z)\to0$ since $y_j\to\infty$.
But $U(y_j)$ and $U(y_{j-1})$ both tend to $\ln(4/3)d_E$.
Taking their difference with the factors in (10) yields
$\sum_{z\in\mathcal S_j}U(z)\to\ln(4/3)d_E$.
