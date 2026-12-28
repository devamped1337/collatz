---
name: theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/joint_survival
desc: |
  The first agreement within any of several groups has an ordered
  Gaussian limit. Stopping only at ties within groups allows different
  groups to cross. A bound for slopes growing with the observation
  date controls products even after a fixed prefix test.
tags: []
sources: []
created: 2026-12-26T08:21:23Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/joint_survival

***

The estimates here give the joint limits used by
[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_index|the dilation test]].
The one-group calculation in
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
motivates the product. The proof below allows different groups,
keeps a prescribed order in each, and controls the dependence
on the slopes. For the endpoint law we use a Gaussian comparison
on the last interval.

## 1. Groups and orders

Use one Haar binary input $U$ and a fixed number of rows
$$
 x_i=c_i3^{a_i}U+b_i,\qquad H_i(v)=a_i+J_v(x_i),\qquad
 Y_i(v)=2H_i(v)-v .
$$
Here $c_i$ are positive integers prime to six, $a_i\ge0$ and
$b_i$ are integers, and $J_v$ counts odd departures before $v$
under $T(2z)=z$, $T(2z+1)=3z+2$. Equal $c_i$ define a group.
At each date the sites are affine functions of the unread
quotient with slopes $c_i3^{H_i(v)}$. This follows by iteration
on the low bits. Say two rows in one group merge when both
their sites and their adjusted counts $H_i$ agree. Such a merger
is determined by the bits read so far and persists on every lift.
Let $S_v$ mean no merger by $v$. No test compares different
groups for merger.

Fix an order within each group and let $W$ be its strict chamber
in the full coordinate space. Write $i\prec j$ for a comparison
in that order inside a group. Put
$$
 V(y)=\prod_{i\prec j}(y_j-y_i),\qquad
 V_W=V\mathbf1_W,\qquad p=\sum_g\binom{k_g}{2},\qquad
 D=\prod_g\prod_{j=0}^{k_g-1}j!,
$$
with $k_g$ the sizes of the groups. Denote the standard normal
density by $\varphi$. For fixed data, $L_W=\lim_v\mathbb E V_W(Y(v))$
exists. For bounded continuous $F$ on the closed chamber,
$$
 \begin{aligned}
 &n^{p/2}\mathbb E[\mathbf1_{S_n}\mathbf1_W(Y(n))
                        F(Y(n)/\sqrt n)]\\
 &\qquad\longrightarrow
 \frac{L_W}{D}\int_W F(y)V(y)\prod_i\varphi(y_i)\,dy .       \tag{1}
 \end{aligned}
$$
Survivors with an internal tie have mass $o(n^{-p/2})$.
One may multiply the expectation and the one defining $L_W$
by the same bounded weight known from a fixed number of low bits.

Here and below an internal tie means equality of $H_i,H_j$ in
one group. A tie between different groups is always allowed.

There is a uniform version with fixed $c_i$. For $R\ge1$ assume
$$
                 a_i\le K R,\qquad |b_i|\le 2^{KR} .         \tag{2}
$$
Constants may depend on $K$, the number of rows, and the fixed
$c_i$. For $n\ge R^2$,
$$
                  \Pr(S_n)\ll R^p n^{-p/2}.                  \tag{3}
$$
If $R\to\infty$ and $R^2=o(n)$, the difference in (1) is
$o(R^p)$ with $V_W(2a)$ replacing $L_W$, without the weight.
The scaled mass of surviving ties is also $o(R^p)$.
When $p=0$ use the empty product one and the whole space.
Section 5 gives a separate uniform estimate for growing $c_i$.

## 2. Signs in short blocks

Let $\mathcal F_v$ record the first $v$ low bits of $U$.
Every increment of each $Y_i$ is a fair sign given $\mathcal F_v$,
since the slope of the current site is odd. Each product of
two next signs is already determined by $\mathcal F_v$. In
particular a difference of adjusted counts holds or takes a
fair unit step, with the move decided before its direction.

For two rows in one group we use the smaller-exponent site
as the new Haar variable. The other equals $3^d$ times this
variable plus an integer $I$, with $d$ the absolute count gap.
The change preserves every unread low-bit filtration.
Unless the pair has merged, the probability of no merger over
the next $m\ge1$ steps is at most
$$
         C\,\frac{1+d+\sqrt{\ln(2+|I|/(1+3^d))}}{\sqrt m}      \tag{4}
$$
by [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
Its interval convention applies by using sufficiently large
positive lifts. The same argument applies at a stopping time
of the full family, by conditioning on the prefix.

Take a large scale $t\ge R^2$ and consider dates through $ct$
for fixed $c>0$. Put $v_0=\lceil t^{7/10}\rceil$,
$l=\lceil t^{3/20}\rceil$. At any date order two rows by
decreasing current slope and reduce the two slopes by their
greatest common divisor, getting $L\ge M$. We have
$$
 \theta|H_i-H_j|\le\log_2 L\le
    \log_2\max_i c_i+\theta|H_i-H_j|,\qquad \theta=\log_2 3 .
$$
Indeed the factors prime to three cannot cancel the excess
power of three. The logarithm of $L$ changes by at most $\theta$
in one step. Equality $L=M$ is possible only at an internal tie.

**Large slopes.** Fix any $A>0$. Outside a set of probability
$O(t^{-A})$ the following estimates hold simultaneously.
At all dates $v_0\le v\le ct$, the within-group normalized
intercepts $|I|/(1+3^d)$ are bounded by a fixed power of $t$.
On any complete block of $l$ steps in this range starting with
$\log_2 L> t^{1/5}$, the sum of the two-row sign products is
at most $2l t^{-1/20}$ in modulus.

To prove this, at each date $v$ write
$$
 T^v x_i=2^{-v}3^{J_v(x_i)}x_i+U_i(v).
$$
The offset starts at zero and updates by $u\mapsto(3^e u+e)/2$
at a bit $e$. Its expectation is $v/4$. Impose simultaneously
$$
 |J_v(x_i)-v/2|\le t^{27/50},\qquad U_i(v)\le t^{A+5}.
$$
Fair binomial tails and Markov's inequality suffice. At these
dates $\log_2 L<v$, and $2^{-v}3^{J_v(x_i)}b_i$ is small
because $1-\theta/2>0$. With $i$ the higher slope and $j$
the lower, $I_*=M T^v x_i-L T^v x_j$ is integral and fixed
by the past. The $U$ terms cancel, so $|I_*|/L$ is polynomially
bounded. This proves the assertion on normalized intercepts.

Fix the date, two counts, order, and $\lfloor I_*/L\rfloor$.
There are polynomially many choices. At the fixed count $J$
of the higher row,
$$
          2^v I_*\equiv M(3^J b_i+2^v U_i(v))\pmod L .
$$
Each residue of $I_*$ fixes the offset numerator modulo $L$.
At a fixed count that numerator determines the parity word.
Indeed if the odd positions are $j_1<\cdots<j_J$ it is
$\sum_{s=1}^J 2^{j_s}3^{J-s}$. Remove the lowest term using
its valuation and repeat. Each such word has probability
$2^{-v}$ on the one row. The probability of the tuple and
one intercept residue, imposing the bounds at this date, is
therefore at most $t^{A+5}/L+2^{-v}$. This is an unconditional
mass bound.

For the next block the lower site modulo $2^l$ is uniform,
and the higher is obtained from it by the relation with $I_*$.
Sum the bad-block probability over the $L$ consecutive possible
intercepts at the fixed quotient. The mass bound costs at most
$t^{A+5}+1$ times their uniform average. A uniform intercept
gives two independent uniform residues up to $O(2^l/L)$ in
total variation, since $M$ is odd. The parity words have the
same error by the parity bijection. Thus the average is at most
$$
                 2\exp(-2l t^{-1/10})+O(2^l/L).
$$
For $\log_2 L>t^{1/5}$ this absorbs all polynomial costs,
including summation over block starts. In particular we did
not condition the mass bound on a surviving history.

**Small slopes.** From any prefix, stop at the next internal
tie, immediately if there is one. For a given pair let $N$
count steps in any ensuing interval of length at most $ct$,
before this stop, with $\log_2 L\le2t^{1/5}$. Conditionally
on the prefix,
$$
                 \mathbb E N\ll t^{9/10},\qquad
                 \mathbb E N^2\ll t^{19/10}.                  \tag{5}
$$
Only $O(t^{1/5})$ levels of the signed count difference qualify.
At one level the expected number of departures is at most
$\sqrt{ct}$. Indeed it equals the expected increase of distance
to that level by the fair move rule, bounded by the root mean
square displacement. Consecutive holds at a visit cost at most
$O(1+\log_2 L)$ in conditional mean. To hold $s$ steps the
two parity words must agree, hence the sites agree modulo
$2^s$. Their difference has slope of valuation $\nu_2(L-M)$
in the unread quotient, giving probability at most
$\min(1,2^{\nu_2(L-M)-s})$. Here $L>M$ before the stop,
also for a zero count gap across groups. Sum over visits,
at most one more than departures per level, and use
$N^2\le ct N$ for the second bound.

## 3. Stability on successive intervals

For $p>0$ and an integer $j\ge1$ set
$$
 \begin{aligned}
 R_t&=\max_i |Y_i(t)|,\qquad A_t=\mathbb E|V(Y(t))|,\\
 G_t&=\mathbb E[\mathbf1_{S_t}
                 (t^{p/2}+t^{-j/2}R_t^{p+j})].
 \end{aligned}
$$
Take $2^{-j/2}<q<1$ and $D_0>0$. For $t\le u\le2t$,
$$
 \begin{aligned}
 |A_u-A_t|&\ll t^{-1/20}G_t+t^{-D_0},\\
 G_{2t}&\le qG_t+C A_t+O(t^{-D_0}).                          \tag{6}
 \end{aligned}
$$
The first line also holds for $\mathbb E V_W$ in place of
$A$, and for either expectation with a weight of modulus at
most one measurable at time $t$, kept fixed at time $u$.
The bounds on the right stay unweighted.

Here are the details. All exceptional events of Section 2
can be charged unconditionally at cost $O(t^{-D_0})$ by
choosing $A$ large, since the radius is deterministically
$O(t)$ through $2t$. For a surviving prefix at $t$, put
$b=\sqrt t+R_t$ and $Z=1+\max_{t\le w\le2t}R_w$. Then
$\mathbb E_t Z^m\ll_m b^m$ for each fixed positive integer
$m$, by the maximal fair-walk tail in each coordinate.
The subscript denotes conditioning on this prefix.

Order the rows within groups at $t$. Stop at the first
internal tie up to $u$ or at $u$. The product in this order
cannot change sign before the stop and vanishes at a tie.
For a prescribed chamber use zero before the stop if the
initial order was wrong. The polynomial is harmonic. Its
Laplacian alternates in each group, so is divisible by $V$,
yet has degree less than $p$ unless it vanishes. At a step
$w$ before stopping Taylor expansion gives the conditional drift
$$
 \sum_{i<k}(\partial_i\partial_k V)(Y(w))
            \Delta Y_i(w)\Delta Y_k(w)+O((1+R_w)^{p-3}),
$$
using the chosen order for the sign of $V$. The linear terms
have zero mean, and diagonal terms cancel. Omit the remainder
if $p<3$ and the sum if $p<2$.

First take the expectation of the stopped sum of drifts. For
a given mixed derivative split the interval into $l$-blocks.
On complete large-slope blocks freeze the derivative at the
block start. Section 2 bounds this sum in modulus by
$O(t^{19/20}Z^{p-2})$, with variation $O(tlZ^{p-3})$ for
$p\ge3$. A fragment costs $O(lZ^{p-2})$. On the other
complete blocks $\log_2 L\le2t^{1/5}$ throughout. By (5)
and Cauchy–Schwarz their conditional cost is
$O(t^{19/20}b^{p-2})$. All these expectations, including
the Taylor error, are $O(t^{-1/20}b^p)$ apart from the
separate unconditional error.

At a tie choose one tied pair by index. When at least
$\sqrt t$ steps remain, apply (4) at that date on the
polynomial intercept bound, which is known then. Failure
to merge costs $O(t^{-1/4}\sqrt{\ln t})$ in probability.
The terminal product is zero after a merger. Cauchy–Schwarz
with the moment of $Z^{2p}$ bounds the remaining contribution
by $O(t^{-1/8}(\ln t)^{1/4}b^p)$. With fewer steps left the
tied factor has conditional second moment at most $4\sqrt t$
by the move rule. The cost is $O(t^{1/4}b^{p-1})$. Since
$b^p\ll t^{p/2}+t^{-j/2}R_t^{p+j}$, averaging gives the
first line of (6), also with the prefix weight.

For the second line, if $R_t>K'\sqrt t$, drop the final
survival test and expand the power of $R_t$ plus the maximum
displacement. Its displacement moments of order $m$ are
$O_m(t^{m/2})$. The coefficient of $t^{-j/2}R_t^{p+j}$ in
the resulting bound is $2^{-j/2}+O(1/K')$. Choose $K'$ large.
Below that radius, if one internal gap is at most
$\epsilon\sqrt t$ in count units, (4) and Cauchy–Schwarz
bound the conditional contribution by
$O_{K'}((\epsilon+\sqrt{\ln t/t})^{1/2}t^{p/2})$ off the same
exceptions. Choose $\epsilon$ small, then $t$ large. In the
remaining case each internal factor has modulus at least
$2\epsilon\sqrt t$, and the product absorbs the conditional
bound $O_{K'}(t^{p/2})$.

On a finite sequence of doublings from $t$, (6) gives
$\max G\ll G_t+\max A+t^{-D_0}$ and
$\max A\le A_t+O(t^{-1/20}\max G+t^{-D_0})$. Absorb the
last multiple of $\max G$ for large $t$ and use $A_t\ll G_t$.
Between doublings $G_u\ll G_t$ for $t\le u\le2t$ by conditional
moments. Thus $G$ stays bounded for fixed rows. Summing the
first line proves existence of the product limits, with error
$$
                  O(t^{-1/20}G_t+t^{-D_0})                    \tag{7}
$$
from the date $t$ expectation. This holds under the same
prefix weights, also for the signed product by summing over
orders with signs.

**Initial scale.** At $t=\lceil R^2\rceil$ the marginal
moments give $G_t\ll R^p$, proving (3) by the preceding
bounds. Bounded $R$ uses a sufficiently large constant
initial date. The same stopped calculation on $[0,t]$
gives
$$
                    L_W=V_W(2a)+O(R^{p-1/10}).               \tag{8}
$$
Indeed the first $v_0$ steps have total drift
$O(t^{7/10}b^{p-2})$ for $p\ge2$, with $b=\sqrt t+R_0$.
At a tie on these steps the intercept is at most
$2^{O(R+v_0)}$ by iteration on canonical input residues.
With order $t$ steps left, (4) bounds failure by $O(t^{-3/20})$.
Even after Cauchy–Schwarz this suffices. The later steps use
Section 2 as before. Combine the resulting error at $t$
with (7).

If one internal pair starts tied, (4) gives
$\Pr(S_t)\ll R^{-1/2}$ at $t=\lceil R^2\rceil$. Cauchy–Schwarz
with the marginal moments gives $G_t\ll R^{p-1/4}$ there.
Iteration yields the useful refinement
$$
           \Pr(S_n)\ll R^{p-1/4} n^{-p/2}\qquad(n\ge1).       \tag{9}
$$
For $n\le R^2$ use (4) directly, since
$\sqrt{R/n}\le R^{p-1/4} n^{-p/2}$ in that range.

## 4. The last interval

Take $v/n\to\alpha$ with $0<\alpha<1$ and set $m=n-v$.
We prove (1) for fixed data or (2) with $R^2=o(n)$. Use
$j=1$ and scale the mass by $n^{p/2}/R^p$. On $S_v$ this
mass is bounded for fixed $\alpha$ by (3). If $p=0$ use
the ordinary probability measure and marginal moments.

On $[v,n]$ append independent fair signs in all rows after
the first internal tie, including a tie at $v$. Write $Y'$ for
this modified process. For a smooth function $f$ with bounded
derivatives through order four, $|Z|\le1$ measurable at $v$,
and a vector $G$ of independent standard normals independent of
the bits, we have
$$
 \frac{n^{p/2}}{R^p}\mathbb E\!\left[
  \mathbf1_{S_v} Z
   \left(f(Y'(n)/\sqrt m)-f(Y(v)/\sqrt m+G)\right)\right]
       \longrightarrow0 .                                   \tag{10}
$$

Indeed use the functions
$g_w(z)=\mathbb E f(z+\sqrt{(n-w)/m}\,G)$ for $v\le w\le n$.
They have the same derivative bounds, and adding one independent
normal increment of covariance $m^{-1}$ times the identity
takes $g_{w+1}$ back to $g_w$ in mean. Compare the two
increments by Taylor expansion at $Y'(w)/\sqrt m$. The
constant, linear, and pure second terms cancel. Remainders
sum to $O(m^{-1/2})$. Mixed terms after the tie vanish in
conditional mean. Before it, for each pair they are the
sign products times a bounded mixed derivative of $g_{w+1}$
divided by $m$. The derivative varies by $O(l/\sqrt m)$
over a block, including the change of the Gaussian convolution
by at most $l$ increments. By Section 2 the full large-slope
blocks have total cost $O_\alpha(v^{-1/20}+l/\sqrt m)$
including this variation. The small blocks cost
$O_\alpha(v^{-1/10})$ in conditional mean by (5). End
fragments cost $O(l/m)$. Here use scale $v$ with $c=2/\alpha$
and $l=\lceil v^{3/20}\rceil$. The unconditional exceptional
probability remains negligible after the scaling. This proves
(10), uniformly for bounded families of these derivative norms.

A fixed-width tube about any internal wall has scaled mass
$O_\alpha(\epsilon)+o(1)$ at $Y'(n)/\sqrt m$ for width
$\epsilon>0$. Use a smooth majorant supported in twice the
tube in (10), and the bounded normal difference density.
Consequently the scaled mass of a first tie during the last
$\sqrt m$ steps tends to zero. Indeed the tied difference in
the modified process then has conditional second moment at
most $4\sqrt m$, so outside the tube its probability tends
to zero at fixed $\epsilon$. Then decrease $\epsilon$.
An earlier first tie without merger by $n$ in the original
process has vanishing scaled mass by (4) and the polynomial
intercept estimate of Section 2. Thus, to this precision,
survival from $v$ can be replaced by no internal tie.
In particular this proves the assertion about terminal ties.

Start with a smooth compactly supported $F$ inside $W$. Extend
$F(\sqrt{m/n}\,y)$ by antisymmetry under permutations within
each group, setting it zero on the walls. In (10) include the
test $Y(v)\in W$ in $Z$. If a tie occurs, interchanging the
two tied continuations of the modified process gives zero
conditional mean of the extension. Without a tie the order
cannot change. A different initial order can reach $W$ only
through a tie, already negligible on survival. Thus the
normal comparison gives the kernel at $z=Y(v)/\sqrt m$
$$
 K(z)=\int_W F(\sqrt{m/n}\,y)
            \prod_g\det[\varphi(y_j-z_i)]_{i,j\in g}\,dy ,
$$
used with the initial order indicator. The same formula
extends to bounded continuous $F$ by cutting off the tails
and wall tubes and approximating uniformly on the remaining
compact set. The tails have arbitrarily small scaled mass
at fixed $\alpha$ by the marginal displacement moments from
$v$ and $G_v$, and tubes have the bound just proved. For the
Gaussian kernel use the same estimates on its finitely many
permuted terms.

Expand at $z=0$. Factoring the Gaussian leaves determinants
of $e^{z_i y_j}$. Repeated powers in a group contribute zero,
so the lowest degree uses $0,\ldots,k_g-1$ once each there.
The resulting first term of $K$ is
$$
 \frac{V(z)}{D}\int_W F(\sqrt{m/n}\,y)V(y)\prod_i\varphi(y_i)\,dy .
$$
The error is $O(\|z\|^{p+1})$ globally, since translated
Gaussian derivatives have uniformly bounded first norms.
For $\alpha<1/2$ its scaled expectation on $S_v$ is
$O((n/m)^{p/2}\sqrt{v/m}\,G_v/R^p)=O(\sqrt\alpha)$.
For $p=0$ use $\mathbb E R_v=O(\sqrt v+R)$ instead.
The main term uses $\mathbb E V_W(Y(v))$ since any merger
sets that product to zero. Apply (7), and (8) in the moving
case, first sending $n$ to infinity and then $\alpha$ to zero.
A bounded fixed prefix weight passes through (10) and (7).
This proves (1) and its uniform version.

## 5. A comparison at the length of a slope

Fix the base exponents and translations, and keep the grouping
fixed while allowing distinct group multipliers $c_g\le C$ to
vary, still prime to six. Take
$t=\log_2 C+O(\log_2\log_2 C)$ integral, $t'=t+\lceil t^{13/20}\rceil$.
For $p>0$, (7) holds at $t$ uniformly over these multipliers
with $G_t$ evaluated at the actual tuple.

Indeed on each interval $[v,2v]$ from $v\ge t'$ repeat
Section 2 at scale $v$ just for block starts $w\ge v$.
Now $\log_2 L\le\log_2 C+O(v^{27/50})<w$ on the count
event. The original translations and the offsets still
bound $|I_*|/L$ independently of $C$. Fix the tuple of
multipliers before counting intercepts. There is no union
over multipliers. For small slopes (5) already counts
only levels satisfying the upper bound on $\log_2 L$.
Within one group the common multiplier cancels from (4).
Thus (6) is uniform from $t'$ onward.

Finally $G_{t'}\ll G_t$ by displacement moments. Expanding
the product change over this intervening interval costs
$O(\sqrt{(t'-t)/t}\,G_t)$ by the same moments on $S_t$.
For a prescribed order use the product of positive parts
of the differences, each a Lipschitz function, and for the
absolute product take absolute values factor by factor.
After a merger both products vanish. Since the intervening
factor is $O(t^{-7/40})$, summing as before gives (7)
at $t$, including for a bounded weight known by $t$.
