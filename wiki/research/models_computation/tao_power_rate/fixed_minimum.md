---
name: research/models_computation/tao_power_rate/fixed_minimum
title: Fast odd returns at a fixed minimum
desc: |
  The first descent from the minimum limits the number of
  possible first visit depths. A tilted cut gives a uniform formula
  for their reciprocal weight. On finite descent the weight
  tends to zero even before division by the number of returns.
tags: []
sources: []
created: 2026-12-24T05:28:18Z
updated: 2026-12-27T05:30:29Z
---

# Fast odd returns at a fixed minimum

***

Fix an odd integer $z>1$ prime to three. If its orbit ever falls
below $z$, the total reciprocal weight of fast paths with minimum
$z$ tends to zero. If it never does, this weight grows linearly.
A finite estimate measures how long a delayed descent can contribute.

## The row at $z$

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. For odd $x$
set $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$. Put
$$
 \begin{aligned}
 G_n(x)&=\sum_{i<n}g(S^ix),\qquad D_n(x)=2n-G_n(x),\\
 Q_n(x)&=\prod_{i<n}\left(1+\frac1{3S^ix}\right),\qquad
 m_n(x)=\min_{0\le i\le n}S^ix .
 \end{aligned}
$$
The sums and product start at $i=0$. For $n\ge1$ put
$m=\lceil n^{2/3}\rceil$. Write $B_n(z)$ for the sum of $1/x$ over
$$
 0<x<4^n,\qquad x\text{ odd},\qquad D_n(x)\ge m,\qquad m_n(x)=z .
$$
Write $B_n^+(z)$ for the part with $Q_n(x)>n+1$ and $B_n^-(z)$
for the rest. These are the two masses at $z$ in
[[research/models_computation/tao_power_rate/endpoint_duration|the minimum law (7)]]
before division by $n$.

Put $L_z=\min\{t\ge1:S^tz<z\}$, with empty minimum infinity.
For absolute constants $C,\eta>0$, uniformly for
$n\ge C\log_2(2z)$,
$$
 \frac{(\min(n,L_z)-Cm)_+}{z}
      \ll B_n(z)\ll z^{-\eta}\min(n+1,L_z),                    \tag{1}
$$
where $u_+=\max(u,0)$. The upper bound holds for every $n\ge1$.
For each fixed $z$ with $L_z<\infty$ we have
$$
 B_n(z)=o(1),\qquad \sum_{n\ge3}\frac{B_n(z)}{n\ln n}<\infty .    \tag{2}
$$

## A cut through the first visit

Let $Z_z$ consist of the positive integers $a$ first reaching $z$
at some finite shortcut date $r_a$ and satisfying
$$
 T^ia\ge z,\qquad 2^{i/16}T^ia\ge a\qquad(0\le i\le r_a).
$$
This includes $a=z$. Every $a$ is odd since an initial halving
would lower the tilted value. Write $k_a$ for the number of odd
departures before $r_a$.

A strict arrival at $a$ has $T^\ell x=a$ and
$T^i x>2^{(\ell-i)/16}a$ for $0\le i<\ell$. Include $\ell=0$.
For a path with minimum $z$, cut at the first minimum of
$2^{i/16}T^i x$ through its first visit to $z$. All even sites
before the visit are at least the following odd site. The prefix
is a strict arrival at some $a\in Z_z$. Conversely each such
prefix reaches only sites greater than $a\ge z$ before the cut.
Thus appending the path from $a$ through $z$ gives a first visit
even when $z$ is periodic. The strict and weak inequalities around
the cut recover it uniquely.

If the prefix uses $h$ odd departures, the first visit has odd
depth $h+k_a$. The path has minimum $z$ exactly when the number
of remaining returns satisfies
$$
         t=n-h-k_a,\qquad 0\le t<L_z .                          \tag{3}
$$

Uniformly in $z$ and $R\ge1$,
$$
 \sum_{a\in Z_z,\ a\ge R}\frac1a\ll R^{-\eta}.                          \tag{4}
$$
Indeed on $[2^b,2^{b+1})$ at most $2^{r+1}$ starts reach $z$
by $r=\lfloor b/2\rfloor$ steps, by counting parents. For the
others in $Z_z$, if $J$ counts odd departures in $r$ steps, then
$$
 2^{-r/16}a\le T^ra\le 3^J2^{-r}a+(3/2)^r .
$$
The upper bound follows by iterating the affine steps. For large
$b$ this forces $J>57r/100$, since
$(57/100)\log_2 3<15/16$. The parity words are uniform on this
interval. Indeed adding $2^i$ preserves the first $i$ parities
and changes the site at $i$ by a power of three, so the two lifts
have opposite next bits. The fair binomial tail is exponentially small
in $r$ by Hoeffding's inequality. Summing over the intervals proves
(4), in particular with $R=z$.

## Strict arrivals at one odd count

Let $H_a(h,\ell)$ sum $1/(2x)$ over all strict arrivals at $a$
of duration $\ell$ and odd count $h$, including even starts.
Put $H_a(h)=\sum_\ell H_a(h,\ell)$. For odd $a$ this is the sum
of $1/x$ over the odd starts alone. Adding or removing initial
halvings preserves strictness and the odd count, and
$\sum_{d\ge0}1/(2^{d+1}x)=1/x$.

We use the strict arrival estimates in
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|L14169, equations (2) and (3) and the convolution between them]].
With $g_a$ the mass of $G_\infty(a)$ there, they give
$$
 H_a(h)=g_a+O\left(\frac1{a(h+1)}\right),\qquad
 0\le g_a\ll1/a,\qquad g_a\gg1/a\quad(3\nmid a).                \tag{5}
$$
For the lower bound, $g_a=\int dB_a(v)/(a-v)$ for the offset
measure of that proof. The proposition on the offset measure
in *Strict arrivals and the first-visit measure*
(`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
`strict_bands_measure`) gives $B_a((0,1/4))\gg1$ uniformly
for $3\nmid a$.

For the duration restriction we need, uniformly for $0\le h\le n$,
$$
             \sum_{|\ell-2h|\ge m/2}H_a(h,\ell)\ll\frac1{am}.   \tag{6}
$$
To see this, use the same convolution with the whole line as
interval test. For $p_b(j)=2^{-b}\binom bj$ on $0\le j\le b$
and zero elsewhere, it reads
$$
 H_a(h,\ell)=\frac12\sum_{s=0}^\ell\sum_{i=0}^s
      e_a(s,i)p_{\ell-s}(h-i),\qquad
 \sum_i|e_a(s,i)|\ll\frac1{a(s+1)^2}.
$$
Here $e_a(s,i)$ integrates the signed error in L14169 against
$1/\max(a-v,e^{-8}a)$, of supremum and variation $O(1/a)$.
For $j\ge0$, $p_b(j)/2$ as a law in $b$ is the sum of $j+1$
independent gaps of masses $2^{-u}$ at $u\ge1$, minus one.
Thus $s>m/8$ costs $O(1/(am))$ after summing over all durations.
For $s\le m/8$ and $j=h-i\ge0$, the mean of $\ell$ is
$s+2j+1$, within $m/8+1$ of $2h$. The fourth centered moment
is $O((n+1)^2)$ by independence and the finite fourth moment
of a gap. The probability in (6) is therefore
$O(n^2/m^4)=O(1/m)$ for large $n$. This proves (6) by absolute
summation, enlarging the constant for bounded $n$. The same upper
bound holds for odd starts weighted by $1/x$, at cost of a
factor two by restriction.

## The contribution from each cut

Uniformly for $n\ge C\log_2(2z)$,
$$
 B_n(z)=\sum_{a\in Z_z}g_a\min((n-k_a)_+,L_z)
                  +O(mz^{-\eta}).                              \tag{7}
$$
For each $a$, (3) gives at most $\min(n+1,L_z)$ counts $h\ge0$.
By (5) each costs $O(1/a)$. Summing by (4) gives the upper bound
in (1). The terms with $a>z2^m$ in both sides of (7) cost
$O((n+1)(z2^m)^{-\eta})$.

For the remaining cuts, take $t$ in (3) with $t\ge C_1m$ and
odd strict arrivals with $\ell\le2h+m$. All odd sites from $a$
through the endpoint are at least $z\ge5$. Thus with
$\beta=2-\log_2(3+1/5)>0$,
$$
 D_{k_a+t}(a)\ge\beta(k_a+t)+\log_2(S^{k_a+t}a/a)
                  \ge\beta t-m .
$$
This follows by multiplying the odd steps. The prefix contributes
$2h-\ell\ge-m$, so $C_1\ge3/\beta$ suffices for the duration
cutoff. Also
$$
        x\le a2^\ell/3^h\le z2^{2m}(4/3)^n<4^n
$$
for $C$ large enough. Thus the only possible loss at each such
$h$ is $O(1/(am))$ by (6). The remaining $t<C_1m$ cost $O(m/a)$.
Replacing $H_a(h)$ by $g_a$ costs $O(\ln(2n)/a)$ in total by (5).
The count of admissible $h$ is $\min((n+1-k_a)_+,L_z)$,
differing by at most one from the count in (7). These errors
sum to $O(m/a)$ for each cut and give (7) by (4).

For the lower bound in (1), use only $a=z$, with $k_z=0$.
The error for this cut alone is $O(m/z)$ and $g_z\gg1/z$
by (5). In particular if $L_z=\infty$ then
$B_n(z)/n\to\sum_{a\in Z_z}g_a\gg1/z$ by (4) and (7).

## Finite descent

Fix $L_z<\infty$. For large $n$ take $L_z\le m/4$.
If $k_a<m/4$, the suffix from $a$ has excess at most
$k_a+t<m/2$, since each return takes at least one step.
Thus the prefix must have $2h-\ell\ge m/2$. By (6) its weight
summed over the allowed counts is $O(L_z/(am))$. For the other
cuts use (5) to obtain
$$
 B_n(z)\ll L_z\left(\frac{z^{-\eta}}m+
             \sum_{\substack{a\in Z_z\\m/4\le k_a\le n}}\frac1a\right).
$$
The sum tends to zero by (4), since every $k_a$ is finite.
For a given $k_a\ge1$ it occurs only at
$k_a\le n\le(4k_a)^{3/2}$. The sum of $1/(n\ln n)$ there for
$n\ge3$ is bounded absolutely, by integration. Summing first
over $n$ and then over the cuts proves (2).

## The two signs

If the $n$ odd departures are distinct, ordering by size gives
$Q_n(x)\le\prod_{i=1}^n(1+1/i)=n+1$. A repetition forces the
path to remain among sites already seen. Hence $B_n^+(z)=0$
for all $n$ if $L_z<\infty$ or if $z$ escapes.

If $L_z=\infty$ and $z$ enters a cycle, each complete circuit
multiplies the product by a fixed factor greater than one.
Thus $Q_n(x)\le n+1$ requires $t=O_z(\ln(2n))$ returns after
the first visit to $z$. At each $t$, (3) fixes at most one $h$
per cut. Equations (4) and (5) give $B_n^-(z)=O_z(\ln(2n))$.

Any path missing one has a least odd site after its first odd
return, prime to three. At that site $L_z=\infty$. Conversely
such a $z>1$ misses one. The unresolved step is to exclude
these permanent minima. The estimates show why a bound for
sites that eventually descend leaves exactly those rows open.

## Tests at a permanent minimum

The [[research/models_computation/tao_power_rate/minimum_increments|difference at consecutive depths]]
has a positive limiting weight at every permanent minimum prime
to three. There are absolute $c_0,\epsilon>0$ for which the
following bound holds for all sufficiently large $n$. Use the
same integer cutoff $\sqrt n\ln n\le m\le\epsilon n$ at depths
$n$ and $n+1$. For odd $z>1$ prime to three the difference is
$\gg1/z$ when $z\le2^{c_0m}$ and $S^jz\ge z$ through $j=n+1$.

The [[research/models_computation/tao_power_rate/optimal_segments|comparison of incoming paths]]
bounds the number of changes of maximizing ancestor. The
[[research/models_computation/tao_power_rate/tail_minimum_deficit|logarithmic correction]]
controls how often a contracting multiplier can coexist with
a nondecreasing endpoint. The
[[research/models_computation/tao_power_rate/phrase_boundaries|parity word bound]]
limits how much of a long path of distinct sites can be
copied from earlier in the same word.
