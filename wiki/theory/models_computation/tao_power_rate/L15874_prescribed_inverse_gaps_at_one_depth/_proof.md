---
name: theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_proof
desc: |
  Resolve the signed first-visit source by date and height.
  Condition on the prescribed parity prefix by comparing a
  single ternary class. Sum a reflected kernel over complete
  laps before integrating against the source.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_proof

Use the [[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_index|statement and input roles]]
and write $\alpha=\theta/(2\gamma)$. The estimate for first
visits comes first. In the last two sections we remove the
filter by using the same signed measure at all lap counts.

## 1. The first-visit source with a product

Before the first visit to an odd target all odd departures
are distinct and greater than one. Repetition would trap
the path before the visit, and one can visit no other odd
target from one. Thus L13889 gives $20/29\le W_t(x)\le1$
at a first visit and in the limit on escape. Composition
gives at such a visit to $y$
$$
 W_t(x)=\frac{3^{J_t}x}{2^t y},\qquad
 \gamma t=\log x-\log y+\theta D_t/2-\log W_t(x).             \tag{6}
$$
Put
$$
 \begin{aligned}
 F_{r,t}(s)&=2^{-s}\sum_{\substack{x\le2^s,\,t_y(x)=t\\
                              M_t=D_t=r}} W_t(x)^e,\\
 E_{r,t}(s)&=F_{r,t}(s)-\tfrac12 F_{r+1,t-1}(s-1)
                         -\tfrac12 F_{r-1,t-1}(s+\theta-1)
 \end{aligned}
$$
with zero for negative indices in $F$. For $r,t\ge0$,
$$
 \sum_{r,t}|E_{r,t}(s)|\ll_A (1+|s|)^{-A}                    \tag{7}
$$
for every $A>0$, uniformly in the odd target. It vanishes
for $s<1-\theta$. Each input contributes at most one
coordinate in each count, giving boundedness. For large
$s$ the even branch cancels. The odd images are the class
two modulo three through $2^{s+\theta-1}+1/2$. Correcting
for the initial target, deleting a possible last point,
and ignoring the first product factor costs
$O((1+s)2^{-s})$, since the factor differs from one by
$O(1/x)$.

At log width $s'=s+\theta-1$ ignore visits before
$l=\lfloor s'/2\rfloor$ and drop all product factors
before $l$. Fewer than $2^l$ inputs have such early visits
by the two-parent bound. Inputs through $2^{3s'/4}$ have
mass $O(2^{-s'/4})$, and on larger inputs every site before
$l$ exceeds $2^{s'/4}$, so the cost of dropping factors is
$O((1+s')2^{-s'/4})$ in all. Retaining the maximum, the
modified weighted label depends only on $(D_l,M_l,T^l)$.
L13856 (1) then gives (7).

Let $K_i(h,r)$ be the killed fair walk mass from $h$ at
$r$ at date $i$, zero at negative dates, killing at $-1$.
Iterating the recursion for $F$ and integrating in the log
cutoff, as in
[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_proof|L15869, Section 2]],
gives
$$
 A_e(h,m,y)=(\ln2)\int_{\mathbb R}
                   \sum_{r,t\ge0}K_{m-t}(h,r)E_{r,t}(s)\,ds . \tag{8}
$$
Indeed each translated integral has the same value and
$(\ln2)\int_{\log x}^\infty 2^{-s}ds=1/x$. By (6), each
nonzero source coordinate has $r\equiv t\bmod2$ and
$$
                 m-t=V-\alpha(r-h)+O(1+|s|).                 \tag{9}
$$
This includes coordinates shifted by one step in $E$,
since those shifts change (6) by bounded terms.

## 2. Small heights and the span of the walk

For $p_i$ the unrestricted mass from zero, reflection gives
$K_i(h,r)=p_i(r-h)-p_i(r+h+2)$. For $i\ge1$,
$$
 K_i(h,r)\ll i^{-1/2}\min(1,(h+1)/\sqrt i)
                        e^{-c_0(r-h)^2/i}                     \tag{10}
$$
with absolute $c_0>0$. Without the minimum this follows
from the binomial bound. For $h<\sqrt i$ telescope in
steps of two, using
$|p_i(k)-p_i(k+2)|\ll i^{-1}\exp(-c_1 k^2/i)$ from the
binomial ratio and symmetry. The displacement changes by
$O(\sqrt i)$ within the sum, absorbed by decreasing $c_0$.

Put $L=\min(1,(h+1)/\sqrt V)$. For $1-\theta\le s\le c_2 V$
with sufficiently small $c_2>0$, (9) implies either
$i=m-t\ge V/2$ or $r-h\ge c_3 V$ for fixed $c_3>0$.
In the latter case $i<V/2$ gives exponential decay or zero.
Therefore $\sqrt V K_{m-t}/L$ is bounded throughout this
range. Beyond $c_2 V$ the trivial bound $O(V)$ gives
$o(1)$ after integration against (7).

Use $G_V(h,r)=\exp(-(r-h)^2/(2V))-\exp(-(r+h+2)^2/(2V))$.
At fixed $s$ on source coordinates,
$$
           \sqrt{\pi V/2}\,K_{m-t}(h,r)=G_V(h,r)+o(L).        \tag{11}
$$
If $|r-h|/\sqrt V$ is bounded, (9) gives
$i=V+O_s(\sqrt V)$ with $i\equiv r-h\bmod2$. When
$h+1\gg\sqrt V$, Stirling's formula on this lattice of
span two gives (11), with a negligible reflected mass if
$(r+h)/\sqrt V$ tends to infinity. For $h+1=o(\sqrt V)$,
telescope the two binomial terms as in (10). Uniformly on
the required parity and $|k|=O(\sqrt V)$,
$$
 \begin{aligned}
 \sqrt{\pi V/2}\,(p_i(k)-p_i(k+2))
   &=\frac{2(k+1)}{i+k+2}\sqrt{\pi V/2}\,p_i(k)\\
   &=e^{-k^2/(2V)}-e^{-(k+2)^2/(2V)}+o(V^{-1/2}).
 \end{aligned}
$$
The ratio is $O(V^{-1/2})$, so an ordinary $o(1)$ error
in the scaled mass suffices after multiplication. Sum
$h+1$ differences. If $|r-h|/\sqrt V\to\infty$,
(9) and (10) give $o(L)$ since $i=O_s(V+|r-h|)$, using
the preceding exponential estimate for $i<V/2$. The same
bound holds for the Gaussian difference by the mean value
theorem at small $h$. Its absolute value is always $O(L)$.
A bounded shift of $r$ costs $o(L)$, since the first and
second derivatives of $\exp(-u^2/(2V))$ are bounded by
$O(V^{-1/2})$ and $O(V^{-1})$, respectively.

## 3. The moving target

Consider sequences on which $V\to\infty$. For bounded
targets pass to a fixed one. At fixed $s$ every source
coordinate is bounded, so $G_V(h,r)=o(L)$ by the derivative
bound at large $h$ and the bound
$|G_V(h,r)|\le 2(r+1)(h+1)/V$ at small $h$. This holds also
for a fixed record index. For growing targets pass to distinct
components or a fixed component. In distinct components all
fixed inputs eventually miss, and the component densities
tend to zero by summability. Within a fixed component each
path has only finitely many sites off the chosen ray, taken
empty in a periodic basin. Along the chosen ray the excess
tends to infinity by $T^i x\le2^{D_i}x$ and nonrepetition.
After coalescence, excesses agree up to a fixed shift in
index and value. Hence every fixed visitor eventually
sees the same drawdown below the maximum. An odd site off
the record list has positive drawdown, or the next step
would be a strict record. Thus the sources eventually
vanish at fixed $s$ in those cases as well.

At $y=y_{E,j}$ for fixed $E$ and $j\to\infty$, each fixed
visitor in $E$ eventually has excess equal to its maximum
and $r=j+O_s(1)$ in the source, allowing dependence on the
chosen ray. Set
$$
 A(s)=2^{-s}\sum_{x\le2^s,\,x\in E} W_\infty(x)^e .
$$
The total source at $s$ tends to
$A(s)-A(s-1)/2-A(s+\theta-1)/2$. Its integral exists by
(7). Integrate first up to $B$, obtaining
$$
           \tfrac12\int_{B-1}^B A-\tfrac12\int_B^{B+\theta-1}A.
$$
As this has a limit, averaging over $0\le B\le H$ has the
same limit. Boundedness gives the average as
$\gamma H^{-1}\int_0^H A(s)\,ds+O(1/H)$. Direct integration
of each term gives
$$
 \frac1H\int_0^H A(s)\,ds
 =\frac1{\ln(2^H)}\sum_{x\le2^H,\,x\in E}\frac{W_\infty(x)^e}x
          +O(1/H).
$$
This proves existence of $\Lambda_{E,e}$. The density and
product bounds follow by L14133, partial summation, and
L13889. The limiting source integral is
$\gamma\Lambda_{E,e}$. Replace $r$ by $j$ in (11). The
domination following (10) applies after division by $L$,
and $G_V(h,j)/L$ is bounded. Thus (8) gives (1) since
$\gamma\ln2=c/2$. The subsequences cover all possible
failures of uniformity.

## 4. The class after a prescribed prefix

In (2), reducing successively modulo three and dividing by
three gives exactly the stated integral reverse steps. In
detail, multiply the congruence by $2^{s_1}$, subtract one,
and divide by three. The same congruence remains with
$u_1$ in place of $y$ and positions $s_i-s_1$ for $i>1$.
The resulting predecessors are positive odd integers. The
forward path from $z$ has $2n-1$ departures and excess one.
Just after leaving $u_i$ its excess is $2-2i+s_i$. Thus (2)
describes precisely odd starts reaching $y$ at that date with
maximum and final excess both one. Each forward path gives
its list uniquely. Under the filter the visit must be the
first, since an earlier one would force a return within
$2n$ steps. By the allowance rule in L15869, Section 4,
starting at $z$ with allowance one represents $2z$ and
terminates at $y$. Thus each list gives an odd parent
$p(2z)=y$ in the notation of that claim. In particular
the preceding record $y_{E,j-1}$ can occur at $y_{E,j}$
only when $2n-1=O_E(j)$ for $j\ge1$. Indeed (6) from
$o_E$ bounds the full record date by $O_E(j)$, using
$y_{E,j}\ge1$ and the product lower bound.

Require a prefix $w$ of length $l\le2n-1$ starting with
one, of maximum excess at most one, and with $p$ ones.
Put $h=1+l-2p$, $m=2n-1-l$, and use $V$ as in (1).
Restrict $z$ to a class modulo $3^b$ and let $p+b\le10^{-5}V$.
Then uniformly under the filter as $V\to\infty$,
$$
 2^l3^b\sum_{\rm restricted}\frac{W_{2n-1}(z)^e}{z}
       = A_e(h,m,y)+O(V^{-5/4}(\ln V)^2).                    \tag{12}
$$

Indeed the remainder from $u=T^l z$ needs exactly the test
of (1), since the prefix spends $1-h$ excess. The affine
image $u=\lambda z+Y$ has $\lambda=3^p2^{-l}$ and
$0\le Y\le(3/2)^p$, by summing the individual affine terms.
The word and input residue specify one class for $u$ modulo
$3^{p+b}$ by the progression calculation of L15869, Section 1.
Every first visit in this remainder has
$$
                u=2^{\gamma V} W_m(u)
           \in[(20/29)2^{\gamma V},2^{\gamma V}]
$$
by (6). Hence $u>Y$ and $Y/u$ is exponentially small. For
$e=1$ the summand on the left before scaling is exactly
$\lambda W_m(u)/u$, by splitting the product. For $e=0$
it is $\lambda/u$ up to relative error $O(Y/u)$.

For $\gamma V+\log(20/29)\le s'\le\gamma V$, compare the
normalized counts of the remainder through $2^{s'}$ with
those in this one class multiplied by $3^{p+b}$. We have
$p+b\le s'/20000$ eventually since $\gamma>1/5$. The
early visits and discarded product factors in Section 1
still cost exponentially little after class multiplication,
since $\theta(p+b)<s'/4$ with linear slack. Apply L15869 (1)
to the retained triple to get error $O(V^{-5/4}(\ln V)^2)$.
Partial summation on the displayed interval gives this
same error for reciprocal weights because its log length
is bounded. A possible term at the lower endpoint costs
$O(3^{p+b}2^{-\gamma V})$. The normalized class sum of
reciprocals is bounded by counting that progression in
the interval, so the error from $Y/u$ is negligible.
Since $2^l3^b\lambda=3^{p+b}$, this proves (12).

## 5. Filtered maxima

For $e=1$ each listed start has weight $2(3/4)^n/y$
by (6). Use $w=1$, $b=0$ in (12), giving $h=0$,
$m=2n-2$, and $V=2n-2+\log y/\gamma$. Thus the left
side of (3) equals $nA_1(0,m,y)/4+o(1)$. On a fixed
escaping component at $j=O(\sqrt n)$, $V=2n+O_E(\sqrt n)$
since $y_{E,j}\le2^j o_E$. Expanding
$$
 G_V(0,j)=e^{-j^2/(2V)}(1-e^{-2(j+1)/V})
$$
in (1) gives (3). If $j/\sqrt n\to\infty$, then
$V\ll_E n+j$ gives $j/\sqrt V\to\infty$, so the contribution
vanishes by the Gaussian bound after (11). In distinct components the means tend to
zero. Indeed $n/V$ is bounded and $G_V(0,j)=O(V^{-1/2})$
uniformly. This proves uniformity in (3).

Nonempty families of positive summable weights attain
their maximum. For an escaping component attaining the
largest $\Lambda_{E,1}$ choose
$j=\lfloor\sqrt{2n}-n^{1/4}\rfloor$. The record date from
$o_E$ is at least $j$, so by (6) the site satisfies
$$
                 y_{E,j}\le(29/20)o_E(3/2)^j .               \tag{13}
$$
This gives the lower bound within the size restriction.
Maximize $u e^{-u^2/4}$ over $u\ge0$ for the upper bound.

For (4) take a prefix with ones at offsets zero and $g$
and zeros between, of length $g+1$. This fixes exactly
the gap in question, with $h=g-2$, $m=2n-g-2$, and
$V=V_1\asymp n$ throughout the range by $\beta<2\gamma$.
Use (12) with $e=1$. The expression in (4) is
$\sqrt{\pi V/2}\,A_1(h,m,y)/2+o(1)$. The Gaussian
difference in (1) is at most one. On a maximizing component
choose $j=g-\lfloor n^{1/4}\rfloor$. By (13) the target
qualifies, and the difference tends to one. With no escaping
component the zero main term suffices for both maxima.

## 6. Removing the filter

The prescribed gaps in (5) force a prefix with ones at
offset zero and the $s$ successive partial sums. The
inequalities in the statement are exactly the bound of
one on its maximum excess. Thus $p=s+1$, $l=g+1$,
$h=g-2s$, $m=2n-g-2$, and $V=V_s$. We have
$7n/10<V_s\ll n$ for large $n$ by $\gamma>1/5$.
For nonperiodic targets (12) with $e=0$ gives
$B_n(y)=A_0(h,m,y)+O(n^{-5/4}(\ln n)^2)$. Their unscaled
maximum tends to zero. The scaled maximum tends to
$(c/2)\max_E d_E$ by (1) and (13), choosing
$j=h-\lfloor n^{1/4}\rfloor$ on a maximizing component.
This choice is available for all prescribed patterns.

There is no list at $y=1$ since $s_1=1$ requires class
two modulo three. For an odd site on any other cycle of
least period $P$ put $\Delta=D_P(y)$ and $\delta=\Delta/P$.
Each odd multiplier is greater than $3/2$ and at most
$5/3$, since such sites are at least three. Multiplying
around the cycle gives
$$
 \frac3{20}<\frac2{\log(10/3)}-1\le\delta
              <\frac2\theta-1=1/\alpha .
$$
Here $(10/3)^{23}<2^{40}$ and $\alpha>19/5$ follows from
$3^{12}>2^{19}$. If $M_P(y)>\Delta$, no complete final
lap is possible, since the last lap must start with
allowance $\Delta$. If $M_P(y)=\Delta$, any number $k$
of final laps is possible from allowance $k\Delta$. Each
cycle contains an eligible odd site. Take the site just
before a strict record departure after at least one lap,
which exists since $\Delta>0$. The preceding lap ends at
its maximum.

Separate the first visit to $y$ in the remainder after
the prefix. It leaves $k$ complete laps, with $0\le k\le m/P$
for an eligible target and $k=0$ otherwise. Visits during
the prefix are allowed. Write
$$
 A^a_{h,t}(y)=\sum_{\substack{t_y(x)=t,\ M_t\le h\\h-D_t=a}}\frac1x.
$$
The first visit has $a=k\Delta$, $t=m-kP$. Its size
parameter is
$$
 \begin{aligned}
 V_k'&=m-kP+\log y/\gamma-\alpha(h-k\Delta)\\
     &\ge \log y/\gamma+\alpha(\delta m-h)>n/25
 \end{aligned}
$$
for large $n$, by $1-\alpha\delta>0$, $\delta>3/20$, and
$\alpha>19/5$. Also $V_k'\le V_s$. Hence
$p+b\le10^{-7}n\le10^{-5} V_k'$. The class comparison of
Section 4 applies separately at each first visit using
(6) with excess $h-k\Delta$. The new allowance at arrival
is determined by the same retained triple after discarding
early visits. The reconstructed prefix need only give a
positive start. We obtain
$$
          B_n(y)=\sum_k A^{k\Delta}_{h,m-kP}(y)+o(1) ,        \tag{14}
$$
uniformly, since $O(n)$ errors of size
$O(n^{-5/4}(\ln n)^2)$ sum to $o(1)$. For an ineligible
site the sole term tends uniformly to zero by (1).

## 7. The sum over laps

Use (7)–(9) of
[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_proof|L15869]]
for the unweighted first-visit measure $\Sigma_y(v)$.
A visitor $u$ supplies the shifted label
$(l,q,b)=(t_y(u)+1,D_{t_y(u)}(u)+1,M_{t_y(u)}(u)-D_{t_y(u)}(u))$.
The measure includes the correction for the target itself,
adding the label $(0,0,0)$ and subtracting the shifted
label from $Ty$ when it visits. Its total mass integrates
to $\gamma d_C$ since the visitors of a cycle site are
the entire component, and its first norm has a common
integrable bound. By L15869 (8) the sum in (14) at an
eligible site equals $\ln2$ times the integral against
this measure of the multiplier
$$
       \sum_{0\le k\le m/P}
          [k\Delta\ge b] K_{m-l-kP}(h,k\Delta+q).             \tag{15}
$$
At date $i=m-l-kP\ge0$ the displacement equals $J-\delta i$
with $J=q+\delta(m-l)-h$. By (10), including $i=0$
separately, (15) is bounded by a constant times
$$
  \sum_{i\ge0}(i+1)^{-1/2}
      \exp\left(-c_4(J-\delta i)^2/(i+1)\right).
$$
For $J>1$ the range $J/(2\delta)\le i\le2J/\delta$ is
bounded by a Gaussian of width $O(\sqrt J)$ and height
$O(1/\sqrt J)$. The exterior ranges have exponential decay
in $i$. For $J\le1$ the same decay holds beyond a fixed
initial range. These bounds are uniform in the cycle.

On a fixed eligible cycle site fix the source label.
Pass to a subsequence with $s/n\to a$. The central indices
$k=h/\Delta+O(\sqrt n)$ have
$$
             i/n\to\lambda=7/4-(1/4-2a)/\delta>0.
$$
They lie inside the summation range and satisfy $k\Delta\ge b$
eventually. The Gaussian bound just proved, with $J\asymp n$,
makes the tails outside $K\sqrt n$ of the center arbitrarily
small as $K\to\infty$. Here $h\asymp n$, so the reflected
term is exponentially small. Parity is correct throughout:
$m\equiv h$, $l\equiv q$, and $P\equiv\Delta$ modulo two.
Stirling's formula on the span-two lattice with mesh
$1/\sqrt n$ in $(k-h/\Delta)/\sqrt n$ gives the limit
$$
 \int_{\mathbb R}\sqrt{\frac{2}{\pi\lambda}}\,
        e^{-\Delta^2 u^2/(2\lambda)}\,du=\frac2\Delta.
$$
The limit is independent of $a$. By dominated convergence
(14) tends to $c\,d_C/\Delta$ at each such site. For
targets on distinct cycles every bounded input eventually
misses, so $\Sigma_y(v)$ vanishes eventually at each fixed
$v$. The uniform domination gives zero there. This proves
the unscaled maximum by subsequence selection. A fixed
eligible site has positive component density by L14133,
giving divergence after scaling. In the absence of extra
cycles only nonperiodic targets and one remain. This proves
(5) without scaling the error from summing over laps.

Finally, in the exponential family in the statement choose
a pattern minimizing the raw sum separately at each target.
For an extra cycle use the first maximum of (5), and for
escape alone use the second with $V_s\asymp n$. Undoing
the factor $2^{g+1}$ gives the asserted lower bound for the
minimum at a single target in each sufficiently large row.
