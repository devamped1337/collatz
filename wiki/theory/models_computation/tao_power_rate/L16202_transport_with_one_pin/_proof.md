---
name: theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/_proof
desc: |
  Counting strict records bounds concentration away from zero. On the pinned escaping component this forces positive variance even after clipping the free competitors.
tags: []
sources: []
created: 2026-12-27T11:49:54Z
updated: 2026-12-27T11:49:54Z
---

# theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/_proof

***

For [[theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/_index|L16202]] use the positive slope-three laws and edits
of [[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_index|L16200]]. The
[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_proof|mean, record, and merger arguments]] there supply
(1) through (5), Lemmas 2 through 4, and (18). References to sections 1 to 9 are to
that proof. Its $M_0$ is the scale $M$ of the statement. In particular $\log$ is binary
and
$\ln$ natural. For exponents above two use
[[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_index|L16201]] through the general variance estimate
(19) in its [[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_proof|proof for admissible functions]].
Only this last comparison with bridge energy requires (19).
For clipped or normalized functions we use the fixed error bounds
from admissibility, which may depend on the law and the normalization.

## 10. Critical gradient energy and escape

On odd returns $x\to y$ with total halving count $g$ the homogeneous displacement
satisfies $2^g q_y=3q_x$. Extend by $q_{2x}=2q_x$. With $u_x=q_x/x$ this gives
$$
 u_{Fx}=\beta_x u_x,\qquad
 \beta_x=1\ (2\mid x),\quad \beta_x=3x/(2Fx)\ (2\nmid x).
$$
We require $u$ bounded. Around a cycle the product condition for nonzero displacement
would equate a positive power of two to a power of three, impossible. The zero
propagates to all predecessors.

Here is a uniform bound on escaping paths for the stated laws. On octave $[2^l,2^{l+1})$
look $l$ steps ahead. Since an escaping path is simple, at most $O_F(l(l+1))$ of its
sites there encounter an edit in those steps, by the base growth bound $O_c(2^{2l+1})$
before the first edit and the count of edits. By parity bijection at most $2^l r^l$
starts have more than $3l/5$ odd departures, where $r=(5/4)(2/3)^{3/5}<1$ by exponential
Markov. All remaining endpoints are distinct on the path and at most
$$
 2^{l+1}(3^{3/5}/2)^l+|c|(3/2)^l
$$
by the affine iteration. Dividing these counts by $2^l$ and summing gives a uniform
finite bound $K_F$ on the path reciprocal sum. Since the odd numerator errors
$c_x=2Fx-3x$ are bounded, $|\ln\beta_x|\le C/x$ for large odd $x$. The finitely many
small sites can each occur at most once. Thus on escaping components
$A_x=\prod_{i\ge0}\beta_{F^i x}$ is bounded above and below by positive law-dependent
constants. As $A_x=\beta_x A_{Fx}$, the transport is equivalent there to $A_xu_x$
constant per component. In particular a single escaping component gives a nonzero
bounded mode by taking this constant one there and zero elsewhere. For $c=1$ suppose
every escaping component has
a member prime to three. Any nonzero mode has nonzero constant on one such
component. Lemma 3 gives it positive density, and the product bound makes
$|u|$ bounded below there by a positive constant. Thus $d_p=d_{|u|^p}>0$
once we show the mean exists. For the native law and the explicit edited
chains in §2 all unlinked odd outputs are prime to three. With extra links every
escaping tail still has an odd output prime to three after
leaving the finite linking set. Since $\beta_x=1+O_F(1/x)$ on odd sites and $u$ is bounded,
$u$ is admissible. So are $|u|^p$ for $p\ge1$ by Lipschitz continuity
on the bounded range. Lemma 2 supplies all their means.

Writing $b_p=b_{|u|^p}$ from (4), for any fixed $1\le p<\infty$ we obtain
$$
 \sum_{x\le N} x^{p-1}|u_{Fx}-u_x|^p
 =\frac{|c|^p d_p}{2\cdot3^p}\ln N+K_p+o(1),                    \tag{20}
$$
$$
 K_p=\frac{|c|^p(b_p+d_p\ln2)}{2\cdot3^p}+
 \sum_{x\ \mathrm{odd}} |u_x|^p
 \left[x^{p-1}|1-\beta_x|^p-\frac{|c|^p}{3^p x}\right].
$$
Indeed on unedited odd sites $|1-\beta_x|=|c|/(3x+c)$ so the bracket is
$O_{p,c}(x^{-2})$ by the mean value theorem. Edited sites cost $O_{F,p}(1/x)$ on a
summable set. Even terms vanish and the odd harmonic sum of $|u|^p$ is the full sum less
half the sum to $N/2$. This proves (20), including absolute convergence of the
correction.

For $c=1$ and a retained cycle at 1 write $\delta$ for the density of its entire
component and $B=\|u\|_\infty>0$. For the normalized function $f=u/B$ the variance tends
to $(d_2-d_u^2)/B^2\ge\delta d_2/B^2$ by Cauchy-Schwarz off the zero component. Also
$d_2/B^2\ge (d_p/B^p)^{2/p}$ for $p\le2$ by the power mean inequality, and
$d_2/B^2\ge d_p/B^p$ for $p\ge2$ by boundedness. Thus for $1\le p<\infty$, writing $a_p$
for the coefficient of $\ln N$ in (20), the direct coupling is
$$
 \delta\left(\frac{2\cdot3^p a_p}{B^p}\right)^{\max(1,2/p)}
 \le o(1)+e^{30000\sqrt{\ln M_0}}\,
 \left(\frac{E_p(u,N)}{B^p\sqrt{M_0}}\right)^{\min(1,2/p)} .     \tag{21}
$$
This is (18) or (19). For a mode confined to one escaping component of density
$\delta_C$, with $A_xu_x=1$ there, the coefficient in (20) is comparable to $\delta_C$
up to constants depending only on the law and $p$. This follows from the uniform bounds
on $A_x$. The next estimate handles the absence of any pinned zero.

## 10A. Concentration away from zero

Here $B=\|u\|_\infty$ with no assumption on a reference cycle. We take the supremum
over centers before passing to upper density.

Put $b=1/2048$. For large dyadic $Y$, apart from $O_F(XY^{-23/500})$ exceptions, each
$Y<x\le X$ reaches a $b$-record endpoint along an unedited segment
$$
 Y^{1/20}/2\le y\le Y.
$$
Indeed, from a record at $w>Y$, including the empty one, seek the next strict record
through $l'=\lfloor19l/20\rfloor$ further steps with $l=\lfloor\log w\rfloor$. Failure
implies $W_{l'}\le bl'$ on the segment, so the odd fraction is at least
$(1-b)/\theta>63/100$ by $\theta<793/500$. Discard also $w$ whose first $l'$ base
departures include an edit. By the fair-bit bound on the full octave and the count of
preimages of edits the combined bad fraction is at most
$$
 \exp(-2(13/100)^2 l')+O_F((l+1)^2 2^{l'-l})
 \ll_F 2^{-23l/500}.
$$
For the first term use $\ln 2<347/500$, obtained by summing through degree five in the
exponential series at $347/500$. For the second, all pre-edit sites are $O_c(2^{2l+2})$
and each date has at most $2^{l'}$ preimages per edit. By the prefix bound $O(X/w)$ of
§4, summing the bad endpoints by octaves costs $O_F(XY^{-23/500})$. From a good $w$ the
next record has endpoint at least $w2^{-l'}-C_b\ge Y^{1/20}/2$ by (5) on that segment.
Take the first record at most $Y$, which must occur since the endpoint at record date
$t$ is at most $x2^{-bt}+C_b$. This proves the covering and also bounds the upper
density outside components meeting $[1,Y]$ by $O_F(Y^{-23/500})$.

Now take $L=\log(1/\varepsilon)$ large, $Y=2^{\lfloor19L/20\rfloor}$ and
**independently** $K=\lceil128L\rceil$. For upper density discard a finite initial
interval depending on $L$, including all starts with $t<K$ since $x\le2^K(Y+C_b)$ then.
Fix a remaining record to $y$ as above. As in §4 write $W'_j$ for the log ratio on its
suffix of length $j$. Take the last minimizer $l$ of $W'_j-bj/2$ for $K\le j\le t$.
Then
$$
 K\le l\le 2K/b,\qquad R=2^{W'_l}>2^{bl}.
$$
Indeed $W'_K\le K$, whereas $W'_l>bl$. The prefix to the site $w$ at inverse date $l$
is a $b/2$ record since every longer suffix has strictly greater adjusted log ratio.
The suffix to $y$ is itself a $b$-record since all its nonempty final segments pass the
test. Thus
$$
 |w/R-y|\le C_b,\qquad
 u_w=u_y R y/w,\qquad |u_x-u_w|\ll_{F,B}1/w .                   \tag{22}
$$
For the last assertion, a prefix of ratio $R_0$ gives $u_x=u_w R_0 w/x$ by multiplying
the transport, and $|x/R_0-w|\le C_{b/2}$. These estimates are uniform because
$w\ge R(y-C_b)$.

If $|u_x-a|\le\varepsilon$ and $|a|\ge a_0$, then
$|aw-u_y R y|\le\varepsilon w+O_{F,B}(1)$. For fixed $y,l$ and suffix odd count the ratio $R$ is fixed. There are at most $O_{F,B,a_0}(1+\varepsilon R y)$ possible integers $w$, using $w\le R(y+C_b)$. The prefix count of §4 at drift $b/2$ bounds starts through $X$ for each such $w$ by $O(X/w)$. Dividing by $X$, summing $1/(Ry)+\varepsilon$ over $Y^{1/20}/2\le y\le Y$ and the $O(K^2)$ choices of length and count, then restoring the exceptions, bounds the upper density by
$$
 O_{F,B,a_0}\big(Y^{-23/500}
     +K^2((1+K)2^{-bK}+\varepsilon Y)\big)
 \ll_{F,B,a_0}\varepsilon^{1/23}.
$$
Indeed $(19/20)(23/500)>1/23$, $bK\ge L/16$ and $\varepsilon Y\le2^{-L/20}$. The finite
segments removed are independent of $a$. The same estimate holds on a single octave in
upper proportion with twice the constant, by inclusion in the initial interval through
its upper endpoint.

If $d_p>0$ then $d_2>0$ by boundedness and the power mean inequality. Were
$d_2-d_u^2=0$, the proportion with $|u_x-d_u|>\varepsilon$ would tend to zero by the
mean square estimate, for every fixed $\varepsilon>0$. Since then $|d_u|>0$, the
concentration bound contradicts this for small $\varepsilon$. Thus (18) or (19) applies
with strictly positive variance for $d=1$, and the upper bound follows from §5. Apply
the variance bounds to $u/B$ and absorb $B^p$ in the slack of (2). More generally every
positive-density active component has zero limiting proportion in shrinking
neighborhoods of any fixed nonzero amplitude, even conditional on that component, by
division by its density. Cyclic components instead have a point mass at zero. No
assumption about gaps among the mode amplitudes enters these conclusions.

One can also quantify this last coupling. Normalize $B=1$ and $c=1$, and set
$T=(2\cdot3^p a_p)^{\max(1,2/p)}\le d_2$, so $T\le1$. For $0<a_0\le1$ the concentration
constant is at most $C_F/a_0$ by the count of possible $w$ after (22), enlarging
$C_F\ge1$ for large $\varepsilon$. If $d_u^2<T/2$ the limiting variance exceeds $T/2$.
Otherwise, for $T>0$, take $a_0=\sqrt{T/2}$ and $\varepsilon=(a_0/(2C_F))^{23}$. At
least half the mass in lower density lies outside the interval of that radius about
$d_u$. Thus the variance is at least $c_F T^{23}$ for a fixed $c_F>0$ in either case.
Without any zero reference we can therefore replace the left side of (21) by
$c_F T^{23}$ in this normalization.

## 10B. A one-pin test for transport

Take $c=1$. Let $B_p(z,N)$ be the minimum of the bridge objective of L16201 subject to
$u_z=1$ and $u_{Fx}=\beta_x u_x$ on retained rows. Use either cutoff, with
infeasibility assigned $+\infty$. All free voltages may be arbitrary reals. In a
component of retained rows a cycle forces zero, by §10. In a finite connected component
without a cycle all forward paths meet at the unique vertex whose output was dropped.
Indeed each vertex has one such terminal or a cycle, and both ends of a retained row
have the same outcome. Therefore the values are a single scalar times positive
multipliers, obtained by transporting one basis value. For a full escape use $1/A_x$ as
basis. Only components meeting the pin or retained bridges need be included in the
bridge optimization. At the active pin choose the basis with value one there. A finite
path to a cycle and around it eventually lies inside the box, proving the infeasibility
assertion. Conversely the fixed full mode
$$
 g_x=A_z/A_x \quad (x\in C(z))
$$
on an escaping pin component $C(z)$, with value zero elsewhere, is bounded, admissible,
and feasible. Its energy gives the upper bound in (1).

For the lower bound let $U>\max(1,\|g\|_\infty)$ be fixed, and take **any** feasible
voltage. Clip it to $[-U,U]$. This decreases or preserves bridge costs. Only
admissibility is needed after clipping, since the clip need not preserve transport. The
resulting function $f$ is uniformly admissible despite possible unboundedness before
clipping. For $\beta>0$, the absolute difference between the clips of $v$ and $\beta v$
is at most $U|\beta-1|/\min(1,\beta)$ by splitting at the clipping points. This is
$O_F(U/x)$ on base odd rows and zero on even rows. On the retained pin component the
original voltage must equal $g$, so clipping preserves all those values.

Let $I_N$ indicate that retained component. For the full convention take
$I_N=1_{C(z)}$. The three bounded functions $I_N,I_Ng,I_Ng^2$ are uniformly admissible
on the boxes and converge pointwise to $1_{C(z)},g,g^2$. Lemma 2 and the grid
calculation of §7 give their angular means at $j=J$ tending to $\delta_C,d_g,d_{g^2}$,
respectively. Here $\delta_C>0$ by Lemma 3 under the unit hypothesis. In particular
each escaping tail in the chain examples of §2 contains such a unit, since odd outputs
on the specified chains and at unchanged rows are prime to three and finite linking
edits are eventually left behind. Restricting both independent samples in the variance
formula to the pin component gives
$$
 \liminf \operatorname{Var}(G_J(f))\ge \delta_C d_{g^2}-d_g^2>0.
$$
Equality to zero on the right would concentrate $g$ at its conditional mean there,
which is positive by the uniform product bounds, contradicting §10A. Thus (18) and (19)
after scaling by $U$ prove the power lower bound, uniformly over all competitors.

The unit hypothesis cannot be dropped indiscriminately. Take the signed ray $r_i$ from
11 and change only $z_i=3r_i$ to output $z_{i+1}$, with numerator changes from $1$ to
$\pm3$. This is an allowed sparse law. The component consists exactly of the numbers
$2^k z_i$ for $k,i\ge0$, because no unchanged odd output is divisible by three and the
only other incoming rows are halvings and the specified chain. Its reciprocal mass is
finite by geometric growth. No bridge head is divisible by three. The fixed mode
supported here has bounded bridge cost and zero critical coefficient. This example also
explains the separation condition in the binary and free-voltage bounds.

**The dual.** On either finite active set with a feasible pin write
$u_x=\alpha_x v_{C(x)}$ in these bases, taking $\alpha_x=0$ on forced zeros. The
component index here refers to the retained graph. Put $w_e=1/x$ at departure $x$. Let
$B$ send the scalar vector to oriented bridge differences
$\alpha_x v_{C(x)}-\alpha_y v_{C(y)}$, keeping even loops in the quotient when
multipliers differ. Put $s=C(z)$ with the pin normalization. For $1<p<\infty$ write
$p'$ for the conjugate exponent $p/(p-1)$. When the minimum is positive and finite,
$$
 B_p(z,N)^{-1/(p-1)}
 =\min_{B^{\mathsf T}I=e_s}\sum_e w_e^{1-p'}|I_e|^{p'} .        \tag{23}
$$
The transpose condition weights each signed end current by its basis multiplier, with
no second terminal. To see attainment, the image of $v_s=1$ under $B$ is a translate of
the span of the free columns, a closed set by finite elimination. Restricting to any
finite cost sublevel bounds every image coordinate. Minimization on this compact set
works for $p=1$ as well. For $p>1$ differentiation at free coordinates and pairing with
the minimizing vector show that the currents
$w_e |(Bv)_e|^{p-1}\operatorname{sgn}((Bv)_e)$ have transpose image $B_p e_s$. Divide
by $B_p$ for equality, and apply Hölder to $I\cdot Bv=1$ for the reverse bound. At
$p=1$ the largest $\lambda$ with $B^{\mathsf T}I=\lambda e_s$, $|I_e|\le w_e$, is the
minimum cost. The upper bound follows from pairing. For attainment let $p$ decrease to
one in the unnormalized currents. A fixed feasible trial bounds all minimizing image
coordinates uniformly. The objectives converge uniformly to the absolute-value
objective on that common bounded set by continuity, hence the minima converge by also
testing a fixed minimizer at one. A subsequence of currents converges with limiting
magnitudes at most $w_e$, proving the assertion.

**Critical comparison.** With the same pin and transport constraints minimize the
critical gradient sum (20) separately, counting only retained rows with departures
through $N$. Its minimum divided by $\ln N$ tends to $d_{|g|^p}/(2\cdot3^p)$. For full
rows this follows from (20), since all other components can be set to zero. Internally
the minimizing voltage is $I_Ng$ by nonnegativity. For any fixed $0<\lambda<1$ all rows
through $N^\lambda$ are retained eventually. Lemma 2 on expanding boxes gives
$$
 X^{-1}\sum_{x\le X} I_N(x)|g_x|^p=d_{|g|^p}+o(1)
 \quad(X\to\infty,\ N\to\infty,\ X\le N^\lambda).
$$
For clarity about this enlarged range, in the discrepancy proof use depth
$\lfloor\sigma\log X\rfloor$ with $0<\sigma<\min(1/4,(1/\lambda-1)/2)$. All base
iterates through that depth on fixed multiples of $X$ are inside the box. The same
summable bound on the renewal error therefore holds up to $\log X+O(1)$, enough for
both the translated subsequence and the integral identity of Lemma 2. This proves the
displayed joint limit by the identical argument along every such sequence. Partial
summation through $N^\lambda$ and removal of evens now give half the mean times
$\lambda\ln N+o(\ln N)$ for the odd reciprocal sum. The error series of §10 is
uniformly bounded since $|I_Ng|\le\|g\|_\infty$. This gives the lower coefficient with
factor $\lambda$. Let $\lambda$ increase to one and use $g$ for the upper bound.

Thus the extra transport constraint gives a genuine one-pin distinction. The test
assumes the exact law at all retained rows, and feasibility in every box is itself a
pointwise question. It yields no finite escape certificate merely from large ordinary
capacity.

## Finite one-pin checks

Use the four edited chains of §2 at internal size 127. Solve the quadratic normal
equations on their active components and substitute into (23). For the signed
chain the two-pin equality minimum at 1 and 11 is $C_2=47/48$.
Its one-pin transport value is
$229532162448119181118238719/220926578674346529203520000$ at 127. The same pin 11 is
used, but the constraint spaces differ. All four transport tests have positive cost and
a unit transpose current. The computation checks identities at finite sizes. The
asymptotic arguments stand separately.
