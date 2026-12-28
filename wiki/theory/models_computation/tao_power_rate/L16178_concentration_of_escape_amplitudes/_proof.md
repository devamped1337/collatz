---
name: theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/_proof
desc: |
  Products of the height ratios parametrize bounded displacements on escaping components. Counting strict records bounds the mass in small intervals away from zero and forces positive variance when the gradient coefficient is positive.
tags: []
sources: []
created: 2026-12-27T10:47:23Z
updated: 2026-12-27T10:47:23Z
---

# theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/_proof

***

For [[theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/_index|L16178]] use the positive slope-three laws and edits
of [[theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/_index|L16176]]. The
[[theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/_proof|mean, record, and merger arguments]] there supply
(1) through (5), Lemmas 2 through 4, and (18). Section numbers
below refer to that proof. In particular $\log$ is binary and
$\ln$ natural. For exponents above two use
[[theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/_index|L16177]] through the general variance estimate
(19) in its [[theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/_proof|proof for admissible functions]].
Only this last comparison with bridge energy requires (19).
For clipped or normalized functions we use the fixed error bounds
from admissibility, which may depend on the law and the normalization.

## Critical gradient energy and escape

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
bounded mode by taking this constant one there and zero elsewhere. For $c=1$ suppose every escaping component has
a member prime to three. Any nonzero mode has nonzero constant on one such
component. Lemma 3 gives it positive density, and the product bound makes
$|u|$ bounded below there by a positive constant. Thus $d_p=d_{|u|^p}>0$
once we show the mean exists. For the native law and the explicit edited
chains in §2 all unlinked odd outputs are prime to three. With extra links every escaping tail still has an odd output prime to three after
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

## Concentration away from zero

Here $B=\|u\|_\infty$ with no assumption on a reference cycle.

Put $b=1/16$. We first prove a covering claim with uniform error. For a sufficiently
large integer $K$ put $Y=2^K$. Apart from $O_F(XY^{-1/128})$ exceptions, each
$4Y^2<x\le X$ reaches a $b$-record endpoint $Y<y\le4Y^2$ by a segment containing no
edited departure.

Use base records as in §4. Include the empty record. From any record ending at $w>4Y^2$,
seek the next strict record during $l'=\lfloor l/2\rfloor$ more base steps, where
$l=\lfloor\log w\rfloor$. It suffices to have $W_{l'}>bl'$ on that segment. If this
fails, the odd fraction is at least $(1-b)/\theta>(15/16)(5/8)=75/128$, using $3^5<2^8$.
Also discard $w$ whose first $l'$ departures include an edit. On the full octave of $w$,
parity bijection and the exponential estimate in §3 bound the combined bad fraction by
$$
 \exp(-2(11/128)^2 l')+O_F((l+1)^2 2^{l'-l})
 \ll_F 2^{-l/128}.
$$
For the first term use $(11/128)^2>(\ln 2)/128$ (for instance $\ln 2<3/4$ by the
exponential series). For the second, before an edit all sites are $O_c(2^{2l+2})$, each
date has at most $2^{l'}$ preimages per edit, and there are $O_F(l+1)$ possible edits.
By the prefix count $O(X/w)$ proved in §4, the union over all bad record endpoints above
$Y$ therefore costs $O_F(XY^{-1/128})$.

For a good $w$ there is a next record in at most $l'$ steps, strictly increasing the
record date. Its endpoint $y$ satisfies $y\ge w/2^{l'}-O_c(1)$ by (5) on this segment.
If $w>4Y^2$, this is above $Y$ for large $Y$. Use the simple stopping rule of taking the
**first record with endpoint at most $4Y^2$**. Until then the endpoints are above
$4Y^2$. The procedure cannot continue forever since at record date $t$ the endpoint is
at most $x2^{-bt}+C_b$ by (5). Thus except for the stated bad starts, for $x>4Y^2$ the
terminal $y$ lies in $(Y,4Y^2]$ and the whole segment is unedited. This proof also
bounds the upper density outside the components meeting $[1,4Y^2]$ by $O_F(Y^{-1/128})$.

Take $0<\varepsilon$ small and $K=\lfloor\log(1/\varepsilon)/64\rfloor$. For the upper
density we may discard any finite initial segment depending on $K$, in particular the
starts with $t<K$, since $x\le2^K(4Y^2+C_b)$ then. Fix a remaining record to $y$ as
above. As in §4, write $W'_j$ for the log ratio on its suffix of length $j$. Take the
last minimizer $l$ of $W'_j-bj/2$ for $K\le j\le t$. Then
$$
 K\le l\le 2K/b,\qquad R=2^{W'_l}>2^{bl}.
$$
Indeed $W'_K\le K$, whereas $W'_l>bl$. The prefix to the site $w$ at inverse date $l$ is
a $b/2$ record since every longer suffix has strictly greater adjusted log ratio. The
suffix to $y$ is itself a $b$-record since all its nonempty final segments pass the
test. Thus
$$
 |w/R-y|\le C_b,\qquad
 u_w=u_y R y/w,\qquad |u_x-u_w|\ll_{F,B}1/w .                   \tag{22}
$$
For the last assertion, a prefix of ratio $R_0$ gives $u_x=u_w R_0 w/x$ by multiplying
the transport, and $|x/R_0-w|\le C_{b/2}$. These estimates are uniform because
$w\ge R(y-C_b)$.

If $|u_x-a|\le\varepsilon$ and $|a|\ge a_0$, then
$|aw-u_y R y|\le\varepsilon w+O_{F,B}(1)$. For fixed $y,l$ and suffix odd count the
ratio $R$ is fixed. There are at most $O_{F,B,a_0}(1+\varepsilon R y)$ possible integers
$w$, using $w\le R(y+C_b)$. The prefix count of §4 at drift $b/2$ bounds starts through
$X$ for each such $w$ by $O(X/w)$. Dividing by $X$, summing $1/(Ry)+\varepsilon$ over
$Y<y\le4Y^2$ and the $O(K^2)$ choices of length and count, then restoring the
exceptions, bounds the upper density by
$$
 O_{F,B,a_0}\big(2^{-K/128}+K^2((1+K)2^{-bK}+\varepsilon 2^{2K})\big)
 \ll_{F,B,a_0}\varepsilon^{1/32768}.
$$
Indeed $2^{-K/128}\ll\varepsilon^{1/8192}$, $2^{-bK}\ll\varepsilon^{1/1024}$, and
$\varepsilon 2^{2K}\le\varepsilon^{31/32}$ absorb the polynomial losses. The finite
segments removed are independent of $a$. The same estimate holds on a single octave in
upper proportion with twice the constant.

If $d_p>0$ then $d_2>0$ by boundedness and the power mean inequality. Were
$d_2-d_u^2=0$, the proportion with $|u_x-d_u|>\varepsilon$ would tend to zero by the
mean square estimate, for every fixed $\varepsilon>0$. Since then $|d_u|>0$, the
concentration bound contradicts this for small $\varepsilon$. Thus (18) or (19) applies
with strictly positive variance for $d=1$, and the upper bound follows from §5. For
$f=u/B$ the variance tends to $(d_2-d_u^2)/B^2$. Multiplying the resulting energy bound
by $B^p$ still gives (1) for $E_p(u,N)$, since a fixed positive factor is absorbed by
the slack in (2). More generally every positive-density active component has zero
limiting proportion in shrinking neighborhoods of any fixed nonzero amplitude, even
conditional on that component, by division by its density. Cyclic components instead
have a point mass at zero. No assumption about gaps among the mode amplitudes enters
these conclusions.

One can also quantify this last coupling. Normalize $B=1$ and $c=1$, and set
$T=(2\cdot3^p a_p)^{\max(1,2/p)}\le d_2$, so $T\le1$. For $0<a_0\le1$ the concentration
constant is at most $C_F/a_0$ by the count of possible $w$ after (22), enlarging
$C_F\ge1$ for large $\varepsilon$. If $d_u^2<T/2$ the limiting variance exceeds $T/2$.
Otherwise, for $T>0$, take $a_0=\sqrt{T/2}$ and $\varepsilon=(a_0/(2C_F))^{32768}$. At
least half the mass in lower density lies outside the interval of that radius about
$d_u$. Thus the variance is at least $c_F T^{32768}$ for a fixed $c_F>0$ in either case.
Without any zero reference we can therefore replace the left side of (21) by
$c_F T^{32768}$ in this normalization.
