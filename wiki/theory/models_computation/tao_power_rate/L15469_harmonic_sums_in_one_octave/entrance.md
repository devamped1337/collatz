---
name: theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/entrance
desc: |
  Centering at the biased count gives one test for each power of
  the logarithm in a uniform time bound. At the normal scale it
  gives a test for convergence with unrestricted entrance times.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/entrance

***

Use (8) through (10) of the [moving calculation](moving_bias.md).
Throughout this proof
$$
 a=b_z(0)=1-\theta p(z),\qquad A=an,\qquad
 R_n(z)=\frac{G_{n,a}(z)}{(\ln2)(\cosh z)^n}.
$$
Here $G_{n,a}$ sums $e^{zD_n(x)}/x$ on $[2^A,2^{A+1})$,
with $D_n=2J_n-n$ and $J_n$ the first $n$ odd departure
count. We use positive $z$.

## 1. The coefficient for a power of the logarithm

Fix $0<r<1$ and let $b_r^*$ be the infimum of $b\in[0,1]$
for which some $C$ gives
$$
 D_t(v)\le bt+C(\ln(2v))^{1/r}
            \qquad(t\ge0,\ v\ge1).
 \tag{1}
$$
For fixed $s>0$ take
$$
 \alpha=\frac{1-r}{2-r},\qquad z=s n^{-\alpha},\qquad
 U=nz,\qquad N=nz^2=s^{2-r}U^r,\qquad
 P_r(s)=\limsup_n\frac{\ln R_n(z)}N.
$$
Choose $0<\alpha'<\alpha$ and use the same rectangle
$t\le M=\lfloor n^{1-\alpha'}\rfloor$, $v\le2^M$ as in
the moving calculation. Here $k_0=np(z)$, so the first
term of (8) there after normalization tends to $1/2$
by the binomial central limit estimate, since $p(z)\to1/2$.
The second term after normalization is exactly
$$
 \sum_{\substack{v\in\mathcal V\\v\le2^M}}\pi_v
   \sum_{t=0}^M L_{t,v}\exp(zD_t(v)-t\ln\cosh z),\qquad
 L_{t,v}=\frac{\beta_0}{\sqrt{2\pi g}}
                     e^{-g\mathcal D(q_{t,v}\mid p(z))}.
 \tag{2}
$$
This uses the entropy identity at $z$ itself, with
$g=n-t$. Uniformly on the rectangle,
$$
 g\mathcal D(q_{t,v}\mid p(z))
     =\left(\frac{\beta_0^2}2+o(1)\right)\frac{(t-t_v)^2}n,
 \qquad t_v=\frac{\log_2 v}{a},
 \tag{3}
$$
since $q_{t,v}-p(z)=a(t_v-t)/(\theta g)$, $g/n\to1$,
$a\to\delta$ and both proportions tend to $1/2$.

Suppose $b=b_r^*>0$. Take coefficients below it approaching
$b$ and constants tending to infinity in the failure of (1).
This gives $t\to\infty$, $\ln v=o(t^r)$ and
$D_t(v)/t\to b$, using (1) above the infimum for the
upper limit or $D_t\le t$ if $b=1$. Shift to a unit in
$\mathcal V$ as in Section 5 of the moving calculation.
The shift costs $O(\ln(2v))$ dates in terms of the
original start and increases the starting value by at
most a factor two. The count $D_t$ at fixed duration
changes by at most twice the shift. Thus both limits
persist. Choose $n$ with $t=(b/\beta_0^2)U+O(1)$,
possible since $U$ tends to infinity with vanishing
increments. Then $t=o(M)$, $\ln v=o(N)$,
$\ln n=o(N)$ and $\ln\pi_v=o(N)$. In (2) this single
term has logarithm divided by $N$ tending to
$$
 -\tfrac12\beta_0^2(b/\beta_0^2)^2+b^2/\beta_0^2
                    =b^2/(2\beta_0^2).
$$
Here $t\ln\cosh z=o(N)$. For $b=0$ keep the first
term alone. This proves the lower bound for every $s$.

Conversely discard $\ln v>C_1N$ in (2) at cost $o(1)$
for a sufficiently large absolute $C_1$. Indeed completing
the square in (3) with $D_t(v)\le t$ bounds the inner sum
by $C_2\exp(C_2 N+C_2 z\ln v)$. Use the power tail of
$\pi$. On the remaining sites, for large $n$,
$$
 z(\ln(2v))^{1/r}
       \le (2C_1)^{1/r-1}s^{(2-r)/r}\ln(2v).
$$
Apply any valid (1). For sufficiently small fixed $s$
its error after tilting costs at most $(2v)^\epsilon$,
with $\epsilon>0$ as small as needed. Completing the
square with $bt$ in place of $t$ gives
$$
 O\left((2v)^\epsilon e^{O(z\ln v)}
          \exp\big((b^2/(2\beta_0^2)+o(1))N\big)\right).
$$
The coefficient of $N$ is uniform and the other factors
are summable against $\pi$. Thus
$$
 P_r(s)\ge \frac{(b_r^*)^2}{2\beta_0^2},\qquad
 \lim_{s\downarrow0} P_r(s)=\frac{(b_r^*)^2}{2\beta_0^2}
$$
by taking $s\downarrow0$ before $b\downarrow b_r^*$.
When the infimum is attained equality holds for every
sufficiently small fixed $s$.

## 2. Entrance into cycles

If (1) holds at some $b<\beta_0$, every segment starting
at $v$ with distinct departure sites has length
$O((\ln(2v))^{1/r})$. Indeed (4) of the
[fixed proof](_proof.md) gives
$D_t(v)\ge\beta_0t-O(\ln(2v)+\ln(t+2))$. Absorb the
logarithm of $t$. Thus every start enters a cycle by the
given bound. Every cycle has $\beta_C\le b$ by repeated
laps. Its minimum $m$ has
$\beta_C\ge 2\ln2/\ln(3+1/m)-1$ by (1) of the fixed
proof. As $m\to\infty$ this lower bound tends to $\beta_0$,
so there can be only finitely many cycles.

Conversely, with finitely many cycles and this uniform
entrance bound, (1) holds at their largest $\beta_C$.
Separate the initial path, full laps and a final piece
shorter than the maximal period. Repeating laps forces
this coefficient to be best. Hence in all other cases
$b_r^*\ge\beta_0$ and $P_r(s)\ge1/2$ for every $s>0$.

Suppose now the finite collection has largest fraction
$b>0$ in the centered convention. Apply (10) of the
moving calculation at $\beta=b$. For each fixed $v$
the kernel center is asymptotic to $(b/\beta_0^2)U$
since $a=\delta-\theta z/2+O(z^3)$. The restoring
exponent satisfies
$$
 nbz-A s_b\ln2-n\ln\cosh z
               =\left(\frac{b^2}{2\beta_0^2}+o(1)\right)N.
$$
Indeed $f_z(s_b)=bz$ and
$L s_b=(b/\beta_0)z+O(z^2)$. Expand
$(\delta-a)s_b\ln2+\ln\cosh(z-Ls_b)-\ln\cosh z$.
Thus the first term of (8) there becomes negligible
under the new normalization. The discarded $\ln v>C_1 N$
terms in (2) stay negligible as the denominator increases.
On the retained sites (1) at $b$ and $s_b=O(z)$ give
a summable bound $O((2v)^{2\epsilon})$ for the inner
sum after normalization, for sufficiently small $s$,
using the bounded kernel mass. At each fixed site in
a maximizing basin $D_t(v)=bt+O_v(1)$. The adjusted
kernel therefore has mass tending to one. In every other
basin $z(D_t(v)-bt)\to-\infty$ within any bounded number
of standard deviations of the center, so its mass tends
to zero. Dominated convergence gives
$$
 \frac{G_{n,a}(z)}{(\ln2)\exp(nb z-A s_b\ln2)}
            \longrightarrow\sum_{C:\,\beta_C=b}d_C
$$
with $d_C$ the density of the entire basin.

If the largest fraction is zero the only cycle is
$\{1,2\}$. Use (2) and (1) at zero. The same truncation
and domination apply for sufficiently small $s$. At
each fixed $v$, $D_t(v)=O_v(1)$ and $t_v\to\log_2 v/\delta$.
For $t/\sqrt n\to y>0$ fixed, $\sqrt n L_{t,v}\to
\beta_0\varphi(\beta_0 y)$ and $e^{-t\ln\cosh z}$ tends
to one, $e^{-s^2y/2}$ or zero according as $\alpha$
is above, equal to or below $1/4$. The Gaussian bound
from (3) justifies integration over $y>0$, for instance
using step functions on this mesh. Add the first term's
limit $1/2$ and complete the square at $\alpha=1/4$.
The result is
$$
 \lim_n R_n(z)=
 \begin{cases}
  1 & r<2/3,\\
  1/2+\exp(s^4/(8\beta_0^2))(1-\Phi(s^2/(2\beta_0)))& r=2/3,\\
  1/2 & r>2/3 .
 \end{cases}
$$

## 3. No uniform time bound

Let $z=\lambda/\sqrt n$ with fixed $\lambda>0$. Put
$F(u)=e^{u^2/2}\Phi(u)$ and
$B=\sup_{v\ge1}\limsup_{t\to\infty} D_t(v)/t$.
In (9) of the moving calculation we have
$h=\sqrt n(\tanh z-z)=o(1)$. For each fixed $\lambda$
the rescaled terms with $t/\sqrt n$ as variable have
a summable Gaussian bound uniformly in $v$, since
$D_t(v)\le t$. At fixed $v$ on a cycle basin
$D_t(v)/t\to\beta_C$. On escape its lower limit is at
least $\beta_0$. The integral of $\varphi(y)e^{uy}$
over $y\ge0$ is $F(u)$. Thus, writing $d_E$ for the
total density of escape,
$$
 \liminf_n R_n(\lambda/\sqrt n)
       \ge \tfrac12+\sum_C d_C F(\lambda\beta_C/\beta_0)
                            +d_E F(\lambda).
$$
Equality holds with a limit when $d_E=0$. Similarly
the upper limit is at most $1/2+F(\lambda B/\beta_0)$.
For both bounds first keep finitely many sites, then
use the Gaussian bound on the rest at fixed $\lambda$.
A single miss has a component of positive mass by
Section 5 of the moving calculation. Thus the lower limit
is one exactly when every start reaches one.

For the growth of the upper limit, take a unit
$v\in\mathcal V$ with $b=\limsup_t D_t(v)/t>0$. A fixed
forward shift to such a site preserves the upper proportion,
so the restriction leaves the supremum unchanged whenever
$B>0$. Along $t_j\to\infty$ attaining that upper proportion
choose $n_j$ with
$t_j/\sqrt{n_j}\to b\lambda/\beta_0^2$ at each fixed
$\lambda$. Keep $t_j\le t\le t_j+\sqrt{n_j}$ in (9) of
the moving calculation. Then
$D_t(v)\ge D_{t_j}(v)-\sqrt{n_j}$. Bounding the Gaussian
by its minimum on the interval gives
$$
 \ln\left(\limsup_n R_n(\lambda/\sqrt n)\right)
  \ge \frac{b^2\lambda^2}{2\beta_0^2}-(1+b)\lambda+O_v(1),
$$
where the constant includes $\ln\pi_v$ and the fixed
Gaussian factor at distance $\beta_0$. Divide by
$\lambda^2$, let $\lambda\to\infty$ and take the
supremum in $b$. The previous upper bound gives
the matching limit $B^2/(2\beta_0^2)$, including
$B=0$ by the first term alone. The cycle minimum bound
and the escape estimate imply $B\ge\beta_0$ if there
is escape or there are infinitely many cycles.
Otherwise $B$ is the largest centered cycle fraction,
regardless of the entry times across starts.
