---
name: theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/_proof
desc: |
  Lift strict real rows at every ternary address.
  Cut at the last large multiplier and count compatible
  words after reducing the real coordinate modulo one.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/_index|statement]].
Let $\omega$ be Haar probability on $\mathbb Z_3$ and
write $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$M_i=3^{k_i}2^{-i}$, $M_0=1$ and
$U_l=\sum_{i=1}^l b_iM_i/3$, $U_0=0$. Each nonzero
summand is dyadic and ternary integral. Both series
converge almost surely since $k_i/i\to1/2$ and
$\gamma>0$. The first bit gives stationarity under
the equally likely maps $x\mapsto x/2$ and
$x\mapsto(3x+1)/2$ acting at both places.

## 1. Strict histories

For fixed $0<s\le1/16$ let $\Pi_s$ be the subprobability
obtained by requiring $M_i<2^{-si}$ for every $i\ge1$.
Put $C_s=1/(3(2^s-1))$. We will use a disintegration
$$
        \Pi_s(du,dv)=B_v^\infty(du)\,\omega(dv)
$$
on $[0,C_s]\times\mathbb Z_3$. For every $v$ and finite
$\Lambda\subset\mathbb R$ of spacing at least one,
$$
 \left(\sum_{\lambda\in\Lambda}
   \left|\int h(u)e(\lambda u)\,dB_v^\infty(u)\right|^p\right)^{1/p}
       \ll_{s,p}\|h\|_{L^2(B_v^\infty)} .                        \tag{3}
$$
These measures are unnormalized.

For each length $l$ word $w$ satisfying strictness through
$l$ and $v\equiv U_l\bmod3^{k_l}$ place mass $M_l$ at
$U_l$. Denote the sum by $D_l^\infty(v)$. At a sufficiently
large positive integer target $a\equiv v\bmod3^l$, this
is exactly the length $l$ row of L15596 summed over counts.

Indeed the inverse sites from $a$ are $x_i=(a-U_i)/M_i$.
The final congruence implies $a\equiv U_i\bmod3^{k_i}$
at every prefix since each subsequent nonzero term has
ternary valuation at least $k_i$. Thus $x_i$ is integral
and equals either $2x_{i-1}$ or $(2x_{i-1}-1)/3$, with
the required parity. Conversely an integral history forces
the congruence. At fixed length, positivity is automatic
for large $a$. The inequality $x_i>2^{si}a$ is eventually
equivalent to $M_i<2^{-si}$ since $U_i\ge0$, including
the equality case. The real offset equals $U_l$, and the
forward parities distinguish the starts.

Write $D_l(a)$ and $B_{a,s}$ for the finite and limiting
measures of L15596. For intervals $I$ in $[0,C_s]$,
§1 of its proof, summing (3) there over counts and
telescoping, gives for every $H>0$
$$
       \sup_{a,I}|D_l(a)(I)-B_{a,s}(I)|\ll_{s,H}(1+l)^{-H}.
$$
Use a common large lift for any two lengths. Thus
$D_l^\infty(v)$ is uniformly Cauchy on intervals with
uniformly bounded mass. The limiting distribution
functions are continuous since finite rows at length
$l$ give mass at most $(l+1)(w+2^{-sl})$ in width $w$.
The weak limits $B_v^\infty$ form a measurable kernel
since finite rows depend on finitely many trits.
For fixed $v$, choose one such large lift $a_l$ per
length. Then $B_{a_l,s}$ also converges weakly to
$B_v^\infty$. The dual of L15596 (1) with multiplier
one gives
$$
 \int\left|\sum_{\lambda\in\Lambda} c_\lambda e(\lambda u)\right|^2
             dB_{a_l,s}(u)\ll_{s,p}\|\mathbf c\|_{p/(p-1)}^2 .
$$
Hold the polynomial fixed, pass to the weak limit and
dualize back to obtain (3).

For the disintegration use a continuous test of the real
coordinate times a function of the first $j$ trits.
Integrating the mass of a word over $v$ gives
$M_l3^{-k_l}=2^{-l}$. If $k_l\ge j$ the trit test agrees
with its value on every continuation. Words with fewer
ones have total probability tending to zero. On the bit
space the finite strict indicators decrease to the
infinite one and the real partial sums converge.
Bounded convergence proves the identity for these tests,
which determine the measure.

## 2. Cut at the last large multiplier

Fix $p>2$, put $b=p/(p-1)$, $\eta=1/2-1/p$ and choose
$s>0$ sufficiently small, $s\le1/16$, that
$$
 \delta=\eta(1-H_2(\alpha))-s/p>0,\qquad
                    \alpha=(1-s)/\theta,                        \tag{4}
$$
where $H_2$ is binary entropy. This is possible since
$1/\theta>1/2$. Let $l$ be the last index with
$M_l\ge2^{-sl}$, including zero. It is finite almost
surely since $s<\gamma$. Write $h=k_l$, $M=3^h2^{-l}$
and $U=U_l$. As $M_{l+1}\ge M/2$,
$$
        2^{-sl}\le M<2^{1-s(l+1)},\qquad h=\alpha l+O(1).        \tag{5}
$$
The remaining bits form a strict history since
$M_{l+i}/M_l<2^{-si}$ for $i>0$.

Fix $l,h$ as in (5). For each corresponding word $w$,
the remaining pair $(u,v)$ maps to $(U+Mu,U+Mv)$.
The weighted law from this cut and count is the sum
over $w$ of the images of
$$
          2^{-l}g_w(u,v)\,d\Pi_s(u,v),\qquad
          2^{-l}\sum_w\|g_w\|_{L^2(\Pi_s)}^2\le\|g\|_2^2 .       \tag{6}
$$
Here we may start with any square-integrable $g$ on
the bit space and use its norm there. For each fixed
prefix multiply the weight on the remaining bits by the
indicator of the exact last index event. On the strict
suffix space take its conditional expectation given
$(u,v)$, obtaining $g_w$. Contraction in second norm
proves (6) since the prefix cylinders are disjoint.
The sum over all cuts converges in total variation since
the events partition the histories and $g$ is integrable.

## 3. Overlap after reducing by the diagonal

Work first modulo the diagonal integers. Use coordinates
$$
 r=\lfloor Y\rfloor,\qquad x=Y-r\in[0,1),\qquad z=V-r\in\mathbb Z_3 .
$$
For a word and integer $r$, put
$$
 I_{w,r}=\{0\le u\le C_s:0\le U+Mu-r<1\},\quad
 E_{w,r}=\{z:z+r\equiv U\bmod3^h\}.
$$
Keep only nonempty intervals. There are $O_s(1)$ choices
of $r$ per word by (5). For $z\in E_{w,r}$ put
$v=(z+r-U)/M$. The change from $v$ to $z$ takes Haar
probability to $3^h\mathbf1_{E_{w,r}}\,d\omega$ since
$2^{-l}$ is a ternary unit. Thus the corresponding part
of (6) disintegrates against $d\omega(z)$ with fiber
the image under $u\mapsto x=U+Mu-r$ of
$$
      M\mathbf1_{I_{w,r}}(u)g_w(u,v)\,dB_v^\infty(u)
$$
on $E_{w,r}$ and zero outside.

At every $z$,
$$
         \#\{(w,r):z\in E_{w,r},\ I_{w,r}\ne\varnothing\}
                       \ll_s 1+M^{-1}.                          \tag{7}
$$
Choose a common large positive integer $z_0\equiv z\bmod3^h$.
Each such pair gives an integer
$$
             a=\frac{z_0+r-U}{M}
                \in\frac{z_0}{M}+[-1/M,C_s].
$$
Indeed $2^lU$ is integral, the congruence supplies
divisibility by $3^h$, and any $u\in I_{w,r}$ gives
$(r-U)/M=u-x/M$. The integer is positive for large $z_0$.
As in §1 the first $l$ forward shortcut parities from $a$
are the reversed word, and the endpoint $z_0+r$ recovers
$r$. The assignments are injective, proving (7) even at
$h=0$. This argument does not bound $U$ itself at the cut.

## 4. Fourier estimates within one cut

Let $\nu_z$ be the sum of these fibers at fixed $l,h$,
and put
$$
 A(z)=\left\|\int e(nx)\,d\nu_z(x)\right\|_{\ell^p(n\in\mathbb Z)} .
$$
For one pair $(w,r)$ this norm is at most
$$
 C_{s,p}M^{1-1/p}D_{w,r}(z),\qquad
 D_{w,r}(z)=\|\mathbf1_{I_{w,r}}g_w(\cdot,v)\|_{L^2(B_v^\infty)}
$$
on $E_{w,r}$, taken zero elsewhere. Indeed split $n$ into
$\lceil1/M\rceil$ residue classes so $nM$ has spacing
at least one in each class. Apply (3) by finite exhaustion
and use $M<2$. The estimate still holds on inserting
any common multiplier of modulus at most one depending
on $x$ in the fiber.

The disjoint union of the labeled address balls has
total Haar mass $O_s(\binom lh 3^{-h})$. Also
$$
  \sum_{w,r}\int D_{w,r}(z)^2\,d\omega(z)
   =3^{-h}\sum_w\|g_w\|_{L^2(\Pi_s)}^2
   \le3^{-h}2^l\|g\|_2^2
$$
since the intervals for each word partition $[0,C_s]$.
By the triangle inequality and Hölder at fixed $z$,
passing to the $b$-sum costs the multiplicity in (7)
to power $1/p$. Then pass from the $b$-norm to the
second norm on the disjoint union. This gives
$$
 \begin{aligned}
 \|A\|_{L^b(\omega)}
 &\ll_{s,p} M^{1-1/p}(1+M^{-1})^{1/p}
       \left(\binom lh 3^{-h}\right)^\eta
       (3^{-h}2^l)^{1/2}\|g\|_2\\
 &= (1+M^{-1})^{1/p}
       \left(2^{-l}\binom lh\right)^\eta\|g\|_2
 \ll_p 2^{-\delta l}\|g\|_2 .                                  \tag{8}
 \end{aligned}
$$
In the last estimate $s$ is fixed in terms of $p$.
Use $\binom lh\le2^{l H_2(h/l)}$, (4) and (5), absorbing
bounded lengths separately.

The period-one characters are
$$
 e((n+\xi)Y-\{\xi V\}_3)=e((n+\xi)x-\{\xi z\}_3)
                 \qquad(n\in\mathbb Z,\ \xi\in\Xi)
$$
since $\xi r-\{\xi r\}_3$ is integral. Expand $e(\xi x)$
in powers of $x$ with coefficients $(2\pi i\xi)^j/j!$
whose suprema sum to at most $\exp(2\pi)$. For each $j$
set $H_n(z)=\int x^j e(nx)\,d\nu_z(x)$. By the
Hausdorff-Young inequality and Minkowski,
$$
 \begin{aligned}
 \left\|\int H_n(z)e(-\{\xi z\}_3)\,d\omega(z)
                    \right\|_{\ell^p(n,\xi)}
 &\le\left(\sum_n\|H_n\|_{L^b(\omega)}^p\right)^{1/p}\\
 &\le\left\|\left(\sum_n |H_n(z)|^p\right)^{1/p}\right\|_{L^b(\omega)}
 \ll_p 2^{-\delta l}\|g\|_2 .
 \end{aligned}
$$
The first bound follows already on finite trit groups
by interpolation of the first norm bound and Parseval.
For any finite set of characters replace $H_n$ by its
conditional mean at a common trit depth, preserving
those coefficients and contracting the input norm.
The second bound uses $p>b$, and the last uses (8)
with multiplier $x^j$. Sum over $j$, then over the
boundedly many $h$ at each $l$ and over $l$. This
proves (2) at $L=1$.

## 5. The full dual and all periods

Replacing $g$ by $g e(aY)$ preserves its norm and translates
the real frequency by $a$. Integrate the period-one
estimate in $0\le a<1$. For each fixed $\xi$ the intervals
$n+\xi+[0,1)$ partition the real line, giving (1).

All characters of $G$ are indexed by $(t,\xi)$ as in (1).
Indeed a continuous character on $\mathbb Z_3$ factors
through a finite trit group since a small arc about one
contains no nontrivial subgroup. The characters descend
to the quotient of period $L$ exactly when $L(t-\xi)$
is integral. Thus their indices are the union of $L$
disjoint translates of the period-one indices, with
real shifts $a=j/L$, $0\le j<L$. Summation gives (2).
For $g=1$ the real transform at $\xi=0$ is continuous
and equals one at zero. There are $\gg L$ indices $n/L$
in a fixed neighborhood of zero, proving the matching
lower bound.

For $3\nmid L$, the real frequencies are precisely
$L^{-1}\mathbb Z[1/3]$, and $t-\xi\in L^{-1}\mathbb Z$
forces $\xi=\{t\}_3$. Conversely for such $t$,
$L(t-\{t\}_3)$ belongs both to $\mathbb Z_3$ and
$\mathbb Z[1/3]$, hence to $\mathbb Z$. If $3\mid L$
then $(0,0)$ and $(0,1/3)$ are distinct allowed characters.

## 6. Endpoint and convolutions

Use the sampled density law of L15464. Let $m$ be real
length times $\omega$. Read the real coordinate in
intervals of width $2^{-j}$ and the ternary coordinate
modulo $3^j$. For the observation cell let $Q_j$ be its
$\Pi$-mass divided by its $m$-mass, viewed as a function
constant on cells. By L15464,
$Q_j/\sqrt{\min(j/\gamma,2j)}$ at the sample converges
in law to a positive random variable. Thus $Q_j\to\infty$
in $\Pi$-probability. Choose $j_i$ so that
$A_i=\{Q_{j_i}\ge2^i\}$ has $\Pi$-mass at least $1-2^{-i}$.
Since $\int Q_{j_i}\,dm=1$, $m(A_i)\le2^{-i}$. The lower
limit of the sets has full $\Pi$-mass and zero $m$-mass.
This proves singularity.

The image on each diagonal quotient remains singular.
A fundamental domain is $[0,L)\times\mathbb Z_3$ with
$m/L$ there giving Haar probability after identification,
by translation invariance and partition into translates.
A null set reduces into a countable union of translated
null sets. On either group square integrability of the
transform would force an $L^2$ density by Plancherel
and uniqueness, excluding $p=2$ for $g=1$.

Finally take the image of each weighted measure under
the identity or negation. Negation reflects the frequency
argument. By (1) or (2) and Hölder, the product of two
transforms belongs to $L^2$ using $p=4$, and the product
of three belongs to $L^1$ using $p=3$. Plancherel and
Fourier inversion give respectively the square-integrable
and bounded continuous densities.
