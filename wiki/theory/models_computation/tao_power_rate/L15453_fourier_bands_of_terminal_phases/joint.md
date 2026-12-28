---
name: theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/joint
desc: |
  Track the two centered counts up to Brownian contact.
  Compute the mixed kernel and propagate the geometric row
  to each earlier height with an absolute second-norm bound.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/joint

***

We complete the [[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_proof|proof]] of
[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_index|L15453]] with the same inputs and the
coalescing rows estimate specified below. Now $F=\varnothing$,
$L=\Delta=2\gamma$, $\rho=1$, $Q=2j-t$, $H=N\Delta$.
Write $w=\sqrt H\langle k/\Delta\rangle$.
Use a bounded real exact invariant with $\sum_z p_z f(z)=0$.

## Combining the two rows at one height

For $i=0,1$ put
$$
 Z_i(k)=\mathbb E_{\xi} f(z(n))
   e(-k(\xi+Q(n))/\Delta)e(iwQ(n)/\sqrt H),
 \qquad H\le\xi<H+\Delta,\qquad n=\lfloor2^\xi\rfloor .
$$
The expectation is uniform in $\xi$. Then
$Z_0=\widehat G_H^f$ and $Z_1=M_H$ by integrality of $Q$,
invariance, and $H/\Delta=N$. For the product
$Z_i\overline{Z_j}$ unfold as in (2) with the test
$\Phi(w)e(w(iQ-jQ')/\sqrt H)$ on each pair of count slices.
There are only finitely many slices at each height. The
argument of $\widehat\Phi$ becomes
$$
          -(p+Q'-Q+iQ-jQ')/\sqrt H .                            \tag{5}
$$
Here $c=0$ in L15452 (2), so we still have the integrable
majorant of (2).

When $p/\sqrt H\to x\ne0$, the joint limiting law of
$Q/\sqrt H,(p+Q')/\sqrt H$ consists of the time-one positions
of two coalescing Brownian motions starting at $0,x$ with
variance rate $1/\gamma$. To see this for $x>0$ use the
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|two-clock comparison]] in L15452. Now $p=2m-\ell$.
If $i_0$ is the first $\ell$-step odd count, then
$2i_0-\ell=o_{\Pr}(\sqrt H)$ and $2d/\sqrt H\to x$ in probability
for $d=m-i_0$. The stripped prefix adds $2i_0-\ell$ to both
coordinates in the unscaled pair. At the cutoff of $n_0$
fair steps the remaining pair through that date is
$$
       2J_{n_0}(y)-n_0,\qquad
       2(d+J_{n_0}(3^dy))-n_0 .
$$
Post-cutoff centered counts are $O_{\Pr}(H^{9/20})$ by the
marginal estimates at $W\sim H^{9/10}$. The comparison at the
delay after cutoff restores the counts. These estimates thus
identify the terminal law using unconditional expectations.

Use `tracks_coalescing_rows` in
`paper/parts/p02_two_starts/several_tracks.tex` at size
$b=\lfloor H\rfloor$ with one common word of length $n_0$,
both fixed rows $(1)$, and exponents $0,d$. The prescribed
common extra power of three permutes this word. The rescaled
time tends to one, since $\gamma n_0/b\to1$. Both rows are
in one group and the initial positions tend to $0,\sqrt\gamma x$.
Divide by $\sqrt\gamma$. The result is uniform on the retained
prefixes by subsequences. For $x<0$ interchange and translate
the positions back to the indicated starts.

The limiting agreement mass from L15452 (3) is
$\operatorname{erfc}(\sqrt\gamma|x|/2)$. This equals the
Brownian contact probability by reflection of the difference
process, of variance rate $2/\gamma$. Agreement gives a tie,
so every possible subsequential limit restricted to agreement
is dominated by the diagonal part and has its full mass.
On this part the common terminal label has limiting second
moment $V$ for $f$, by the fresh restart uniformly over the
retained histories. Both scaled coordinates are determined by
that history up to $o_{\Pr}(1)$. The survival contribution
vanishes by the label independence proved after (3) and
centering.

Let $\mathcal T_x$ be the contact time and $B_1$ the position
of the first particle at time one. Integrating over $x$ in (5)
gives the band density $V K_{ij}(w)$ with
$$
 K_{ij}(w)=\int_{\mathbb R}\mathbb E_{0,x}
  \left[\mathbf1_{\mathcal T_x\le1}
       e\big(w((i-j)B_1+jx)\big)\right]\,dx .                    \tag{6}
$$
The contact probability is integrable in $x$, so Fourier
inversion and integration commute. Both zero modes tend to
zero. The static tail and replacement by $S=\widehat\lambda_f$
through $|k|\le 2^H$ follow from (4) and its proof. For the
dynamic row average squared translation differences over
$|h|\le 2^{-H}$. Away from the seam the integer arguments
change by bounded amounts, so L14135 at zero gap, invariance,
and bounded physical sampling density give $o(1)$. Parseval
therefore bounds the entire dynamic squared tail above $2^H$
by $o(1)$. These tail arguments also work at a cutoff within
any fixed factor of $2^H$. Use Cauchy–Schwarz for mixed terms.

## Propagation to an earlier height

For fixed $0<u<1$ put $N'=\lceil uN\rceil$ and
$\zeta=\pi^2w^2/\gamma$. We prove
$$
 \sum_{|k|\le2^{uH}}
   |M_H(k)-e^{-2\zeta(1-u)}M_{\Delta N'}(k)|^2=o(1).             \tag{7}
$$
Use $F_h(s)=f(\lfloor2^{h+\Delta s}\rfloor)$ on $[0,1)$
extended periodically. The recurrence L15452 (10) holds with
$F_h$ in place of $G_h^f$. In a cell of $s$, use the same
physical variable $v=3^e2^{h+\Delta s-1}$ for first parity $e$.
The odd branch tests a function of the later site by exact
invariance. Thus
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes the class modulo three exactly as there, with no
count sum or stopping exceptions.

Take $b=\lfloor uH+H^{17/20}\rfloor$,
$N''=N'+\lceil H^{9/10}\rceil$, $n=2(N-N'')$. Iterate with
the fair steps $-1,\theta-1$ to date $l=n$ or $n+1$.
The mean heights are at least $\Delta N''-1$ through these
dates, exceeding $b+b^{4/5}$ by $\gg H^{9/10}$ eventually.
Bounded-increment deviations and a union bound give exponentially
small probability in a positive power of $H$ of dropping below
that threshold. Stop the recurrence on such a drop and charge
bounded row norms. Summing L15452 (10) elsewhere costs $o(1)$
in second norm. By (1) dropping $P_b$ after low projection
costs $O(2^{uH-b})$. At date $l$ with $j$ odd steps we have
the row $F_{H-l+\theta j}$.

We need continuity along integral shifts of the earlier
height. For integral $|r|=o(H)$ we have
$$
             \|F_{\Delta(N'+r)}-F_{\Delta N'}\|_2=o(1).
$$
Let $m=|r|$. The smaller physical input is
$\lfloor3^m v/2^{2m}\rfloor+O(1)$ for the larger integer $v$.
It suffices to use a uniform integer on the larger interval
and consider both possible roundings. The true log sampling
has bounded relative density. Expose $v=2^{2m}x+c$ and put
$i=J_{2m}(v)$. Then $i-m=o_{\Pr}(\sqrt H)$ by the fair prefix.
After stripping this prefix from the larger input the two
sites are affine in $x$ with slopes $3^i,3^m$ and log absolute
intercepts $O(1+m)$. The site with smaller exponent thus has
fair low $\lfloor uH/4\rfloor$ bits up to exponentially small
error. Apply L14135 with gap $|i-m|$ and log intercept $o(H)$.
The paths agree at that deadline with probability $1-o(1)$.
Invariance proves the norm estimate.

Now $H-l+\theta j=\Delta(N-j)+(2j-l)$. Write this as
$\Delta(N'+r+\delta)$ with $\delta=\{(2j-l)/\Delta\}$ and
$r=o(H)$ on typical binomial rows. The estimate just proved,
on the two sides of the wrap with shifts $r,r+1$, permits
$F_{\Delta N'}(s+\delta)$ instead. At fixed $l$ its averaged
Fourier multiplier is $\cos(2\pi k/\Delta)^l$. Average the two
dates. For $t=2\pi\langle k/\Delta\rangle$ the multiplier
$$
                   \tfrac12(1+\cos t)(\cos t)^n
$$
differs by $o(1)$ uniformly on $[-\pi,\pi]$ from
$\exp(-(1-u)Ht^2/(2\gamma))$. Near zero use
$n\sim(1-u)H/\gamma$, the quadratic expansion for bounded
$\sqrt H t$, and Gaussian decay outside that range. Near the
endpoints the prefactor suppresses the second peak. Elsewhere
there is exponential decay. Parseval proves (7).

## Evaluating and differentiating the cumulative kernels

The contact density for $x\ne0$ at $0<t<1$, by reflection, is
$$
        \frac{\sqrt\gamma\,|x|}{2\sqrt\pi\,t^{3/2}}
                             \exp(-\gamma x^2/(4t)).
$$
Given this contact time, $B_1$ is Gaussian with mean $x/2$
and variance $(1-t/2)/\gamma$. The center before contact is
independent of the difference process and contributes
$t/(2\gamma)$. The common continuation adds $(1-t)/\gamma$.
Write $\mathcal D(z)=e^{-z^2}\int_0^z e^{v^2}\,dv$.
Integrating (6) first in $x$ gives
$$
 K_{ij}(w)=\frac{C_2}{2}\int_0^1
 \frac{\exp(-2\zeta(i-j)^2(1-t/2))}{\sqrt t}
     \mathcal D'((i+j)\sqrt{\zeta t})\,dt .                      \tag{8}
$$
Indeed $\int_0^\infty e^{-v^2}\sin(2zv)\,dv=\mathcal D(z)$,
since both sides satisfy $D'=1-2zD$ and vanish at zero.
Differentiate for the factor $|x|$, taking
$v=\sqrt\gamma |x|/(2\sqrt t)$. With $s=\sqrt t$ this yields
$$
 \begin{aligned}
 K_{00}&=C_2,\\
 K_{10}=K_{01}&=C_2 e^{-2\zeta}\int_0^1
                       e^{\zeta s^2}\mathcal D'(\sqrt\zeta\,s)\,ds,\\
 K_{11}&=C_2\int_0^1 e^{-4\zeta(1-s^2)}\,ds .
 \end{aligned}
$$
For the last line integrate $\mathcal D'$ first and use its
definition, taking the continuous value at zero.

For the cutoff $2^{uH}$, $0<u\le1$, apply (6) at the earlier
height $\Delta\lceil uN\rceil$. Its phase is
$\sqrt u\,w+o(1)$ on compact sets. The bounded rounding in
height costs $o(1)$ by the tail bounds and continuity of the
static limit at relative cutoff one. Use (7), trivial at $u=1$,
and Cauchy–Schwarz with the bounded static band mass. The
cumulative density in $w$ becomes
$$
               V\sqrt u\,P(u,w)^{i+j}K_{ij}(\sqrt u\,w).
$$
Changing $s$ to $s\sqrt u$ in the integrals for the kernels
puts $\sqrt u$ in the upper limit. Differentiating gives the
matrix in the statement. In particular the mixed derivative is
$$
       \frac{C_2 V}{2\sqrt u}\,
               e^{-2\zeta+\zeta u}\mathcal D'(\sqrt{\zeta u}).
$$
The cumulative entries tend to zero with $\sqrt u$ at zero.
Subtract cutoffs and approximate by step functions in $u$.
Cauchy–Schwarz bounds the mixed total variation on compact
bands by the diagonal masses. This gives vague convergence
and also covers interval tests in $w$ by absence of boundary
mass in either limiting diagonal.

Finally $R(z)=e^{-z^2}\mathcal D'(z)=1-3z^2+O(z^4)$.
Thus $1+P^2-2PR(\sqrt{\zeta u})=6\zeta u+O(\zeta^2)$ uniformly
for $0\le u\le1$ at small $w$. Integrating over this range
and $|w|\le\epsilon$ gives the cubic term in the statement.
The mixed correlation has modulus strictly below one for
$w\ne0$ and $u>0$ when $V>0$, since the differentiated sine
integral gives $|\mathcal D'|\le1$.
