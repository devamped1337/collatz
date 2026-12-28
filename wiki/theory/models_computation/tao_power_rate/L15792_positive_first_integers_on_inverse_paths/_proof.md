---
name: theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_proof
desc: |
  Count moves at the absolute dates, then use the
  remaining bits to make the ordered intercepts equal.
  Approximate balance removes the last block.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_proof

***

Use (1) to (5) of the [[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_index|statement]].
Put $K=\sqrt n$. For discrete laws use the sum of absolute
errors, twice the total variation distance for probabilities.

## 1. Sign and width

For either input $x$ let $e_r$ be its bit at date $r$.
Then
$$
 T^j x=2^{-j}3^{J_j(x)}x+U_j(x),\qquad
 2^j U_j(x)=C_j(x)=
 \sum_{r=0}^{j-1}e_r 2^r 3^{J_j(x)-J_{r+1}(x)}.             \tag{6}
$$
Each bit is the next unrevealed input bit plus a known
bit modulo two, since after a prefix the slope in the
remaining variable is a power of three. This holds also
for $x=gu$, even at negative powers. Thus for either
row the word is bijective on residues, its bits are fair
independent and the site after the prefix is Haar given
that prefix. The two next bits either coincide or differ
predictably. So $D$ is a martingale, moving by a fair
sign when the bits differ. In particular $\mathbb E D_j=a$.
The finite limit $L$ exists by
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]].
This proves the first moment assertion.

To pass to the integral family of
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]],
expose $r=\lceil10\log_2 n\rceil$ bits and write
$u=u_0+2^r w$, $0\le u_0<2^r$ integral. The new rows are
$$
  3^{J_r(u)}w+T^r u_0,\qquad
  3^{a+J_r(gu)}w+T^r(g u_0).
$$
Except on probability $O_g((1+r)^{C_g}2^{-r})$ the second
count clears all fixed denominators and the exponents
are nonnegative, by the binomial law. Then the constants
are integral by (6) and integrality at two. Their sizes
are at most $2^{O_g(r)}$. Translating $w$ by an integer
of that size makes both constants nonnegative without
changing its Haar law. The family parameter in L15456
can be taken $O_g(r)$.

Write $c_\pm$ for the limiting expected oriented widths
after this prefix and $\ell=c_++c_-$. Identical rows
have both widths zero. With $N=n-r$ the expected widths
at the final date differ from $c_\pm$ by $O(\ell/\sqrt N)$.
Thus the average of $\ell$ on retained prefixes is
bounded, as its multiple $1-O(1/\sqrt N)$ is bounded
above in mean by $\mathbb E|D_n|$. Omitted prefixes
cost $o(1)$ in first moment by $|D_n|\le n+|a|$.
Hence the respective averages of $c_\pm$ tend to $M_\pm$.
The fair two-class tail in L15456 has leading term
$2c_\pm e^{-z^2 n/N}/\sqrt{\pi N}$ at threshold $zK$,
with uniform $o(\ell/\sqrt N)$ error since $r=o(\sqrt N)$.
Averaging proves (1). Only the fair part is used.

At $m=n-s$ the same estimate applies since $m/n\to1$.
From $|D_m|\ge\eta K$ a change of sign or a tie in
the next $s$ steps costs at most $s/(\eta K)^2$ given
the prefix, by the martingale maximum bound. Smaller
nonzero gaps cost $O(\eta^2/K)+o(1/K)$ by (1). Sending
$\eta$ to zero bounds the loss of either sign. Subtract
the two marginal masses to bound the gain as well.

## 2. Sampling the two densities

Use the real conclusions of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
The successive waiting times for ones have masses
$2^{-g}$, $g\ge1$. Thus $f$ is positive for $x>0$,
comparable there to $(1+x)^{-2}$, and fixed by
$$
   \mathcal L F(x)=\tfrac13\sum_{g\ge1}F((2^g x-1)/3).
$$
In particular $f(x)=f(2x)+f((2x-1)/3)/3$ pointwise.
For a mesh $x_j=x_0+j\Delta$ over all integers $j$,
uniformly in the origin, $0<\Delta\ll3^{-d/2}$ and
$|e|\ll3^{-d/2}$, for every $B>0$,
$$
 \left|\Delta\sum_j f(x_j)-1\right|
  +\Delta\sum_j|f(x_j+e)-f(x_j)|\ll_B d^{-B}.               \tag{7}
$$

Indeed take $p=\lfloor d^{1/5}\rfloor$ and a continuous
probability density $F$ of bounded variation supported on
$[1,2]$. By L13786, $\mathcal L^p F$ approximates $f$
uniformly to every inverse power of $d$. It is bounded by
a constant times $f$, by positivity and $F\ll f$. Truncate
at $d^{B+2}$ by the quadratic tail, then use sufficient
uniform accuracy on the remaining interval.

In the approximant discard lists with some $g>p^2$.
Before the first such inverse step the argument must
lie in $[0,2^{-p^2}(1+9(3/2)^p)]$ for a nonzero term.
Indeed after that step it is obtained from $[1,2]$
by at most $p$ maps $y\mapsto(1+3y)/2^g$, so it is at
most $3(3/2)^p$. Pulling back through the earlier
steps increases length by at most $(3/2)^p$. There
are at most $(p+1)(p^2)^p$ earlier lists. The discarded
sum is bounded, and the mesh mass of each covering
interval is at most its length plus $\Delta$. Thus both
mesh and integral losses are smaller than every inverse
power of $d$. The retained sum has variation at most
$(p^2)^p3^{-p}\operatorname{Var} F=\exp(o(d))$. The
quadrature error is bounded by mesh times variation,
and the integrated absolute translation error by $|e|$
times variation. This proves (7) without a variation
assumption on $f$.

Let $R_d^\omega$ condition the ternary law on a fixed
initial string $\omega$ of the $b_i$, empty for $R_d$.
For $d\ge h$ sufficiently large,
$$
 3^{-d}\sum_{A\bmod 3^d}|R_d^\omega(A)-R_h^\omega(A)|
             \ll_{B,\omega} h^{-B}.                          \tag{8}
$$
For the empty string this is
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E3)]].
After fixing $l$ bits with $q$ ones, the series is a
translate of $3^q2^{-l}V$ in law. On its residue class
both densities gain the factor $3^q$, canceled by the
class mass, and (8) follows at depths $d-q,h-q$.

For weights (2) with this tag, a periodic error in
$R_d^\omega$ of period $3^d$ costs at most a constant
times its mean absolute size. Indeed on a fixed residue
class the real arguments form a unit grid with bounded
sum by the quadratic tail. The same applies with bounded
shifts and fixed nonzero real scalings. Replace the
density by $R_h^\omega$ at $h=\lfloor d/4\rfloor$ and
apply (7) per class modulo $3^h$. Their mean weight is
one. This proves the normalization assertion, also with
tags. All normalizers are positive by positivity of $f$
and periodicity. Denote the resulting probabilities by
$\mu_d^\omega$, or $\mu_d$ without a tag.

## 3. Balancing the ordered rows

From an integral ordered row $(d,A)$ choose a fair lower
bit $j$ and take the upper bit $i=(A+j)\bmod2$. Until
a tie the next row is
$$
 D=d+i-j,\qquad a'=(3^i A+i-3^D j)/2.                       \tag{9}
$$
Kill the chain at zero. Write $P$ for this kernel, $P_i$
for its restriction to transitions having upper bit $i$,
including their actual probabilities. For any interval
$I$ of integral levels in $[cK,CK]$, $0<c<C$ fixed,
put $\lambda_I^\omega=\sum_{d\in I}\mu_d^\omega$,
regarding the level as part of the state. At each
interior level $D$, incoming mass from $\lambda_I^\omega$
by $P_i$ differs from $\mu_D^{i\omega}/2$ by $O_B(K^{-B})$
in summed absolute error. Here $i\omega$ prepends $i$.
Constants can depend on the fixed tag and level range.

Indeed for each $j$ the incoming state must have
$$
   d=D+j-i,\qquad A=(2a'-i+3^D j)/3^i,
$$
allowed exactly when $3^i$ divides $2a'-i$. The parity
in (9) then holds. Put $h=\lfloor cK/4\rfloor$.
By (8) we may use the unnormalized weight with
$R_h^\omega$ at the preimage, with negligible error
since the transition contracts absolute mass.

The density there equals $R_h^\omega((2a'-i)/3^i)$.
Writing $x=-a'/3^D$, the real argument is
$(2x-j+i/3^D)/3^j$. Drop the last shift by (7) on
classes modulo $3^{h+i}$, whose mesh after scaling is
$O(3^{-D/2})$. The factor $3^i$ times the restricted
ternary weight has mean one, being exactly
$R_{h+i}^{i\omega}(a')$ by the first bit of the series.
Since $3^{-d}=3^{-D}3^{i-j}$, summing over $j$ now gives
$$
       \tfrac12 3^{-D} f(x)R_{h+i}^{i\omega}(a').
$$
Restore the full depth and normalize by (8) and §2.
Summing both upper bits for the empty tag gives the
untagged assertion, since the two conditional densities
average to the original density before normalization.

For $t\ge1$ we obtain
$$
 \|\lambda_I P^t-\lambda_I\|_1
       \ll_B \sqrt t+t|I|K^{-B}.                            \tag{10}
$$
First kill on exiting $I$. Missing incoming terms at
the boundaries can only decrease the mass, by the
comparison with one additional level at each end.
Thus the one-step positive excess over $\lambda_I$
has norm $O_B(|I|K^{-B})$. Positivity and contraction
bound the excess after $t$ steps by $t$ times this.
Total lost mass is $O(\sqrt t)$ by summing
$\min(1,t/r^2)$ from each initial level at distance
$r$ to the complement, using the martingale maximum
bound. This controls the deficit too. Restoring exits
costs at most the lost mass.

For fixed $l$ steps one may retain the last upper bits
in reverse order. The result is within
$O_{B,l}(1+|I|K^{-B})$ of the law giving each string
$\omega$ mass measure $2^{-l}\lambda_I^\omega$.
Iterate the tagged one-step comparison by contraction,
paying bounded mass on the boundary levels and their
immediate neighbors at each step.

## 4. Counting moves on the actual prefix

For (3) with $K=o(s)$ first retain the chosen sign and
$\eta K\le |D_m|\le CK$, $0<\eta<C$ fixed. This costs
a conditioning factor $O(K)$ by (1). With conditional
probability tending to one, throughout the suffix the sign
persists with gap in $[\eta K/2,2CK]$ by §1. We work on
that range. Take
$$
 t=\left\lfloor\frac{s}{\min((s/K)^{1/2},K^{1/10})}
       \right\rfloor .
$$
Then $K=o(t)$ and $t=o(s)$. For the number $Q$ of moves
over the first $s-t$ fresh steps we claim, with conditional
probability tending to one,
$$
       |Q-(s-t)/2|\ll s K^{-1/4}\ln n+K^{1/2}=o(t).         \tag{11}
$$

At every date $m\le j\le n$ take both odd counts within
$n^{2/3}$ of $j/2$ and both offsets $U_j\le n^{20}$.
Failure at any date has unconditioned probability $o(1/K)$
by binomial tails and $\mathbb E U_j=j/4$, from the
one-step recursion with a fresh fair bit. At any such
date in the range, call the original inputs $x_H,x_L$
in upper and lower order. Write $x_H=3^b x_L+I'$ with
$(b,I')$ taken from $g$ or its inverse. Then
$$
 A=U_j(x_H)-3^d U_j(x_L)+2^{-j}3^{J_j(x_H)}I'.              \tag{12}
$$
The last term is exponentially small in real size.
Also $A$ is integral, since the upper count clears the
denominator and $A$ is integral at two. Its quotient
on division by $3^d$ has polynomially many choices.
Moreover $2^jA$ specifies $C_j(x_H)$ modulo $3^d$
since the upper count exceeds $d$ by more than the
fixed denominator exponent.

For fixed counts, each candidate $C_j(x_H)$ specifies
$x_H\bmod 2^j$ by (6), hence one word. The numerator
lies in $[0,2^j n^{20}]$. The unconditioned probability
of a given $A$ with those counts and restrictions is at
most $2^{-j}+n^{20}3^{-d}$.

Divide the first $s-t$ steps into blocks of
$r=\lfloor K^{1/2}\rfloor$ bits and a remainder.
At each block start use just the past restrictions.
The lower site is fresh Haar. For each quotient enlarge
to all $3^d$ intercepts, paying at most
$3^d2^{-j}+n^{20}$ times their uniform average.
A uniform intercept gives uniform low $r$ bits within
$2^r/3^d$ in variation. Thus the two block words are
independent fair words to this accuracy, by adding the
intercept to $3^d$ times the lower site and applying
the parity bijection. Their number of differing bits
deviates from $r/2$ by more than $K^{1/4}\ln n$ with
probability smaller than every inverse power of $n$.
This pays for all counts, quotients, blocks and the
conditioning factor. Differing bits are exactly moves.
Adding the deviations and remainder proves (11).

## 5. Coupling the last steps

Keep the orientation at $m$. At moves use successive
independent fair signs for the oriented increments,
with separate independent bits at stays. This constructs
the correct low bits because the move decision precedes
the next bit. Complete the sign stream independently
before drawing the last $t$ bits. By (11) the displacement
at $Q$ moves differs from the displacement at
$\lfloor(s-t)/2\rfloor$ moves by $o_{\Pr}(\sqrt t)$.
Indeed apply the maximum bound in each direction over
the deterministic window of radius $o(t)$ in (11).
No independence from $Q$ is required.

Couple the deterministic sign sum to a rounded normal
of variance $(s-t)/2$ with $O_{\Pr}(1)$ displacement
error. Rounding first to the correct parity lattice
gives $o(1)$ variation error by Stirling on each fixed
normalized compact interval followed by tail truncation.
Changing to integer rounding moves by at most two.
The coupling uses only the sign stream and fresh
randomization given the prefix. Hence the model at
$n-t$ can start at the rounded normal level centered at
$|D_m|$ with that variance and clamped below at one.
Its level differs from the true one by $o_{\Pr}(\sqrt t)$
in the conditional average, since clamping is negligible.
Draw the model intercept from $\mu_d$ at its level.

For the last $t$ steps use the same fresh Haar lower
site for both rows. This is valid given earlier low bits
by (6), as a change of variable on the unread bits.
Both initial upper intercepts have logarithmic size
$O_{\Pr}(K)$ by (12) and §2. Indeed for the model the
tail beyond $R3^d$ is $O(1/R)$ for $R\ge1$ at large
levels by unit periods. The two upper sites, ordered
by their degrees above the common lower site, now have
the form $x,3^h x+I''$ with
$$
 h=o_{\Pr}(\sqrt t),\qquad
 I''\in\mathbb Z,\qquad
 \log(2+|I''|)=O_{\Pr}(K)=o_{\Pr}(t)
$$
outside a negligible event. Here $x$ is Haar for each
pair of rows. Agreement of sites and adjusted counts
at $t$ depends only on $x\bmod2^t$ by (6), so one may
use a positive interval of representatives for both
inputs. By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
failure has probability at most
$\min(1,C'(1+h+\sqrt{\log(2+|I''|)})/\sqrt t)$,
zero for identical rows. The average tends to zero.
Each row has negligible tie probability during this
block by the maximum bound. Agreement makes the two
final ordered records identical since their levels and
both sites agree.

Remove the last $t$ model steps by (10). Truncate its
initial levels to $[\eta K/3,3CK]$ with uniform $o(1)$
loss. For each retained prefix the remaining Gaussian
weights are unimodal with maximum $O(s^{-1/2})$. Write
each weight as the integral of its superlevel indicators.
These indicators select intervals with integrated length
at most one. Thus the change costs
$O(\sqrt{t/s})+O_B(t K^{-B})+o(1)=o(1)$ for $B>2$.
Changing variance to $s/2$ costs $o(1)$ by rescaling
the normal density. The coupling kept the prefix fixed
and integrated its conditional error. This proves the
upper assertion in (3) after removing the level cutoffs
by (1).

For the other direction suppose
$s\le(\log_2 3-\epsilon)|D_m|$ on the retained range
for some fixed $\epsilon>0$. Any prefix admits at most
$2^s$ actual records. The predicted level satisfies
$d=|D_m|+o_{\Pr}(K)$ uniformly there. Replace $R_d$
by $R_h$ at fixed large $h$ by (8), paying
$O_B(h^{-B})$ at large levels. The remaining atoms have
mass $O_h(3^{-d})$. Thus all possible actual records
together have vanishing model mass, taking $h$ to
infinity last. This gives the second assertion for
$s=o(K)$ and the interval versions. If $s/K\to c$
finite, integrate over levels $|D_m|/K$ strictly above
$c/\log_2 3$ by taking compact subintervals first and
using (1). This proves the stated lower limit.

## 6. Unconditional row and final parities

For the law given just the final sign we may choose
$s=o(n)$ sufficiently slowly decreasing relative to $n$.
Indeed by (1), conditional on the chosen sign at $j$,
the quantile coupling of $|D_j|/\sqrt j$ with $Z$
has error tending to zero in probability. Choose
$a_n\downarrow0$ so the probability of error above
$a_n$ tends to zero uniformly for $j\ge n/2$.

With $s=\lceil n\max(a_n,n^{-1/4})\rceil$ this gives
$|D_m|=\sqrt n Z+o_{\Pr}(\sqrt s)$, using also
$\sqrt n-\sqrt m=o(\sqrt s)$. Replacing the center in
(3) by $\sqrt n Z$ therefore costs $o(1)$ in variation
by normal translation. After scaling by $K$ the added
independent normal is an approximate identity on the
density of $Z$ in $L^1$. Rounding with a half-unit
shift instead of taking the ceiling costs $o(1)$ by
the same translation continuity. Applying the kernel
$\mu_d$ preserves the bound. Change the conditioning
sign date by (a). This proves the untagged assertion.

Apply it at $n-l$ with $l$ fixed. By (a) and the maximum
bound we can neglect all sign changes through $n$ in this
conditional comparison. Thus the upper row stays the
same. Replacing $\sqrt{n-l}$ by $\sqrt n$ costs $o(1)$
by scaling densities. On compact positive scaled levels
the ceiling weights are unimodal with maximum $O(1/K)$.
Integrating the tagged bound after (10) over their
interval superlevel sets gives $o(1)$ error. Remove
the cutoffs by (1). This proves the final parity claim.

## 7. Components at a prescribed positive root

For a prescribed endpoint $v$ the $n$ inverse choices
give each binary word once in reverse order, by the
two inverse formulas. Consequently the entire record
and prefix have the same law as above. In particular
at a positive level we evaluate the shifted terminal
site by $X_n=3^d v+A$.

The bounded left-continuous density $f$ is Riemann
integrable on compact intervals. Indeed for each
$\epsilon>0$, every point with oscillation at least
$\epsilon$ has an open interval immediately to its left
on which $f$ varies by less than $\epsilon$. No other
such point lies inside. These intervals are pairwise
disjoint, so there are only countably many such points.
Taking $\epsilon=1/k$ for positive integers $k$ covers
all discontinuities. The quadratic bound in §2 gives
mesh-weighted tails $O(1/R)$ above $R\ge1$, uniformly
in the origin and in mesh sizes at most one.

Under $\mu_d$, $-A/3^d$ converges in law to the density
$f$. Indeed replace $R_d$ by $R_h$ at fixed large $h$
using (8). On each class modulo $3^h$ the mesh is
$3^{h-d}$. Apply Riemann sums on bounded intervals,
sum with class weights $3^{-h}R_h$ and let $h$ increase.
In particular the boundary at $v$ has zero limiting
mass. For large $d$, $3^dv$ is integral. We claim that
restricting to $3^d v+A>0$ and reporting its component
gives mass measure converging in variation to
$H(v)\rho$.

For ordinary integers on $[1,X]$ the component law
tends in variation to $\rho$ by projecting the tilted
minimum in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
The same holds on any fixed residue class modulo $3^h$.
Indeed any bounded integral shift changes the component
on a vanishing proportion of $[1,X]$. Drop bounded
end pieces and apply L14135 with degree zero on full
periods of length $2^{\lfloor(\log_2 X)/2\rfloor}$,
discarding at most two incomplete periods. The cost
remains negligible upon restriction to a fixed class.
Hence the classes have pairwise vanishing distances
and converge to their common mixture limit. Subtracting
initial intervals gives the result on each fixed
proportional subinterval of $(0,X]$.

Now truncate again at $R_h$. On each residue class
bound $f$ on $[0,v]$ above and below by step functions
whose integrals differ by arbitrarily little. Put
$X=3^d v$. Each step tests a proportional subinterval
of positive integers $3^d v+A$ in one class. Summing
and using mean one of $R_h$ proves the claim with
$h$ taken to infinity last.

By (3), conditionally on positive sign at $m$, these
comparisons apply in mean conditional variation since
the model levels tend to infinity in probability. By
(a) the terminal sign can be imposed at negligible
conditional cost. To handle the starts, (6) and (12)
give on the retained ranges
$$
  3^{-d}X_n=v-U_n(u)+o(1),\qquad
  u=2^n3^{-J_n(u)}(v-U_n(u)).
$$
The inverse multiplier grows exponentially there, and
the first expression has an atomless limiting law.
Thus outside vanishing relative probability the signs
of $u,gu,X_n$ coincide and $X_n$ is integral.
After a first integer, all subsequent sites are integers
and belong to the same component for positive starts.

Averaging the conditional errors against any prefix
event and multiplying by the sign probability proves
(4) when $M_+>0$. If $M_+=0$ both sign probabilities
are already $o(1/K)$. Integrate the bounded function
on components and use (1) to obtain (5). This argument
uses only fixed residue classes after truncation.
