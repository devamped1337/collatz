---
name: research/models_computation/tao_power_rate/record_flux
title: First entrance and the flow between successive record minima
desc: |
  First visits split exactly over the preceding record minimum.
  The weight entering a set of k labels below B is bounded by
  a power error plus k/B times a cubic logarithm. The remaining
  question concerns the labels that feed a common minimum.
tags: []
sources: []
created: 2026-12-24T09:10:10Z
updated: 2026-12-27T05:30:29Z
---

# First entrance and the flow between successive record minima

***

Use $T(2v)=v$, $T(2v+1)=3v+2$, the next odd site $S$ and
binary logarithms. All record minima and entrance labels are
positive odd integers. A unit here is prime to three. Include
one among the units. Write
$$
 L_u=\min\{j\ge1:S^ju<u\},\qquad p(u)=S^{L_u}u
$$
If there is no descent, set $L_u=\infty$ and leave $p(u)$ undefined.
For integer $B\ge1$, $z\le B$ and $d\ge0$ put
$$
 H_{B,d}(z)=\sum_{\substack{x>0\ {\rm odd},\ S^dx=z\\
                     S^ix>B\ (0\le i<d)}}\frac1x,
 \qquad F_d(z)=H_{z,d}(z).
$$
Set both rows to zero at negative depths. There is no upper
cutoff on the start or duration. These are the
[[research/models_computation/tao_power_rate/minimum_increments|first visits in the increment formula (7)]]
with a variable lower barrier on the earlier sites.

## The preceding record

For all $d\ge0$,
$$
 F_d(z)=H_{B,d}(z)+
            \sum_{z<u\le B,\ p(u)=z} F_{d-L_u}(u).             \tag{1}
$$
A start outside the first term has a least odd site $u$ before
arrival. Take its first occurrence. The path before it stays
strictly above $u$ and the first descent from $u$ lands at $z$.
Conversely concatenating such a prefix and descent recovers
the start. At depth zero only the first term contributes.
The identity includes multiples of three, which can occur as
records only at the start. A separate upper cutoff on $x$ would
have to be the same in every term of (1).

Write $c=\tfrac12\ln(4/3)$. With $x$ uniform on the positive
integers through $X$, let $\pi_B(z)$ be the limiting probability
that the first odd site at most $B$ is $z$, allowing time zero.
Misses are left out. The limits satisfy
$$
 f(z)=\lim_d F_d(z)=c\pi_z(z),\qquad
 h_B(z)=\lim_d H_{B,d}(z)=c\pi_B(z).                           \tag{2}
$$

Indeed use the
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|first visit partition in L14169 (1), (3) to (6)]]
at the fixed target $z$. For the first equality retain just
visitors with every earlier shortcut site strictly above $z$.
This is equivalent to the odd restriction since earlier even
sites are strictly above the next odd site. Each strict prefix
ending at a cut $a$ stays strictly above $a$ before arrival.
Thus the test keeps or rejects the entire piece according as
the suffix from $a$ through the first visit passes or fails
the test. This works even at an even cut before cycle entry.
The separate cycle starts vanish at large depth and have zero
density. Initial halvings preserve the test, so summing over
the doubles of an odd start with half reciprocal weight gives
exactly its odd reciprocal weight.

For each retained piece the limit as the odd count tends
to infinity is $c$ times its density by L14169 (3) and the
strict size law in `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
(`strict_size_law`, `first_visit_series`). Both tails are
bounded by a constant times the sum of $1/a$ over omitted cuts,
which tends to zero by L14169 (4). This proves the first
equality for units. A multiple of three has only its own
initial doubles as visitors. Finally the same partition as
(1) holds for the events defining $\pi_z(z)$ at every finite
$X$, without depth indices. Subtract the finite sum in (1)
and pass to the two limits to get the second equality.

## A bound uniform in depth

There is an absolute $s_0<0.906311$ such that for every set
$A$ of $k\ge1$ units at most $B$,
$$
 \frac{k}{B}\ll\sum_{z\in A} h_B(z)
 \le\sum_{z\in A}\sup_{d\ge1}H_{B,d}(z)
 \ll B^{s_0-1}+\frac{k}{B}(1+\log(B/k))^3.                    \tag{3}
$$
The exponent $s_0$ uses the finite-place rational Subspace
Theorem and the three integer vector checks of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
Depth zero would add $1/z$ even at fixed small $z$.

For the lower bound choose the least $g\ge1$ with
$2^gz\equiv4\pmod9$ and $u=(2^gz-1)/3>B$. Two has order
six modulo nine, so $u\ll B$ and $u$ is an odd unit.
Appending one return gives $H_{B,d+1}(z)\ge F_d(u)$.
The strict arrivals in the
[[research/models_computation/tao_power_rate/minimum_increments|proof of (8)]]
give $f(u)\gg1/u$.

For the upper bound let $y$ be the unique $2^jz$ in $(B,2B]$.
Here $j\ge1$. From an odd start above $B$, the first shortcut
entry to $[1,B]$ is a halving. Its preceding site must be $y$
since successive halvings from there end at $z$. All sites
through $y$ exceed $B$. The count of odd departures through
arrival at $y$ equals $d$.

Cut at the earliest minimum of $2^{\sigma i}T^ix$ through
this visit to $y$, with $\sigma$ chosen below. The cut $a>B$
determines the first crossing from there and hence both $y$
and the number of odd departures left to it. For any fixed
$d$ the strict prefix therefore costs $O(1/a)$ by
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423 (6) and its extension to even terminals]].
Indeed summing the duration convolution at a given count costs
at most the absolute sum of its errors. The cut can be even
only at $y$ since halving decreases tilted height. At this
terminal the last gap may stop before the next odd site.
The empty prefix at an even terminal contributes nothing from
odd starts. Each cut has only one label so it suffices to
bound the sum of $1/a$ over all possible cuts.

Use the
[[theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers/_proof|image and parity estimates of L14539, Sections 1 and 2]].
Fix an integer $K\ge1$ and $1/2<\xi<s_0<0.906311$ with
$|T^{Km}[1,2^m]|\ll2^{\xi m}$ on integer starts by L14098.
Take $0<\sigma\le1/128$ so small that $\xi+K\sigma<s_0$
and $50K\sigma<1/2$.

On $X/2<a\le X=2^m$ with $X>B$, put
$$
 n=\begin{cases}
 \lceil40\log(X/k)\rceil & \log(X/k)\le m/50,\\
 Km & \text{otherwise}.
 \end{cases}
$$
Thus $1\le n\le Km$ and $n\le50K(1+\log(X/k))$.
First consider cuts with at least $n$ steps left to $y$.
In the first case $n\le m$. The survival estimate in the proof
of L14539 (8) bounds the number satisfying the tilt through $n$ by
$O(X2^{-n/40})=O(k)$. In the second case, with $J$ odd
departures through $n$ steps, the product of step ratios gives
$$
 0\le 2^n3^{-J}T^na-a
   =a\left(\prod_{i<n,\ T^ia\ {\rm odd}}
            (1+1/(3T^ia))-1\right)\ll n2^{\sigma n}.
$$
Indeed $T^ia\ge2^{-\sigma i}a$ and $n2^{\sigma n}/X$ is
bounded. Counting images and the $n+1$ choices of $J$ gives
$O((1+n)^2 X^{\xi+K\sigma})=O(X^{s_0})$ cuts. Summing these
two bounds with weight $2/X$ costs $O(k/B+B^{s_0-1})$.

For the other cuts let $0\le t<n$ be the time to $y$.
The same product through $t$ has logarithm $O(n/B)$ since
all sites exceed $B$, and also $O(n2^{\sigma n}/X)=O(1)$.
Consequently
$$
 a\le 2^t3^{-J}y\ll a,\qquad
 0\le 2^t3^{-J}y-a\ll nX/B
$$
with $J$ now the odd count through $t$. At fixed $t,y,X$
only $O(1)$ integers $J$ meet the first condition. For each
there are $O(nX/B)$ choices of $a$. The shell costs
$O(kn^2/B)$ in reciprocal weight. The tilt gives
$X<4B2^{\sigma n}$, so
$$
 \log(X/k)<2+\log(B/k)+50K\sigma(1+\log(X/k)).
$$
This bounds both $n$ and the number of contributing shells
by $O(1+\log(B/k))$. Summation proves (3).

## Conservation and a missing contraction

Let $B$ grow in (1) after taking $d\to\infty$. The singleton
bound (3) gives
$$
 f(z)=\sum_{p(u)=z}f(u),\qquad
 h_B(z)=\sum_{u>B,\ p(u)=z}f(u).                              \tag{4}
$$
There is no contribution from records at infinity. Summing
the finite subtraction in (1) instead gives
$$
 \sum_{z\le B}h_B(z)-f(1)
   =\sum_{1<z\le B,\ L_z=\infty}f(z).                         \tag{5}
$$
By (2) the total on the left before subtraction tends to $c$.
Indeed a miss requires the site minimizing $2^{i/16}T^ix$
to exceed $B$. Its limiting law is a probability on odd sites by
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].

For a fixed unit $z>1$ and $B\ge z$ let $A_B(z)$ be the
units through $B$ reaching $z$ by iterating $p$, including
$z$ itself. Iteration stops on an undefined value. Partition
at the first entrance through $B$ in (2) to obtain
$$
                  f(z)=\sum_{u\in A_B(z)}h_B(u).              \tag{6}
$$
In fact the first odd site at most $z$ is $z$ precisely when
the successive strict records from that entrance include $z$.
Entrance labels divisible by three have zero limiting mass.

In particular writing $r_B=|A_B(z)|/B$, we have
$$
 \frac{f(z)}{(1+\log z)^3}\ll r_B\ll f(z)
       \qquad(B\ge z^C).                                    \tag{7}
$$
Here $C$ is an absolute constant large enough that the power
error in (3) is at most $f(z)/2$, using $f(z)\gg1/z$.
The upper bound follows directly from (3) and (6). For the
lower bound, $f(z)\ll r_B(1+\log(1/r_B))^3\ll\sqrt{r_B}$.
Thus $\log(1/r_B)\le2\log z+O(1)$. Substitute this in the
first inequality.

## Why arrival counts alone cannot contract

For every odd unit $z>1$, uniformly for $B\ge z^4$,
$$
 r_B=\frac{f(z)}{3c}+O((\log B)^{-25/206}).                    \tag{8}
$$
No condition on the orbit after reaching $z$ is needed.

Let $q_z(x)$ indicate that the first odd site at most $z$ is
$z$. It has mean $f(z)/c$ by (2). Take the odd sites through
$z$ as the finite target in
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159, the uniform finite target bound]],
with $R=z$ and height $\log(B/z)$. The average of $q_z$ through
$B$ has error $O((\log B)^{-25/206})$ from that mean.

For $x>z$ the indicator is unchanged by a shortcut step.
Thus the number of adjacent changes through $B$ is
$O(z\sqrt B+B/\sqrt{\log B})$ by `neighbours_coalesce` (iii)
in `paper/parts/p02_two_starts/pair_law.tex`.
On each block of six consecutive integers without a change,
exactly one third of the indicated starts are odd units.
A block with a change costs at most six, as does the last
partial block. An odd unit through $B$ is indicated exactly
when it belongs to $A_B(z)$. This gives (8).

In particular $r_D/r_B\to1$ for **every** fixed $z$, uniformly
in $D\ge B$ as $B\to\infty$. Since $f(z)\gg1/z$, the same
holds as $z\to\infty$ for $D\ge B\ge2^{z^9}$. A contraction
by a fixed factor cannot follow from increasing the entrance
cutoff alone, even for a target known to descend. The
comparison (1) in the
[[research/models_computation/tao_power_rate/collatz_proof|proof sketch]]
also uses what happens after the first visit.
