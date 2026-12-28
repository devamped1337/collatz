---
name: theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_proof
desc: |
  Cancel consecutive rows with the mark retained. A ternary
  digit estimate at varying depth removes the weights. Count
  early crossings to determine the sharp range of thresholds.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_index|statement]]. Use
$\theta=\log_2 3$, $\gamma=1-\theta/2$, $\sigma=1/128$,
$\kappa=\gamma\ln2$, $N=\log_2 B$ and
$E_\lambda(t)=\exp(-\lambda(\ln t)^2)$ for $t\ge1$.
Throughout, $0<\lambda<1/(4\ln(1/\gamma))$. In estimates
valid for every such $\lambda$ we can first use a slightly
larger exponent below the endpoint. This absorbs fixed
powers of the argument, rescaling by fixed positive factors
and summing over all larger integers. In particular we keep
the same notation for the rate after such operations.

Let $d(x)=3x/(3x+1)$ on odd $x$ and one on even $x$.
Write $d_j(x)=\prod_{i<j}d(T^ix)$, $J_j(x)$ for the odd
count in those $j$ steps and $Z_j(x)=(T^jx,J_j(x))$.
The identity
$$
 d_j(x)=\frac{3^{J_j(x)}x}{2^j T^j x}                            \tag{1}
$$
follows by multiplication. For $y\le B$,
$$
 F_B(y)=F_B(Ty),\qquad D_B(y)=d(y)D_B(Ty).
 \tag{2}
$$
The zero mark on paths staying inside is needed here, even
at the least site of the cycle.

## 1. A digit estimate with varying excess

We give the argument for the rate used below. The inputs on
fair gaps are `eng_digit_split_budget` in
`paper/parts/p07_machinery/ternary_digits.tex`, with
parameter $1/2$ and auxiliary modulus one. For independent
gaps $g_i$ of law $\Pr(g_i=l)=2^{-l}$ for integers $l\ge1$
write
$$
 s_i=\sum_{k=1}^i g_k,\qquad
 Y_j=\sum_{i=1}^j 3^{i-1}2^{-s_i}.
$$
Read ternary digits using the inverses of powers of two
modulo powers of three, with the units digit first. For the
law $p$ of digit $h$ of $Y_j$ conditional on $s_j$ and
the first $h-1$ digits put
$$
 I_h(j)=\mathbb E\left[\frac32\sum_{i=0}^2(p_i-1/3)^2\right].
$$
It lies in $[0,1]$. By Cauchy–Schwarz the mean sum of
absolute differences from uniform is at most $\sqrt{2I_h(j)}$.
The two manuscript estimates in this notation are
$$
 I_h(j)\le I_h(r)I_{h-r}(j-r)\quad(1\le r<\min(h,j)),
 \qquad
 \sum_{i=1}^h I_i(j)\ll_\epsilon\ln(2j)
 \quad(\theta h\le(2-\epsilon)j,\ 0<\epsilon\le1).                \tag{3}
$$
Here the split conditions on both durations and both lower
residues. These determine the carry in
$Y_j=Y_r+3^r2^{-s_r}Y'_{j-r}$, leaving the two digits
conditionally independent. The entropy estimate counts the
gaps recoverable from the duration and offset digits.

Choose $D>1/\gamma$ so close that
$\xi=1/(4\ln D)>\lambda$. Fix $\theta D/2<R<D-1$.
For any excess $a\ge1$ put $F_h=I_h(h-a)$ for $h>a$.
It decreases weakly in $h$ by the split with $r=1$.
For large integers $w>a$, $p=\lfloor Rw\rfloor$ and
$p+w<h\le\lfloor Dw\rfloor$, (3) gives
$$
 F_{\lfloor Dw\rfloor}\le F_h\le I_h(p)F_{h-p}\le I_h(p)F_w .
$$
There are $\gg_D w$ such $h$ and $\theta Dw\le(2-\epsilon)p$
for a fixed $\epsilon>0$. Average over $h$ to get
$$
 F_{\lfloor Dw\rfloor}\ll_D \frac{\ln(2w)}w F_w.                 \tag{4}
$$
This is the split in [[theory/g2_divergence/L14005_signed_crossing_rows/_proof|L14005, (5)]]
with the iteration stopped according to $a$. Apply (4) at
$w=\lfloor h/D^i\rfloor$, $i\ge1$, while $w>a$ and
above the fixed threshold. Rounding is allowed since
$\lfloor D\lfloor h/D^i\rfloor\rfloor\le\lfloor h/D^{i-1}\rfloor$.
The logs of the $w$ equal $\ln h-i\ln D+O(1)$ down to
$\ln(a+1)+O_D(1)$. Sum this arithmetic progression and
bound the terminal $F$ by one. Uniformly for $h>a$ large,
$$
 \sqrt{2I_h(h-a)}\le
 \exp\left(-\xi((\ln h)^2-(\ln(a+1))^2)
                  +O_D(\ln h\ln\ln h)\right).                   \tag{5}
$$
If the iteration is empty, the difference of squares is
$O_D(\ln h)$ and the trivial bound suffices.

### A block of progression indices

Let $z$ range uniformly over a block of $2^t$ consecutive
integers starting at $z_0$, with $x=3^v z+b>0$ and $v\ge0$
integral. Write $e_{t,v}$ for the supremum over such blocks
and shifts of the sum of absolute mass differences between
the law of $(z\bmod3,Z_t(x))$ and uniform times the law of
$Z_t(x)$. We need the bound at varying $v$. Following
`lem_index_digit` in the same manuscript, we derive it here
from (5).

All words of $t$ parities occur once. Indeed varying the
next binary digit of $z$ preserves prior parities and flips
the next one because the numerator slope is odd. Under
the restriction $J_t(x)=j\ge1$, the offset
$U=T^tx-3^j2^{-t}x$ has the fair gap law of $Y_j$ with
weight $2^{s_j-t}[s_j\le t]\le1$, without normalization.
To see this, read ones backwards starting at position one
for the last bit. Positions $s_i$ give the affine sum
$Y_j$ and have fair gap mass $2^{-s_j}$, while a word
has mass $2^{-t}$. Also $U\le(3/2)^j-1$.

Discard $j<t/3$ with exponentially small probability by
the binomial tail. For given $j$ the first $j+v$ digits
of $U$ specify the endpoint $y$ modulo $3^{j+v}$, since
$y\equiv3^j2^{-t}b+U$. Take its representative in
$$
 3^j2^{-t}(3^vz_0+b)+[0,3^{j+v}).
$$
This equals $y$ except possibly in the last $2^{-t/3}$
fraction of the block up to one index. Indeed adding the
offset can cross the upper end only if
$1-(z-z_0)/2^t\le U/3^{j+v}\le2^{-j}$. With this representative
in place of $y$, the next digit determines the corresponding
class of
$$
 z=\frac{2^t(y-U)-3^j b}{3^{j+v}}
$$
modulo three by an affine permutation with slope $-2^t$.
The weight is determined by the duration, which can be
retained in (5). Replacing this digit by a fair one and
restoring the true variables thus gives for some $c>0$
$$
 e_{t,v}\ll e^{-ct}+
     \sum_{t/3\le j\le t}\sqrt{2 I_{j+v+1}(j)} .                 \tag{6}
$$
In particular $e_{t,0}\ll_\lambda E_\lambda(t)$.

### Changes of the ternary weights

Write $k_0=1$, $k_i=K^i1$ with
$$
 Kf(x)=\tfrac12 f(2x)
       +\tfrac32[x\equiv2\bmod3]f((2x-1)/3).
$$
Omit the second term when the indicator is zero. The operator
preserves the average over a ternary period and raises the
depth by at most one. Equivalently it sends a density of
ternary residues to the new density after either affine
branch, chosen fairly. The even branch permutes a period
and the odd branch maps uniform input onto the class two
modulo three. These assertions follow by counting lifts to
one further ternary digit.

Set $\Delta_i=k_i-k_{i-1}$ and
$\delta_i=3^{-i}\sum_{a=1}^{3^i}|\Delta_i(a)|$. Then
$$
 \delta_i\ll_\lambda E_\lambda(i).                               \tag{7}
$$
Indeed $K1-1=(3[x\equiv2\bmod3]-1)/2$. Thus $\delta_i$
is half the sum of absolute differences of two output
laws after $i-1$ independent fair branches, starting with
uniform residues conditioned on class two or unconditioned.
Use precision $i$ at input and output. Given $j$ odd
branches, the linear term is $3^j2^{1-i}$ times the input.
In the conditioned case the first $j$ output digits come
from the offset and the next is the next offset digit
plus a fixed trit. All higher digits are uniform and
independent given the word. In the other case all digits
after the first $j$ are already uniform. Use the same
weighted fair gaps, with $a=1$ in (5), retaining duration
and lower digits. Summing over $j\ge(i-1)/3$ and adding
the binomial lower tail proves (7) for large $i$.

## 2. A uniform estimate on strict products

For any positive $v$, let $\mu_{v,l}$ put mass $1/x$
at $d_l(x)$ on each strict arrival from $x$ at $v$ in
$l\ge0$ steps. Strictness means $T^{l-b}x>2^{\sigma b}v$
for $1\le b\le l$. Set $\mu_{v,-1}=0$.
By [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, Section 2]]
the limit $\mu_v$ is atomless, has mass $O(1/v)$ and
has mass $\kappa\pi(v)$ at any head $v$. We need the
stronger rate
$$
 \sup_{0\le t\le1}
  |(\mu_{v,l}-\mu_v)([0,t])|\ll_\lambda v^{-1}E_\lambda(l)
       \qquad(l\ge2).                                          \tag{8}
$$

We adapt the offset recurrence `strict_bands_error` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
That calculation uses tilt $1/16$. Here we give the
estimates at $\sigma=1/128$ with (6) in place of its
progression estimate. Write
$$
 \alpha=(1-\sigma)/\theta>1/2,\qquad
 M=\tfrac13\sum_{b\ge1}2^{-\sigma b}.
$$
For a path ending at $v$ let $j_b$ count the odd departures
in its final $b$ steps, $x_b=T^{l-b}x$. At a strict test
$3^{j_b}2^{-b}x_b\le v$ gives $j_b<\alpha b$. Thus with
$j=J_l(x)$, $q=3^j2^{-l}$, the offset $U=v-qx$ satisfies
on strict paths
$$
 0\le U=\sum_{b:\ x_b\ {\rm odd},\ 1\le b\le l}
        3^{j_b-1}2^{-b}\le M,\qquad
 d_l(x)=1-U/v\ge e^{-M/v}.
$$
The last inequality follows by summing $1/(3x_b)$. At the
first failed test reading backwards, say $b$, the product
in those last $b$ steps is still at least $3e^{-M}/4$,
since all earlier tests in that order passed. Then
$x_b\le2^{\sigma b}v$ and (1) give
$j_b\ge\alpha b-O(1)$.

Let $R_l^I(j)$ give weight $q$ to each strict arrival
of count $j$ with $U\in I$. Work uniformly over intervals
of length at most $M+1$ with arbitrary endpoints. On the
range $0\le j\le\alpha l+1$ we have $q\le3\cdot2^{-\sigma l}$.
For $t=\lfloor\sigma l/16\rfloor$ omit the tests $b>l-t$.
Once $x$ is restricted to the interval $v-qx\in I$ of
$O(1/q)$ positive integers, the remaining conditions depend
only on $Z_t(x)$. On full blocks of $2^t$ starts use (6)
with $v=0$ there, namely slope one. The error in comparing
three times the mass in any one residue modulo three with
the full mass is $O_\lambda(E_\lambda(l)+q2^t)$, allowing
one incomplete block.

Restoring the omitted tests costs exponentially little.
Indeed failure at $b>l-t$ requires at least
$\alpha a-O(1)$ odd steps in the last
$a=b-(l-2t)>t$ positions of the first $2t$ bits, by
subtracting $j_{l-2t}<\alpha(l-2t)$ from the failure
bound. On each full block of $2^{2t}$ consecutive starts
the words are fair. Sum the binomial tails over $t<a\le2t$
and allow $O(q2^{2t})$ at the boundary. This proves the
same comparison for strict arrivals, since the class loss
multiplied by three is bounded by three times the full loss.

Prepend a step to the previous strict row, omitting the
new test initially. Restoring it costs the same exponentially
small error, as a first failure could occur only at $b=l$.
An even predecessor halves the weight and fixes the offset.
An odd predecessor exists exactly for a preceding start
two modulo three. It multiplies the weight by $3/2$ and
increases the offset by half the preceding spacing,
$3^{j-1}2^{-l}$ at final count $j\ge1$. Apply the class
comparison at $(l-1,j-1)$ on the translated interval.
Returning to $I$ in the unrestricted row changes at most
one start per endpoint, each of weight $2q/3$.
Consequently
$$
 \left|R_l^I(j)-\tfrac12 R_{l-1}^I(j)
                     -\tfrac12 R_{l-1}^I(j-1)\right|
       \ll_\lambda E_\lambda(l).
$$
Take zero outside valid counts. Above $\alpha l+1$ all
terms vanish. Summing over counts and then over later
durations proves a Cauchy bound $O_\lambda(E_\lambda(l))$
on all interval masses. For reciprocal weights multiplied
by $v$ the extra factor is $(1-U/v)^{-1}$ by (1). On
the common support it is increasing and bounded by $e^M$,
so partial summation preserves the bound, also after any
mark threshold. Identifying the limit by L14021 proves
(8). For bounded $l$ each word gives at most one arrival
and each reciprocal weight is at most $1/v$. In particular
the analogous differences between successive distribution
functions, starting at $l=0$, have a summable uniform
majorant times $1/v$.

Two consequences will be useful. First, for $a>0$ fixed,
$v\le B^{a/4}$ and every interval $I$ of length at most
$B^{-a}$,
$$
 \mu_v(I)\ll_{a,\lambda} E_\lambda(\ln B)/v.                    \tag{9}
$$
Use $l=\lfloor(a/4)\log_2 B\rfloor$. At each count $j$
the allowed starts lie in an interval of length at most
$B^{-a}2^l v/3^j<1$. Any strict start has weight at most
$2^{-\sigma l}/v$. Sum over counts and apply (8) at both
ends, using atomlessness. Second, the heads have
$$
 \sum_{v>V,\ v\ {\rm head}}\frac1v\ll V^{-\epsilon}
 \quad\text{for some }\epsilon>0.                              \tag{10}
$$
Indeed for $2^k\le v<2^{k+1}$ the head test at time $k$
implies $J_k(v)\ge\alpha k-O(1)$ by
$T^k v\le3^{J_k(v)}2^{-k}v+(3/2)^{J_k(v)}$. The second
term is at most the first for $v\ge2^k$. Use the binomial
tail on the complete octave. The same estimate at any
earlier date holds by partitioning into complete periods.

## 3. Subtracting two observations

Fix $0<\beta<1$, $l=\lfloor(1-\beta)\log_3 B\rfloor$,
$n=l+1$. For arbitrary $|a_z|\le1$ real and $0\le t_z\le1$
put
$$
 W_j=\sum_{T^jx\le B}\frac1x\,a_{F_B(T^jx)}
       [d_j(x)D_B(T^jx)\le t_{F_B(T^jx)}].
$$
The starting points are unrestricted except for this
endpoint test. In particular the sum is finite since
$x\le2^jB$. Write
$$
 H_z(t)=\sum_{v\ {\rm head},\ F_B(v)=z}
        \mu_v\{w:wD_B(v)\le t\}.
$$
Then
$$
 W_n-W_{n-1}=\sum_z a_z H_z(t_z)
                     +O_{\beta,\lambda}(E_\lambda(\ln B)).      \tag{11}
$$

Use the subtraction at a common cutoff of
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|L13901, Section 2]], retaining the mark.
Cut each path at its earliest minimum of $2^{\sigma i}T^ix$
through the observation. For a suffix of $b$ steps from
$v$ require
$$
 2^{\sigma i}T^iv\ge v\quad(0\le i\le b),\qquad T^bv\le B .
$$
Hold this suffix fixed in both rows. With $h=n-b$ and
$z=F_B(T^bv)$, its contribution is $\mu_{v,h}-\mu_{v,h-1}$
applied to the test
$$
 a_z[w\,d_b(v)D_B(T^bv)\le t_z].
$$
The strict prefix and weak suffix inequalities characterize
the earliest minimum exactly and $h=0$ includes the new
suffix of length $n$. The test is a constant times an
initial interval, possibly the whole interval.

For $h\ge\lceil n/2\rceil$ sum (8) over those $h$ and
use $\sum_{v\le2^n B}1/v=O_\beta(n)$. For smaller $h$
discard $v>2^{\sigma n/4}$. Indeed the suffix includes
$k=\lfloor\sigma n/8\rfloor$ steps and the head test
at that date forces $J_k(v)\ge\alpha k-O(1)$ as in (10).
Bound each octave by the complete periods of length $2^k$
in the whole octave. Only $O_\beta(n)$ octaves occur.
The summable difference bound of Section 2 makes the
total discarded cost exponentially small in $n$.

At $v\le2^{\sigma n/4}$ any violation of the head test
must occur before $n/4$ since every site is positive.
The remaining suffixes therefore come precisely from these
small heads. Their paths stay in the box through date $n$
since $T^iv+1\le(3/2)^i(v+1)$ and
$(\sigma/4+\log_2(3/2))/\theta<1$. Hence (2) fixes the
label at $F_B(v)$ and replaces $d_b(v)D_B(T^bv)$ by
$D_B(v)$. Sum over $0\le h<\lceil n/2\rceil$ to telescope.
Apply (8) at the last retained prefix and (10) to the
omitted heads. This proves (11).

## 4. The incoming and outgoing boundaries

Write $L(x)=k_{\lceil\log_3 x\rceil}(x)/x$. For either
choice of weight $w(y)$ from the statement put
$$
 S_z(t)=\sum_{B/2<y\le B,\ F_B(y)=z,\ D_B(y)\le t} w(y),
 \qquad t_\beta=1-B^{-\beta}.
$$
We first prove for $w(y)=L(2y)$
$$
 \sum_z\sup_{0\le t\le t_\beta}|S_z(t)-H_z(t)|
           \ll_{\beta,\lambda} E_\lambda(\ln B).                 \tag{12}
$$
We also prove at this weight
$$
 \sum_z\left|S_z(1)-S_z(t_\beta)
        -\sum_{x\le B<Tx,\ Tx=z}L(x)\right|
           \ll_{\beta,\lambda} E_\lambda(\ln B).                 \tag{13}
$$

In $W_n-W_{n-1}$ paths with both observations inside
cancel by (2). The positive boundary has $T^l x=2y$
with $B/2<y\le B$. The negative one has $T^l x=v\le B<Tv$.
Both sites at date $l$ exceed $B/2$. Throughout these
prefixes
$$
 T^i x+1\ge(2/3)^{l-i}(T^l x+1),\qquad
 1-d_l(x)\le C(3/2)^l/B=:\epsilon_B=o(B^{-\beta}).              \tag{14}
$$
For the second bound sum $1/(3T^ix)$ over departures.
The stated order follows since $\log_3(3/2)<1$.
Also $d_l(x)d(v)>t_\beta$ on the negative boundary
for all sufficiently large $B$.

Suppose $t_z\le t_\beta$ for every label and $0\le a_z\le1$.
There is no negative contribution. The positive sum tests
$d_l(x)D_B(y)$ against $t_z$. The same sum with $D_B(y)$
alone against $t_z$ lies between the two differences in
(11) at $(1-\epsilon_B)t_z$ and $t_z$. Their main terms
differ by $O_{\beta,\lambda}(E_\lambda(\ln B))$. Indeed
a zero head mark is always included. If $D_B(v)>0$, the
changed interval in the strict product has length at most
$2\epsilon_B$ whenever it intersects $[0,1]$, since then
$(1-\epsilon_B)t_z/D_B(v)\le1$. Choose a fixed $a>0$
with $2\epsilon_B\le B^{-a}$ eventually, apply (9) up to
$v\le B^{a/4}$ and use (10) above. This also bounds any
such multiplicative change by $1+O(B^{-a'})$ for a fixed
$a'>0$, with constants depending on $a'$.

Replacing $1/x$ by $d_l(x)/x$ costs $O(\epsilon_B\ln B)$
by the bound on $x$ in Section 3. By (1) and the two inverse
branches,
$$
 \sum_{T^l x=v}d_l(x)/x=k_l(v)/v .
$$
Furthermore, uniformly for $c\ln B\le i\le\lceil\log_3(2B)\rceil$
with any fixed $c>0$,
$$
 \sum_{B/2<v\le2B}|k_i(v)/v-L(v)|
     \ll_{c,\lambda} E_\lambda(\ln B).                           \tag{15}
$$
Telescope by digit depth. Each increment up to the maximum
depth has period $\le6B$ so complete periods covering the
range cost $O(\delta_j)$ after division by $v$, and (7)
sums. Lower depths in this telescoping are still at least
a fixed positive multiple of $\ln B$. Apply (15) at $l$.
This proves (12) by splitting signed coefficients and
choosing the thresholds and signs separately for every
label. For a supremum that is not attained use arbitrarily
close thresholds. Only finitely many sampling labels occur
and the head masses are summable.

At $t_z=1$ all negative terms remain with weight $1/x$.
The same weight replacements on both boundaries give the
full octave minus the outgoing weights on the left of (11).
The total added head mass from $t_\beta$ to one is
$O_\beta(B^{-c_\beta})$ for some $c_\beta>0$. Every head is
odd, as a halving would violate the first test. For $v\le B$
one has $D_B(v)\le d(v)$, so an added product requires
$v\gg B^\beta$, also true for $v>B$. Use (10).
Subtract (12) at $t_\beta$ to prove (13).

## 5. The distribution of early exits

Let $\epsilon_i$ be independent fair bits and write
$g_0=1$, $g_j=3^{\sum_{i<j}\epsilon_i}/2^j$,
$c_j=\sum_{i<j}\epsilon_i/(3g_i)$,
$\tau(r)=\inf\{j\ge1:r g_j>1\}$.
Use the measure
$$
 \mathfrak m(A)=\int_{1/2}^1
    \Pr\{\tau(r)<\infty,\ c_{\tau(r)}/r\in A\}\,\frac{dr}{2r}.
$$
It is atomless since on each crossing word $c_j>0$ and
$r\mapsto c_j/r$ is strictly decreasing.

To compute its mass consider a two-sided walk with fair
independent increments $\ln(1/2),\ln(3/2)$ and Lebesgue
measure for the height at time zero. The resulting measure
on paths is invariant under shifts by translation invariance
in height. By the strong law the height tends to $+\infty$
backwards for almost every path. Pair each upcrossing of
zero with the last downcrossing before it. Conversely each
downcrossing followed by an eventual upcrossing is paired
with the first such upcrossing. Partition by the finite gap
and translate each part. The measure of an upcrossing at a
specified step, $\ln(3/2)/2$, thus equals the measure of a
downcrossing at that step followed by an eventual upcrossing.
The downcrossing lands at height $\ln r$, $1/2<r\le1$, with
measure $dr/(2r)$ and independent future. This proves
$\|\mathfrak m\|=\ln(3/2)/2$.

Put $J=\lfloor(1-\beta)N/4\rfloor$ and let $\tau_B(y)$
be the first date above $B$, infinite if none. We claim
uniformly for real $s$ and both weights
$$
 \sum_{\substack{B/2<y\le B,\ \tau_B(y)\le J\\
                   B(1-D_B(y))\le s}} w(y)
  =\mathfrak m([0,s])+O_{\beta,\lambda}(E_\lambda(\ln B)).       \tag{16}
$$
The same formula holds for $s=\infty$. Every such exit
has $D_B(y)>t_\beta$ for large $B$. Indeed, on a parity
word the exact state at time $i$ is $g_i(y+c_i)$,
$c_i<2^i$, and on first exit at $j$ one has
$D_B(y)=y/(y+c_j)$ by (1).

For a prescribed word of length $J$ and candidate first
exit $j\le J$, write $r=y/B$. For $s>0$ intersect the
octave with
$$
 r\le1/g_i-c_i/B\ (0\le i<j),\qquad
 r>1/g_j-c_j/B,\qquad
 r\ge c_j/s-c_j/B.
$$
Omit the last test at infinity. At $s\le0$ no exit
contributes. Removing the shifts $-c_i/B$ moves each
endpoint by at most $2^J/B$, so the symmetric difference
has length $O(2^J/B)$ even when one interval is empty.
The unshifted inequalities are precisely those of the walk.

For $L(2y)$ use (15) at $a=\lfloor(\log_3 B)/4\rfloor$.
For $1/(2y)$ use $a=0$ directly. Each word fixes one
class modulo $2^J$. In a period of length $2^J3^a$ the
sum of $k_a(2y)$ on this class is $3^a$ by coprimality.
Positivity bounds a partial period by the same amount.
Partial summation on any allowed interval therefore gives
$2^{-J}\int dr/(2r)$ with error $O(3^a/B)$, using the
actual endpoints before removing the shifts. Summing all
rounding and shift costs gives $O(J2^J(3^a+1)/B)$.
Finally
$$
 \mathbb E\sqrt{g_j}=\eta^j,\qquad
 \eta=\frac{1+\sqrt3}{2\sqrt2}<1 ,
$$
so the probability that $r g_j>1$ at any $j>J$ is
$O(\eta^J)$ uniformly in $r\le1$. This proves (16).

For $L(2y)$ the total mass above $t_\beta$ equals
$\ln(3/2)/2+O_{\beta,\lambda}(E_\lambda(\ln B))$ by (13).
Indeed the outgoing sites are the odd integers in
$((2B-1)/3,B]$ and the same period argument at depth $a$
gives half the logarithmic length with this error.
Thus by positivity (16) holds also replacing
$\tau_B(y)\le J$ by $D_B(y)>t_\beta$. The omitted part
has at most the stated error uniformly in $s$.

## 6. Ordinary reciprocal weights

To pass (12) to $1/(2y)$ we erase one ternary increment at
a time. Put $H=\lceil(\ln N)^3\rceil$, $m=\lfloor J/20\rfloor$.
For every function $|\psi|\le1$ on the positive integers,
$$
 \left|\sum_{B/2<y\le B}\frac{k_m(2y)-1}{2y}
           [\tau_B(y)>H]\psi(T^J y)\right|
       \ll_{\beta,\lambda} E_\lambda(\ln B).                     \tag{17}
$$

Indeed, with $t=J-H$, for $1\le i\le m$, $0\le v\le i+H-1$,
(5) and (6) give
$$
 e_{t,v}\le R_i=
 \exp\left(-\xi((\ln N)^2-(\ln(i+H+2))^2)
                  +O_{D,\beta}(\ln N\ln\ln N)\right).
$$
For $j\ge t/3$ in (6) the digit index $j+v+1$ is
$\asymp_\beta N$ and the excess is $v+1$. The bound
absorbs summation over counts and the exponentially small
terms.

Fix a word through $H$ steps. Write its starts as
$y=2^H u+r$ over consecutive indices $u$. Requiring
survival through $H$ and intersecting with any initial
subinterval of the octave still gives an interval since
all sites through $H$ are increasing affine functions of
$u$. On it $T^H y=3^k u+b$ with $k\le H$. A prescribed
class of $y$ modulo $3^i$ specifies one class of $u$.
Compare $3^i$ times the sum of $\psi(T^J y)$ in that
class to the unrestricted sum over the $U$ indices of
the interval. At stage $0\le v<i$, the multiplier in
the telescoping difference is
$$
 3^v[u\equiv a\bmod3^v](3[u\equiv a\bmod3^{v+1}]-1).
$$
On the progression of step $3^v$ the slope at time $H$
is $3^{k+v}$. On full blocks of $2^t$ progression indices
the total error is $O((U+3^v)R_i)$ by (6), with $R_i$
replaceable by $\min(2,R_i)$. The remainder costs
$O(3^v2^t)$. Summing over $v$ gives $O(iUR_i+3^i2^t)$.
Then sum over the $2^H$ words and use partial summation
for $1/(2y)$. The resulting difference in weighted sums
is $O(iR_i+3^i2^J/B)$ for every class of $y$.

Average these differences against the corresponding
$\Delta_i(2y)$ over classes modulo $3^i$. The mean is
zero and the mean absolute value is $\delta_i$ because
multiplication by two permutes the classes. Thus the $i$th contribution
to (17) is at most
$$
 O\big(\delta_i(iR_i+3^i2^J/B)\big).
$$
The rounding term is exponentially small in $N$, since
$J\le N/4$ and $i\le J/20$. Use (7) at exponent $\xi$,
which lies below the endpoint. Since
$\ln(i+H+2)\le\ln i+O(\ln\ln N)$,
$$
 \delta_i R_i\le
 \exp\left(-\xi(\ln N)^2+O_{D,\beta}(\ln N\ln\ln N)\right).
$$
This proves (17) on summing $1\le i\le m$.
By (15) the comparison holds also with $L(2y)$ in
place of $k_m(2y)/(2y)$.

### Applying the comparison to label thresholds

An exit by date $H$ is already in the upper layer by
Section 5. Exits between $H$ and $J$, excluding $H$, cost
$O_{\beta,\lambda}(E_\lambda(\ln B))$ in total under both
weights. In fact an exit at date $j\le J$ requires $g_j>1/2$
since $y+c_j\le B+2^J<2B$. The proportion of such words
is $O(\eta^j)$ by the square-root moment. Use the joint
period count from Section 5 at depth $m$ or zero with
rounding cost $O(J2^J3^m/B)$. The geometric sum after $H$
is smaller than the required error.

On $\tau_B(y)>J$ the label at $T^J y$ equals $F_B(y)$ and
$$
 (1-\epsilon)D_B(T^J y)\le D_B(y)\le D_B(T^J y),\qquad
 \epsilon=O(2^J/B)=o(B^{-\beta}).
$$
Indeed $d_J(y)=y/(y+c_J)$. For $0\le a_z\le1$,
$t_z\le t_\beta$, test the endpoint in (17) with
$a_{F_B(\cdot)}$ times its mark indicator at $t_z$
or $t_z/(1-\epsilon)$. Write $S^{\rm ord},S^{\rm ter}$
for the two starting sums. Up to the stated error,
$$
 \sum_z a_zS_z^{\rm ter}((1-\epsilon)t_z)
 \ \le\ \sum_z a_zS_z^{\rm ord}(t_z)
 \ \le\ \sum_z a_zS_z^{\rm ter}(t_z/(1-\epsilon)).
$$
For the lower bound, the ternary starting test at the
reduced threshold implies the endpoint test at $t_z$.
The same endpoint test after (17) implies the ordinary
starting test. For the upper bound use the enlarged
endpoint threshold. Exits through $J$ give no starting
terms even there by $1-D_B(y)\ll 2^J/B$ on such exits.

Apply (12) for ternary weights with any fixed
$\beta<\beta'<1$ since the enlarged thresholds are
$\le t_{\beta'}$ eventually. The head sums change by
at most the required error by (9) and (10) as in Section 4.
Taking signs and separate thresholds proves (12) for
ordinary weights. At $t_\beta$ the total head mass is
$\kappa+O_\beta(B^{-c_\beta})$ since $\pi$ is a probability
on the heads by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. The ordinary octave
has mass $(\ln2)/2+O(1/B)$, whose difference from $\kappa$
up to rounding is $\ln(3/2)/2$. Thus for ordinary weights
too, positivity extends (16) to the entire upper layer
with the same error. We use (13) only at the ternary weight.

## 7. Tail of the walk and the sharp comparison

Start $\zeta_i=r g_i$ at $0<r\le1$. This positive martingale
tends to zero almost surely by negative logarithmic drift.
Stop at the first crossing $\tau$ above one. The stopped
walk is bounded by $3/2$. By dominated convergence,
$$
 2r/3\le\Pr_r(\tau<\infty)\le r,\qquad
 c_\tau/r=\sum_{i<\tau}\frac{\epsilon_i}{3\zeta_i}
       \quad\text{on crossing}.
$$
For $s\ge1$ and $1/2<r<3/4$, the probability of reaching
$(0,1/(3s)]$ before crossing is at least $1/4$ by the
probability of never crossing. At first entry the height
is above $1/(6s)$ since the down factor is $1/2$.
The conditional probability of a later crossing is at
least $1/(9s)$. On that event the first up step after
entry contributes at least $s$ already. Integrating
gives a lower bound $\gg1/s$.

For the upper bound let $N_j$ count visits before crossing
to $(2^{-j-1},2^{-j}]$, $j\ge0$. Uniformly in $r$,
$$
 \Pr_r(N_j\ge k,\ \tau<\infty)\ll 2^{-j}\eta^{k-1}
       \qquad(k\ge1).
$$
After the first visit, a $k$th visit requires the multiplier
at some lag $i\ge k-1$ to exceed $1/2$. The square-root
moment and a geometric sum give $O(\eta^{k-1})$. From
the $k$th visit the crossing probability is at most
$2^{-j}$. Use the strong Markov property at both visits.
Put $J_0=\lfloor\log_2 s\rfloor$. Any visit at or below
$2^{-J_0}$ followed by crossing costs at most $2^{-J_0}$
in probability. For $j<J_0$, if all
$N_j<b\,2^{(J_0-j)/2}$ for a small enough absolute $b>0$,
the sum of these bands' contributions is at most
$\sum_{j<J_0}2^{j+1}N_j/3<s$. The remaining probability
is bounded by a constant times
$$
 2^{-J_0}\sum_{h\ge1}2^h\eta^{b\,2^{h/2}-1}\ll1/s .
$$
Integrate, and use monotonicity and the total mass for
$0\le s\le1$. Thus
$\mathfrak m([s,\infty))\asymp(1+s)^{-1}$.

Now take $\beta=1/2$ and write $t_0=1-B^{-1/2}$.
For $t\le t_0$ the desired label comparison and signed
total follow from (12) since the walk tail is $O(B^{-1/2})$.
For $t>t_0$ put
$A_z(t)=S_z(t)-S_z(t_0)$ and $C_z(t)=H_z(t)-H_z(t_0)$.
Both increments are nonnegative and nondecreasing there.
The difference between $\sup_{0\le u\le t}|S_z(u)-H_z(u)|$
and $A_z(t)$ in absolute value is at most
$$
 \sup_{0\le u\le t_0}|S_z(u)-H_z(u)|+C_z(1)
$$
by the triangle inequality and evaluation at $t$.
This bound sums to $O_\lambda(E_\lambda(\ln B))$ by
Sections 4 and 6. It also bounds the error for the signed
difference at $t$. By (16) on the upper layer, $\sum_z A_z(t)$
equals $\mathfrak m([B(1-t),\infty))$ to the same error.
Atomlessness allows a strict or weak boundary here by
taking one-sided limits in the uniform estimate.
This proves both comparisons. The two-sided tail bound
gives the stated equivalence for arbitrary moving caps.

## 8. The same label as a small start

Let $x\le X$, $F_B(x)\ne1$ and $B\ge(2X)^{129}$.
Strip initial halvings and take the first odd step. Its
successor $w$ is prime to three and at most $2X$. From
$w$ take the earliest global tilted minimum $v$. It is an
odd head prime to three and $v\le w$. Its date from $w$
is at most $128\log_2(2X)$ by positivity. Since $Tu\le2u$
for positive $u$, all sites through this minimum stay in
the box. Hence $F_B(v)=F_B(x)$ by (2), and
$$
 D_B(v)\le d(v)\le1-1/(6X+1)\le1-B^{-1/2}.
$$
The whole mass $\kappa\pi(v)\gg1/v\gg1/X$ contributes
at this label, by L13778 for a head prime to three.
Equation (12) proves the lower bound with either weight.
For fixed $x$ the error tends to zero and with ordinary
weights each start contributes at most $1/B$. This gives
the cardinality assertion. A fixed miss has $F_B(x)\ne1$
for every $B\ge\max(3,x)$.

Finally, for a fixed head $v$ a path entering a cycle
eventually stays inside every sufficiently large box,
with that cycle's label. A path without a repeat tends
to infinity, hence exits every box. In both cases
$D_B(v)\le d(v)<1$ once $B\ge v$. Thus any sequence
$t_B\to1$ includes the full mass of each fixed head
eventually. By dominated convergence against $\kappa\pi$
and L13778 for invariant sets, the head totals converge
to $\kappa$ times the corresponding densities. Transfer
the totals by the label comparison when $B(1-t_B)\to\infty$.
This argument has no bound on the time needed to exit.

## 9. Individual labels and ordered masses

The obstruction to summing the errors does not occur
at a single label. Fix $t_0=1-B^{-1/2}$ and use Section 5
at $\beta=1/2$. For one prescribed exit $z$ there are at
most $\sum_{j=1}^J 2^j$ early starts with that label.
Indeed a word and its endpoint determine the start by
the affine identity, and $J=\lfloor N/8\rfloor$.
Every weight is $O(B^{\log_3 2-1})$ since $k_i\le2^i$
by induction. Thus these early starts contribute
$O(B^{-7/8+\log_3 2})$ per label, a power saving.
The rest of the upper layer has total mass
$O_\lambda(E_\lambda(\ln B))$ by Sections 5 and 6.
The added head mass has a power saving by Section 4.
Together with (12) this proves
$$
 \sup_z\sup_{0\le t\le1}|S_z(t)-H_z(t)|
      \ll_\lambda E_\lambda(\ln B).                             \tag{18}
$$

Suppose only $t_B\to1$ with $0\le t_B\le1$. Let
$t'_B=\min(t_B,t_0)$. At this smaller cap sort the
sampling masses in decreasing order separately on exits
and on cycle labels other than one. Pad with zeros.
By (12) and Section 7 these sequences are within $o(1)$
in sum of absolute differences of the corresponding
sorted head masses. Sorting contracts this distance.
Indeed every inverted matching of two pairs can be
uncrossed without increasing the sum of absolute
differences. This gives the assertion for finite lists
and truncation gives it for summable sequences.

The sorted head masses at $t'_B$ converge in that norm
to $\kappa$ times the corresponding decreasing lists of
component densities. To see this, first keep only a
finite set of heads with $\pi$-mass at least $1-\epsilon$.
Each contributes its full mass eventually, by Section 8.
Two retained heads in the same component have equal labels
for all large $B$, since their paths merge at finite dates
and the paths through the meeting fit in the box. Distinct
components can never have the same label, as both paths
reach that site. The types of these finitely many labels
are eventually correct. By L13778 the omitted tail on
either side costs at most $\kappa\epsilon$. This proves
the assertion as $\epsilon\to0$.

Returning to $t_B$ changes only exit labels because cycle
marks are zero. Each increase is $O_\lambda(E_\lambda(\ln B))$
by the first paragraph. Sorting preserves coordinatewise
order and does not increase the largest change. The sum
of the increases is
$\mathfrak m([B(1-t_B),\infty))+O_\lambda(E_\lambda(\ln B))$
by Section 7, also if $t_B\le t_0$ by the tail bound.
After sorting, the distance in the sum norm from the
smaller-cap list equals this sum. The triangle inequality
therefore gives the stated distance to the limiting list
up to $o(1)$. The largest coordinate error tends to zero
and the sum of absolute errors stays bounded, which gives
convergence in every fixed $\ell^p$, $1<p\le\infty$.
