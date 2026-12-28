---
name: theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/_proof
desc: |
  Cut each path at the first record maximum through its
  first visit. Control the mass for one date by binomial
  smoothing and sum over pairs by counting first contacts.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/_index|statement]]
and binary logarithms. We need uniform bounds before we use
the Gaussian limit at any fixed target.

## 1. Image count and distinct sites

Let $I_l$ count the distinct images under $T^l$ of the integers
in $[1,2^l]$. For $l\ge1$ we have
$$
 I_l\ll 2^{\xi l},\qquad \xi=1931/2000.                         \tag{3}
$$
Indeed put $p=67/110$. Each parity word occurs once. Two
inputs giving the same word have difference divisible by
$2^l$, since the output difference is the input difference
times $3^j/2^l$ for $j$ odd departures. Words with $j\ge pl$
each have probability at least $2^{-l H_2(p)}$ under
independent bits of mean $p$, where $H_2$ is binary entropy.

Write $J_i$ for the number of odd departures before date $i$,
$R_i=2^i3^{-J_i}$. Telescoping the shortcut steps gives
$$
 R_i(x)T^ix-x=\frac13\sum_{\substack{0\le r<i\\ T^rx\ {\rm odd}}}
 R_r(x).                                                        \tag{4}
$$
Since $R_r\le2^r$, the endpoints with $j<pl$ are at most
$2\cdot3^{pl}$. Both $H_2(p)$ and $p\theta$ are below $\xi$.
For instance raise $110^{110}/(67^{67}43^{43})$ and $3^{67}$
to power 2000 and compare each with $2^{110\cdot1931}$.

On the set $G$ of sites of any one forward orbit, $T$ loses
at most one distinct element of any finite subset. Only entry
to a cycle can have two different predecessors in $G$.
So $|G\cap[1,2^l]|\le I_l+l$. Summing over octaves gives an
absolute bound for $\sum_{x\in G}1/x$. On any path with distinct
departures through step $h$ this gives an absolute $D_*>0$ with
$$
 D_*\le \frac{x}{R_h(x)T^h x}
   =\prod_{\substack{0\le r<h\\T^r x\ {\rm odd}}}
         (1+1/(3T^r x))^{-1}\le1 .                              \tag{5}
$$

## 2. Records at one date and in a strip

Put $a=1/4096$, $D_i=\log R_i-ai$. Call $h$ a record when
$D_h>D_i$ for all $0\le i<h$. This includes zero.
For $z\ge1$ let $A_z(h,j)$ be all positive starts setting a
record at $h$ with site $z$ and odd count $j$. Set
$R=2^h3^{-j}$ and $L_z(h,j)=\#A_z(h,j)/R$. We derive
the recurrence in the proof of `floor_records` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.
For all $h\ge0$ and $0\le j\le h+1$,
$$
 L_z(h+1,j)\le\tfrac12(L_z(h,j)+L_z(h,j-1))
                          +O((1+h)^{-4}).                      \tag{6}
$$
All cells outside their count range are zero. Constants
are uniform in the site.

For nonempty $A_z(h,j)$, $R\ge2^{ah}$ and $R_i/R<2^{-a(h-i)}$
for $i<h$. By (4) its starts lie in
$[R(z-C_a),Rz]$, $C_a=1/(3(2^a-1))$. We claim
$$
 R^{-1}\left|\sum_{x\in A_z(h,j)}(3[x\equiv2\bmod3]-1)\right|
                       \ll (1+h)^{-4}.                          \tag{7}
$$
The interval suffices for bounded $h$. For large $h$ take
$r=\lfloor ah/4\rfloor$. The positive part of the interval
contains $M\asymp R$ integers since $z\ge1$. On this entire
interval test the endpoint and count, retaining only $D_h>D_i$
for $r\le i<h$.
These tests depend just on $(T^r x,J_r(x))$. Since $\log M$
lies between $ah-O(1)$ and $h+O(1)$, apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with step one, modulus three, power four and $r\ge(a/8)\log M$.
The signed sum is $O(R h^{-4})$ by the joint estimate with
the residue.

A false positive requires $D_i\ge D_h>D_{2r}$ at some
$i<r$. Hence $J_{2r}-J_i>(1-a)(2r-i)/\theta$. The threshold
fraction exceeds $1/2$. Over a full parity period of length
$2^{2r}$ the binomial tail and a union bound cost an
exponentially small fraction in $r$. The incomplete period
costs at most $2^{2r}\le R2^{-ah/2}$. This proves (7).
Deleting the first step preserves the remaining record.
In the other direction ignore the extra comparison with time
zero. An even predecessor has relative weight $1/2$ and an
odd predecessor has relative weight $3/2$ exactly on the
class $2\bmod3$. Apply (7) on the row with count $j-1$
to obtain (6).

Convolve the fair binomial rows $2^{-h}\binom hj$ with
positive masses consisting of a unit at $(0,0)$ and the
error bounds of (6) at $(h+1,j)$. The convolution dominates
$L_z$. At time $s\ge1$ the inserted mass is $O(s^{-3})$.
Mass inserted through $h/2$ is smoothed by at least $h/2$ steps,
so the maximum cell from these sources is $O(h^{-1/2})$ by
the central binomial bound. The remaining mass is
$O((1+h)^{-2})$ for $h\ge1$. Thus
$$
 \sup_j L_z(h,j)\ll(1+h)^{-1/2},\qquad
 \sum_{h,j:\ h-\theta j\in I}L_z(h,j)\ll_K1                    \tag{8}
$$
for every interval $I$ of length $K$. For the second estimate
the binomial walk in $h-\theta j$ has mean increment $\gamma>0$.
After first entrance to $I$, the probability of a visit $s$
steps later is at most the probability of displacement $\le K$
in $s$ fresh steps. This is exponentially small for
$s>2K/\gamma$ by the binomial tail. The expected number of
visits is uniformly bounded from every starting point, so
we can sum over the inserted masses.

## 3. The cut through the first visit

Write
$$
 \mathcal Z_v=\{z\ge1:\tau_v(z)<\infty,\
           D_i(z)\le0\ (0\le i\le\tau_v(z))\},\qquad
 H(z)=\frac{\sqrt{\log(2z)}}{z}.
$$
For a first visit from $x$ at $n$, take the first maximum
of $D_i(x)$ through $n$, at date $h$. This is a record.
Its site $z=T^h x$ belongs to $\mathcal Z_v$, since
$D_{h+i}(x)-D_h(x)=D_i(z)$ and $\tau_v(z)=n-h$.
The sites through $n$ are distinct, even for periodic $v$,
since removing any repetition gives an earlier visit.

Apply (5) to these actual paths. On the sample interval
$$
 2^b/z<R_h(x)\le 3\cdot2^b/(D_*z).                             \tag{9}
$$
Now enlarge the count at each $h,j$ to the full record cell.
Its contribution to probability is $O(L_z(h,j)/z)$ since
each start weighs $O(2^{-b})$. For all dates together, (9)
restricts $h-\theta j$ to a strip of bounded width, so (8)
bounds the probability with this cut by $O(1/z)$.
At a specified $n$ there is only one possible $h=n-\tau_v(z)$
and a bounded number of $j$. Use the first part of (8) for
a bound $O(1/(z\sqrt{1+h}))$. If $z\le2^{b/2}$, (9) gives
$h\ge b/2$. Otherwise $b<2\log z$. This proves
$$
 W(v)\ll\sum_{z\in\mathcal Z_v}H(z),                            \tag{10}
$$
with each summand bounding the corresponding cut contribution
up to an absolute factor.

## 4. Counting possible pairs of cuts

For $w$ fixed, let $G$ be its forward orbit as a set.
If $(u,v)\in\mathcal P$, $z\in\mathcal Z_u$ and
$w\in\mathcal Z_v$, then $z$ meets $G$ by date $\tau_u(z)+1$.
Thus $D_j(z)\le0$ strictly before first contact. We do not
assume this inequality on arrival.

For fixed $z,w$ there are at most three choices of $(u,v)$.
Off cycles the common child must be the first common site,
since after any earlier common site both paths use the same
edge into this nonperiodic child. On a cycle at least one
incoming edge must come from outside. Each path can supply
at most one such edge, which fixes the other parent and
the order. This allows the two paths to join off a cycle and
share their eventual entry edge.

For $2^{l-1}<z\le2^l$, $l\ge1$, stop at the earlier of
first contact and date $l$. For a fixed stop date $i<l$
the stop sites belong to $G$. Applying another $l-i$ steps
loses at most $l-i$ distinct sites by §1. The resulting set
has at most $I_l$ sites, so at most $I_l+l$ sites were possible
at $i$. At $l$ use $I_l$ directly. Once $i,J_i$ and the stop
site are given, (4) puts $z$ in an interval of length at most
$l2^{al}/3$ because $R_j(z)\le2^{aj}$ for $j<i$. Hence the
number of possible $z$ is
$$
 \ll (1+l)^3 2^{al}(I_l+l)\ll(1+l)^3 2^{(\xi+a)l}.             \tag{11}
$$
The same count with $w=v$ bounds $\mathcal Z_v$ in each
octave, since each of its sites meets the orbit of $v$ by
its first visit to $v$. Thus (10) is finite uniformly in $v$.

For the pair sum put the larger cut in the role of $z$ by
symmetry. The case $z=w=1$ costs a constant. At octave $l$,
sum $H(w)$ for $w\le2^l$ at cost $O((1+l)^{3/2})$.
Use $H(z)\ll(1+l)^{1/2}2^{-l}$, (11) and multiplicity three.
The total cost is $O((1+l)^5 2^{-(1-\xi-a)l})$. Since
$1-\xi-a>0.034$, for $D\ge1$ we have
$$
 \sum_{(u,v)\in\mathcal P}
 \sum_{\substack{z\in\mathcal Z_u,\ w\in\mathcal Z_v\\
                 \max(z,w)>D}} H(z)H(w)\ll D^{-0.034}.         \tag{12}
$$
This gives (1) by (10). The bound in (12) controls the
discarded scaled probability when either cut exceeds $D$.

## 5. Averaging one period and summing over parents

For each fixed $v$ we show
$$
 \sum_{n\ge0}|f_{b,n}(v)-d(v)g_b(n)/B_b|
 +\sup_{n\ge0}|B_b f_{b,n}(v)-d(v)g_b(n)|\longrightarrow0.   \tag{13}
$$
This is `endpoint_sample_visit` in
`paper/parts/p04_backward_tree/inverse_mass.tex` at both
charges one. Here are the details. If $3\mid v$, only
$2^i v$, $i\ge0$, visit $v$, since an odd step cannot land
on a multiple of three. Thus $d(v)=0$ and their combined
probability is $O(2^{-b})$.

Otherwise put $X=2^b$, $F_t(n)=t^{-1}\#\{x\le t:\tau_v(x)=n\}$.
By [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]],
uniformly for $X\le t\le3X$,
$$
 F_t(n)=d(v)\frac{g_b(n)}{B_b}\Omega_v(n-\log(t/v))
                 +e_t(n),\qquad
 \|e_t\|_1+B_b\|e_t\|_\infty=o(1).
$$
Indeed $\lfloor t\rfloor/t\to1$ uniformly and $\log(t/v)=b+O_v(1)$.
The corresponding Gaussian centers differ by $O_v(1)$
and their scale ratio tends to one. This replacement costs
$o(1)$ in the two norms by uniform convergence on bounded
standardized intervals and the Gaussian tail estimate outside.
The periodic factor is bounded and retains the exact argument,
in particular $n-b+2$ at $t=X$, $v=4$.

Partial summation gives
$$
 f_{b,n}(v)\sum_{X<x\le3X}1/x
 = F_{3X}(n)-F_X(n)+\int_X^{3X}F_t(n)\,\frac{dt}{t}.
$$
The main endpoint terms cancel. The integral of the periodic
factor against $dt/t$ is $\ln3$ by its mean one and period
$\theta$. The normalizer tends to $\ln3$ as well, proving (13).

Summing (13) and using the Gaussian Riemann sum shows
$d(v)\le W(v)$. For each fixed pair the product error in (2)
tends to zero uniformly in both dates by (13). Its supremum
is bounded by $2W(u)W(v)$. Apply dominated convergence with
(1) to obtain (2).
