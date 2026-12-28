---
name: theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_proof
desc: |
  Stop the upper comparison at a width above the cutoff.
  For the lower comparison insist on survival to a fixed
  date, then fit every retained input below the cutoff.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:53:35Z
---

# theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_index|L15870]]
using the trit and valuation estimates of
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
and the component law from
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$.

## 1. Terminal and allowance

For the positive shortcut $T$ count odd departures before
date $i$ by $J_i$. Set $D_i=2J_i-i$ and
$M_i=\max_{0\le t\le i}D_t$. The map $P$ fixes odd
integers and powers of two. At any other even $v$ it
takes the value $(3v+2^{v_2(v)})/4\le5v/6$. Thus its
iterates have an eventual fixed point $p(v)$.

Give $x$ initial allowance $h\ge0$ integral. While
$M_i\le h$ the represented integer is $2^{h-D_i}T^i x$.
A halving preserves it. An odd step at positive remaining
allowance applies $P$ once. Thus
$$
       p(2^h x)=p(2^{h-D_i}T^i x)\quad(M_i\le h).                \tag{4}
$$
At the first departure taking $D$ above $h$, the odd
departure site itself is the terminal. Without a crossing
there are infinitely many affordable odd steps, so the
represented integer eventually fixes at a power of
two greater than one. Every represented
integer is in $C(x)$ because removing its factor
$2^{h-D_i}$ takes it to $T^i x$. This also proves that
$p(2^h x)$ belongs to $C(x)$.

## 2. Transfer

Put $Z_k=(D_k,M_k,T^k x)$. For $1\le k\le w/2$,
$j$ modulo three, and every $H>0$,
$$
 \left\|E_w\big((3[x\equiv j\bmod3]-1)\delta_{Z_k(x)}\big)\right\|_1
       \ll_H k^{-H}+2^{2k-w}.                                  \tag{5}
$$
Use full blocks of length $2^{2k}$ and bound the last
remainder trivially. On translating by $v2^{2k}$ the first
$k$ parities stay fixed and the endpoint increases by
$v2^k3^{J_k}$. This follows by induction, and $J_k$ is
determined by $D_k$. Thus each full block takes the triple
to a function of itself and permutes the input trit.
Apply L13856 (1) on that block at width $2k$. In particular
(5) bounds the change for any function of the triple
of first norm at most one.

Consider the vector $V_h(x)=[p(2^h x)\le2^L]\delta_{C(x)}$.
At positive $h$, even starts in $E_w V_h$ give
$\tfrac12 E_{w-1}V_{h+1}$ and odd starts give
$$
 \tfrac12 E_{w'}\big(3[x\equiv2\bmod3] V_{h-1}(x)\big)
                      +O_{\ell^1}(2^{-w}),\qquad w'=w+\theta-1 .
$$
Indeed the odd images go through $2^{w'}+1/2$ in that
class. At $h=0$ the even term still applies and the odd
term has mass at most $2^{L-w}$. Removing the factor
$3[x\equiv2\bmod3]$ in the first case and dropping
the odd term at zero leaves equal branch weights with
killing at $-1$. The cost of removing the factor will
depend on which test is being transferred.

Let $h_i$ be a fair walk from zero, adding one at an
even step and subtracting one at an odd step. Let
$\tau$ be its first hit of $-1$. At date $i$ the width is
$$
                 w_i=B-\gamma i-\theta h_i/2.                  \tag{6}
$$
The fair weights of all live states at each date sum to
at most one. Hence uniform errors in the recursion sum
over dates. By reflection, writing $b_i(h)=\Pr(h_i=h)$,
$$
 \Pr(\tau>i,\ h_i=h)=b_i(h)-b_i(h+2)\quad(h\ge0).
                                                                  \tag{7}
$$
Summing and using Stirling gives $\Pr(\tau>i)\sim c_0/\sqrt i$.
The mass above $u\ge0$ is one binomial atom at the first
attainable height above $u$. In particular on multiplying
by $\sqrt i$, heights $o(\sqrt i)$ or above a threshold
growing faster than $\sqrt i$ have negligible mass, by
the central binomial estimate and the ratios of successive
atoms.

## 3. Upper bound

Set
$$
 R=\min(g^{2/3},L/2),\qquad k=\lfloor g^{1/4}\rfloor,\qquad
 \sigma=\inf\{i:w_i\le L+R\}.
$$
Here $R/\sqrt g\to\infty$ and $R=o(g)$. Stop at $\sigma$
or killing. On live paths $\sigma$ occurs by
$t_+=\lceil(g-R)/\gamma\rceil$ if killing has not occurred
by then. A live stop by
$t_-=\lfloor(g-R)/\gamma-g^{7/10}\rfloor$ requires height
at least a constant times $g^{7/10}$. Its probability
is exponentially small in $g^{2/5}$ by reflection for
the unrestricted walk and a binomial tail bound. Hence
$$
 \Pr(\tau>t_+)\le\Pr(\sigma<\tau)
       \le\Pr(\tau>t_-)+O(\exp(-c_1g^{2/5}))
       \sim c_0\sqrt{\gamma/g}
$$
with $c_1>0$, and the lower bound has the same asymptotic.

For each trit removal before the stop, at width $w'$,
replace $V_{h-1}$ by $[M_k\le h-1]V_{h-1}$. This is a
function of $Z_k$ by (4). On the discarded part an odd
terminal occurs within $k$ steps and is at least $x/2^k$.
The loss with or without the class weight is therefore
$O(2^{L+k-w'})=O(2^{k-R})$. Including (5), the rounding
costs, and the odd terms at zero, the total error over
$O(g)$ dates is $O_H(g^{-H})$ for every $H$, using (5)
at a sufficiently high power. Bound $V_{h_\sigma}$ above
by $\delta_{C(x)}$. For every collection of components
$\mathcal C$ we obtain
$$
 E_B[p(x)\le2^L,\ C(x)\in\mathcal C]
 \le\mathbb E\big[\,[\sigma<\tau] E_{w_\sigma}[C(x)\in\mathcal C]\big]
                                                  +O_H(g^{-H}). \tag{8}
$$
On this event $w_\sigma>L+R-1$.

## 4. Lower bound

Use the strict cutoff and keep only paths with $M_n=0$,
where $n=\lceil(g+R)/\gamma\rceil$. With $s$ steps left
transfer
$$
 G_{s,h}(x)=[M_s(x)\le h,\ p(2^h x)<2^L]\delta_{C(x)}.
$$
The two branches decrement $s$, and the odd branch at
zero vanishes for $s>0$. When $s\ge k$, the vector is
a function of $Z_k$. A crossing kills it and otherwise
one continues from $T^k x$ with allowance $h-D_k(x)$.

Iterate through $i=n-k$, discarding states whenever the
width falls below $L/4$. Every odd removal now sees at
least $k$ remaining steps at the image, and width at
least $L/4$. The total error from (5) and rounding is
again $O_H(g^{-H})$. A discarded live prefix must reach
a height at least $c_2 L$ with $c_2>0$ by (6), since
$B-\gamma i\ge L-R-O(1)\ge L/2-O(1)$. The probability
of reaching $\lceil c_2L\rceil$ before $-1$ is
$1/(1+\lceil c_2L\rceil)$ by the linear hitting
probability on an interval. This is $o(g^{-1/2})$.

At $i=n-k$ take only $k\le h_i\le R/2$. The remaining
$k$ steps cannot kill any input. Its represented size has
binary logarithm at most
$$
 w_i+h_i=B-\gamma i+\gamma h_i
                 \le L-R+\gamma k+\gamma R/2<L .
$$
Thus the remaining vector is the full $E_{w_i}\delta_{C(x)}$.
By (7) the retained fair mass is asymptotic to
$c_0\sqrt{\gamma/g}$, including the loss for the width
restriction.

## 5. Component limits

By L13778(a),(b) the law of the site at the first
minimum of $2^{i/128}T^i x$ tends in first norm to a
probability whose component masses equal $d_C$. That
site is in $C(x)$. Therefore $E_w\delta_{C(x)}$ tends
to $(d_C)_C$ in first norm uniformly for $w\ge L/4$,
including the negligible rounding of $2^w$. Applying
this to both bounds gives (1) uniformly over component
subsets and for either endpoint. Taking separately the
subsets of positive and negative errors gives first norm.

For $L=aB$ the normalization $\sqrt N$ gives limiting
mass $c_0(1-a)^{-1/2}$ times the component law. Take
differences at fixed endpoints in $(0,1)$ and approximate
$f$ uniformly by step functions on a compact subinterval
there. Its scaled mass is bounded, giving (2). At $L=A$
the corresponding factor is $c_0$. The only even terminals
above $2^A$ have valuation greater than $A$. Their scaled
mass is $O(\sqrt N/A)=o(1)$ by the bounded mean in L13856.
This proves (3). All these bounds apply along every choice
of $b\in[B,B+2\gamma]$ in place of the input width with the
same cutoffs and $\sqrt N$. This gives uniformity on that
interval and proves the averaged assertion.
