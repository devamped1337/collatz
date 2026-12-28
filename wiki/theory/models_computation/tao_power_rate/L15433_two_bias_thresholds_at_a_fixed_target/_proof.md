---
name: theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof
desc: |
  Split strict inverse words into blocks with exponentially small
  long tails. A Taylor polynomial in the bias then controls the
  absolute errors of the binomial recurrence. Restoring each
  visitor's actual suffix gives the two thresholds.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_index|the bias and count formulas of L15433]].
We derive the strict estimates using the residue comparison of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
and use [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
for a positive lower bound. The
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words|calculation with initial words]]
finishes the proof for moving targets.

## 1. Two bounds on ordinary paths

Put $\theta=\log_2 3$, $\sigma=1/16$, and
$\alpha=(1-\sigma)/\theta>1/2$. For a path from $x$ to $z$ in
$l$ shortcuts with $h$ odd departures put
$$
 w=3^h2^{-l},\qquad U=z-wx,\qquad
 D=\frac{wx}{z}
   =\prod_{0\le j<l,\ T^jx\ {\rm odd}}\frac{3T^jx}{3T^jx+1}.
$$
In particular $U\ge0$. Reading a path backwards, let $x_i$ be
the site at distance $i$ from $z$, $k_i$ the count so far, and
$w_i=3^{k_i}2^{-i}$. Then
$$
 U=\frac13\sum_{i=1}^l [x_i\ {\rm odd}]w_i,\qquad
 T^l x\le w(x+2^l).
 \tag{1}
$$
For the inequality divide the offset by $w$ and sum the powers
of two. In every interval of $2^l$ consecutive starts all length
$l$ parity words occur once. In fact extending a class modulo
$2^j$ to its two classes modulo $2^{j+1}$ changes the value at
$j$ by the odd number $3^{J_j}$ between corresponding starts.

There are absolute $D_*,\eta>0$ such that on a segment with
distinct sites before its endpoint,
$$
 D\ge D_*,\qquad \#\{\text{departures at sites}\le R\}\ll R^{1-\eta}.
 \tag{2}
$$
Take $l=\lfloor\log_2 R\rfloor$ and omit the last $l$ departures.
Among integers up to $R$ only $O(R e^{-c l})$ have more than
$3l/5$ odd departures in $l$ steps, by parity counting and the
binomial tail. Each other image at time $l$ is at most
$2R\,3^{3l/5}2^{-l}$ by (1). The images along the retained
segment are distinct. Since $3^3<2^5$, this proves the count.
Summing the reciprocals by dyadic intervals proves the product
bound. The same argument counts one lap of any cycle.

A strict path to $z$ has $x_i>2^{\sigma i}z$ at every positive
distance. Then $w_i<2^{-\sigma i}$, so $U\le
1/(3(2^\sigma-1))<8$. At the first failure at distance $i$
the preceding successful inequalities and the last factor at
least $3/4$ still give $w_i x_i/z\gg1$. Thus
$$
                k_i\ge\alpha i-O(1).
 \tag{3}
$$

## 2. The fair row and a prescribed residue

Write $D_l^p(h,z)$ for the sum of $(3p)^h q^{l-h}$ over strict
paths of length $l$ and count $h$ to $z$, with $q=1-p$. The
empty path is strict. Use zero for impossible indices. Write
$D_l^p(h,z\mid c,Q)$ to restrict the starts to $c\bmod Q$.
For arrays use $\|V\|=\sup_z\sum_h|V(h,z)|$. Let $b_p$ act by
convolution in count with $(q,p)$ and put
$$
 E_l^p=D_l^p-b_p D_{l-1}^p.
$$
For every $B>0$ there is $\epsilon_B>0$ such that at $p=1/2$
$$
 \|E_l^p\|+\|Q D_l^p(\cdot,\cdot\mid c,Q)-D_l^p\|
     \ll_B (1+l)^{-B}\qquad (Q\le 2^{\epsilon_B l},\ Q\ {\rm odd}).
 \tag{4}
$$

Here are details of the fair comparison. This is the total mass
case of the strict row argument in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
under “Strict arrival and its offset”. Fix $h\le\alpha l+1$,
$w=3^h2^{-l}\le3\cdot2^{-\sigma l}$, and $t=\lfloor l/256\rfloor$.
Use all positive integers with $0\le z-wx\le9$. Their number
$M$ is comparable to $1/w$ for large $l$, since $z\ge1$.
Retain the tests only at reverse distances $i\le l-t$. The
state $(T^t x,J_t(x))$ determines the endpoint, count, and
remaining tests. Apply L13897 (1) with step one,
$t\ge(\log_2 M)/512$ for large $l$, shrinking $\epsilon_B$ to
admit $Q$ since $\log_2 M\gg l$. Counting class sizes to within
one, the error after multiplying the class count by $Qw$ and
the total count by $w$ is $O_B(l^{-B-2}+Qw)$.

A discarded path failing at $i>l-t$ has at least
$\alpha v-O(1)$ odd bits in the last $v=i-(l-2t)$ of its
first $2t$ steps, by (3) and the successful test at $l-2t$.
Here $t<v\le2t$. On each full period of $2^{2t}$ starts in
either progression the parity words are uniform since the
step is odd. The binomial tail summed over $v$ gives a loss
$O(e^{-c_0 t}+Qw 2^{2t})$ in the weighted counts. Shrink
$\epsilon_B$ again. This proves the residue bound on summing
over $h$, since larger counts cannot occur on strict paths.

To obtain the first bound in (4), prepend one step to a strict
path of length $l-1$. A doubling in reverse always works. An
odd predecessor exists precisely for starts $2\bmod3$, so its
fair multiplier $3/2$ gives coefficient $1/2$ by the residue
estimate just proved. The new strict test can fail only at
$i=l$. Before testing, the offset is at most $8+w/3\le9$
for large $l$. Apply the same loss bound at $Q=1$. This gives
(4), absorbing bounded lengths in the constants.

## 3. The recurrence with a changing bias

On a nonempty strict path take the **last** minimum of
$B_i=\log_2(x_i/z)-\sigma i$ over $1\le i\le l$. The reverse
segment ending there is a complete block. Its last height is
at most every earlier positive-date height. Every strict
continuation works, since its heights relative to the end
of the block are strictly positive. This gives a unique
factorization into complete blocks.

Let $A_d(p)$ sum over complete blocks of length $d$ at $z$.
For a block of count $k$ ending at $u$ use the input array
at $u$, shift count by $k$, and multiply by $(3p)^k q^{d-k}$.
There are $c,\epsilon>0$ such that in operator norm
$$
  \|\partial_p^j A_d(p)\|\ll_j e^{-cd}
       \qquad (|p-1/2|\le\epsilon,\ j=0,1,\ldots).
 \tag{5}
$$
Indeed $B_i=(1-\sigma)i-\theta k_i+O(1)$ by (2).
For $v=\lfloor d/32\rfloor$, comparing $B_{d-v}$ with
$B_d$ gives $J_v(u)\ge\alpha v-O(1)$. This still holds if
$B_d$ is within any fixed constant of the minimum. At each
count $k$, the interval for $u$ has length at most $8/w_d$.
Cover it by full periods of $2^v$ consecutive starts.
Since $w_d^{-1}>2^{d/16}$ the binomial bound gives
$O(e^{-c_1d}/w_d)$ choices. Each determines the path and
costs $w_d$ at the fair bias. Sum over $k$ and allow a factor
$O_j((1+d)^j(1+2\epsilon)^d)$ for the change of weights and
derivatives. This proves (5).

Write $\Delta$ for the array supported at duration and count
zero, equal to one there for every target. Using convolution
in duration, the block partition gives
$$
 D^p=\Delta+A(p)*D^p,\qquad E^p=J^p+A(p)*E^p,
 \quad J_l^p=\Delta_l-b_p\Delta_{l-1}.
 \tag{6}
$$
The count shifts commute with $b_p$. For fixed $a,C>0$,
$|p-1/2|\le C N^{-a}$, and every $B>0$ we claim
$$
            \|E_l^p\|\ll_{B,a,C}(1+l)^{-B}
                           \qquad (0\le l\le N).
 \tag{7}
$$
This also holds for each fixed derivative with its own constant.

Set $\delta=|p-1/2|$ and let $P_l$ be the Taylor polynomial of
$E_l^p$ at $1/2$ through degree $m$. Each entry of $E_l^p$ is
the fair entry times $(2p)^h(2q)^{l-h}$. Thus every fixed
Taylor coefficient decreases faster than every inverse power
of $1+l$ by (4). In
$$
        P_l-J_l^p-\sum_{d=1}^l A_d(p)P_{l-d}
$$
all derivatives through order $m$ vanish at $1/2$ by (6).
By (5) the next derivative on $|p-1/2|\le\epsilon$ is
$O_{m,B}((1+l)^{-B})$, using convolution of an exponential
with the Taylor coefficient bounds. Hence the residual is
$O_{m,B}(\delta^{m+1}(1+l)^{-B})$.

At each total duration $j$ the sum of all products of the
block operators has norm at most $\|D_j^p\|$ by positivity
and uniqueness of factorization. Set $R=\max_{j\le N}\|D_j^p\|$.
Solving (6) for the difference and summing the residual with
$B=2$ gives $\|E_l^p-P_l\|\ll_m R\delta^{m+1}$. The definition
of the difference gives
$$
 R\le\sum_{l=0}^N\|E_l^p\|\ll_m 1+(N+1)\delta^{m+1}R.
$$
Choose $a(m+1)>\max(1,B)$. Then $R$ is bounded and the error
from $P_l$ proves (7). The scalar multiplier formula bounds
each fixed derivative by the same estimate times a fixed
power of $1+l$, absorbed by increasing $B$.

## 4. Local counts and columns

Let $b_{l,p}(h)=\binom lh p^h q^{l-h}$ and put
$K_z=\sum_{l,h}E_l^{1/2}(h,z)$. The series converges absolutely
uniformly in $z$ and gives the limit of the fair strict row
masses. For $1\le d\le N$ in the window of (7),
$$
 D_d^p(h,z)=K_z b_{d,p}(h)+O(d^{-1}+\delta d^{-1/2}).
 \tag{8}
$$
Indeed convolve $E_l^p$ with $b_{d-l,p}$ and sum over
$l\le d$. For $l\le d/2$ the cost per entry in replacing the
shifted binomial by $b_{d,p}(h)$ is $O(l/d)$ before multiplying
by the error mass. A spatial first difference at duration
$r$ is $O(1/r)$ by integrating
$|1-e^{it}|\,|q+pe^{it}|^r$ on the circle. A time difference
is a multiple of a spatial difference. Now use (7) on both
the moment in $l$ and the tail and use its derivative bound
to replace the sum of the masses by $K_z+O(\delta+d^{-1})$.
This proves (8). At even $d$, $h=d/2$, the strict lower bound
of L14147 now gives
$$
 K_z\asymp1\quad(3\nmid z),\qquad K_z=0\quad(3\mid z).
 \tag{9}
$$
In the latter case all inverse steps are doublings.

Put $C_j(p,z)=p\sum_{d\ge0}D_d^p(j,z)$, zero for $j<0$.
For $0\le j\le N$,
$$
 \begin{aligned}
 C_j(p,z)&=\sum_{l\ge0}\sum_{h\le j} E_l^p(h,z),\qquad C_0(p,z)=1,\\
 |C_j(p,z)-C_j(1/2,z)|&\ll\delta,\\
 \sum_{i\ge j}|C_{i+1}(1/2,z)-C_i(1/2,z)|
      +|C_j(1/2,z)-K_z|&\ll_B(1+j)^{-B}.
 \end{aligned}
 \tag{10}
$$
The first line sums the convolution, since
$\sum_{d\ge0}b_{d,p}(r)=1/p$ for $r\ge0$. For $l>C_0' N$
with $C_0'$ large, the entries at counts through $N$ and
their first derivatives are exponentially small in $l$ in
summed norm. Indeed each word determines at most one start,
so use $\binom lh (3p)^h q^{l-h}$ and the preceding row
with $p$ near $1/2$. For instance sum with an extra factor
$4^{N-h}$ and use $q+3p/4<1$. This justifies the summations.
Use (7) through $C_0' N$ with an enlarged window constant.
At $p=1/2$ each extra count uses just its column of $E$,
so (4) proves the last line.

## 5. The cut and the delay series

Off cycles put $\mathcal W_y=\{y\}$, $\mathcal C_y=\varnothing$.
On a cycle $\mathcal C_y$ use the nonperiodic sites $w$
with $Tw\in\mathcal C_y$ for $\mathcal W_y$. Use $L_y$
of the statement. Following the first-minimum argument in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
under “The first minimum before a visit”, separate starts
in $\mathcal C_y$ and cut every other first visit at the
earliest minimum of $2^{\sigma t}T^t x$ through its visit
to $w\in\mathcal W_y$. This gives a strict path to $z\in L_y$
followed by its actual suffix. Explicitly $L_y$ consists of
the sites $z$ visiting a $w\in\mathcal W_y$ with
$2^{\sigma t}T^t z\ge z$ through that visit. Such a $z$
can itself serve as start. Conversely every strict path to
$z$ works. The site $w$ is nonperiodic, so it cannot have been
visited earlier. In the periodic case no path can leave the
cycle to reach $w$. Strict inequalities before the cut and
weak ones afterwards give uniqueness even at a tie.

For some $\eta>0$, uniformly in $y$,
$$
 \#\{z\le R:z\in L_y\cup\mathcal C_y\}\ll R^{1-\eta},
 \qquad
 \sum_{z\in L_y\cup\mathcal C_y,\ z>R} z^{-1+\eta/2}
          \ll R^{-\eta/2}.
 \tag{11}
$$
Indeed (2) bounds the number of cycle sites through $R$ by
$O(R^{1-\beta})$ for some $0<\beta<1$. The same holds for
$\mathcal W_y$ since $Tw\le2w$ and there are at most two
parents. In $[2^m,2^{m+1})$ use $l=\lfloor\beta m/4\rfloor$.
Cuts reaching $w$ in fewer than $l$ steps number at most
$O(2^l 2^{(1-\beta)(m+1+l)})$. Otherwise (1) and the minimum
test imply $J_l(z)\ge\alpha l-O(1)$, saving a power by the
parity count. Sum over $m$ and then sum with the indicated
weight to get (11).

Fix $y$ prime to three. With $a_z=t_y(z)$, $k_z=J_{a_z}(z)$
and $D_z=z3^{k_z}2^{-a_z}/y$, set
$$
 M_y(k)=\sum_{z\in L_y,\ k_z=k}\frac{D_z K_z}{z}.
$$
Then the threshold in the statement satisfies
$$
 A_y(\tau)=\liminf_{k\to\infty}\frac{-\ln M_y(k)}{k^\tau},
 \qquad 0<\tau<1,
 \tag{12}
$$
where $-\ln0=\infty$. For unit cuts this follows by the
series test, (2), and (9). For the other cuts first set aside
the finite $\mathcal W_y$. Any remaining nonunit cut $z$ is
odd since a halving would fail the weak minimum test. Its
successor $u=Tz$ is a unit. Cut the path from $u$ to $w$
at its own first minimum $v$ at distance $l$ from $u$.
This is a unit in $L_y$. Then
$$
 2^{\sigma l} v\le u\le 2z\le2^{1+\sigma(l+1)}v,
 \qquad k_z\le1+l+k_v.
$$
The strict path to $v$ has final reverse height bounded above
by $1+\sigma$. The proof of (5) therefore gives total
$\sum v/u\ll e^{-c l}$ at each $v,l$, using (2) to compare
$v/u$ with the fair weight. Since $z\mapsto u$ is injective
on odd sites, $1/z\le2/u$, and
$(1+l+k_v)^\tau\le(1+l)^\tau+k_v^\tau$, convergence on the
unit cuts implies convergence on all cuts at the same exponent.
This proves (12).

If the series converges at $b>0$, its individual terms imply
$k_z^\tau\ll_y \ln(2z)$. Now
$$
 a_z=\theta k_z+\log_2(z/(yD_z))
 \tag{13}
$$
and the strict prefix has duration at most $16\log_2(x/z)$.
This gives the visitor bound, including the finitely many cycle
starts. Conversely that bound on the cuts and (11) give
convergence at sufficiently small $b>0$.

## 6. The odd clock

Write $s=-\log_2 q$, $v=\ln((2^s-1)/3^{s-1})$. Every path of
duration $l$ and count $h$ has weight $e^{v h}(3^h2^{-l})^s$.
For odd $y$, sum weighted first visits over all shortcut
durations at count $n$ and multiply by $p$. This equals
$W_n^\flat(p,y)$ since the initial halvings are free to vary,
with sum of weights $1/p$. Grouping by cuts gives
$$
 y^{-s}W_n^\flat(p,y)=
 \sum_{z\in L_y}(D_z/z)^s e^{v k_z} C_{n-k_z}(p,z)
 +p\sum_{z\in\mathcal C_y,\ k_z=n}(D_z/z)^s e^{vn}.
 \tag{14}
$$
The full version sums over further laps. For a cycle of
duration $P$, count $Q$, and multiplier $r=3^Q2^{-P}<1$,
each lap costs $r^s e^{v Q}$ and removes $Q$ from the
available count. The inequality $r<1$ follows from (1) and
the positive offset. At a fixed cycle the lap weights are
bounded by $\rho^l$ for $l$ laps and some $\rho<1$ near
$p=1/2$.

For $p\le1/2$ close to $1/2$ we have $v\le0$, since
$v'(1)=\ln(4/3)>0$ as a function of $s$. By (10) and (11),
dominated convergence in the shrinking window gives
$$
 c_y^\flat=y\sum_k M_y(k),\qquad
 c_y=c_y^\flat/(1-r)
 \tag{15}
$$
with $r=0$ off cycles. Positivity also follows from the strict
lower bound in (8)–(9) at $y$, using the strict column in (10)
for odd $y$. Strict paths give first visits.

Now $v n^{1-\tau}\to u>0$ from above the fair bias, so
$p-1/2=O(n^{-(1-\tau)})$. Take $0\le b<A_y(\tau)$, allowing
$b=0$ even if the threshold is zero. The sum over cuts at
each available depth through $n$ is bounded up to a fixed
factor by
$$
 \max_{0\le k\le n}\exp(vk-bk^\tau)
       =\max(1,\exp(vn-bn^\tau)),
$$
by convexity, (10), and convergence of the series at $b$.
The finite cycle part at its fixed first counts and the
geometric lap sum preserve this bound. If $u<A_y(\tau)$
take $u<b<A_y(\tau)$ for domination to recover (15).

A fixed unit cut gives the lower rate zero. At finite threshold
take $n\to\infty$ realizing (12) at $k=n$. Remove
$z>\exp(B n^\tau)$ from this mass with $B$ large enough to
lose a negligible fraction by (11). On the rest
$z^{1-s}\ge\exp(-o(n^\tau))$ and the column at zero is one.
Equations (9) and (14) therefore give the other lower rate
$u-A_y(\tau)$. Letting $b$ approach the threshold in the
upper bound proves the odd-clock assertion.

## 7. Fixed duration

At any auxiliary bias $p$ the normalized count divided by
$y^s$ is the sum of
$$
 (D_z/z)^s e^{v k_z}(r^s e^{vQ})^l
     \frac{D_d^p(h,z)}{b_{H,p}(j)},\qquad
 d=H-a_z-lP,\quad h=j-k_z-lQ.
 \tag{16}
$$
Use just $l=0$ on first visits or off cycles. A cycle start
uses $[d=h=0]$ instead of a strict array. This follows by
multiplying path weights and cancelling their common factor
at count $j$.

First take $p=j/H$ on the lower side of the fair bias.
For $j-H/2=O(\sqrt H)$ one can instead use $p=1/2$. In both
cases the denominator is comparable to $H^{-1/2}$. At
$d\ge H/2$ the ratio is bounded by (8) and tends to $K_z$
at each fixed cut and lap number by the central binomial
estimate. This part is dominated by (11) and the geometric
lap sum. For $d<H/2$ discard $z>2^{\epsilon H}$ or
$l>\epsilon H$ at exponentially small cost, using (7) for
the row bound. By (13), at the remaining terms
$k_z+lQ\ge(1/2+c)(H-d)$ for small enough $\epsilon>0$
depending on $y$. Thus $h\le pd-c'H$. Such strict mass is
$O_B(H^{-B})$ for every $B$. Indeed a contributing $d$ is
then of order $H$, and the convolution in Section 4 has
either an error at duration $\gg H$ or a binomial deviation
of order $H$. A pure cycle start is impossible here. This
proves (15) for the counts as well, including even targets.
The lower bound from L14147 gives $c_y^\flat>0$ also there.

For the upper side put $Y=H^{1-a}$, $X=H^{1-2a}=Y^\tau$.
At $p=1/2$ the log denominator is $-(2u^2+o(1))X$ by
Stirling's formula. Remove $z>\exp(BX)$ or $l>BX$ by
(11) and the lap bound, at exponentially small cost in $X$
for sufficiently large $B$. On the rest (13) gives
$$
         h-d/2=uY-\gamma k_z+o(Y),
         \qquad\gamma=1-\theta/2.
$$
For $k_z>LY$ with $L$ large, compare the fair prefix with
its weight at $p'=1/2-H^{-a}$. The log ratio is
$4H^{-a}(h-d/2)+O(X)$ uniformly for $d\le H$. The tilted
row is bounded by (7). Thus these terms are negligible
even after division by the denominator. A cycle start cannot
supply the required duration with the retained laps.

For $k_z\le LY$ we have $d=H-O(Y)$, $h/d=1/2+O(H^{-a})$.
Only units contribute. Apply (8) at $p'=h/d$ and remove
the tilt at this count. Uniformly,
$$
 D_d^{1/2}(h,z)=(1+o(1))K_z b_{d,1/2}(h).
$$
With $t=k_z/Y$ the log ratio of the two fair binomial
masses is
$$
     (4\gamma u t-2\gamma^2t^2+o(1))X.
 \tag{17}
$$
Indeed the quadratic loss in the numerator is
$2(h-d/2)^2/d$, and the logarithmic prefactors and
higher terms are $o(X)$ uniformly for bounded $t$.

Use the series at $b$ as in Section 6 and subtract $bt^\tau$
inside (17). Maximizing on $[0,L]$ and taking $b$ up to the
threshold gives the upper bound. At infinite threshold the
maximizers must tend to zero. A fixed unit cut gives the
lower rate zero. For a finite threshold and any $t>0$ take
$k\to\infty$ realizing (12) and round $H$ to the nearest
integer to $(k/t)^{1/(1-a)}$. Use no laps and choose $B$
large enough that the large-$z$ discard is negligible even
relative to $M_y(k)$. Then (17) gives the lower bound at
$t$. This argument uses the given sequence $j(H)$ throughout.

Under strict negativity for $t>0$, the portion
$\epsilon\le t\le L$ is negligible by taking $b$ sufficiently
close to the threshold, after fixing $\epsilon$. For
$k_z<\epsilon Y$ use (16) at $p=j/H$. Its binomial ratio
with strict numerator is bounded by (8). Here $s\ge1$ and
$$
 v k_z\le C_u H^{-a}k_z
          \le C_u\epsilon^{1-\tau}k_z^\tau
$$
since $Y^{1-\tau}=H^a$. Choose $\epsilon$ small enough to use
the convergent series and sum the laps geometrically again.
Each fixed term tends to its fair value. This proves the
claimed actual limit. Finally a positive threshold allows
strict negativity for sufficiently small $u>0$, since
$t^{1-\tau}(4\gamma u-2\gamma^2 t)$ has positive maximum
of order $u^{2-\tau}$. At zero threshold the supremum
in (17) is $2u^2$.
