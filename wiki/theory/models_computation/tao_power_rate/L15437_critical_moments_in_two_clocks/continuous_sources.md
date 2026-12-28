---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/continuous_sources
desc: |
  A continuous mean-one source lies between one half and three
  halves. In both clocks the excess over the linear term can
  be larger than any prescribed sublinear rate on a subsequence.
tags: []
sources: []
created: 2026-12-26T08:14:32Z
updated: 2026-12-26T08:14:32Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/continuous_sources

***

For [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_index|L15437]] in the range $B_r=1$,
$\theta>\log_3 2$. Fix positive $\epsilon_k\downarrow0$.
The source below works for every such bias, with constants
allowed to depend on the bias.

## 1. A function of high trits

For $j\ge1$ put $M_j=3^j$, $b_j=2^{-M_j}$ and $a_j=j\bmod2$.
Choose integers $K_j\ge2^{10^j}$, also $K_j\ge K_{j-1}^{10}$
for $j>1$, so large that $\epsilon_{K_j}\le b_j^3/M_j^2$.
Put $N_j=K_j^4$, $L_j=2N_j$. Drop the index on these
parameters during the calculation at stage $j$.

For $e_h(y)=\exp(2\pi i [y]_{3^h}/3^h)$ on the residue
modulo $3^h$ define

$$
 F_j(y)=N^{-1/2}\sum_{h=1}^N
            \Re e_{L+h}(2^{a(N-h)} y),\qquad
 g_j=\frac{\operatorname{clip}_M(F_j)-
                       \int\operatorname{clip}_M(F_j)\,du}{2M}.
$$

Clip to $[-M,M]$. Then $g_j$ has mean zero, is bounded by
one in absolute value, and uses at most $3N$ trits. Hence

$$
                         g=1+\sum_{j\ge1} b_j g_j
$$

is continuous by uniform convergence, of mean one and
between $1/2$ and $3/2$.

Condition on the low $L$ trits of a Haar root. Before
division by $\sqrt N$ the real parts are martingale differences
of conditional second moment $1/2$. Each new trit gives
three rotations by cube roots of unity, since the numerator
is a unit. Thus $F_j$ has conditional mean zero and second
moment $1/2$, with conditional absolute tail at most
$2e^{-s^2/2}$ at height $s$ by the bounded martingale
difference inequality. Integrating the tails beyond $M$
bounds the conditional first and second moment errors of
clipping by $O(e^{-M^2/4})$. Consequently for large $j$,

$$
              |P_L g_j|\ll e^{-M^2/4},\qquad P_L(g_j^2)\gg M^{-2}.
$$

Both estimates hold for $g_j(2^K y)$ as well since multiplication
by $2^K$ permutes the cylinders and preserves Haar measure.

## 2. All words of one cost

Use clock $a=a_j$. For a legal word $w$ of length $H$, count
$d$ and cost $K$, put $D(w)=2^H Y(w)$. Its source $v$ satisfies

$$
 (2^a3)^d v=2^K y-2^{ad}D(w),\qquad 0\le 2^{ad}D(w)<6^K.
$$

Indeed $D(w)<2^H3^d$ by its geometric sum. In
$F_j((2^a3)^d v)$ the term $h>d$ becomes term $h-d$
in $F_j(v)$. The omitted and added terms cost at most
$2d/\sqrt N$. Translating any argument by an integer of
absolute value at most $6^K$ changes $F_j$ by at most

$$
              O(6^K 2^N 3^{-L}/\sqrt N)
$$

by the character difference bound and geometric summation.
Clipping is Lipschitz, so pointwise over all these words,

$$
                       g_j(v)=g_j(2^K y)+O(1/K).                  \tag{23}
$$

## 3. The excess

Write $g_{<j}=1+\sum_{i<j}b_i g_i$ and put

$$
 X=Z_K^a(p,1),\qquad U=Z_K^a(p,g_{<j}),\qquad Y=Z_K^a(p,g).
$$

The all-zero word gives $X>0$. Both $U/X$ and $Y/X$ lie in
$[1/2,3/2]$. The functions $U,X$ are known given the low
$L$ trits, since $K+3N_{j-1}<L$ at large $j$. By positivity,
(23), and $\sum_{i>j}b_i=O(b^3)$,

$$
            (Y-U)/X=b g_j(2^K y)+O(b/K+b^3).
$$

Its conditional mean has magnitude $o(b^2/M^2)$ and its
conditional second moment is $\gg b^2/M^2$. Indeed
$M^2(e^{-M^2/4}/b+1/(Kb)+b)\to0$, and the error has
supremum $o(b/M)$. The second derivative of $s^r$ has
positive minimum on $[1/2,3/2]$. Taylor expansion about
$U/X$ and conditional integration therefore give

$$
 \int Y^r\,du-\int U^r\,du
      \gg_r b^2 M^{-2}\int X^r\,du\gg_p b^2 M^{-2}K ,
$$

using (3) for the full row.

The earlier source $g_{<j}$ has mean one, supremum at most
$3/2$, and uses at most $3K^{2/5}$ trits. For all
$k\ge K^{1/2}$ this is at most $(k-2)^{9/10}$ for large $j$.
Thus [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|the uniform estimate (9)]] gives
$C_k=C/(1+ap)^r+O_p(k^{-2})$ there. Below that range the
error is bounded uniformly by (8) and the overlap bound.
Use the bounded coefficients in (7) to conclude

$$
       \int U^r\,du=\frac{C K}{(1+ap)^r(1+a\theta)}+O_p(\sqrt K).
$$

Since $b^2M^{-2}=K^{-o(1)}$, the excess from $Y$ dominates
this error, and its ratio to $\epsilon_K K$ tends to infinity.
Even and odd $j$ give the two clocks.
