---
name: theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/_proof
desc: |
  Split at the first letter. Group the signed sources by
  the maximum and endpoint before taking absolute values.
  Integrate a difference of counts on each escaping component
  to determine its coefficient.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:51:50Z
---

# theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/_proof

Use the [[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/_index|statement and input roles]],
binary logarithms, $\theta=\log 3$, and $\gamma=1-\theta/2$.
Write $J_k$ for the odd count in $k$ shortcut steps,
$D_k=2J_k-k$, and $M_k=\max_{0\le i\le k}D_i$. Put
$$
 q_k(x)=\prod_{\substack{0\le i<k\\u=T^i x\ {\rm odd}}}
             \frac{3u}{3u+1}=\frac{3^{J_k}x}{2^k T^k x}.
$$

## 1. Inverting a generation

At allowance $a\ge0$ and site $u$ represent the integer
$2^a u$. An even step increases $a$ by one and preserves the
integer. An odd step decreases $a$ by one and applies $P$
once, provided $a>0$. At zero allowance an odd site is the
terminal. These rules follow by substitution. The map $P$
decreases strictly except at odd integers and powers of two,
which it fixes. A power of two above one encountered as the
represented integer stays fixed and cannot end at an odd root.

With initial allowance zero the first forbidden departure
therefore occurs at odd $v$ after $m$ applications of $P$
exactly when $T^{2m}x=v$ and $D_{2m}=M_{2m}=0$. Indeed
the end has zero allowance, so the numbers of odd and even
departures agree. Composition gives $x=(4^m v-A(w))/3^m$.
Integrality suffices. In reversing the steps any division by
three that fails leaves a reduced denominator divisible by
three, which survives every earlier inverse step. On success
each reverse step gives a positive integer of the prescribed
parity, by doubling or taking $(2u-1)/3$. This proves the
count with multiplicity one per legal word. In particular
the last letter is one, so $r(w)\equiv2\bmod3$ and $b_m(1)=0$.

On an escaping orbit $D_i\to+\infty$ since $T^i x\to\infty$
and $T^i x\le2^{D_i}x$. Starting with allowance $j$ shows
that $y_{E,j}$ is the odd site just before the first strict
crossing of $j$ from $o_E$. Thus these sites are distinct,
and $y_{E,j}\le2^j o_E$. By L13889, $q(x)\ge20/29$ on
escape. By L14316 the component means exist, and by L14133
each component has positive density. Thus
$0\le\kappa\le1$, with equality to zero precisely in the
absence of escaping components.

## 2. A signed source at each height

For integers $k,h\ge0$ take the measure $R_{k,h}$ assigning
weight $q_k(x)/x$ to $T^k x$ for every $x$ with $D_k=M_k=h$
and odd endpoint. Let $E_{k,h}$ be the same sum weighted
also by $\chi(x)=3[x\equiv2\bmod3]-1$. Both are finite on
bounded sets. Splitting off the first letter gives for $k>0$
$$
 R_{k,h}=\tfrac12R_{k-1,h+1}
    +\tfrac12[h\ge1]\,(R_{k-1,h-1}+E_{k-1,h-1}).                \tag{4}
$$
Indeed a first odd step requires $h\ge1$, and its image $z$
has one odd predecessor exactly at class two modulo three.
The factor from that predecessor is $3/(2z)$.

For simple symmetric walk started at zero write $P_i(a)$ for
the mass at $a$ at time $i$ with every height nonnegative.
In (4) start at height zero and stop a branch that steps
below zero. The signed term enters from height $h+1$. With
$\delta_v$ a unit mass, iteration gives
$$
 \sum_v G_m(v)\delta_v=mR_{2m,0}
   =mP_{2m}(0)\sum_v\frac{\delta_v}v+
     \frac m2\sum_{0\le k<2m}\sum_{h\ge0}
              P_{2m-1-k}(h+1)E_{k,h}.                        \tag{5}
$$
At fixed $x,h$ there is at most one eligible $k$. Its next
step is the first crossing to $h+1$, even on periodic paths.

## 3. Truncation before taking limits

In each block $2^u\le x<2^{u+1}$ for integer $u\ge0$ set
$l=\lfloor u^{1/4}\rfloor$ and group by $Z_l=(D_l,M_l,T^l x)$.
Then for every $A>0$,
$$
 2^{-u}\sum_z\left|\sum_{x\ {\rm in\ block},\,Z_l(x)=z}
                      \chi(x)\right|\ll_A(1+u)^{-A}.          \tag{6}
$$
For large $u$, shift the block endpoints by one at a cost
$O(2^{-u})$ and divide it into translates of $1,\ldots,2^{2l}$
by multiples of $2^{2l}$. A translation by $b$ preserves the
parity prefix and adds $3^{J_l}b/2^l$ to the endpoint. This
is determined by $D_l$ and $b$. The trit class also shifts.
Apply L13856 (1) at width $2l$ with an arbitrarily large
power and sum. Enlarge the constant for bounded $u$.

For $k\ge l$, the retained triple fixes eligibility, the
endpoint, and $q_k(x)/x=3^{J_k}/(2^k T^k x)\le2^{-u}$.
For $k\le m$ reflection and the binomial bound give
$$
 mP_{2m-1-k}(h+1)\ll
       (h+2)m^{-1/2} e^{-c_0 h^2/m}                            \tag{7}
$$
with $c_0>0$. In fact $P_i(a)=p_i(a)-p_i(a+2)$ for the
unrestricted mass $p_i$, a factor $2(a+1)/(i+a+2)$ times
$p_i(a)$ on the support. Stirling's bounds on $|a|\le i/2$
give $p_i(a)\ll i^{-1/2}e^{-c_0 a^2/i}$, and the outer range
follows by the exponential binomial tail with smaller $c_0$.
Sum (7) over heights. Uniqueness of the date at each height
and (6) bound the block in first norm by
$O_A(\sqrt m(1+u)^{-A})$ for $l\le k\le m$.

For $k>m$ and $u\le\gamma m/4$, heights above
$\gamma m/(2\theta)$ have exponentially small walk mass.
Below this threshold,
$$
 q_k(x)/x\le2^{-\gamma k+\theta h/2}\le2^{-u-\gamma m/2}.
$$
The polynomial number of blocks, dates, and heights costs
only a polynomial factor. For $u>\gamma m/4$ and $k\ge l$,
use (6) with a larger power to absorb even the crude
$O(m^3)$ bound for the sum of coefficients. Thus the entire
$k>m,\ k\ge l$ contribution is negligible.

For $k<l$ and endpoint $v\le H$, the bound $v\ge2^{u-k}$
forces $u\le2m^{3/5}$ for large $m$. Each block satisfies
$\sum_x|\chi(x)|/x\ll1$. Use the unique date at each height
$h<l$ and (7). This part has first norm
$$
 \ll m^{-1/2}\sum_{u\le2m^{3/5}}(1+u)^{1/2}=O(m^{2/5}).
$$
For a scalar sum through arbitrary $Y$, instead split each
such block by its $k$ letters and the endpoint parity. Each
word with odd endpoint gives one class modulo $2^{k+1}$, by
successive lifting of parity words. The cutoff cuts out an
interval on this progression since the endpoint is increasing
affine. The signs have bounded partial sums there, and
$q_k(x)/x$ decreases. Summation by parts costs $O(2^{-u})$
per word before the walk factor. That factor is bounded for
$k\le m$ and at most $m<l$ otherwise. Summing over the at
most $2^k$ words and $k<l$ gives a summable block bound
$O((1+l)2^{l-u})$ independent of $Y,m$. At fixed $u$ the
bound tends to zero by (7).

## 4. A fixed input

We may now retain finitely many blocks of inputs and later
remove the truncation in units of $\sqrt m$. For a fixed
input eventually on a cycle, $q_k(x)\to0$ by repetition of
an odd factor. Discard finitely many dates using (7), then
use the small product and the summed bound (7). This gives
$o_x(\sqrt m)$ in first norm.

On escape there is one eligible date $k(h)$ for every $h$.
Put $Q(x)=x/q(x)$. The product identity gives
$$
 h\le k(h),\qquad \gamma k(h)\le\log Q(x)+\theta h/2 .
$$
For $h/\sqrt{2m}$ in a compact positive interval we have
$k(h)=O_x(\sqrt m)$ and the walk has the required parity.
By the ratio in (7) and Stirling on the lattice of span two,
$$
             mP_{2m-1-k(h)}(h+1)=f(h/\sqrt{2m})+o_x(1).
$$
The tails cost arbitrarily little in units of $\sqrt m$ by
(7) and the large date bound. Replace $q_{k(h)}(x)$ by its
limit. Once the path meets that of $o_E$, the two excesses
differ by a constant after aligning the dates. All sufficiently
high records occur on this common tail. A fixed shift of the
index costs $O_x(1)$ in first norm since $f$ has bounded
variation. Thus the signed part in (5) from $x$ is
$$
 \frac{\chi(x)}{2Q(x)}
          \sum_{j\ge0} f(j/\sqrt{2m})\delta_{y_{E,j}}
             +o_x(\sqrt m)                                   \tag{8}
$$
in first norm.

## 5. The grouped coefficient

On each group in (6) the component and, on escape,
$1/Q(x)=\lim_k q_k(x)/x$ are constant. Thus summing
$\chi(x)/Q(x)$ by these groups gives absolutely summable
group totals, even across all escaping components.

For fixed $E$ put
$$
 H_E(v)=2^{-v}\#\{x\in E:Q(x)\le2^v\},
$$
and let $J_E$ insert $\chi(x)$ in this count. Integrating
the absolute value for each group costs its absolute signed
total divided by $\ln2$. Thus $J_E$ is integrable and
$(\ln2)\int J_E=\sum_{x\in E}\chi(x)/Q(x)$ with this grouping.
For an image $z=Tx$, the two possible values of $Q(x)$
are $2Q(z)$ on the even branch and $2Q(z)/3$ on the odd
branch, available for $z\equiv2\bmod3$. Consequently
$$
 H_E(v)=\tfrac12 H_E(v-1)+\tfrac12(H_E+J_E)(v+\theta-1).
$$
By L14316, the empirical law on $E$ of $(x/X,q(x))$ through
$X$, divided by $X$ in count, tends weakly to Lebesgue
measure on $[0,1]$ times the limiting product measure.
Indeed apply the product law through each $aX$, $0<a\le1$,
and subtract initial segments. The diagonal is null for the
limit. Testing $x/X\le q(x)$ gives $H_E(v)\to\kappa_E$.
Integrating the recurrence through $V$ leaves
$$
 \int_{-\infty}^{V+\theta-1}J_E
  =\int_{V-1}^V H_E-\int_V^{V+\theta-1}H_E
  \longrightarrow (2-\theta)\kappa_E.
$$
This identifies the grouped sum as $c\kappa_E$.

Remove the block truncation in (8) by (6) and Section 3.
The initial term of (5) has $P_{2m}(0)=C_m/4^m$ by reflection.
Its norm through $H$ is $O(m^{1/10})$ by Stirling. These facts
give (1) and (2). At either cutoff $H$ or $2\cdot3^m$, the
sum of $L_m$ divided by $\sqrt m$ tends to $c\kappa/\sqrt\pi$.
Indeed $y_{E,j}\le2^j o_E$ includes each fixed compact range
of $j/\sqrt{2m}$ eventually in each fixed component. Use
$\int_0^\infty f=\sqrt{2/\pi}$ and summability of $\kappa_E$.
At the latter cutoff each word occurs once and the sum of
odd reciprocals is $m(\ln3)/2+O(1)$. Substituting
$C_m\sim4^m/(\sqrt\pi m^{3/2})$ gives both limits in (3).
