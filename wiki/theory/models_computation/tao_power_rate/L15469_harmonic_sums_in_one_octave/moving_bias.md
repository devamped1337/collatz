---
name: theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/moving_bias
desc: |
  A relative estimate for a moving tilt from the strict offset
  measure and the actual continuation at a fixed set of integers.
  The error is relative to the entire sum.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/moving_bias

***

Use the notation of the [fixed-tilt proof](_proof.md).
We prove the two relative formulas and the one-sided limits
of [[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]].

## 1. The fair strict row

For strict arrivals $T^gx=v$ of count $k$ put mass
$(3p)^k(1-p)^{g-k}$ at each offset $U=v-3^k2^{-g}x$.
Denote the measure by $D_g^p(k;v,dU)$, distinguished by
the superscript from the centered count $D_t(v)$. Include
the empty path. Let $b_{g,p}$ be the binomial probability
row of length $g$ and bias $p$. For arrays of measures
use the norm
$$
 \|M\|=\sup_v\sum_k\sup_I |M(k;v,I)|
$$
where $I$ runs through intervals with either boundary
convention. With convolution in count and negative rows
zero, put
$$
 E_g^p=D_g^p-b_{1,p}*D_{g-1}^p .
$$
We need the estimate
$$
          \|E_g^{1/2}\|\ll_P (1+g)^{-P}\quad(P>0).
 \tag{1}
$$
This is the strict offset argument in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
under `strict_bands_error`, allowing a factor $g+1$ to
take the interval supremum before the count sum. We give
the details used here.

For a fixed $g,k$ with $k\le\rho g+1$ put $w=3^k2^{-g}$,
so $w\le3\cdot2^{-\sigma g}$. Test the offset on any
interval $I\subset[0,9]$ by first restricting the positive
starts to $v-wx\in I$. This leaves an interval of $M$
integers with $M\ll1/w$. If $M<2^{\sigma g/2}$ its fair
mass at that count is exponentially small. Otherwise set
$r=\lfloor g/256\rfloor$ and first keep only the strict
tests at reverse distances $i\le g-r$. The joint value
$(T^r x,J_r(x))$ decides these tests and the required
endpoint and count. By
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897(1)]]
with step one, modulus three and $r\ge(\log_2 M)/512$
for large $g$, the fair mass from any one residue class
is a third of the unrestricted mass up to
$O_P(g^{-P})$. Indeed $\log_2 M\asymp g$, the fixed
modulus meets the power cutoff and $wM\ll1$.

A first failure at $i>g-r$ has reverse odd count
$k_i\ge\rho i-O(1)$. In fact the product correction
through distance $i-1$ is bounded by (2) of the fixed
proof, and the extra step increases it at most by $4/3$.
The failed inequality gives the stated lower count.
At distance $g-2r$ success gives $k_{g-2r}\le\rho(g-2r)$.
Thus the last $j=i-(g-2r)$ bits among the first $2r$
forward bits have at least $\rho j-O(1)$ ones, where
$r<j\le2r$. On complete periods of length $2^{2r}$ the
union of these events has exponentially small frequency
by the fair binomial tail. Covering the interval of
starts by such periods costs $O(1)$ after multiplying
by $w$, since $w2^{2r}\ll1$. The failures therefore have
exponentially small mass, also in any residue class.

Prepend one step to a strict path. The even predecessor
always exists and contributes half the old weight with
unchanged offset. The odd predecessor exists on the
class $2\bmod3$ of the old start. It contributes $3/2$
times the weight, increases the count by one, and adds
$w/2$ to the offset. Moving either boundary of $I$ by
$w/2$ costs $O(w)$ since the old offsets lie on a
lattice of spacing $w$ with mass $w$ per point. Thus
the odd predecessor contributes the other half up to
rapidly decreasing error. New paths failing just the
last test have offset in $[0,9]$ and count at most
$\rho(g+1)+1$. Apply the failure estimate at length
$g+1$. This proves (1) on summing the individual errors
over counts with the exponent increased first.

It follows by summing (1) over lengths that
$\sum_k D_g^{1/2}(k;v,\cdot)$ converges uniformly on
intervals to a measure $K_v$. Indeed the distribution
functions are uniformly Cauchy on the common compact
support $[0,8]$, and the largest jump is at most
$(g+1)2^{-\sigma g}$. The limit is continuous and has
$d_v(U)=1-U/v\ge D_*$ on its support. Its mass is
uniformly bounded. On multiples of three it vanishes
since only reverse doubling is possible. For units,
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
with $|g-2k|\le\sqrt k$ gives mass $\gg 1/\sqrt g$ at
each of $\gg\sqrt g$ central counts for large $g$.
Thus $K_v(\mathbb R)\asymp1$ uniformly on units.

## 2. Changing the bias

For fixed $a_0,C_1>0$ and $|p-1/2|\le C_1 n^{-a_0}$,
we claim uniformly
$$
 \max_{g\le n}\|D_g^p\|\ll1,\qquad
              \|E_g^p\|\ll_P(1+g)^{-P}\quad(0\le g\le n).
 \tag{2}
$$
For a nonempty strict path let $x_i$ be the site at
reverse distance $i$ from $v$. Cut at the last minimum
of $\log_2(x_i/v)-\sigma i$ over the **positive**
reverse indices. The initial reverse block is strict
and ends at a height no larger than each earlier positive
height. Any strict continuation after such a block works,
since all later heights exceed that minimum. Thus the
factorization is unique, even with ties.

Let $A_d(p)$ act by summing all such initial blocks of
length $d$ from $v$ to $u$ in reverse order. For a block
of count $k$ and offset $U_1$ use the row at $u$, shift
its count by $k$, send its offset $U_2$ to
$U_1+3^k2^{-d} U_2$, and multiply by the block weight.
These maps preserve interval tests. For $p$ in a small
fixed neighborhood of $1/2$, the operator norm of
$A_d(p)$ and of each fixed derivative is $O_j(e^{-cd})$
for some $c>0$. Indeed comparing the terminal height
with that at $d-l$, $l=\lfloor d/32\rfloor$, gives
$J_l(u)\ge\rho l-O(1)$ by the bounded correction.
At fixed count, $u$ lies in an interval of length
$8/w$, $w=3^k2^{-d}<2^{-\sigma d}$. Cover by complete
periods of $2^l$ starts. The binomial tail gives
$O(e^{-c'd}/w)$ possibilities, each determining the
block and costing $w$ at the fair bias. Count choices,
differentiation and the change in bias cost at most
$O_j((1+d)^{j+1}(1+2|p-1/2|)^d)$, proving the bound.

With duration convolution, $E^p=J^p+A(p)*E^p$.
Indeed the same identity holds for $D^p$ with the
empty-path term, and count convolution commutes with
the operators. Thus $J^p$ is the empty row at zero,
its negative convolved with $b_{1,p}$ at one, and zero
thereafter. At count $k$ the measure $E_g^p$ is its
fair version times $(2p)^k(2-2p)^{g-k}$. Every fixed
Taylor coefficient at $1/2$ therefore decreases faster
than any power by (1). Put $\epsilon=|p-1/2|$. Replacing
$E^p$ by its Taylor polynomial through order $m$ leaves
a residual of norm
$O_{m,P}(\epsilon^{m+1}(1+g)^{-P})$ at duration $g$.
The coefficients through order $m$ cancel, and the
derivative bound for $A_d$ convolved with the rapidly
decreasing coefficients bounds the remainder.

The response to a forcing term shifted by $j$ steps has
operator norm at most $\|D_j^p\|$, by positivity and
unique block factorization. Conversely the count recurrence
gives $\|D_j^p\|\le\sum_{i\le j}\|E_i^p\|$. Thus for
$R=\max_{j\le n}\|D_j^p\|$ we get
$$
 \|E_g^p\|\ll_{m,P}(1+g)^{-P}+\epsilon^{m+1}R,\qquad
 R\ll_m1+(n+1)\epsilon^{m+1}R
$$
using $P\ge2$. Choose $a_0(m+1)>\max(1,P)$ and absorb
the last term. This proves (2), and the explicit tilt
gives the same rapid bound on the first derivative of
the errors by spending one power.

Consequently, for $g\sim n$, $|k/g-1/2|\le C_1 n^{-a_0}$,
$$
 D_g^{1/2}(k;v,dU)=b_{g,1/2}(k)\big(K_v(dU)+o(1)\big)
 \tag{3}
$$
uniformly in interval norm. To see this take $p=k/g$
and convolve $E_i^p$ with $b_{g-i,p}$ at count $k$.
For $i\le g/2$ any shift from zero through $i$ in that
binomial entry changes it from $b_{g,p}(k)$ by $O(i/g)$.
Indeed the first difference of a binomial row of length
$l$ is $O(1/l)$ uniformly near the fair bias by integrating
$|1-e^{iu}||1-p+pe^{iu}|^l$ on $[-\pi,\pi]$, bounded by
$|u|e^{-clu^2}$ in the integrand. Average over $i$ added
bits. The total error is $O(1/g)$ by (2), including the
rapid tail $i>g/2$. The sum over $i\le g$ and all counts
of $E_i^p$ is $K_v+O(\epsilon)+O_P(g^{-P})$ by the first
derivative estimate and the fair recurrence. Finally
$b_{g,p}(k)\asymp g^{-1/2}$ by Stirling's formula. Divide
by it and cancel the common tilt, proving (3). This
argument also permits interval integrals against $d_v^{-1}$
by uniform bounded variation on the allowed support.

## 3. The two classes at the cut

Fix $0<\alpha'<\alpha<1/2$. Suppose
$|z|\le Cn^{-\alpha}$ and $|A-\delta n|\le Cn^{1-\alpha}$.
Write $M=\lfloor n^{1-\alpha'}\rfloor$, $a=A/n$,
$g=n-t$, $k_0=(n-A)/\theta$. For $g>0$ put
$$
 q_{t,v}=\frac{g-A+\log_2 v}{\theta g},\qquad
 H_{t,v}=g(2q_{t,v}-1)=\beta_0 g-2(A-\log_2 v)/\theta,
$$
using the last expression also at $g=0$. On $t\le M$,
$v\le2^M$, define
$$
 W_{t,v}=
 \frac{\exp(-g I(q_{t,v})+z(H_{t,v}+D_t(v)))}{\sqrt{2\pi g}},
 \qquad W_0=W_{0,1}.
$$
The earliest minimum gives the exact conditions
$$
 v\in\mathcal V_t,\quad
 0\le g-\theta k+\log_2 v+\log_2 d_v(U)-A<1,\quad
 1/x=\frac{3^k2^{-g}}{v d_v(U)}
 \tag{4}
$$
on a strict arrival. Thus $D_g(x)=H_{t,v}+O(1)$, including
the case $g=0$. We estimate the sum of $e^{zD_n(x)}/x$
over this octave. Errors exponentially smaller than
$e^{-C_2 n^{1-2\alpha}}/\sqrt n$ for any fixed $C_2$
are negligible against $W_0$ by Taylor expansion at $1/2$.

First discard $t>M$. If $v\le2^t$ take $u=-c_1 n^{-\alpha'}$
for a small fixed $c_1>0$ and use (2) at $p(u)$. To restore
the weight in (4) multiply that row by
$$
       (\cosh u)^g\exp((z-u)D_g(x)+zD_t(v))/(v d_v(U)).
$$
Here $D_g(x)=-\beta_0t+O(n^{1-\alpha})+(2/\theta)\log_2 v$.
By (3) of the [fixed proof](_proof.md) the factor
$v^{O(n^{-\alpha'})}/v$ sums to $O(1)$ through $2^t$
on $\mathcal V_t$. Since $|D_t|\le t$ and
$\ln\cosh u\le u^2/2$, the negative term
$-(z-u)\beta_0t$ dominates. Summing gives
$O(\exp(-c_2 n^{1-2\alpha'}))$ for some $c_2>0$.

If $v>2^t$, use (2) at $p(z)$ and sum (3) of the fixed
proof on $O(n+1)$ octaves. The cost for $t>M$ decreases
exponentially in $M$ since $n z^2=o(M)$. For $v>2^t$,
$t\le M$, discard also $k>n/2+M$ using $u=c_1 n^{-\alpha'}$.
Now $D_g(x)\ge2M$, and $\exp((z-u)2M)$ absorbs
$e^{|z|M}(\cosh u)^n$ and polynomial factors for small
$c_1$. These errors too are negligible against $W_0$.

### Large cut sites

For $v>2^t$ put $Y=2^{A-g+\theta k}$. From (4),
$Y\le v\le2Y/D_*$, hence $Y\gg2^t$ and $k\ge k_0-O(1)$.
All retained counts satisfy (3) with $a_0=\alpha'$.
Write $X_z\sim\operatorname{Bin}(n,p(z))$. For each $t,k$
the sum over these $v$ costs at most
$$
 C' e^{-ct+|z|t}(\cosh z)^g b_{g,p(z)}(k)
 \tag{5}
$$
by (3), (4) and the reciprocal estimate of the fixed proof.
Summing the binomial probabilities over the retained counts
costs at most $\Pr(X_z\ge k_0-O(1))$ by adding $t$ bits.
This is $(1+o(1))\Pr(X_z\ge k_0)$ uniformly. Indeed any
fixed number of entries at bounded distance from $k_0$
are negligible against the tail by comparing them with
arbitrarily many succeeding ones, since successive ratios
there tend to one. For each fixed $t$ the same argument
sandwiches the tail for $g$ bits between the two tails
for $n$ bits with thresholds displaced by at most $t$.
The truncation at $n/2+M$ costs exponentially little in
$M^2/n$ by the binomial bound. For comparison the tail
starting at $k_0$ contains its first entry, at least $e^{-C_2 n^{1-2\alpha}}/\sqrt n$ for suitable $C_2$
by Stirling's formula. Thus it suffices to find the
factor in (5) for fixed $t$ as $k-k_0\to+\infty$.

For independent fair bits with cumulative counts $X_i$
put $S_i=(1-\sigma)i-\theta X_i$ and
$$
 q_t^-=\Pr(S_i<0,\ 1\le i\le t),\qquad
 r_b^+=\Pr(S_i>0,\ 1\le i\le b),\qquad r_\infty^+=\lim_b r_b^+ .
$$
For fixed $t$ and $Y\to\infty$, membership in $\mathcal V_t$
on $[Y,2Y)$ agrees with the negative test on the first
$t$ forward bits. Indeed at bounded lengths the affine
correction tends uniformly to zero in relative terms,
and the finitely many nonzero linear forms are separated
from zero by irrationality of $\theta$. This test depends
on $v\bmod 2^t$, with fraction $q_t^-$.

The mass $K_v(\mathbb R)$ is uniformly approximable by
the total fair strict row at large fixed length $b$, by
(1). For large $v$ this finite row depends only on
$v\bmod3^b$. A reverse bit string with $k'$ ones is
admissible in one class modulo $3^{k'}$ since the
reverse steps are doubling and $w\mapsto(2w-1)/3$.
Clearing its final denominator gives a congruence with
coefficient $2^b$ on $v$ and implies every intermediate
congruence by reduction. Its strict tests reduce to
$S_i>0$ on the reverse bits by the same separation.
Its weight is $3^{k'}2^{-b}$, so the mean row mass is
$r_b^+$. By coprimality, the two tests average independently
over a common period. The sum of $1/v$ over each class in
$[Y,2Y)$ tends to $\ln2$ divided by that period. Take
$Y\to\infty$ first and then $b\to\infty$ to obtain
$$
 \sum_{\substack{Y\le v<2Y\\v\in\mathcal V_t}}
                   K_v(\mathbb R)/v\longrightarrow
                          (\ln2) q_t^- r_\infty^+ .
$$
Replacing the range by $Y\le v-U<2Y$ as required by
(4) changes only boundedly many boundary terms. We
also have $d_v^{-1}=1+o(1)$ and $e^{zD_t(v)}=1+o(1)$.
Thus by (3) this limit is the factor multiplying
$(\cosh z)^g b_{g,p(z)}(k)$.

The unique maximum of $S_i$ through $l$ steps splits the
walk into a reversed positive piece and a negative piece.
Independence gives $\sum_{t=0}^l r_{l-t}^+q_t^-=1$.
As $q_t^-$ decays exponentially by the binomial tail,
$r_\infty^+\sum_{t\ge0}q_t^-=1$. Summing over $t$ in
(5) with the limiting factors gives the first term
$(\ln2)(\cosh z)^n\Pr(X_z\ge k_0)$ up to relative $o(1)$
on the retained range.

### Small cut sites

For $v\le2^t$, $t\le M$ use the periodic function
$$
 A_v(u)=\int d_v(U)^{-1}\sum_{k\in\mathbb Z}
 \mathbf1_{[0,1)}\big(\theta(u-k)+\log_2 d_v(U)\big)\,dK_v(U).
$$
Its variation on a period is uniformly bounded since
each offset gives a translated interval on the circle.
The mean is $\theta^{-1}\int d_v^{-1}\,dK_v$. By (3),
(4) and Stirling's formula, for $v\in\mathcal V_t$
the contribution at $t$ is
$$
 \frac{2W_{t,v}}v\left[
          A_v\left(\frac{g-A+\log_2 v}{\theta}\right)+o(1)\right].
 \tag{6}
$$
Indeed $q_{t,v}=1/2+O(n^{-\alpha'})$. The possible
counts differ by a bounded amount from $gq_{t,v}$,
so both the binomial entry and the tilt vary by factors
$1+o(1)$. The error in the bracket is uniform. For a
nonunit the contribution is zero for large $n$ since
the count must be positive.

On the full rectangle $t\le M$, $v\le2^M$, we have
$$
 W_{t,v}/W_0\le\exp(C_3 n^{-\alpha'}(t+\log_2 v)),\qquad
 |\ln(W_{t+1,v}/W_{t,v})|\ll n^{-\alpha'}
 \tag{7}
$$
for successive times in range. Use $I'(q)=O(n^{-\alpha'})$,
$I(q)=O(n^{-2\alpha'})$ throughout and increments of
size one for $D_t$. We may replace $\mathcal V_t$
by $\mathcal V$ and extend $v\le2^t$ to $v\le2^M$ at
cost $O(W_0)$. Indeed sites removed have
$\log_2 v>\sigma t$ and sites added have $\log_2v>t$.
The reciprocal estimate (3) of the fixed proof and (7)
then give geometric tails in both indices.

At each $v$ average (6) in consecutive groups of between
$\lfloor n^{\alpha'/2}\rfloor$ and twice as many dates,
merging a final short group. The weights within each
group have ratio $1+o(1)$ by (7). The phases advance by
$-1/\theta$. The discrepancy tends to zero uniformly in
the initial phase. Indeed each fixed nonconstant Fourier
mode has mean tending to zero by the geometric series.
Approximate interval indicators above and below by
continuous functions and then trigonometric polynomials,
first on a finite interval mesh, then refine the mesh.
By bounded variation the group average of $A_v$ differs
from its mean by $o(1)$ uniformly. The mean is bounded
below on units. Thus the aggregate error is relative.

Put
$$
 \pi_v=\frac1{\delta v\ln2}\int d_v^{-1}\,dK_v
 \qquad (v\in\mathcal V).
$$
This vanishes off the units and is comparable to $1/v$
on units. In particular $\sum_v\pi_v v^\epsilon<\infty$
for some $\epsilon>0$ by the reciprocal estimate. The
term at $v=1$ alone contributes
$\gg n^{\alpha'}W_0$ by (7), absorbing the $O(W_0)$
errors. Combining the two classes and using
$2\delta/\theta=\beta_0$ gives
$$
 \frac{G_{n,a}(z)}{\ln2}=(1+o(1))\left[
  (\cosh z)^n\Pr(X_z\ge k_0)+
  \beta_0\sum_{\substack{v\in\mathcal V\\v\le2^M}}\pi_v
              \sum_{t=0}^M W_{t,v}\right].
 \tag{8}
$$
The error is relative to the entire right side, uniformly
for the stated parameters.

## 4. The normal range and the probabilities

Let $\alpha>1/3$ and choose $\alpha'>1/3$. Put
$$
 r=\frac{2(\delta n-A)}{\theta\sqrt n},\qquad
 \lambda=\sqrt n z,\qquad h=r-\lambda.
$$
Write $\varphi,\Phi$ for the standard normal density and
distribution function. By (7) and the power tail of
$\pi_v$, sites with $\log_2 v>C_4 M^2/n$ cost $o(W_0)$
for sufficiently large $C_4$, since $M^2/n\gg\ln n$.
On the remaining terms replacing $H_{t,v}$ by
$H_{t,1}=r\sqrt n-\beta_0t$ in both the entropy and
tilt changes the logarithm by $O(M^3/n^2)=o(1)$.
The same error suffices for
$$
 gI(q_{t,1})=H_{t,1}^2/(2n)+O(M^3/n^2),\qquad
 n\ln\cosh z=nz^2/2+O(M^3/n^2)
$$
by Taylor expansion and $g=n+O(M)$.

Complete the square and divide by $(\cosh z)^n$. We can
restore the omitted $v$ since the power tail still pays
for $e^{|z|M}$ and polynomial factors. We can also extend
to all $t$ since $|D_t|\le t$, $|h|=o(M/\sqrt n)$ and
$n|z|=o(M)$. The added Gaussian tail costs
$O(e^{-c M^2/n})$, negligible against
$W_0/(\cosh z)^n$.

On $|2k-n|\le2M$, the same Taylor and Stirling estimates
give $b_{n,p(z)}(k)$ with relative error $o(1)$ as
$2\varphi((2k-n)/\sqrt n-\lambda)/\sqrt n$.
Truncation outside costs exponentially little in $M^2/n$.
On the retained mesh the density varies by a factor
$1+o(1)$ across each cell. Moving the lower boundary
by a mesh changes the tail integral by relative $o(1)$
since $1-\Phi(h)\gg \varphi(h)/(1+|h|)$, by integrating
over a length $1/(1+|h|)$ to the right. Thus
$$
 \frac{G_{n,a}(z)}{(\ln2)(\cosh z)^n}=(1+o(1))\left[
 1-\Phi(h)+\frac{\beta_0}{\sqrt n}\sum_{t\ge0}
 \varphi(h-\beta_0 t/\sqrt n)
                 \sum_{v\in\mathcal V}\pi_v e^{zD_t(v)}\right].
 \tag{9}
$$

Take $z=0$ and $A=\delta n-n^{1-\alpha}$. Then $h\to\infty$,
the first term vanishes and the Gaussian sum over $t$ with
its mesh tends to one. The left side tends to one by the
harmonic sum. Hence $\sum_v\pi_v=1$.

In fact $\pi$ is the law of the site of the earliest
minimum over all dates in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
Keep only a fixed $v\in\mathcal V$ in the small-site
calculation at this $A,z$. Equations (6) through (9)
give mass tending to $\pi_v$ after division by $\ln2$.
The finite minimum at this site is also the earliest
global minimum, since $v\in\mathcal V$. By L14130
and partial summation the harmonic octave proportion
at that global site tends to its mass in the limiting
law. Thus every such mass is at least $\pi_v$. Both
laws sum to one, proving equality. In particular
$\sum_{v\in B}\pi_v$ is the natural density of every
invariant set $B$, where $x\in B$ iff $Tx\in B$.
Here and below extend $\pi$ by zero off $\mathcal V$.

## 5. The entropy correction

For $0<\alpha<1/2$ use (8) with any $0<\alpha'<\alpha$.
Let $s=s_\beta$, $u=z-Ls$, $p=p(u)$, $b=b_z(s)$.
Write
$$
 \mathcal D(q\mid p)=q\ln(q/p)+(1-q)\ln((1-q)/(1-p)).
$$
The exact identity
$$
 \frac{\beta_0 W_{t,v}}{\exp(n\beta z-A s\ln2)}
  = K_{t,v}^{(\beta)}\,v^s e^{z(D_t(v)-\beta t)},
 \qquad
 K_{t,v}^{(\beta)}=\frac{\beta_0}{\sqrt{2\pi g}}
           \exp(-g\mathcal D(q_{t,v}\mid p))
 \tag{10}
$$
follows from $\mathcal D(q\mid p)=I(q)-u(2q-1)+\ln\cosh u$
and $f_z(s)=\beta z$. For $\beta=\beta_0$ and $z>0$,
$s=z/L$ and $v^s e^{z(D_t(v)-\beta t)}$ equals
$(T^t v/Q_t(v))^{z/L}$ by (1) of the fixed proof.

The kernels have bounded total mass in $t$ uniformly
on the rectangle in (8). In fact
$$
 q_{t,v}-p=\frac{b(t_v-t)}{\theta g},\qquad
 t_v=n-\frac{A-\log_2 v}{b}.
$$
Use $\mathcal D(q\mid p)\ge2(q-p)^2$ by the second
derivative bound, so the kernel is
$O(n^{-1/2}\exp(-c(t-t_v)^2/n))$. At fixed $v$ when
$t_v/\sqrt n\to+\infty$ and $(M-t_v)/\sqrt n\to+\infty$,
the mass tends to one. For bounded $(t-t_v)/\sqrt n$
the kernel is
$$
 \frac{\beta_0}{\sqrt n}
       \left(\varphi(\beta_0(t-t_v)/\sqrt n)+o(1)\right)
$$
by Taylor expansion and $2\delta/\theta=\beta_0$.
The Gaussian bound takes care of the tails.

Suppose $\sqrt n|z|\to\infty$. First let $z>0$ and
$A=\delta n-\theta nz/2$. For fixed $0<\beta\le\beta_0$,
$$
 b=\delta-\tfrac{\theta}2(1-\beta/\beta_0)z+O(z^2),
 \qquad t_v\sim (\beta/\beta_0^2)nz
$$
at fixed $v$, so the mass tends to one. On escape,
$D_t(v)\ge\beta_0t-O_v(\ln(t+2))$ by (4) of the fixed
proof. On a basin of $C$, $D_t(v)=\beta_C t+O_v(1)$.
In either case with the corresponding positive $\beta$,
the last two factors of (10) after the kernel are at
least $1-o_v(1)$ through $M$. Keep finite sets of sites
and take their supremum. By positivity and the invariant
density identity, this gives the lower limit of at least
the full density of escape for $\beta=\beta_0$ and of
all basins with $\beta_C=\beta$ for $0<\beta<\beta_0$.
The exponent at $\beta_0$ is exactly $nz^2$.

Every component, defined by meeting at possibly different
dates, has positive mass. From any $x$ move to a unit if
needed by taking the initial halvings and one odd step.
The resulting site is at most $2x$. Its earliest global
minimum occurs within $\log_2(2x)/\sigma$ further steps by
positivity. The site there is a unit of $\mathcal V$ no
larger than $2x$, so gives mass $\gg1/x$ to that component.

Finally let $z<0$, $A=\delta n$, $\beta=0$. Then
$b=\delta-\theta z/2+O(z^2)$ and $t_v\sim n|z|/\beta_0$
at fixed $v$. Also $s_0\le0$ and
$$
              v^{s_0}e^{zD_t(v)}\le v^{|z|/\ln2},
$$
since $1\le T^t v\le v2^{D_t(v)}$. This gives domination
by the power tail. At each fixed $v$ reaching one,
$D_t(v)=O_v(1)$, so its kernel with these extra factors
has mass tending to one. Otherwise $D_t(v)\gg_v t$
eventually by the cycle fractions or (4) of the fixed
proof. Thus the mass tends to zero since $n z^2\to\infty$
and bounded numbers of standard deviations about $t_v$
suffice. The first term of (8) is at most one before
division, being the fair binomial sum weighted by
$e^{z(2k-n)}$ on $k\ge n/2$. The denominator diverges
since
$$
 -\delta s_0\ln2=\ln\cosh(z-Ls_0)
     =\ln\cosh z+\frac{L z^3}{2\delta\ln2}+O(z^4).
$$
This proves the negative limit and explains the need
for its cubic correction when $n|z|^3$ is large.
