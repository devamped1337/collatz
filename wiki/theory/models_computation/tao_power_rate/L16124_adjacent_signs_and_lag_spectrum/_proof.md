---
name: theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_proof
desc: |
  Average the late phase law over odd indices. Read the
  escape mass at irrational frequencies and recover the
  cycle mass at rational ones. Evaluate the first four lags
  using the short support of the escape correction.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_proof

***

Use the notation and hypothesis of [[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_index|L16124]].
We use [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|L16025, Sections 1 to 4]]
for neighboring starts in their original order.

## 1. Passing to fixed lags

L16025 gives $C_0$, the component densities, and the weak
limit $\mu$. Every component has positive density and the
densities sum to one. Each lift grows by $3+1/z$ at the
odd part $z$, so the bits are binary. On an extra cycle
of shortcut period $n$ and odd period $q$ the lift scales
by $2^n$ after $q$ updates. Its bit mean is
$\lambda_C=2-n/q$, strictly between zero and $c$ by
L16025 (4). The cycle of one has only zero bits.

For fixed $h$ retain the interval $N/2+N^{3/4}<i<N-h$.
To see why earlier indices give $o(\sqrt N)$, apply
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025 (1)]] with weight one and the
indicator that the first bits differ. This gives
$\Pr(V_i\ne0)=O(N^{-1/2})$ uniformly, and $o(N^{-1/2})$
uniformly for $i<N/2-N^{3/4}$ because both coefficients
there tend to zero. Use $|V_iV_{i+h}|\le |V_i|$ and sum,
including the central $O(N^{3/4})$ terms.

At angle $t$ form a pair $(B_0,B_h)$ as follows. On each
periodic component draw the bits at offsets zero and $h$
from a uniform odd phase, with the component's natural
weight. For the escape part integrate against $\mu$ at $u$,
using the bits
$$
 f(t+u),\quad f(t+h\theta+u),\qquad
 f(t)=\mathbf1_{\{\{t\}<c\}},
$$
where the inner braces denote the fractional part. Let
$D_h(t)$ be the covariance of this pair under the combined
law. For $s_i=\log X+i\theta$, uniformly on the retained
interval,
$$
 \sqrt N\,\mathbb E V_iV_{i+h}
 =2C_0\int_1^2 D_h(s_i+\log z)\,dz+o(1).                        \tag{3}
$$

Here are the details allowing $h$ in place of two. By
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|L16025, Section 2, equation (6)]]
permanent failure to agree in both site and odd count has
probability asymptotic to $C_0/\sqrt N$. Finite agreement
later than the early cutoff $m'$ there costs $o(N^{-1/2})$.
Agreement by $m'$ makes the lifts coincide from the common
count on, since $R^{J_t(y)}y=2^t T^t y$. By the count
bound of the same section this count precedes $i$ except
at cost $o(N^{-1/2})$.

Given permanent failure, Sections 3 and 4 there give
independent component and phase labels of the two rows,
jointly in the limit with an independent uniform $z=x/X$
on $[1,2]$. The labels include first entries through any
fixed $K_0$, with uniform count phases modulo the odd
period on periodic rows. Cycle entries occur at counts
$N/2+O_{\Pr}(\sqrt N)$. Bounded entries occur in the
same range up to arbitrarily small probability, taking
$X$ large first and then $K_0$ large. Thus periodic bits
are already on their cycles. On escape, corrections at
$i,i+1,i+h,i+h+1$ differ from the total correction by
a quantity tending to zero in probability. Indeed after
a bounded entry the time remaining to each index tends
to infinity and there are only finitely many continuations
from the retained sites. The correction before that entry
is $O(K_0^{-\eta})$ for some $\eta>0$ by Section 1 there.

For clarity, along any sequence of retained $i$ take a
subsequence with convergent $s_i$ modulo one. Keep finitely
many cycle labels up to arbitrarily small discarded mass
and fix $i$ modulo their periods on a further subsequence.
Shifting the uniform phases leaves the same product law.
On each escape label replace the correction by its value
from the entry site. For the four log floors just listed
the additional change from $\log(x+1)$ to $\log x$ is
$O(1/X)$. In the limiting comparison the cost within
$\epsilon$ of a floor boundary is $O(\epsilon)$ times
the label mass, since $\log z$ has bounded density
independently of the label. Summing before enlarging $K_0$
removes the correction approximation, first at fixed
$\epsilon$, then as $\epsilon$ decreases to zero. The
two draws are therefore independent at fixed common angle.
The expected product of their differences is twice the
covariance. The integral in (3) is continuous in $s_i$ by
the same boundary estimate, proving (3) on the whole range.

The mean of this integral over the retained indices tends
to the circle mean of $D_h$. Indeed the angles advance by
irrational $\theta$. Each nonconstant exponential averages
to zero by a geometric sum, uniformly in the first angle,
and the continuous integral can be approximated uniformly
by trigonometric polynomials. The interval has length
$N/2+o(N)$, canceling the two in (3). Thus
$\Gamma_h=\int_0^1D_h(t)\,dt$.

The self product on the escape part averages to $eK(h\theta)$
because $K$ is the overlap length of the arc of length $c$
with its translate. The means of the two bits are
$M+\int f(t+u)d\mu(u)$ and $M+\int f(t+h\theta+u)d\mu(u)$.
Multiplying, integrating, and subtracting from the self
product gives (1).

## 2. Recovering the masses

For an extra cycle $C$ let $\widehat b_C(k)$ be its cyclic
Fourier coefficient, using the mean against
$\exp(-2\pi\mathrm i k j/q)$ at odd index $j$. Put
$\widehat\mu(m)=\int\exp(-2\pi\mathrm i m u)d\mu(u)$.
Extend $\Gamma$ evenly. In the expansion
$\Gamma_h=\sum_t a_t\exp(2\pi\mathrm i h t)$ on frequencies
modulo one, the only possible masses are
$$
 \begin{aligned}
 a_0&=\sum_C d_C\lambda_C^2+ec^2-(M+ec)^2,\\
 a_t&=\sum_{C:\,q_Ct\in\mathbb Z}d_C
              |\widehat b_C(q_Ct)|^2
           &&(t\ne0\text{ rational}),\\
 a_{m\theta}&=\left(\frac{\sin(\pi mc)}{\pi m}\right)^2
             (e-|\widehat\mu(m)|^2)
           &&(m\in\mathbb Z\setminus\{0\}),
 \end{aligned}                                                     \tag{4}
$$
where $q_C$ is the odd period. Indeed the coefficients of
a cyclic autocorrelation are the squared moduli by finite
Fourier inversion. Those of $K$ are the squared moduli
of the integrals of $f$ against the corresponding
exponentials, by integrating the overlap, giving the
displayed sine factor and constant $c^2$. They are summable,
so the continuous overlap equals their Fourier series.
For the cycles the sum of the squares for each word is its
mean bit by finite Parseval. Hence the whole expansion
converges absolutely. The constant term is a variance
using mean $c$ on escape, and $|\widehat\mu(m)|\le e\le1$,
so all coefficients are nonnegative.

Averaging $\Gamma_h\exp(-2\pi\mathrm i ht)$ for
$1\le h\le H$ and sending $H$ to infinity extracts $a_t$
by the geometric sum bound and absolute convergence.
The escape law modulo one has no atoms. In fact
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 (2)]] gives zero mass to any
singleton for the product $2^{-F}$ on an escaping component,
since the gauge tends to zero. The same limit holds on
octaves by subtraction. The countably many component laws
sum to the escape law by truncating to finite sets of
components and using their densities. The map to phases
has countable fibers, proving the assertion.

Since $c$ is irrational we may divide in the last line of
(4), obtaining
$$
 e=\lim_{J\to\infty}\frac1J\sum_{m=1}^J
   \left(\frac{\pi m}{\sin(\pi mc)}\right)^2a_{m\theta}.
$$
The discarded mean of $|\widehat\mu(m)|^2$ tends to zero
by integrating bounded geometric averages against two
copies of $\mu$. Only pairs equal modulo one survive and
they have zero mass. Next,
$$
 \begin{aligned}
 \sum_{t\in\mathbb Q/\mathbb Z}a_t&=M+ec^2-(M+ec)^2,\\
 p&=2M+\sum_{t\in\mathbb Q/\mathbb Z}a_t(1-\cos(4\pi t)).
 \end{aligned}
$$
The first equality uses the bit squares and determines
$M$, since $0\le M\le c(1-e)$ and $2c<1$. For the second,
extra cycles have gaps of two or three between ones by
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|L16025, Section 1]].
The frequencies of gaps two and three per index sum to
$\lambda_C$ and their length-weighted sum is one. Hence
$R_C(2)=3\lambda_C-1$, $R_C(3)=1-2\lambda_C$. The weighted
sum in the second equality is precisely the average of
$R_C(0)-R_C(2)=1-2\lambda_C$ over the extra cycles, with
weights $d_C$.

## 3. Four lags

By [[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502 on escaping paths]],
$\mu$ is supported on $[0,r]$ with $r=0.136923$. This
bound is used only here, and only on escape. Put
$\delta=1-2c$, $a=3c-1$. We have
$0.415<c<0.416$ by $2^{1584}<3^{1000}<2^{1585}$, so
$r<\delta<a<c<1/2$. For $|w|\le r$, the overlaps
$K(h\theta+w)$ at $h=0,1,2,3$ respectively equal
$$
 c-|w|,\qquad w_+,\qquad a-w,\qquad \delta+w.
$$
Indeed the last three centers modulo one are $-c,\delta,-a$
and $a+\delta=c$. With
$$
 A=M+ce(1-e),\quad B=p+e(1-e),\quad D=M^2+2ecM,\quad
 G=\iint|u-v|\,d\mu(u)d\mu(v),
$$
the symmetric difference law in (1) now gives
$$
 \Gamma_0=A-D+G,\quad \Gamma_1=-D-G/2,\quad
 \Gamma_2=3A-B-D,\quad \Gamma_3=B-2A-D.
$$
This proves (2). Positive cycle means give $D>0$ exactly
for $p>0$. Atomlessness gives $G>0$ exactly for $e>0$.
The types have positive density if present. Two adjacent
ones on one row are impossible since growth over two
steps exceeds eight but their floor gain would be only two.
Thus $-V_iV_{i+1}$ is precisely the opposite-sign indicator,
which proves the final test.
