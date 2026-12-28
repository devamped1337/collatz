---
name: theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/_proof
desc: |
  Stop before the input interval becomes small,
  keeping first sign and allowance. Reflect the
  prefix, then integrate the overshoot against the
  product law. Control omitted signed masses by a
  second prefix comparison.
tags: []
sources: []
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/_index|L15639]].
We use the first assertion of
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] for the
positive shortcut at real log sizes, and the component
laws specified below. Write $V$ for the component of
one and $J_i$ for the odd count in $i$ steps.

## Records and terminals

On a power of two $P$ is stationary. Every other even
input shrinks by a factor at most $5/6$, since its odd
part is at least three. Let $\nu$ be the first time
$D_i=j+1$. Until this happens follow $2^{j-D_i}T^i x$.
At an even site this represented input stays unchanged.
At an odd site with positive allowance $j-D_i$ it undergoes
one step of $P$. With zero allowance at an odd site it
is already terminal. Thus $A_j(x)=T^{\nu-1}x$ when
$\nu<\infty$. While $M_i\le j$ we always have
$$
                 A_j(x)=A_{j-D_i}(T^i x).
$$
We have $T^i x\le2^{D_i}x$, with a strict factor at
every odd departure larger than one. Escape implies
$T^i x\to\infty$ and gives every strict record. On
any cycle other than the one through one the net excess
per lap is positive. On the cycle of one it is zero.
Consequently an infinite $\nu$ is possible only on
$V$. At the first visit to one at date $b$, the
remaining allowance then satisfies $j-D_b\ge1$,
giving $A_j(x)=2^{j-D_b}$. Conversely a positive
exponent terminal requires this infinite case.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] the law of
the state minimizing $2^{i/128}T^i x$ at the earliest
minimum tends in first norm to a probability on the
fertile heads. Passing to components gives the limiting
masses $d_C$, of sum one. Each component contains a
positive state prime to three, since an odd departure
gives one. All successors of such a state are prime to
three. Its tilted minimum is odd (an even site decreases
on the following step) and minimizes again at date zero.
It is thus a fertile head, of positive limiting mass.

By [[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]] the
product law $\mu_C$ used in the statement exists and
has no atoms, since the Hausdorff gauge there vanishes
at zero. In particular there is no mass at zero. The
products on escaping trajectories are positive. Dominated
convergence away from the countably many phase boundaries
gives continuity of $\Psi_C$. Integrating the exponential
on a period gives mean $d_C$, and the exponential is
bounded above and below by positive constants.

## A local comparison valid at every terminal

Choose $H=N^{1/10}$. Write $h_i$ for a simple
symmetric walk from zero with even steps $+1$ and
odd steps $-1$, and put
$$
     w_i=B-\gamma i-\theta h_i/2,\qquad
     \sigma=\inf\{i:w_i\le H\},\qquad
     \tau=\inf\{i:h_i=-j-1\}.
$$
For $t$ and $h$ let $w=B-\gamma t-\theta h/2$ and
$L=j+1$. Put
$$
   P_t(h)=\Pr(\sigma=t<\tau,h_t=h),\qquad
   Z_t(h)=\mathbf E[h_1[\sigma=t<\tau,h_t=h]].
$$
For each individual terminal $y$, uniformly in
$y$ and $0\le j\le K\sqrt N$, one has
$$
 \frac1X\begin{pmatrix}n_j(y)\\s_j(y)\end{pmatrix}
    =\sum_{t,h}\begin{pmatrix}P_t(h)\\Z_t(h)\end{pmatrix}
       2^{-w}\sum_{1\le r\le2^w}
                      [A_{j+h}(r)=y]+O_A(N^{-A})             \tag{5}
$$
for every fixed $A$. This is a per-site estimate, so
we will use a different argument to sum errors.

To justify (5), start the exact first-step recursion
at allowance $j$. The even branch increases the
allowance by one and the odd branch decreases it by
one, with a possible terminal already produced on
an odd input at zero allowance. For the fixed target
$y$ that last contribution is at most one start.
At each live scale $w_i>H$ erase the trit in the
odd branch as follows. The odd
images are the integers in class two modulo three
through $2^{w_i+\theta-1}+1/2$. Drop the possible
last half unit at exponentially small cost. Their
normalized sum has coefficient $1/2$ against the
new interval weighted by three times the class
indicator. The even branch has coefficient $1/2$
against its full interval at $w_i-1$. At the new scale
$w'$ with $b=\lfloor w'/2\rfloor$, approximate
the terminal test by ignoring any paths killed
through date $b$ relative to that new input. A
kill means a first odd step with zero allowance.
The ignored **successful** paths must visit $y$
before that date, so there are at most
$\sum_{i<b}2^i<2^b$ of them by the two-parent bound,
uniformly in $y$. This bound allows the target to vary with $X$.
For the others, $(D_b,M_b,T^b r)$ determines survival
and the remaining terminal by the allowance rule.
Thus L13856 (1) applies with error smaller than every
fixed inverse power of $H$, including the endpoint
rounding costs. The first-step sign simply changes
the odd coefficient to minus one half. Absolute
coefficient sums never exceed one. There are $O_K(N)$
steps since $h_i\ge-j$ on live paths. This proves
(5).

### Stopped bridge estimates

For $0\le z<1$ put
$$
     \psi(z)=\Pr(\gamma i+\theta h_i/2>z
                                  \text{ for every }i\ge1).
$$
In fact $\int_0^1\psi(z)\,dz=\gamma$. Write $B_i'$
for the partial sums in the definition. The random
variable $I=\inf_{i\ge0}B_i'$ is integrable since the
positive drift and bounded steps give exponentially
small probabilities of $B_i'<0$ and $|B_i'|\le i$.
The infimum over $i\ge1$ has mean $\gamma+\mathbf E I$
by removing the first step. Its negative part with
sign is $I$ and its positive part is at most one.
Taking expectations of the positive part proves the
integral identity.

Only $t\asymp N$, $h\equiv t\bmod2$ and
$z=H-w\in[0,1)$ contribute in (5). Uniformly over
these indices,
$$
          P_t(h)\ll_K L/N,\qquad |Z_t(h)|\ll 1/N.             \tag{6}
$$
If $h=k-j+o(\sqrt N)$ with $v=k/\sqrt N$ in
the indicated compact interval, then
$$
 \begin{split}
      (N/L)P_t(h)&=2\psi(z)W(u,v)+o(1),\\
            N Z_t(h)&=2\psi(z)S(u,v)+o(1).                    \tag{7}
 \end{split}
$$

Here is a verification. The unsigned and signed
surviving masses without the stopping constraint
are, with $p_t(h)=2^{-t}\binom{t}{(t+h)/2}$,
$$
        p_t(h)-p_t(h+2L),\qquad
        \frac ht p_t(h)+\frac{h+2L}t p_t(h+2L)
$$
for $h>-L$. Indeed reflecting the initial segment
through the first visit to $-L$ changes the start to
$-2L$ and reverses the first increment. Unrestricted
bridges have first mean equal to displacement divided
by duration. Subtracting the reflected unsigned mass
therefore adds its signed mass to the signed formula. The difference is $O(L/t)$ since
$\sup_h|p_t(h)-p_t(h+2)|\ll1/t$ by the consecutive
binomial ratio and the Gaussian tail. The signed
bound is $O(1/t)$ by $\sup_h|hp_t(h)|\ll1$.
In the central range $t=N+O_K(\sqrt N)$ Stirling
gives the two claimed scaled terms before the
factor $\psi(z)$. For the difference when $L$
is small, use
$$
 p_t(b)-p_t(b+2)=\frac{2(b+1)}{t+b+2}p_t(b)
              =4(b/\sqrt N)\varphi(b/\sqrt N)/N+o(1/N)
$$
throughout $|b|=O_K(\sqrt N)$ and sum $L$ terms.
The average of this continuous integrand on the
grid is the corresponding integral average up to
$o(1)$ uniformly, also for bounded $L$.

The stopping constraint at $t$ asks that the reverse
partial sums of $\gamma+\theta\Delta h/2$ exceed
$z$ at all positive times through $t$. Truncate
it to the last $b=\lceil C\ln N\rceil$ bits. The
absolute error is $O(N^{-4})$ for large $C$ even
before imposing the endpoint, by the positive drift
and a binomial tail. Given these last bits, impose
the barrier through them deterministically and use
the preceding two formulas on the remaining $t-b$
steps. They give the same bounds (6), and in (7)
the final height exceeds the barrier by much more
than $b$, so the last bits cannot violate survival.
Their height shift of at most $b$ changes the scaled
limits by $o(1)$. Summing their fair probabilities
gives exactly the factor $\psi(z)$ up to $o(1)$.
This proves (6)–(7).

### The clock on a ray or at one

On an escaping component put
$\chi(r)=D_a(r)-D_b(o_C)$ whenever
$T^a r=T^b o_C$. On the basin of one put
$\chi(r)=D_{t_1(r)}(r)$ at the first visit to one.
In both cases the clock is well defined. On escape
the time differences on a common tail are fixed,
and at one an additional lap adds zero excess.
For $k\ge1$ the equation $A_{j+h}(r)=y_k$
requires
$$
                 r\in C,\qquad h=k-j+\chi(r).               \tag{8}
$$
On escape the site immediately before the strict
record has excess $j+h$ from $r$ and $k$ from
$o_C$. At one a power of positive exponent $k$
requires $j+h-D_{t_1(r)}(r)=k$ by the allowance
formula. For each fixed $r$ in the component (8)
suffices once $k$ is large.

This sufficiency and the bound $|\chi(r)|=o(\sqrt N)$
are uniform outside arbitrarily small mass of
$r\le2^H$. Explicitly, take a fixed finite set
of heads capturing all but $\epsilon$ mass in
L13778. Their first tilted minima occur before
$128H+1$ on these inputs. The remaining initial
passage from each chosen head to a common point
with the reference has bounded duration, with
bound depending on the fixed set. For all large
$N$, $k\gg\sqrt N$ exceeds the corresponding
prefix excess maxima and all the reference
offsets by more than $128H$. In (8) the allowance
$j+h=k+\chi(r)$ therefore survives through the
prefix to the common point, and the specified
record follows. Also $|\chi(r)|\le128H+O_\epsilon(1)$.

For each $r$ the unique possible $h$ in (8) permits
at most $1+1/d$ choices of $t$ in the stopping
strip at the required parity. The cost of omitting
the exceptional $r$ in (5) after either scaling
in (7) is $O_K(\epsilon)+o(1)$ by (6), since
$2^{-w}\le 2^{1-H}$. We may now apply (7), remove
the exceptional restriction in its main term and
let $\epsilon$ decrease. It remains to compute
$$
 2^{-H}\sum_{r\le2^H,\ r\in C}
   \sum_{\substack{0\le z<1\\ z\equiv H-B+k-j+\chi(r)\bmod d}}
       2^z\psi(z)[z\le H-\log r].                            \tag{9}
$$
Indeed $z=H-B+\gamma t+\theta h/2$, hence
$z\equiv H-B+h\bmod d$, and for the retained
central indices every lift corresponds to exactly
one positive date $t$.

The elementary phase identity is
$$
          \log r+\chi(r)\equiv\log(Q(o_C) q(r))\pmod d .
$$
For escape use
$Q(r)=2^{a-b}3^{-(J_a(r)-J_b(o_C))}Q(o_C)$,
and at one use $b=0$ with the first visit.
Adding the clock to the logarithm makes the
difference exactly $d$ times the odd-count
difference.

Write $s=B+j-k$, $b=H-\log r$. The limiting
measure of $(b,q(r))$ in (9) is
$(\ln2)2^{-b}\,db\,d\mu_C(q)$ on $b\ge0$,
by subtracting initial segments in L14316.
The phases in (9) are $z=b-a$ with
$a\equiv s-\log(Q(o_C)q)\bmod d$ and $a\ge0$.
In the integral one obtains, per such $a$,
$$
     (\ln2)2^{-a}\int_0^1\psi(z)\,dz
                             =\gamma(\ln2)2^{-a}.
$$
The geometric sum over $a$ gives $\Psi_C(s)/2$.
For justification one may pass to a subsequence
with $s\bmod d$ converging. The integrands are
bounded, and restricting to bounded $b$ loses
arbitrarily little. The condition at $a=0$ has
null limiting boundary by atomlessness of $\mu_C$.
The other endpoints and the countably many jumps
of the decreasing $\psi$ have null boundaries by
the density in $b$. Thus convergence holds for
every such subsequence, also at the original weak
cutoffs. Combining (7) and (9) proves (1).

## Full first-norm version

Let $Y$ satisfy the hypotheses of (3). Define
two finite measures on terminals $y\le Y$ by
giving each such $y$ its respective masses
$$
                 \frac{\sqrt N}{(j+1)X} n_j(y),
                  \qquad \frac{\sqrt N}X s_j(y).              \tag{10}
$$
The second measure is signed. In first norm the
first differs by $o(1)$ from the following law,
and the second obeys the same assertion with
$S$ in place of $W$ throughout the record sums
and the second coefficient below.

* On the component of one and each escaping component
  give terminal $y_k$, $k\ge1$, mass
  $N^{-1/2}W(u,k/\sqrt N)\Psi_C(B+j-k)$.
* On each other cycle component distribute the
  respective amounts
  $$
        d_C\frac{2\Phi(u)-1}u,\qquad d_C\,2\varphi(u)
  $$
  uniformly on its $l_C=2q_C-P_C$ settled record
  sites, using $q_C$ odd departures and period $P_C$.
  Use the continuous interpretation at zero.

Restrict these comparison laws to terminals below
the cutoff, including equality. The conclusion
extends by further restriction to any smaller $Y$,
including arbitrary $\log Y=o(B)$, by first increasing
it to at least $2^{N^{2/3}}$.

### Settled sites of a cycle

At a fixed settled site of a cycle component
$C\ne V$, use (5) again. For each residual $r$
in this component the membership
$[A_{j+h}(r)=y]$ for $j+h\gg\sqrt N$ and on
the retained head set holds exactly on one class
of $h$ modulo $l_C$. The qualification on $j+h$
here means at least a fixed positive multiple of
$\sqrt N$. This follows by reaching the cycle
through the chosen head, with excess and time
$O(H)+O_\epsilon(1)$ before a settled phase,
then advancing through laps. More explicitly, once
the first visit to a new excess level occurs at least
one lap beyond entry, translating that visit by a lap
gives the first visit to the level $l_C$ higher. An
earlier visit to the latter would translate back to
an earlier visit to the former, since the prefix levels
are smaller. The $l_C$ successive record sites in this
lap are distinct by minimality of the period. They
are independent of the entry path, since any two
paths to the cycle join after fixed time offsets
and a fixed shift of excess. Outside this component
the membership is zero.

Restrict first to
$\epsilon'\le(j+h)/\sqrt N\le K'$ with fixed
$0<\epsilon'<K'$. Each $h$ has at most $1+1/d$
lifts. Equation (6) bounds the cost of the
exceptional heads under (10) on this range by
$O_{K'}(\epsilon)+o(1)$. For fixed $r$ and
$v=(j+h)/\sqrt N$, the kernels (7) apply.
Their overshoot factor including the residual
cutoff is the following periodic function of $H-B+h$.
$$
    \sum_{\substack{0\le z<1\\ z\equiv H-B+h\bmod d}}
         2^z\psi(z)[z\le H-\log r].
$$
Its variation on a period is bounded absolutely,
uniformly in $r$. On each congruence class of $h$
the rotation by $l_C$ modulo $d$ is irrational.
Thus its averages converge uniformly to the
period integral divided by $d$, also after
multiplying by the smooth kernels in $v$ and
summing on the mesh. This follows by approximating
the kernels with step functions and using uniform
interval discrepancy against a bounded variation
test. Summing over $r$ gives the common factor
$$
   \frac1d\int_0^1 2^z\psi(z)\, 2^{-H}
                       \#\{r\le2^{H-z}:r\in C\}\,dz
                          \longrightarrow d_C/2.
$$
Each class has proportion $1/l_C$. Thus (7)
gives $d_C/l_C$ times the kernel integrals
over the indicated interval.

The lower omitted range costs $O(\epsilon')+o(1)$
in (10) by (6). For the upper tail use also the
Gaussian decay in (6) when $h/\sqrt N$ is large
and positive. This follows from the same consecutive
binomial ratio and signed bound, retaining a factor
$O_K(\exp(-c h^2/N))$ when $h\ge\sqrt N$.
The reverse truncation costs at most $O(N^{-4})$
per $(t,h)$ and $t\asymp N$. Thus the tail vanishes
as $K'$ tends to infinity. Integrating the two
kernels gives $(2\Phi(u)-1)/u$ and $2\varphi(u)$,
as claimed.

### Exhaustion of the positive and signed measures

For the positive measure in (10), the retained
components of one and escape contribute their
predicted total masses by (1) and irrational
averaging of $\Psi_C(B+j-k)$ over $k$. One first
takes $k/\sqrt N$ in a compact subinterval of
$(0,\infty)$, where $y_k\le2^k o_C\le Y$ for
large $N$. Then expand the interval to exhaust
the kernel integral. Together with the cycle-site
calculation and summability of $d_C$, these lower
bounds reach total mass $(2\Phi(u)-1)/u+o(1)$,
in the sense of a matching lower limit on each
subsequence with $u$ convergent.

For the matching upper bound put
$H'=4\log(2Y)+N^{1/5}$ and use the argument of (5) for the event
$A_j(x)\le Y$ at initial allowance $j$.
Indeed a success killed during a trit comparison
must visit some site through $Y$ in fewer than
$\lfloor w'/2\rfloor$ steps, of total normalized
cost $O(Y2^{-w'/2})$ at scale $w'>H'-1$. The
same proof as (5) therefore bounds the positive
unscaled mass by the probability of survival to
the stop at this larger threshold plus an error
smaller than every inverse power. The stop occurs
no earlier than $n'=\lfloor(B-H')/\gamma-N^{3/4}\rfloor$
except with exponentially small probability by
the fair maximal bound. Since $n'\sim N$, the
survival probability through $n'$ is
$$
       \frac{L}{\sqrt N}
                \left(\frac{2\Phi(u)-1}u+o(1)\right)
$$
by reflection and Stirling. Uniformity as $u\to0$
uses the exact sum over $L$ central binomial atoms
of the correct parity, each asymptotic to
$2\varphi(0)/\sqrt N$ there. This proves exhaustion
of the positive measure.

For the signed measure one needs control on the
omitted labels at the larger normalization. For any
set $\mathcal S$ of labels below $Y$, write
$P_{\mathcal S}=X^{-1}\sum_{y\in\mathcal S}n_j(y)$.
We show
$$
       \frac{\sqrt N}X\sum_{y\in\mathcal S}|s_j(y)|
        \ll_K \left(\frac{\sqrt N}L P_{\mathcal S}\right)^{1/2}
                        +o(1).                               \tag{11}
$$
Indeed take $r=\lfloor B/8\rfloor$ and $m=\lfloor7B/8\rfloor$.
A terminal at most $Y$ produced by a crossing by $m$
requires $x\le2^m Y$ since $T^i x\ge2^{-i}x$. Its
probability is negligible even after scaling. Thus we
may require $M_m<L$ and compute the label from $D_m,T^m x$.

Split off the first $r$ steps using L13856 as in (5).
Now one keeps survival through $m$, initial sign and
the final label jointly. At each split the log cutoff
is between $B-r$ and $B+r$. The maximum, count and site
at half the new log cutoff determine all later triples
and $m-r$ exceeds this comparison duration. All errors
in first norm are smaller than any power of $1/N$.
This gives a fair prefix of length $r$ and a true
continuation from a fresh uniform start at log size
$w_r$, allowing the negligible floor errors.

In this law, given survival of the prefix and $h=h_r$,
the rest depends only on the height. By the reflected
formula in (6) the conditional first mean is
$
 a_r(h)=\frac hr+\frac{2(h+L)}r
          \frac{p_r(h+2L)}{p_r(h)-p_r(h+2L)}.
$
It differs from $h/r$ by at most $(r+1)/(rL)$.
Indeed when the shifted atom is present,
$
 \ln\frac{p_r(h)}{p_r(h+2L)}
   =2\sum_{i=1}^L\operatorname{arctanh}
                 \frac{h+2i-1}{r+1}
   \ge\frac{2L(h+L)}{r+1}.
$
The sum with the factor two vanishes at $h=-L$
and has derivative at least $2L/(r+1)$ up to $h$.
Use $e^z-1\ge z$ for $z\ge0$.
The surviving
prefix has probability $O_K(L/\sqrt N)$, and
$$
      \mathbf E[(L a_r(h))^2[M_r<L]]\ll_K L/\sqrt N.
$$
For the last bound use the Gaussian version of
the difference estimate in (6) at $r\asymp N$
with $-L<h$. Summing by Cauchy–Schwarz on the
selected event gives (11), since the total scaled
absolute mass is at most
$\sqrt N\,(\mathbf E[a_r(h)^2[M_r<L]]\,P_{\mathcal S})^{1/2}+o(1)$. Exhaustion of the
positive mass now bounds the omitted signed
mass, proving the full first-norm assertion.
Finally (3) follows by taking negative parts
and using irrational averaging of the phase on
each escaping component. The component of one
contributes only to even terminals, up to the
vanishing first-norm error.

Finally $S/(uW)=v\coth(uv)-u$ for $u>0$ and $v>0$.
The sign conclusions and the extraction of many
distinct labels in (4) follow as on the card.
