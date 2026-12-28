---
name: theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_proof
desc: |
  Test real Fourier inversion against a representative of
  each necklace. Control additive collisions one column
  at a time, then exhibit a product with matching cost.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_proof

***

Use the notation of
[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/_index|L15966]].
All logarithms denoted by $\log$ are binary.

## 1. A lower bound from a smaller histogram

Write $e(y)=\exp(2\pi i y)$ and
$\widehat C(k)=\sum_v C(v)e(kv/D)$.
For a nonnegative integer histogram $C$ of mass $n>0$
and even $t\ge2$ set
$$
 E_t=D^{-1}\sum_k|\widehat C(k)|^t.
$$
This counts ordered tuples with the first half and
last half having equal sums modulo $D$, including
multiplicities. Suppose $P\ge\beta C$ on the grid
for $\beta>0$. Then for $1\le H\le D/8$,
$$
 (16\mathcal A_H)^{t-1}\ge
 \frac{(\beta n/(2(H+1)))^t}{8H E_t M}.
 \tag{1}
$$
For $H=1$ without any size condition,
$$
 \mathcal A_1^{t-1}\ge\frac{(\beta n/2)^t}{E_t M}.
 \tag{2}
$$

Indeed set $J=\lfloor D/(4H)\rfloor$ and
$\mu_l=(1-|l|/J)_+/J$. These probabilities have
Fourier sum $\Phi_J(y)/J$ where
$\Phi_J(y)=|\sum_{j<J}e(jy)|^2/J$ with $j$ starting
at zero. For $|l|<J$ use the complete first window
$$
 U_l=\sum_{0\le j<H}\frac{2(H-j)}{H(H+1)}R_r(lH+j),
 \qquad V_l=\sum_v C(v)\cos(2\pi lH(v-r)/D).
$$
In $\sum_l\mu_l U_l V_l$ average $l$ and $-l$.
For each $P$ term of argument $y=(v-r)/D$ the sine
part vanishes. The coefficient of $\cos(2\pi lHy)$ is
$(1+\Phi_H(y))/(H+1)\ge1/(H+1)$ before the factor
$P(v)$. Multiplying the two cosines gives a difference
and a sum, both nonnegative after averaging in $l$.
The difference at equal residues alone pays
$\sum_v P(v)C(v)/(2(H+1))\ge\beta n/(2(H+1))$.

The residues $lH$ in use are distinct and $D/J\le8H$.
Hence $\sum_l\mu_l|V_l|^t\le8H E_t$. By Hölder and
$|U_l|\le M$ the pairing is at most
$$
 (8H E_t M)^{1/t}
 \left(\sum_l\mu_l|U_l|\right)^{1-1/t}.
$$
The cost includes at least $HJ/(2D)\ge1/16$ times
that mean absolute window. This proves (1).
For (2) take $U_k=R_r(k)$ and $V_k$ at $H=1$ with
uniform weights over all frequencies. The difference
diagonal pays $\beta n/2$ and the moment costs $E_t$.

For fixed lengths and weights, splitting a word gives
$N(uv)=3^{p_v}N(u)+2^{|u|}N(v)$ with $p_v$ the weight
of $v$. On an independent product the transform thus
factors at each frequency, with arguments multiplied
by $3^{p_v}$ and $2^{|u|}$ respectively. Taking
magnitudes of products before adding over rectangles
costs at least the absolute real part after pooling.

## 2. Three moment estimates

Take $C$ from distinct words of common length $S$ and
weight $0<p<S$ with $0\le N\le XD$. Each modular
equality in $E_t$ lifts to a signed sum of numerators
equal to a multiple of $D$. There are at most $1+tX$
choices. For each lift the following are upper bounds
on the number of tuples. Write $u=p/S$ and use binary
entropy $H_2$.
$$
 \begin{aligned}
 &2^{tS H_2(u)}
    \left(\frac{1+|1-2u|^t}{2}\right)^S,
    &&\text{any runs},\\
 &z^{-2mt}\left(\frac{(1+z)^t+(1-z)^t}{2}\right)^S,
    &&\text{at most }m,\quad 0<z\le1,\\
 &2^t R^{-t}\left(\frac{1+\rho^t}{2}\right)^S,
    &&\text{exactly }m.
 \end{aligned}
 \tag{3}
$$
In the last bound put $a=m/p$, $b=m/q$,
$\rho=\max(|1-2a|,|1-2b|)$ and
$R=(ab)^m(1-a)^{p-m}(1-b)^{q-m}$ with $0^0=1$.

At column $i$ subtract all earlier contributions from
the specified integer and divide by $2^i$. Unless this
is integral there is no continuation. Its parity
prescribes the column parity because each possible
one contributes an odd coefficient. The prefix fixes
the exponents since the total weight is known.

With independent Bernoulli bits of mean $u$, either
parity has probability at most $(1+|1-2u|^t)/2$.
Every retained tuple weighs $2^{-tS H_2(u)}$. This
proves the first bound.

For the second use the integer-lift argument in
[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof|L15965, section 6]].
There the anchors only select the lift. Here we already
fixed it. Start with predecessor zero and pay $z$ per
change, waiving the forced change just after either
quota is exhausted. This leaves at most $2m$ charges
per word even for equal ends of one. With $k$ change
flags left after waivers, their prescribed parity costs
at most $((1+z)^k+(1-z)^k)/2$, bounded by the same
expression at $t$. Each leaf weighs at least $z^{2mt}$.

Finally guess all predecessor bits. Switch from one
with probability $a$ and from zero with probability
$b$ independently given the past. Before requiring
the last bits to match the guesses, the absolute
conditional expectation of the column sign is at most
$\rho^t$. Keep only matches at the end. Each tuple
then occurs for one guess with weight $R^t$, proving
the last bound.

## 3. Representatives and sizes

By [[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_index|L15910(a)]],
$S\ln2-p\ln3$ is bounded below by an inverse polynomial,
so $2^S/D=S^{O(1)}$. Write $x_i$ for $x$ at left
rotation by $i$. Splitting gives
$2x_{i+1}=3^{w_i}x_i+w_i$. The minimum $y>0$ departs
on a one since halving decreases the state. Multiplying
ratios around the word gives
$$
 \frac D{2^S}=1-\prod_{i:w_i=1}
 \left(1-\frac1{3x_i+1}\right)\le\frac p{3y}.
$$
If $y<1/2$ its immediate successor lies in $[1/2,5/4]$.
Thus either full fixed-run family has $n=B/S$
representatives, one per necklace, with
$X=(p+2)2^S/D$. In the pool use the minima themselves,
giving $n=|F|/p$ since exactly $p$ cuts start on one.

At a fixed bin record the minimum cut $i$, its prefix
weight $j_i$ and $\lfloor y\rfloor$. Its fractional
part is known by $2^iN(\sigma^iw)=3^{j_i}N(w)+D N(w_{<i})$
where $\sigma$ rotates left. The parity of each
odd-denominator state fixes its bit by the recurrence.
Thus $C_F\le A$. We use the positive product estimates
of [[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof|L15965]]
for any subfamily,
$$
 C_F\le P_F<C_F+1/2,\qquad \sum_v P_F(v)\le2|F|.
 \tag{4}
$$
In particular the second bound is a sum over all bins.

Counting marks with powers included by pointing one
run start gives
$$
 L(p,q,m)=\frac Sm\binom{p-1}{m-1}\binom{q-1}{m-1}.
 \tag{5}
$$
Indeed the two positive compositions give all run
lengths. For $m=o(S)$ growing as in (a), binomial
bounds give $\log L=2m\log(S/m)+O(m+\log S)$.
For a repetition factor $h\ge2$ dividing all totals,
replace $p,q,m$ by $p/h,q/h,m/h$ in (5). Its log
is at most $m\log(S/m)+O(m+\log S)$ uniformly.
Even summing over $S$ choices gives $o(L)$ words.
Thus $B\sim L$, $\log S=o(\log B)$ and $\log B=o(S)$.

In the pool $\log |F|=SH_2(u)+O(\log S)$. Indeed
$\binom Sp$ is between $2^{SH_2(u)}/(S+1)$ and
$2^{SH_2(u)}$ by the modal binomial probability.
Powers cost at most $S2^{SH_2(u)/2}$, a single run
costs $S$, and the retained odd fraction is $u$.
The successive distances between ones including the
wrap are the ordered parts in L15910. Periods of bits
map ones to ones, and a period in parts gives a bit
period by summing the corresponding distances.
Exactly $m$ distances exceed one. The feasible pairs
there are in the strip since $(16/5)^4<2^7$.

## 4. Absolute costs and the mass tradeoff

For (a) use the small representatives in (3) with
$z=\sqrt{m/S}$ and any fixed even $t$. The even
polynomial is $1+O_t(m/S)$. Including the lifts gives
$E_t\le B^{t/2+o(1)}$, optimal in exponent by equal
halves. For $M\le B^c$ equation (1) gives
$$
 \liminf\frac{\log\mathcal A_H}{\log B}
 \ge\frac{t(1/2-\theta)-c-\theta}{t-1}.
$$
Here $8H\le D$ eventually. Let $t$ increase after
taking the lower limit. For either specified histogram
Parseval and (4) give
$\mathcal A_H\le\mathcal A_1\le(\sum_v P(v)^2)^{1/2}
\le B^{1/2+o(1)}$. On the deleted frequencies Cauchy
adds the saving $B^{-\epsilon/2}$ to this upper bound.
The difference of the two sign contributions before
deletion is $P(r)$, at most polynomial in $S$.

For (b) take $t=4$ in the first bound of (3).
Substitution into (1) gives
$$
 3\log\mathcal A_H\ge
 S(1-H_2(u)-\log(1+|1-2u|^4))-5\log H-O(\log S).
$$
Here $4/7<u<.631$, $H_2(u)\le H_2(4/7)<.986$ and
$\log(1+.27^4)<.008$. Thus the right side exceeds
$.001 S-O(\log S)$, sufficient for (b) and the two
signs by the same polynomial peak bound.

For (c), in (a) the exact-run law has
$$
 LR=\frac{Sm}{pq}\Pr(\operatorname{Bin}(p,a)=m)
                     \Pr(\operatorname{Bin}(q,b)=m).
$$
Both probabilities are modal, so $R^{-1}\le B S^{O(1)}$.
Eventually $\rho\le1-2m/S$. Take even $t$ of order
$S/m$ with constant large enough in terms of $\epsilon$
that $\log(1+\rho^t)\le\epsilon/4$. Use (2) and
the last line of (3), retaining $2^t$ and $1+tX$
in the error. Then
$$
 (t-1)\log\mathcal A_1\ge S(1-\epsilon/4)-\log M
       -O(t\log S)\ge\epsilon S/2
$$
eventually, since $t\log S=o(S)$ and $D<2^S$
(take $0<\epsilon\le1$, larger values are vacuous).
In the pool use the first line instead, with a large
constant even $t$ such that $\log(1+.27^t)\le\epsilon/4$.
This proves both rates. The constant function $\max C_F$
has only its zero Fourier coefficient and gives the
asserted sharpness.

## 5. Products at a physical cut

Take $S=\lceil p\log 3\rceil$ so that $\omega=3^p/D>1$.
Put $a=b=\lceil10(1+\theta)\log B\rceil$. Use words
$1^a v0^b$ with core totals $P=p-a$, $Z=q-b$ and $m$
runs. Split each of these three totals as evenly as
possible into two and place the higher density of ones
first. In each half take one rotation per necklace,
powers allowed, whose every prefix lies on or above
the chord of cumulative ones. A cut at a minimum of
the deviation achieves this. Both pieces start with
one and end with zero. Their concatenation satisfies
the chord condition by the density order. Runs add
and the padding merges with the end runs.

For totals $P,Z,m$ this selection has at least
$\lceil L(P,Z,m)/(P+Z)\rceil$ choices before splitting.
Applying (5) to each half gives log size
$m\log(S/m)+O(m+\log S)$ there, since $a,b=o(S)$.
The fixed cut recovers both choices. Numbering ones
from zero, one $j$ in the core has position at most
$j(P+Z)/P$. Consequently
$$
 \begin{aligned}
 N(v)&\le P\max(3^P,2^{P+Z}),\\
 N(w)&=3^p+2^a(N(v)-3^P),\\
 |N(w)-3^p|&\le E=(p+1)\max(2^a3^P,2^{S-b}).
 \end{aligned}
 \tag{6}
$$
Here $E/D<1/(8H)$ eventually and $2^aN(v)/3^p<1/3$.
A period at most $a$ forces all ones. For a longer proper period $l$ dividing $S$,
the bit at position $l$ repeats the initial one of
the padded word. It lies in the core and has $pl/S$
earlier ones. Thus it contributes $2^l3^{-pl/S}/3\ge1/3$
to $2^aN(v)/3^p$, impossible. By the rational
separation estimate in the proof of L15965 at multiplier
one, $\|\omega\|\ge2^{-O((\log S)^2)}$ in this range.
Indeed the nearest integer $k$ is positive and polynomial
in $S$. Use (6) there with $k/(k+1)$ of bit height
$O(\log S)$. The form has magnitude
$|k-\omega|/(\omega(k+1))$ and cannot vanish since
$D>1$ eventually and $\gcd(3^p,D)=1$.
As $(\log S)^2=o(\log B)$, all $x$ exceed $1/2$,
lie in an interval of diameter below $1/(4H)$ and
satisfy $\|x\|\ge B^{-o(1)}$. The numerators are
distinct since at the first different bit their
difference has exactly that binary valuation.

The kernel estimate follows immediately. The lower
bound uses all product words in (1) and (3), since
$x$ is polynomially bounded. For either window divided
by $H$, its exponential sum $f(x)$ on $0\le j<H$
satisfies $|f(x)|\ll1/(H\|x\|)$ by summation by parts.
For arbitrary complex $b_w$,
$$
 \frac HD\sum_{|l|\le D/H}
 \left|\sum_w b_w e(lH x_w)\right|^2
 \ll\sum_w |b_w|^2.
$$
Indeed majorize the cutoff by $2(1-|l|/J)_+$ with
$J=\lceil4D/H\rceil$. The diagonal after expansion
is bounded. Off the diagonal use
$\Phi_J(y)\le1/(4J\|y\|^2)$ and
$\|H(x_w-x_v)\|=H|N(w)-N(v)|/D$. Absolute row sums
are bounded by summability of reciprocal squares over
distinct integers. Apply $2|b_w b_v|\le|b_w|^2+|b_v|^2$.
Taking $b_w=f(x_w)$ and using Cauchy gives the upper
bound $B^{1/2+o(1)}/H$ for complete blocks. The two
ends cost $O(HB/D)$, negligible since $\log B=o(S)$.
No coprimality of $H,D$ is needed.

## 6. Two moduli on the same words

Use the totals in (d), $T=3^p$ and
$(a,b,r,j)=(136500,79800,50000,80004)$.
Here $\gcd(S,p)=1$, so $B=L(p,q,m)$. Use (6) with
the two triples $(27018,15828,970)$ and
$(27019,15829,971)$ in that order. Use exactly
$$
 c(P,Z,m)=\left\lceil
 \binom{P-1}{m-1}\binom{Z-1}{m-1}/m\right\rceil
$$
distinct favorable rotations for each triple, chosen
from separate necklaces within each half. The two
counts have bit lengths $11262,11271$, and their
product lies in $(2^{22531},M_0]$ where
$M_0=c(p-a,q-b,m)$. Extend to $M_0$ with arbitrary
additional distinct favorable cores, possible by (5).
The estimates for this size hold for any such selection.
The bit lengths of $D,B,M_0$ are $301971,29730,22562$.
We have $T>15000000D>0$, $2^{79750}E<D$ and
$2^{r+29740}E<D$. Thus all anchors pass the mask.

For a single lift with length $s$, the second line
of (3) at $t=4,z=1/v$ gives
$$
 (v^4+6v^2+1)^s v^{8m-4s}.
$$
At $s=S,v=16$ this is below $2^{72213}$, and
$4(p+2)2^S/D<2^{45}$ gives fewer than $2^{46}$ lifts.
The full families have $n=B/S>2^{29729-19}$ witnesses
and $M\le2B<2^{29731}$ by (4), where $\ell=404$.
For $H=2^{1000}$ equation (1) gives
$$
 3\log(16\mathcal A_H)>
 4(29729-19-1002)-72213-46-1003-29731>3(3900+4).
$$

Let $Z_0=2^rT$, $J=6^{80000}$ and round by
$[x]=\lfloor x+1/2\rfloor$. Put
$$
 k=[Z_0/D],\qquad D'=D+J[(Z_0-kD)/(kJ)].
$$
The two moduli are coprime, both prime to six.
The difference has absolute value below $2^{-50024}D$
and binary valuation $j-1$. The following are bounds
on each individual weight $K_B(Y/d)$ for numerator $Y$
at modulus $d$. In the last line take the inverse modulo
the column modulus.

| $Y$ | $D$ | $D'$ |
| --- | --- | --- |
| $N$ | $<25/B^2$ | $<36/B^2$ |
| $2^rN$ | $<2^{34}/B^2$ | $>1/2$ |
| $3^j(N+D)/2^j-D$ | $<7/B^2$ | $<7/B^2$ |
| $(2^{-j}\bmod d)N$ | $>1/2$ | $<9/B^2$ |

Here and below the
[[theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/_index|integer checks]]
give the following comparisons by clearing denominators.
For the first row $\|T/d\|-E/d$ exceeds $1/5,1/6$
respectively. The second is rotation back through
$r$ zeros. We have $\|Z_0/D\|-2^r E/D>2^{-17}$ and
$(|Z_0-kD'|+2^r E)2^8B<D'$.

The third is rotation forward through $j$ ones using
the actual $D$ in both columns. At $D$ the central
fractional part of $3^j2^{S-j}/D$ is between $.381$
and $.382$, and $(3/2)^j E/D<2^{-100}$. Moving the
denominator changes the value by at most
$(3/2)^j(T+E+D)|D'-D|/(DD')<2^{-3000}$.
Both distances exceed $.38$.

For the last row $2^j$ divides $N+D$ by (6).
At $D'$ add $2^{j-1}D'$ to $N+D'$ to restore this
divisibility. The two arguments modulo one are thus
$(N/D+1)/2^j$ and $1/2+(N/D'+1)/2^j$.
The small offsets are below $2^{24-j}<1/(256B)$.
Using the homogeneous multiplier $3^j2^{-j}$ at $D'$
would therefore shift the true third row modulo one
by $1/2+((3/2)^j-1)(1-D/D')$, with correction below
$2^{-3000}$ in magnitude. Its predicted distance
would be below $.12$. The second modulus has no
asserted dynamical interpretation.

Each row is an affine function of $N(v)$ modulo $d$
with unit slope, respectively $2^a,2^{a+r},3^j2^{a-j}$
and $2^{a-j}$. For length $s$ one has $N<3^s$ since
for fixed weight
$h$ the maximum puts all ones last, giving
$2^{s-h}(3^h-2^h)<3^s$.
As $2\cdot3^{85694}<\min(D,D')$, residues are distinct
and pair sums reduce to one integer lift in the cores.
At $s=85694,v=8$ the fourth bound above is below
$2^{57691}$. For unweighted histograms or either
large weighted entry apply (2) at $\beta=1/2$ with
the unweighted counts as witness. Then
$$
 3\log\mathcal A_1>4(22531-2)-57691-22562>3\cdot3250.
$$
For the remaining weights Parseval and distinctness
give at most $2^{34}\sqrt{M_0}/B^2$.

## 7. Scope of the obstruction

The moment estimates use fixed binary totals and one
numerator per word. In a labeled variant with odd
multiplier $a$ and odd forcings $c_i$ at ones, a
closed integral lap satisfies
$\sum_{i:w_i=1}2^ic_i a^{p-j_i-1}=(2^S-a^p)y$
at each starting state $y$. Its $S$ labeled rotations
therefore give a single atom at zero modulo
$|2^S-a^p|$, fourth moment $S^4$ and unblocked
cost $S$ there. This applies also after clearing
rational states when the resulting forcings are odd.
Parity alone cannot pay for multiplicities of free
labels. On open paths neither the return identity
nor the choice by periodic minimum is available.
