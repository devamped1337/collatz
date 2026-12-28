---
name: theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/_proof
desc: |
  Count lattice points in boxes by preserving the norm.
  Switch embeddings to avoid small Fourier factors. Average
  period costs for two atoms and use a uniform lower bound
  for geometric digits. Transfer the law to finite starts.
tags: []
sources: []
created: 2026-12-26T08:05:34Z
updated: 2026-12-26T08:05:34Z
---

# theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15429_fourier_peaks_at_salem_bases/_index|L15429]].
Finite digits give an absolutely convergent series. The geometric
digits do also almost surely since the expected absolute sum is
$2/(1-u)$. In both cases the Fourier transform is a product by
independence and bounded convergence.

## A box count

For a Salem base a unit-circle conjugate is nonreal. Its inverse
is also a root, so the irreducible polynomial is proportional to
its reciprocal. Consequently $\beta$ is a unit and the conjugates
are $\beta,\beta^{-1}$ and $d-2$ points on the circle. Put
$\ell=(d-2)/2$ and denote the reciprocal embedding by a prime.

Embed $\mathbb Z[\beta]$ into $\mathbb R^d$ by the two real
embeddings and the real and imaginary parts of one embedding per
complex pair. This is a full lattice $\Lambda$ by the Vandermonde
determinant. For an axis-parallel box with side lengths $v,w$
in the real coordinates and equal side length $h$ in all remaining
coordinates, of volume $V=vwh^{d-2}\ge1$, we have uniformly
$$
 \#(\Lambda\cap\mathrm{box})=
             V/\operatorname{covol}(\Lambda)+O_\beta(V^{1-1/d}). \tag{2}
$$
Scale diagonally to a cube of side $V^{1/d}$ preserving volume.
The product of the two real absolute values and the squared complex
moduli is unchanged. It is at least one for nonzero lattice vectors
by the integral norm. The scaled lattice has minimum Euclidean
distance at least one and fixed covolume.

For a uniform covering radius, some translate of a cube of side
$L$ contains at least $L^d/\operatorname{covol}(\Lambda)$ points
by averaging over a fundamental domain. Subtract one point. If
the differences span a proper subspace, packing disjoint half-unit
balls there gives $O_d((1+L)^{d-1})$ points of norm at most
$\sqrt d L$. A sufficiently large fixed $L$ therefore produces
$d$ short independent vectors. Their parallelepiped bounds the
covering radius even for the sublattice they generate. Nearest-point
cells have volume the covolume and uniformly bounded radius. Only
a bounded-width boundary layer of the scaled cube is in doubt.
This proves (2), also for partially open boxes.

## Candidates and small factors

For a finite law, translate and scale to distinct digits
$a_i\in\mathbb Z[\beta]$, $1\le i\le r$, of masses $p_i>0$.
A common integer clears denominators in the power basis. Translation
of all digits preserves Fourier modulus and a nonzero real scaling
rescales absolute frequencies by a constant. Such rescaling preserves
fixed-ratio intervals. In any assertion for every exponent strictly
above a bound, use a slightly smaller admissible exponent first to
absorb the constant change in the logarithm. A one-point law is
immediate. For $r\ge2$ put
$$
 f(t)=\sum_i p_i e^{2\pi i a_i t},\qquad
 g(t)=\sum_i p_i e^{2\pi i a_i't}.
$$
For either function, on each unit interval the sublevel set of
modulus below $0<\eta<1$ is covered by $O(1)$ intervals of length
$O(\eta^{1/(r-1)})$. Indeed at every point a derivative of order
$0,\ldots,r-1$ has magnitude bounded below uniformly, by inverting
the Vandermonde matrix on the distinct frequencies. Some real or
imaginary component has the same property with a smaller bound.
Derivatives through order $r$ are bounded. Subdivide into a fixed
number of short intervals so one such component of one derivative
has magnitude at least $c>0$ throughout each interval. Order zero
is immediate. For order $j>0$, the corresponding component of the
original function crosses either boundary level at most $j$ times
by Rolle's theorem. On a sublevel interval of length $L$ the
$j$th finite difference at equally spaced points has magnitude
at most $2^j\eta$ and at least $c(L/j)^j$, by integrating the
derivative of fixed sign and passing to the endpoints. This gives
the bound.

Fix $\sigma>d-2$, put $T=N^\sigma$ for a large integer $N$, and
take all lattice elements with
$$
 z\in I,\qquad |z'|\le T,\qquad
 |\Re z_v|,|\Im z_v|\le N^{-1/2}
$$
in each complex pair. Here $I\subset(0,a)$ has length bounded below
by a fixed positive constant. Take $a$ small enough that
$-\ln|f(t)|\ll t^2$ for $|t|\le a$, by expansion of the squared
modulus. By (2) there are $\asymp T N^{-\ell}$ candidates. Choose
one uniformly. Write
$$
 K_0=\lfloor\log_\beta T\rfloor,\qquad L_k(z)=-\ln|f(z\beta^k)|,
 \qquad \kappa=\sigma/2-\ell>0 .
$$
For each fixed nonnegative integer $J$ and $0\le k\le K_0+J$,
$$
 \Pr\{|f(z\beta^k)|<\eta\}
       \ll_J(\eta+N^{-1/2})^{1/(r-1)}+N^{-\kappa}.              \tag{3}
$$

Indeed for $\beta^k\le\sqrt T$ the norm of a difference separates
the original real coordinates by $\gg N^\ell/T$. Divide the range
of $\beta^k z$ into $O(\beta^k)$ unit intervals. The sublevel cover
and packing give probability
$O(\eta^{1/(r-1)}+\beta^k N^\ell/T)$. For $\beta^k>\sqrt T$ each
$a_i z\beta^k$ has integral trace, hence
$$
                   f(z\beta^k)=g(-z'\beta^{-k})+O(N^{-1/2}).
$$
The norm separates reciprocal coordinates by $\gg N^\ell$.
The range of $-z'\beta^{-k}$ has length $2T\beta^{-k}\gg_J1$.
The sublevel estimate for $g$ and the same packing give
$O_J((\eta+N^{-1/2})^{1/(r-1)}+N^\ell\beta^{-k})$.
If the enlarged tolerance exceeds one use the trivial probability
bound. This proves (3).

## Selecting a frequency

By (3) all but a proportion $o(1)$ of candidates satisfy
$L_k(z)\le\ln N$ simultaneously for $0\le k\le K_0+J$.
Also $\mathbb E\min(L_k(z),\ln N)\ll_J1$ by integrating (3)
at $\eta=e^{-s}$ for $0\le s\le\ln N$. Choose $J$ large enough
that for $k>K_0+J$ the trace puts every $a_i z\beta^k$ close to
an integer. The squared modulus then gives
$$
                   L_k(z)\ll(T\beta^{-k}+N^{-1/2})^2 .
$$
The sum over $K_0+J<k\le N$ is bounded, as is the sum over $k<0$
by the choice of $a$. On the simultaneous event the mean total
cost is $O(\ln N)$ by the truncated expectation bound divided by
the event probability. At least one candidate therefore gives
$$
         |\widehat\mu(\beta^N z)|
              =\prod_{k=-\infty}^N|f(z\beta^k)|\ge N^{-C_1}.
$$
For given $R$ take the least $N$ with $bR\beta^{-N}\le a/2$ and
$I=[R\beta^{-N},bR\beta^{-N}]$. Its length is at least
$(b-1)a/(2b\beta)$, and $N\asymp\ln R$. This proves the general
finite-support claim.

## Two atoms

Normalize the digits to zero and one, so $f=g$ is periodic.
For $\beta^k\le\sqrt T$, as $\beta^k\to\infty$ the argument
$z\beta^k$ becomes uniform modulo one. Indeed divide $I$ into
periods of length $\beta^{-k}$ and at most two partial periods.
On each fixed positive fraction of a period the relative error in
(2) is $o(1)$ uniformly, since $TN^{-\ell}\beta^{-k}\ge N^\kappa$.
Bound partial periods by full ones. On the other side of the
split use the reciprocal coordinate when $T\beta^{-k}\to\infty$.
Volume per period is then $\asymp\beta^k N^{-\ell}\gg N^\kappa$
and the trace error tends uniformly to zero.

Consequently as the indices tend away from both ends of $[0,K_0]$
the truncated expectations tend to
$$
        -\int_0^1\ln|p+(1-p)e^{2\pi i t}|\,dt
                       =\ln(1/\max(p,1-p)).
$$
First truncate at a fixed height $B$ for a continuous periodic
integrand. The tail from $B$ to $\ln N$ is $O(e^{-B}+o(1))$ by
(3) with $r=2$. The integral follows by factoring out the larger
mass and averaging the logarithm series. At equality use the radial
limit, dominated near the zero by a constant plus the integrable
absolute log distance to that zero.

The convergence holds along every sequence whose distances from
both ends diverge. The remaining bounded end ranges have uniformly
bounded truncated means. Thus after conditioning on the simultaneous
event the mean total cost is at most
$$
       \big(\sigma\log_\beta(1/\max(p,1-p))+o(1)\big)\ln N .
$$
Take $\sigma>d-2$ sufficiently close to $d-2$. The slack in the
claimed exponent absorbs $N\asymp\ln R$ and the fixed digit scaling.

## Geometric digits and the classification

For the geometric digit law summing its series gives
$$
                |f(t)|=(1+8\sin^2(\pi t))^{-1/2}\in[1/3,1].
$$
Use the same box with any $\sigma>\ell$ instead of $\sigma>2\ell$.
Its volume tends to infinity, so (2) supplies a candidate. No
avoidance of zeros is needed. The costs for $0\le k\le K_0+J$
sum to at most $(K_0+J+1)\ln3$. At $k>K_0+J$ use the trace of
$z\beta^k$ and the displayed formula to obtain the same bounded
tail through $N$. Negative $k$ also cost $O(1)$. Letting $\sigma$
approach $\ell$ from above gives every asserted exponent.

If $M>\beta$, [[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|L15426]] applies to both digit
laws and gives the claimed decay since $B(t)/\ln t\to\infty$.
Otherwise $M=\beta$ and $\beta$ is an algebraic integer with all
remaining conjugates of modulus at most one. The Salem case has
just been handled. In the Pisot case the others have modulus less
than one, including the possibility of no others. Integral traces
on positive indices and geometric decay on negative indices give
$\sum_{j\in\mathbb Z}\|\beta^j\|^2<\infty$. For geometric digits
the modulus at $\xi=\beta^n$ has positive limit by the displayed
one-digit formula. For fair signs use $\xi=\beta^n/2$ and the
product $\prod_{j=-\infty}^n|\cos(\pi\beta^j)|$. A nonnegative
power cannot be a half-integer by integrality. A zero at a negative
power requires $\beta^{-j}=2$, impossible with a smaller conjugate
and possible for integer $\beta$ only at $\beta=2$. Without zeros
the product has positive limit by the same square summability.
For $\beta=2$ binary expansion gives the uniform law on $[-2,2]$
for fair signs, whose transform is $O(1/|\xi|)$.

## Positive shortcut starts

Use only the Wasserstein bound in
[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721(c)]]
for $0<u<1$. It compares the empirical law of $H_u$ with exactly
the geometric series law above, including its digit at zero.
The Fourier integrand has Lipschitz constant $2\pi|\xi|$, so
coupling the two laws gives
$$
             |F_Y(\xi)-\widehat\mu(\xi)|
                        \ll_u |\xi|\ln(2Y)Y^{-\gamma}.
$$
For $1\le|\xi|\le Y^{\gamma-\epsilon}$ this is
$O_{u,\epsilon}(|\xi|^{-\epsilon/(2(\gamma-\epsilon))})$,
since $\ln(2Y)=O_\epsilon(Y^{\epsilon/2})$. The power error is
absorbed by reducing the constant in the upper decay bound, since
$B(\ln|\xi|)=o(\ln|\xi|)$. For the lower bound take a geometric
peak exponent strictly between the stated threshold and $C$.
At a peak in $[R,bR]$ the same error is negligible even compared
with $(\ln R)^{-C}$. This proves both empirical estimates.
