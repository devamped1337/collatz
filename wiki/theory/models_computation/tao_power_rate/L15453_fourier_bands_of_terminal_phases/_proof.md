---
name: theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_proof
desc: |
  Unfold the band test before comparing two inputs. Separate
  surviving labels and pass a sharp cutoff through a projected
  recurrence at nearby heights.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_proof

***

Use [[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_index|the conventions and hypothesis of L15453]].
We retain the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|stopping and restart estimates]]
and [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/moments|moment estimates]] of
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]. Their equation numbers are prefixed
here by “L15452”. Write $ds$ for unit length measure on the
circle. For a function $G$ or a measure, $\mathcal Q_K$ denotes
projection to Fourier modes $|k|\le K$. The operator $P_b$
uses the rank $b$ dyadic cells. Set $e(t)=\exp(2\pi i t)$.

## Fourier projection

The following two operator norms act on $L^2(ds)$.
$$
 \|\mathcal Q_K(I-P_b)\|\ll K2^{-b},\qquad
 \|(I-\mathcal Q_K)P_b\|\ll(2^b/K)^{1/2}\quad(K\ge2^b).        \tag{1}
$$
For the first, use the adjoint, the interval Poincaré inequality
on each cell and Parseval for the derivative. For the second,
a cell function translated by $0\le h\le 1/K$ has squared
translation difference at most $4h2^b$ times its squared norm.
Average in $h$ and use Parseval. The resulting multiplier is
bounded below at $|k|>K$.

Let $b=\lfloor\log_2 K\rfloor$ and
$l_\pm=\lfloor(1\pm\delta)b\rfloor$, $0<\delta<1$.
By L15452 (6), $\|P_l\lambda_f\|_2=O((1+l)^{1/4})$. By
(1), summing the dyadic differences of $\lambda_f$ from
$l_+$ upward gives
$$
 \|\mathcal Q_K(\lambda_f-P_{l_+}\lambda_f)\|_2
                  \ll K2^{-l_+}(1+l_+)^{1/4}.
$$
The differences have mean zero in each parent cell and their
partial sums after adding $P_{l_+}\lambda_f$ converge weakly
to $\lambda_f$. Below $l_-$ the other estimate in (1) gives
$\|(I-\mathcal Q_K)P_{l_-}\lambda_f\|_2=o(1)$. Between the two,
orthogonality and L15452 (6) give
$$
 \|P_{l_+}\lambda_f-P_{l_-}\lambda_f\|_2^2
   = C_2\sum_z p_z|f(z)|^2(\sqrt{l_+}-\sqrt{l_-})+o(\sqrt b).
$$
Letting $\delta$ decrease gives
$\|\mathcal Q_K\lambda_f-P_b\lambda_f\|_2=o(b^{1/4})$.
The shifted second moment of L15452 gives the twisted sum
by Parseval, pairing the first function with the conjugate
of the second at $s+r\alpha$ for twist $e(-kr\alpha)$.
This error would be too large for the shrinking phase band.

## Unfolding a band of the finite row

For $\xi$ uniform on $[H,H+L)$, $n=\lfloor2^\xi\rfloor$, use
the density $G_H^f$ of L15452 (7). In particular
$$
 \widehat G_H^f(k)
     =\mathbb E_\xi f(z(n))e(-k(\xi/L+\alpha Q(n))).
$$
First sum over all $k$, including zero. Take a smooth compactly
supported test $\Phi$ on the line and let
$\widehat\Phi(x)=\int\Phi(w)e(-xw)\,dw$.
Periodizing $\Phi(\sqrt H\,\cdot)$ gives its value at
$\langle k\alpha\rangle$ for large $H$. Its series with
exponents $-r$ has coefficients $H^{-1/2}\widehat\Phi(-r/\sqrt H)$.
Thus $\widehat G_H^f\overline{\widehat G_H^f}$ weighted by
$\Phi(\sqrt H\langle k\alpha\rangle)$ pairs $G_H^f(s)$ with
the conjugate of $G_H^f(s+r\alpha)$.

Open each density as a sum on the count $Q$. For a pair of
counts $q,q'$ put $p=r-(q'-q)$. Integrate in the first input
$\xi$. Then
$$
 \xi'=H+L\{(\xi+p\rho-H)/L\},\qquad n'=\lfloor2^{\xi'}\rfloor,
 \qquad r=p+Q'-Q ,
$$
where primes mark the second record. Each $p,\xi$ allows
exactly one pair of counts. The sum is exactly
$$
 \frac1{\sqrt H}\sum_{p\in\mathbb Z}\mathbb E_\xi
       f(z)\overline{f(z')}\,
       \widehat\Phi(-(p+Q'-Q)/\sqrt H).                          \tag{2}
$$
The same formula holds with two possibly different lower
endpoints $H_1,H_2=H+O(1)$, taking $\xi$ in the first interval
and wrapping $\xi+p\rho$ to the second. By L15452 (2),
$\mathbb E|Q-cH|^j+\mathbb E|Q'-cH|^j=O_j(H^{j/2})$
for every $j>0$, $c=(A/2+B)/\gamma$. Thus the expectation
in (2) is $O_j((1+|p|/\sqrt H)^{-j})$. Split at
$|Q'-Q|=|p|/2$ and use rapid decay on the smaller part.

## The survivor contribution

Consider $p/\sqrt H\to x>0$. On each wrap piece
$$
 \xi'-\xi=\theta m-\ell,\qquad Am+B\ell=p,\qquad m=p/L+O(1)
$$
with integral $m,\ell$. Pass to subsequences of converging piece
lengths and ignore pieces of vanishing length. At agreement in
L15452 (3) the argument of $\widehat\Phi$ is zero, $z=z'$,
and the limiting contribution is
$$
 E_a(x)\widehat\Phi(0)\sum_z p_z|f(z)|^2,\qquad
 E_a(x)=\operatorname{erfc}(a|x|).
$$
On survival the limiting subprobability of $(p+Q'-Q)/\sqrt H$
is the image under $v\mapsto v/a$ of
$$
 \frac{e^{-(v-ax)^2}-e^{-(v+ax)^2}}{\sqrt\pi}\,dv,\qquad v>0,
                                                                    \tag{3}
$$
by L15452 (4)–(5). Interchanging gives the reflection for $x<0$.

Here the two labels on survival have independent limiting
laws $(p_z)_z$, jointly with this rescaled difference. In the
restart of L15452, write $b=\lfloor H\rfloor$. Keep gaps
$b^{12/25}\le G\le b^{53/100}$, losing vanishing mass by (3).
At log height $W\sim b^{9/10}$ the lower fresh integer $Y$
can be written $\lfloor Y+U\rfloor$, $U$ uniform on $[0,1)$.
By the upper-input comparison there, use
$\lfloor3^G(Y+U)\rfloor$ for the second site at cost $o(1)$.
The same real point, up to negligible endpoints, is uniform
on $[1,2)$ after division by $2^W$. We apply
`lem_separated_scales` for `shifts_and_residues_real` in
`paper/parts/p02_two_starts/shifts_and_residues.tex` to two
centered indicators of completed finite-set labels. The shift
is zero and the spread is $G$ with $G/\sqrt W\to\infty$ and
$G\le2 W^{3/5}$. Truncate the stop set at
$F\cup(\mathcal H\cap[1,R])$ first. Its first-hit indicators
are completed label tests. Use the marginal landing tails
to remove truncation after the limit. The scaled remainder
is known from the fair history up to $o_{\Pr}(1)$ by L15452
(5). These conditional statements refer to the comparison
experiment. The original pair was replaced in unconditional
expectations as in L15452.

Integrate the limits using the integrable majorant for (2).
The integral of $E_a$ is $C_2$. Integrating (3) over $x>0$
gives $\operatorname{erf}(v)/a$ as density in $v$, where
$\operatorname{erf}=1-\operatorname{erfc}$. After change of
variable and reflection, the limit is
$$
 C_2\widehat\Phi(0)\sum_z p_z|f(z)|^2+
  |m_f|^2\int_{\mathbb R}\widehat\Phi(-t)(1-E_a(t))\,dt .
$$
Mode zero tends to $|m_f|^2\Phi(0)$. Subtract it and apply
Fourier inversion to obtain the asserted band limit at $u=1$
for the full finite row. The same limit for the mixed products
holds uniformly for bounded changes of the two heights.

## Cutting off and passing to the fixed measure

For the finite row the band contribution from $|k|>K$ tends
to zero for every $\log_2 K=H+o(H)$. Use a nonnegative smooth
majorant of the band. Multiply by $1-\cos(2\pi k h)$ and average
over $|h|\le1/K$. The multiplier is bounded below by a positive
constant on the tail. The cosine translates the second angle
in (2) by $\pm h$, shifting $\xi'$ by $\pm Lh$ with wrap.
The seam costs $O(1/K)$. Off it, each possible displacement
of $n'$ has size $O(D)$ and conditional probability $O(1/D)$,
where $D=1+2^H/K$.

For each fixed displacement use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at zero gap and date $\lfloor H/4\rfloor$, since $\log_2 D=o(H)$.
Bounded density relative to uniform physical sampling suffices.
Sum the resulting $o(1)$ failures with the conditional majorant.
Early stops have probability $o(1)$ under each marginal, so
$(Q',z')$ is unchanged with probability $1-o(1)$ uniformly in
$p$ after averaging. This costs $o(1)$ on $|p|\le M\sqrt H$
in (2). The other terms have the same integrable tail bound
since the translated marginal is still uniform in log. Let
$M$ increase. This proves the cutoff claim.

We give a comparison useful both here and for the joint law.
Suppose $H_0=H+o(H)$, $b=H+o(H)$ integral,
$H_0\ge b+b^{4/5}$ and $\log_2 K\le b-b^{4/5}$. Then through
$|k|\le K$ the coefficients of $\lambda_f$ are within $o(1)$
in ordinary second norm of convex combinations of those of
$G^f_{H_0+s}$, $-1\le s\le0$. Indeed the upper difference sum
following (1) with $l_+=b$ costs $o(1)$. Use L15452 (11) on
$P_b\lambda_f$. After projection we can drop $P_b$ from those
finite rows by (1) and their $O(b^{1/4})$ second norms.
In the norm squared weighted by any fixed nonnegative band
test, all these finite rows are within $o(1)$ of each other
by their mixed limits. The phase rescaling by $\sqrt{H/H_0}$
costs $o(1)$ by uniform continuity and smooth majorants.

Take $K=2^H$, $b=\lceil H+2H^{4/5}\rceil$ and
$H_0=b+b^{4/5}$. This proves the band law for $\lambda_f$.
Smooth majorants and approximation allow all continuous
compactly supported tests. Replacing $H$ by $uH$ multiplies
the density by $\sqrt u$ and evaluates it at $\sqrt u\,w$.
This proves the assertion for every fixed $u>0$.

For later use the same argument at $H_0=H$ and
$b=\lfloor H-H^{17/20}\rfloor$ gives
$$
 \sum_{\substack{|k|\le2^H\\ |\sqrt H\langle k\alpha\rangle|\le M}}
       |\widehat G_H^f(k)-\widehat\lambda_f(k)|^2=o(1)         \tag{4}
$$
for every fixed $M$. Indeed the comparison applies up to
$2^{b-b^{4/5}}$. Above it the finite row has vanishing band
mass by the tail assertion. For the fixed measure squeeze
between the cutoffs at $u=1-\delta$ and $u=1$ and use continuity
as $\delta\downarrow0$. Mode zero agrees in the limit by
weak convergence. The [[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/joint|joint calculation]] uses (4)
at the actual sampling height.
