---
name: theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_proof
desc: |
  Smooth the octave, then apply extra steps on the rotated
  piece to cancel its power of two. Two independent binomial
  counts give a normal shift of a common-argument kernel.
  Its transform determines the energy below a frequency cutoff.
tags: []
sources: []
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_proof

***

Use [[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_index|the notation of L15488]].
The proof uses three mark estimates from the paper and
the natural means. Only the basin criterion needs L14133.

## 1. The input estimates

Extend $f$ by zero at nonpositive integers and put
$$
 F_v(x)=f(\lfloor 2^v x\rfloor),\qquad
 g_v(u)=F_v(2^u)\quad(0\le u<1),\qquad p=d(f).
$$
Extend $g_v$ periodically. The mark and its square have
natural means by `landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
As $v\to\infty$ through real values, $F_v$ and $F_v^2$
therefore have integrals tending to $p$ and $d(f^2)$
against any fixed probability density on $[1,2]$. Subtract
initial sums for uniform intervals, then approximate in
$L^1$. In particular
$$
 c_h(0)\longrightarrow p,\qquad
 \mu_h(\mathbb R^2)=\|g_h\|_2^2-|c_h(0)|^2\longrightarrow V.
                                                               \tag{2}
$$

Use `paper/parts/p02_two_starts/several_tracks.tex` for
the next two estimates. Write $L(I)$ for the average of
$f(\lfloor x\rfloor)$ on a positive interval $I$ of length
$2^r$. By `tracks_labels_and_marks` (3) the mark is a
function of the completed label for its finite exceptional
set. The one-point real-floor assertion of
`tracks_restart_labels` with power four gives, uniformly
for large $r$,
$$
 L(I)=\tfrac12\bigl(L(I/2)+L(3I/2)\bigr)+O_f(r^{-4}).           \tag{3}
$$
Let $P_j$ average on dyadic cells of length $2^{-j}$.
By `tracks_row_shifts` (2), for integral $j\ge4$ and
real $v\ge j+1$,
$$
 \int_1^2 |F_v-P_jF_v|^2\,dx\ll_f \sqrt{(1+v-j)/j}.            \tag{4}
$$
Indeed $x=2y$ changes the height and depth to $v+1,j+1$
on $[1/2,1)$, a union of whole cells. Bound the resulting
integral by twice the integral on $[0,1)$.

In `paper/parts/p02_two_starts/erased_digits.tex`,
`prop_two_marks_one_argument` gives, for every fixed $C$
and uniformly in integers $0\le r\le C\sqrt v$,
$$
 \tfrac12\int_0^1|F_{v+\theta r}-F_v|^2\,dx
   =V\bigl(1-\operatorname{erfc}(r\sqrt{\gamma/v})\bigr)+o(1).
$$
For a fixed initial interval $[0,A)$ of positive length,
its average satisfies the same estimate by replacing $v$
with $v+\log_2 A$. This changes the displayed argument of
$\operatorname{erfc}$ by $o(1)$ uniformly. Subtract two
initial integrals and use the marginal second moments.
After the change $x=2^u$, for every interval $I\subset[0,1)$,
$$
 \int_I F_v(2^u)F_{v+\theta r}(2^u)\,du
   =|I|\bigl(p^2+V\operatorname{erfc}(r\sqrt{\gamma/v})\bigr)+o(1).
                                                               \tag{5}
$$
Indeed step approximation handles $dx/(x\ln 2)$ on $[1,2]$.
The error is absolute and uniform even for moving endpoints
by rounding them to a fixed fine mesh and using boundedness.

## 2. Smoothing and averaging

Fix $0<b<1$. Write $H=\sqrt h$, $n=\lfloor bh\rfloor$,
and $N=2^n$. Let $K$ be the Fejér kernel with multiplier
$(1-|k|/N)_+$. It is the periodization of $N\kappa(Nu)$
where $\kappa(u)=(\sin(\pi u)/(\pi u))^2$ with value one
at zero. The triangular transform follows by convolving the
indicator of $[-1/2,1/2]$ with itself. Thus $K$ is
nonnegative, has integral one, and $\|K'\|_1=O(N)$ since
$\kappa'$ is integrable. Write $G_v=K*g_v$ with this same
kernel at every height.

For $v-n$ sufficiently large,
$$
 \|G_v-\tfrac12(G_{v-1}+G_{v-1+\theta})\|_1
      \ll_f (v-n)^{-4}.                                       \tag{6}
$$
Test against a function bounded in absolute value by one.
After convolution this amounts to testing the unsmoothed
rows against a function $\psi$ bounded by one with Lipschitz
constant $O(N)$. In physical coordinates $x=2^{v+u}$
the three rows are the mark at the floors of $x,x/2,3x/2$.
The weight is
$$
 \frac{\psi(\log_2 x-v)}{x\ln 2}\qquad (2^v\le x<2^{v+1}).
$$
Partition into intervals of length $2^{(v-n)/2}$. Freezing
the weight on each costs $O_f(2^{-(v-n)/2})$ in total,
since its variation there is $O(2^{-v}2^{-(v-n)/2})$.
A leftover interval costs at most the same order. Apply (3)
on each complete interval, then use duality.

Take
$$
 m=\left\lfloor\frac{h-n-h^{3/4}}{\gamma}\right\rfloor .
$$
Uniformly for integers $q=m+O(H)$ and $J_q$ binomial
$(q,1/2)$, we claim
$$
 G_h=\mathbb E\,g_{h-q+\theta J_q}+o_{L^2}(1).                 \tag{7}
$$
First iterate (6) with an auxiliary fair walk, writing $J_i$
for its count at step $i$. With probability $1-o(1)$ all
$|J_i-i/2|\le h^{2/3}$ for $i\le q$ by a binomial tail
bound and a union bound. Until the first violation the
height $h-\gamma i+\theta(J_i-i/2)$ exceeds $n+h^{3/4}/2$,
and at time $q$ on the good event it is at most $n+2h^{3/4}$.
Stop on violation and use the uniform bound $\|f\|_\infty$
on both sides for discarded histories. The sum of the other
errors in (6) is $O_f(h^{-2})$. This proves (7) with $G$
on the right, first in $L^1$ and hence in $L^2$ by boundedness.

To remove $K$ on the right, take any good terminal height
$v$. Let $j=n-\lfloor H\rfloor$. On $0\le u<1$ compare
$g_v(u)$ with $(P_jF_v)(2^u)$, also extended periodically.
By (4) their $L^2$ distance is $o(1)$ uniformly. Translation
by $|s|\le R/N$ changes the step function on measure
$O(R2^{j-n})$, counting all cell boundaries and the seam.
For each fixed $R$ this tends to zero. The mass of $K$
at circle distance greater than $R/N$ is at most
$\int_{|x|>R}\kappa(x)\,dx$. Let $h$ tend to infinity and
then $R$ to infinity. This proves $\|G_v-g_v\|_2=o(1)$
uniformly and gives (7).

## 3. Matching the powers of two

Let the integer lag $\ell$ satisfy $\ell/H\to z$. Consider
$$
 C_h(\ell)=\int_0^1 G_h(u)G_h(u-\ell\theta)\,du-|c_h(0)|^2 .
$$
By symmetry take $\ell\ge0$. Split the circle into at most
two intervals on which $d=\lceil\ell\theta-u\rceil$ is fixed.
The translated argument is $u-\ell\theta+d\in[0,1)$ and
$d=\ell\theta+O(1)$. Use (7) with $q=m$ in the first
factor and $q=m+d$ in the second. Each error contributes
$o(1)$ after integration by Cauchy–Schwarz, also on the
restricted interval since translation preserves measure.

In the product of the two averages take independent counts
$J,J'$ with lengths $m,m+d$. The extra $d$ steps cancel
the integer part of the rotation exactly,
$$
 h-(m+d)+\theta J'+u-\ell\theta+d
      =h-m+\theta(J'-\ell)+u .
$$
Thus we have two rows evaluated at the same $2^u$ with
heights $h-m+\theta J$ and $h-m+\theta(J'-\ell)$.
Their minimum $v$ satisfies $v/h\to b$ in probability.
The signed count difference $W=J-J'+\ell$ satisfies
$$
 \mathbb E W=\ell-d/2,\qquad
 \operatorname{Var}W=(2m+d)/4,\qquad
 \frac W H\ \Longrightarrow\ \gamma(z+Z),\qquad
 Z\sim\mathcal N\!\left(0,\frac{1-b}{2a^2}\right).             \tag{8}
$$
Indeed the centered difference has the law of a centered
binomial with $2m+d$ trials. Its variance divided by $h$
tends to $(1-b)/(2\gamma)$. These limits hold for both
choices of $d$.

Apply (5) with $r=|W|$, first restricting to $v\ge bh/2$
and $|W|\le AH$. The complementary probability tends to zero
as $A$ increases after the limit in $h$. Boundedness,
(8), and $v/h\to b$ give the same limiting average on each
piece, multiplied by the piece length with absolute error
$o(1)$. Adding and using (2) gives
$$
 C_h(\ell)\longrightarrow
 B_b(z)=V\,\mathbb E\,\operatorname{erfc}
                     \left(a|z+Z|/\sqrt b\right).               \tag{9}
$$
The limit is even and continuous. By subsequences the error
in using $B_b(\ell/H)$ is uniform on bounded ranges of
$\ell/H$.

## 4. The angular limit

The Fourier transform of $B_b$ with kernel $e(-tz)$ is
$$
 D_b(t)=\frac{2V}{a\sqrt\pi}\int_0^{\sqrt b}
             \exp\!\left(-\pi^2(1-y^2)t^2/a^2\right)\,dy .
                                                               \tag{10}
$$
To see this, use for $x\ge0$
$$
 \operatorname{erfc}(x)=\frac2\pi\int_0^1
          \exp\!\left(-\frac{x^2}{1-y^2}\right)
          \frac{dy}{\sqrt{1-y^2}} .
$$
At zero the right side is one. Substituting
$s=y/\sqrt{1-y^2}$ gives weight $ds/(1+s^2)$ and
exponent $-(1+s^2)x^2$. Differentiation for $x>0$ and the
Gaussian integral give derivative $-2e^{-x^2}/\sqrt\pi$.
Transforming $\operatorname{erfc}(a|z|/\sqrt b)$ now gives
$$
 \frac{2\sqrt b}{a\sqrt\pi}\int_0^1
             \exp\!\left(-\pi^2 b(1-y^2)t^2/a^2\right)\,dy .
$$
The absolute integral before transformation is finite by
the same Gaussian integral. Multiply by $V$ and the transform
$\exp(-\pi^2(1-b)t^2/a^2)$ of the normal law in (8). A change
of variable gives (10).

For a smooth compactly supported test $\phi$ on $\mathbb R$,
the periodization of $\phi(H\,\cdot)$ equals
$\phi(H\langle\cdot\rangle)$ for large $h$. Its Fourier
coefficients are $\widehat\phi(\ell/H)/H$. By Parseval
for the translated product and removal of the zero mode,
$$
 \begin{aligned}
 &\sum_{k\ne0}|c_h(k)|^2(1-|k|/N)_+^2
              \phi(H\langle k\theta\rangle)\\
 &\qquad=\frac1H\sum_{\ell\in\mathbb Z}
                       \widehat\phi(\ell/H) C_h(\ell)
   \longrightarrow \int_{\mathbb R}\phi(t)D_b(t)\,dt .
 \end{aligned}                                                 \tag{11}
$$
Indeed the Riemann sums on bounded ranges use (9). Rapid
decay of $\widehat\phi$ and uniform boundedness of $C_h$
control the tails. The resulting integral of
$\widehat\phi B_b$ equals the displayed one by Fourier
transformation. The bounded masses also allow continuous
compact tests by approximation.

## 5. Sharp cutoff and total mass

For nonnegative tests in (11), replace the squared weight
by $\mathbf 1_{\{|k|\le 2^{bh}\}}$. The weight from
$b-\epsilon$ is a lower bound and that from $b+\epsilon$
is at least $(1-2^{1-\epsilon h})^2$ throughout the sharp
range for large $h$. Here $0<b-\epsilon<b+\epsilon<1$.
By continuity of (10) the sharp sum has the same limit.
Taking differences gives convergence on rectangles with
first coordinate in any $(b_0,b_1]\subset(0,1)$ and
second coordinate in any bounded interval. Interval
endpoints in the second coordinate have zero limiting mass
by (10). Differentiating (10) in $b$ gives (1).

Integrating (1) in $t$ gives $V/(\pi\sqrt{b(1-b)})$, of
integral $V$. This exhausts (2). In particular the mass
outside compact interior rectangles can be made arbitrarily
small in the limit, and approximation on such rectangles
gives weak convergence on $\mathbb R^2$. Integrating in $b$
gives (10) at $b=1$, which by the same Gaussian transform
is $V\widehat E(t)$.

For the mark of visiting one, both the basin and its
complement are invariant since one returns to itself.
By [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|the positive density bound of L14133]],
if the complement is nonempty then $0<p<1$. Hence $V=p(1-p)>0$
and (1) gives positive limiting mass to every rectangle
in the statement. If every start visits one then all the
nonzero Fourier coefficients vanish.
