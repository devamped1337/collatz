---
name: theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_proof
desc: |
  Sum signed sources at a moving site, then over the first N
  dates. A fixed escaping source eventually satisfies the
  duration restrictions and a cyclic one loses its weight.
tags: []
sources: []
created: 2026-12-26T19:31:47Z
updated: 2026-12-26T19:31:47Z
---

# theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_index|the pairing and duration tests of L15575]].
All sums over sites use counting measure on positive odds.

## Transport with a duration

Write $g(x)=v_2(3x+1)$ and
$$
 G_r(x)=\sum_{i<r}g(S^i x),\qquad
 p_r(x)=\prod_{i<r}\frac{3S^i x}{3S^i x+1}
       =\frac{3^r x}{2^{G_r(x)}S^r x}.
$$
Use [[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797, proof (1) to (5) and the positivity argument following (5)]].
It gives $p_r(x)\to p(x)>0$ on escape. On cyclic basins
$p_r(x)\to0$ by the strict loss on each lap.

On masses at $(x,v)$ let $A$ move to $(Sx,v+g(x))$ with
multiplier $p_1(x)$, and let $C$ add a free random gap to $v$
without changing $x$. Start with $\mathcal U_0(x,v)=[v=0]/x$
and put $\mathcal U_t=A^t\mathcal U_0$. By inverse gap
congruences in L13797 (2),
$$
 \mathcal U_t(y,d)=\frac{3^t}{2^d y}N_{t,d}(y),\qquad
 \sum_d\mathcal U_t(y,d)=r_t(y).
$$
Indeed the gaps in inverse order specify successive positive
integral parents precisely when the list satisfies the
congruence. Adding the independent gap $d-j$ costs $2^{j-d}$.
Thus $B_{t,d}(y)=(\mathcal U_t-C\mathcal U_{t-1})(y,d)$.

Define $V_0=\mathcal U_0$ and
$V_t(y,d)=[y>3^{t-1}]B_{t,d}(y)$ for $t\ge1$. With
$\tau_i=AV_i-V_{i+1}-[i=0]C\mathcal U_0$, L13797 (3),(4) give
$$
 \sum_{i,x,v}|\tau_i(x,v)|<\infty,\qquad
 [y\le3^{t-1}]B_{t,d}(y)
   =\sum_{i+r=t-1}(A^r\tau_i)(y,d).                              \tag{5}
$$
To see the index, subtract $C\mathcal U_{t-1}$ from
$\mathcal U_t$ in that expansion and remove $V_t$. Summing
over $d$ gives $a_{t-1}$. In particular a source $\tau_i(x,v)$
at depth $t=i+1+r$ contributes
$$
 \tau_i(x,v)p_r(x)\quad\text{at}\quad
 y=S^r x,\qquad d=v+G_r(x).                                     \tag{6}
$$

## From sources to levels

For each escaping component $E$ and integer $q$ put
$$
 w_{E,q}=\sum_{i,x,v:\ x\in E,\ \ell(x)-i=q}
                    \tau_i(x,v)p(x).
$$
These coefficients are absolutely summable over $E,q$ by (5).
Writing $d_E$ for the relative density of $E$ on the odds,
L13797 (5) and its positivity argument give
$$
 0<\sum_q w_{E,q}
   =c d_E-\sum_{y\in E}\frac{\lim_t R_t(y)}{y(3y+1)}
   \le c d_E.                                                   \tag{7}
$$
For $n=t-1$, each fixed escaping source in (6) eventually
sits at $z_{E,n+q}$. Each cycling source tends to zero in
absolute mass. Truncate the absolutely summable sources and
then remove the truncation to obtain
$$
 \left\|a_n-\sum_{E,q:\ n+q\ge0}w_{E,q}\delta_{z_{E,n+q}}
                   \right\|_1=o(1),                             \tag{8}
$$
where $\delta_y$ is a unit mass. The sites displayed are
distinct. Since the first norm controls the second, the limit
$D$ of [[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
is $\sum_{E,q}w_{E,q}^2$.

Put $J(y)=\lceil\log_3 y\rceil$. The first included increment
has index $J(y)$, so exactly
$$
 r_N(y)=e_N(y)+\sum_{n=0}^{N-1} a_n(y),\qquad
 e_N(y)=r_{\min(N,J(y))}(y)\ll y^{-\log_3 2}.                    \tag{9}
$$
The bound follows from $\max R_t\ll(3/2)^t$ in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(b)]].
In particular $\|e_N\|_2=O(1)$ since $4>3$.

At $y=z_{E,j}$ each source can contribute at most once over
all dates, since returning there would make the orbit cyclic.
For a fixed source in $E$ with $\ell(x)-i=s$ that date is
$n=j-s$ for all sufficiently large $j$. Other components
cannot contribute. Take $j=N-1+q$ with $q$ fixed. The date
belongs to $[0,N-1]$ eventually exactly for $s\ge q$.
Use (5) for domination in (9), and $e_N(z_{E,j})\to0$, to get
$$
 \lim_N r_N(z_{E,N-1+q})=\sum_{s\ge q}w_{E,s}.                   \tag{10}
$$
On the other hand, transport gives
$$
 p(z_{E,j}) r_N(z_{E,j})
   =\sum_{x:\ S^N x=z_{E,j}}\frac{p(x)}x .
$$
As $N$ increases with $j=N-1+q$, these sets increase to
the entire level $q-1$. The tail product $p(z_{E,j})$ tends
to one because $p(z_{E,0})>0$. This proves that (10) equals
$v_{E,q-1}$. Consequently $w_{E,q}=u_{E,q}$ and
$v_{E,q}$ tends to $m_E$ at $-\infty$ and to zero at $+\infty$.
All such level sums are bounded by $\sum_{E,q}|u_{E,q}|$.

## The last increment

We first use a fixed finite $L$. For fixed $x$, the first $r$
shortcut steps contain at least $0.048242(\log_2 r)^2$ even
departures for all sufficiently large $r$, by
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a) at diameter zero]].
The shortcut takes an even input to its half and an odd input
to $(3x+1)/2$. Since $G_r(x)\ge r$ and there are $r$ odd
departures through the $r$ returns,
$$
 G_r(x)-r\ge0.048242(\log_2 r)^2 .
$$
For escaping $x$ use
$S^r x=(3/2)^r2^{-(G_r(x)-r)}x/p_r(x)$.
The strict gap between the constants absorbs every fixed index
shift and fixed multiplier. Thus $z_{E,N-1+q}<U_N$ eventually
for each fixed $E,q$. Insert (8) at $n=N-1$, use (10), and
dominate by $L^k\sum_{E,q}|u_{E,q}|$. This proves the limit
in (1) with either range of sites.

For $G(t)=\int_0^t C_L(s)^k\,ds$ the derivative is nondecreasing.
Use $G(t)-G(s)\le C_L(t)^k(t-s)$ at
$t=v_{E,q-1}$ and $s=v_{E,q}$. The inequality holds also for
negative increments. Telescoping in $q$ gives $G(m_E)-G(0)$,
equal to $m_E^{k+1}/(k+1)$ since $m_E\le c<1$. Sum over $E$.
When the cap is at least every level sum and $k=1$, use
$2t(t-s)=t^2-s^2+(t-s)^2$ instead. This gives the right
side of (2).

## Accumulating the increments

Let $P_N=\sum_{n=0}^{N-1}a_n$ and put
$$
 M_N=\sum_E m_E \sum_{j=0}^{N-1}\delta_{z_{E,j}}.
$$
Summing (8) gives
$$
                       \|P_N-M_N\|_1=o(N).                       \tag{11}
$$
Indeed for fixed $q$ the shifted indices $n+q\ge0$ with
$0\le n<N$ differ from $0,\ldots,N-1$ in at most
$2\min(|q|,N)$ places. After division by $N$ use domination
by $2|u_{E,q}|$. The errors of (8) have mean tending to zero.

For $k\ge2$ we have $|C_1(s)-C_1(t)|^k\le |s-t|$.
Since $C_1(M_N)=M_N$ site by site, (11), (9) and the
triangle inequality give
$$
 \|C_1(r_N)-M_N\|_k
 \le \|e_N\|_k+\|P_N-M_N\|_1^{1/k}=o(N^{1/k}).
$$
The same estimate holds on any subset. On all sites,
$\|M_N\|_k^k=N\sum_E m_E^k$. Removing the first $Y(N)=o(N)$
sites costs $o(N)$ in this sum. For each fixed ray the bound
$Sx+1\le(3/2)(x+1)$ puts at most $O_E(1+(\log N)^2)$ of its
first $N$ sites at or above $U_N$. Divide by $N$ and dominate
by the summable $m_E^k$. This proves the first two limits
in (3).

## Keeping the durations

We compare $F_N$ with $P_N$ on $y>1$. First, a nonzero
$B_{t,d}(y)$ there requires $w\ge1$. A list in the first
term gives $w=x/p_t(x)\ge x$ from its positive odd start $x$.
A list in the second term of duration $j<d$ gives
$$
 w=\frac{2^{d-j}}3\frac{x}{p_{t-1}(x)}.
$$
Here $x\ne1$ since $S1=1$, so even this ratio exceeds one.
This argument removes zero cells before estimating source
contributions. Also $y<(3/2)^t$ implies $y\le3^{t-1}$ for
integer sites, including $t=1$.

At $y=1$ even the sum $\sum_d |B_{t,d}(1)|$ tends to zero.
In (5) each fixed escaping source never visits one and each
cycling source contributes at most $|\tau_i(x,v)|p_r(x)\to0$.
The absolute source sum gives domination. Thus deleting
any cells with $w<1$ costs $o(1)$ in first norm, including
at this site.

In the box in (5) consider the loss from deleting cells with
$y\ge U_t$, $d<t+b(t)$ or $w>H(N)$. At the position in
(6) the ratio is exactly
$$
                w=\frac{2^v x}{3^{i+1}p_r(x)} .
$$
For any fixed escaping source it is bounded. The even
departure estimate used in (1) gives both $y<U_t$ and
$d=v+G_r(x)\ge t+b(t)$ eventually since $t=r+i+1$.
For cycling sources the entire weight tends to zero. By
(5) the first norm lost at depth $t$ is therefore $o(1)$
jointly as $t,N\to\infty$ with $t\le N$. Indeed any finite
selection satisfies these estimates uniformly once both
indices are large, and the absolute source tail bounds the
remaining loss.

Take $t=N$. This bounds $\|B_N^*-a_{N-1}\|_1$ by $o(1)$.
Summing over sites in (8) gives
$$
 \sum_y a_{N-1}(y)
   =\sum_{E,q:\ N-1+q\ge0}u_{E,q}+o(1)
   \longrightarrow\sum_E m_E
$$
by absolute summability and (7). This proves (4a) without
averaging. The multipliers in (1) and (2) are bounded by
$L^k$, so the replacement there has error $o(1)$.

For the elementary cell count suppose $H(N)\ge1$. At any
fixed $t$ the first term with $w\le H(N)$ requires
$x\le H(N)$. Each such start fixes both $y$ and $d$.
In the second term the extra gap
$g=d-j\ge1$ requires $x\le3H(N)2^{-g}$, and $x,g$ fix the
pair. Even counting all positive integer starts before
combining signs gives at most
$H(N)+\sum_{g\ge1}3H(N)2^{-g}=4H(N)$ pairs.

Now use the weaker height restriction $y<(3/2)^t$ in (4).
The bound on the absolute deleted mass still applies.
The total over depths through $N$ is $o(N)$, since each
depth costs at most the absolute source sum and the error
tends to zero jointly. Together with (11) this gives
$$
 \|F_N-P_N\|_1=o(N),\qquad \|F_N-M_N\|_1=o(N).
$$
Apply the clipping inequality used after (11) to complete
(3). For the first moment both $F_N$ and $C_1(F_N)$ have
first-norm error $o(N)$ against $M_N$, by the Lipschitz
bound and $C_1(M_N)=M_N$. The band argument following (11)
works for $M_N$ at power one too, since $\sum_E m_E<\infty$.
This proves the first two limits in (4b).

## The first moment of the row

By (9), (11) and the Lipschitz bound, $C_1(r_N)$ differs
from $C_1(M_N+e_N)$ by $o(N)$ in first norm. Since
$0\le M_N\le c<1$ and $e_N(y)\ll y^{-\log_3 2}$ uniformly,
$C_1(M_N+e_N)=M_N+e_N$ except on a fixed finite set where
the total error is bounded. It remains to sum $e_N$ on $I_N$.

For $1\le j\le N$ let $A_j$ be the odd sites in
$(3^{j-1},3^j]$. On $A_j$, $e_N(y)=R_j(y)/y$.
Its sum there is at most three since one period of $R_j$
has mass $3^j$. For fixed $l\le j$, replacing $R_j$ by
$R_l$ in this sum costs at most
$$
 3\cdot3^{-j}\sum_{y=1}^{3^j}|R_j(y)-R_l(y)|
     =3\|R_j-R_l\|_{L^1(\mathbb Z_3)} .
$$
Use Haar probability on the right. For fixed $l$, the
sequence $[y\ \mathrm{odd}]R_l(y)$ has mean $1/2$ over
its period $2\cdot3^l$, since each residue modulo $3^l$
occurs once among the odd sites there. By partial summation,
$\sum_{y\in A_j}R_l(y)/y$ tends to $\ln(3)/2$ as $j$ grows.
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(b)]]
the first-norm error tends to zero uniformly for $j\ge l$
as $l\to\infty$. Hence the original shell sums also tend
to $\ln(3)/2$.

The band lies below $3^N$. Its upper end gives
$\log_3 U_N+O(1)=N\log_3(3/2)+o(N)$ shells. Either stated
lower cutoff removes at most $O(\log N)$ shells, and partial
shells and the possible site one cost $O(1)$. Averaging the
shell sums gives
$$
 \frac1N\sum_{y\in I_N}e_N(y)\longrightarrow
 \frac{\ln3}2\log_3(3/2)=\frac{\ln(3/2)}2 .
$$
This proves the last limit in (4b). All stated zero tests
now follow from (7) and positivity on every escaping component.

## Counting small sites and retained pairs

Only this step uses
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072 with its stated inputs]].
Let $T$ be the shortcut and $J_h$ its odd count through
$h$ steps. For fixed integer $K$ and fixed $0<s<a$ supplied
there, the pairs $(T^{Km}x,J_{Km}(x))$ from $1\le x\le 2^m$
number at most $2^{sm}$ for all large $m$.

For $Y\ge2$ take $m=\lceil\log_2 Y\rceil$. The entire shortcut
orbit containing any escaping ray is simple in forward time.
Its sites up to $Y$ have distinct images after $Km$ steps.
Thus the number of ray sites up to $Y$ is $O(Y^s)$ uniformly.
With $Y=N^{1/a}$ this is $o(N)$. The contribution removed
from $\|M_N\|_k^k$ is at most $O(Y^s)\sum_E m_E^k$,
including $k=1$. The norm comparisons were uniform on
subsets and the shell estimate included this lower cutoff.
This proves (3) and (4b) with the larger cutoff.

For starts $x\le Z$ with $Z\ge1$ and $l\ge K\lceil\log_2 Z\rceil$,
there are $O(Z^s)$ possible pairs $(S^l x,G_l(x))$. For
large $Z$ the preceding shortcut pair at $K\lceil\log_2 Z\rceil$
determines them. Continue from its site until the remaining
odd departures have occurred and the next odd input is
reached, including any final halvings. For bounded $Z$ count
the starts. On the band in (c), $t>\log_{3/2}Y$ and
$\log H(N)=o(\log N)$, so the condition on $l$ holds for
$l=t,t-1$ and $1\le Z\le3H(N)$ once $N$ is large.
For the single depth $t=N$ this condition holds under
$\log H(N)=o(N)$ alone, regardless of the site.

Each first-term list in (4) starts at $x\le H(N)$ and fixes
a pair $(y,d)=(S^t x,G_t(x))$. In the second term fix the
extra gap $g=d-j\ge1$. Then $x\le 3H(N)2^{-g}$ and
$(y,d)=(S^{t-1}x,G_{t-1}(x)+g)$. Count zero starts when
this bound is less than one. The total number of possible
pairs at one depth is
$$
 O\left(H(N)^s+\sum_{g\ge1}(3H(N)2^{-g})^s\right)=O(H(N)^s).
$$
This proves the asserted bound even before combining signs.
