---
name: theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof
desc: |
  A long gap between nonzero coefficients excludes full divisibility.
  On each translate this makes the restricted pair coprime, so Levin's
  outside-place estimate bounds the selected gcd.
tags: []
sources: []
created: 2026-12-26T04:28:01Z
updated: 2026-12-26T04:28:01Z
---

# theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof

***

Use the [[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|gap and residue conventions of L15356]].
The argument first rules out $d\mid C$ at fixed support using
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 for separation of the two powers]].
Section 3 gives the outside-place theorem used for smaller divisors.

## 1. Depths and the selected divisor

The residues $r_i\equiv E-iS\bmod p$ are distinct. Write $h_r=c_i$
when $r_i=r$. The maximum defining $E$ gives $h_0=0$. In the
degree-below-$p$ representative of $P$ the coefficients are
$$
 P_0=2^{1+h_{p-1}}-1,\qquad
 P_r=2^{h_{r-1}}-2^{h_r}\quad(1\le r<p).
$$
Thus $P_0$ is positive and odd. The linear list of depths in
residue order has exactly $t-1$ changes.

Use cyclic indices in time order. Since $p<S<2p$,
$$
 f_i=\frac{S+r_{i+1}-r_i}{p}\in\{1,2\},\qquad
 c_{i+1}-c_i=g_i-f_i\ge-1.
$$
Every depth between $H=\max_i c_i$ and zero occurs on the way down.
Hence $H\le t-1$ and $\sum_r|P_r|\le t2^{H+1}$. At fixed $T$ only
finitely many lists of nonzero coefficients are possible. Their
positions can vary.

Take $pv+Sw=1$ and $\lambda=2^v3^w\bmod d$. Both bases are units
since $d$ is prime to six. Substituting $2^S\equiv3^p\bmod d$
gives $\lambda^p=2$ and $\lambda^S=3$ modulo $d$. Therefore
$$
 F(\lambda)=\sum_i \lambda^{E-iS+pA_i}
            =\lambda^E3^{1-p}C\bmod d.
$$
Also $(\lambda-1)\sum_{j=0}^{p-1}\lambda^j=1\bmod d$.
In particular $\gcd(d,P(\lambda))=\gcd(d,C)$.

## 2. Why full divisibility fails at large periods

Suppose $d\mid C$. Let $C_i$ denote the numerator at the cut
before gap $g_i$, so $C_0=C$. Expanding the two sums gives
$2^{g_i}C_{i+1}=3C_i+d$. All $C_i$ are odd and $d$ is odd, so
$x_i=C_i/d$ are odd integers. The relation
$2^{g_i}x_{i+1}=3x_i+1$ recovers each gap as $v_2(3x_i+1)$.
If two different cuts had equal labels, their future gap sequences
would agree. The gap word would then repeat a shorter block,
contrary to $\gcd(S,p)=1$.

Choose $0<l<p$ with $lS\equiv1\bmod p$. Put $b_i=[r_i=0]$.
Then $r_{i+l}=r_i-1+pb_i$ and $f_{i+l}=f_i+b_{i+1}-b_i$.
Set
$$
 Y_i=2^{c_i}x_i,\qquad W_i=2^{b_i}Y_{i+l}-Y_i,\qquad
 D_i=2^{b_i+c_{i+l}}-2^{c_i}=P_{r_i}.
$$
Oddness and distinctness of the $x_i$ imply $W_i\ne0$ for every
$i$. By the formula for the depth increments,
$2^{f_i}Y_{i+1}=3Y_i+2^{c_i}$. Multiply the equation at $i+l$
by $2^{b_i}$ and subtract the one at $i$. This gives
$$
 2^{f_i}W_{i+1}=3W_i+D_i.
$$
Between successive nonzero $D_i$ in cyclic time order there is
a run of at least $\lceil p/t\rceil-1$ zeros by averaging. At
the end of this run the corresponding power of three divides
the nonzero integer $W$. Iteration over a full lap gives
$$
 dW_i=\sum_{j=0}^{p-1}3^{p-1-j}
       2^{(jS+r_{i+j}-r_i)/p}D_{i+j}.
$$
Each multiplier is at most $2\cdot 2^S/3$ since
$3^{p-j}2^{jS/p}\le2^S$. Thus
$$
 3^{\lceil p/t\rceil-1}\le\max_i|W_i|
 \le\frac{2\cdot 2^S}{3d}\,t2^{H+1}.                         \tag{1}
$$

By L328, $S-p\log_2 3>1/(360p^{13.3})$. With
$u=S\log2-p\log3$ we have
$d/2^S=1-e^{-u}\ge\min(u,1)/2$ and $\log2>1/2$.
Thus $2^S/d\le1440p^{14}$. For $t\le T$ the right side of (1)
is at most a fixed multiple of $p^{14}$ while the left side is
at least $3^{p/T-1}$. This excludes $d\mid C$ for all sufficiently
large $p$ depending only on $T$.

## 3. The outside-place input

The following is the repository's formulation of
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin (2019), Theorem 3.2, gcd outside a finite set of places]],
quoted verbatim from that result page.

Let $k$ be a number field and $S$ a finite set of places containing
the archimedean ones. Fix coprime $F,G$ in $k[X_1,\ldots,X_n]$.
For each $\varepsilon>0$ there is a finite union of translates of
proper algebraic subgroups of the coordinate torus outside which
every tuple $u$ of $S$-units satisfies
$$
 \sum_{v\notin S}\max\{0,-\log\max(|F(u)|_v,|G(u)|_v)\}
 <\varepsilon\max_i h(u_i).
$$
Here $h$ is absolute logarithmic height with the place
normalizations of the paper. Over the rationals use
$|p|_p=1/p$ and $h(A/B)=\log\max(|A|,|B|)$ for a reduced
fraction. This outside-$S$ assertion allows both polynomials
to vanish at the origin.

## 4. Rational units for the nonzero coefficients

Use $\Sigma=\{\infty,2,3\}$ for the set of places called $S$
in Section 3. All polynomials evaluated below have coefficients
in $\mathbb Z[1/6]$. At rational $\Sigma$-units the left side
in Section 3 is therefore
$$
 \sum_{\ell>3\ {\rm prime}}
   \min\{v_\ell(f),v_\ell(G)\}\log\ell
$$
for the two values $f,G$, with $v_\ell(0)=+\infty$.

Suppose $\log\gcd(d,C)\ge\delta p$ for some $\delta>0$ along
a sequence with $p$ strictly increasing and $t\le T$. Pass to
a subsequence with $t$ fixed and with the list of nonzero
coefficients $a_1,\ldots,a_t$ fixed in increasing residue order.
For their respective positions $s_k$ choose $0\le j_k<p$ with
$j_k S\equiv s_k\bmod p$. Put
$$
 U=2^S3^{-p},\qquad
 V_k=3^{j_k}2^{-\lfloor j_k S/p\rfloor}.
$$
These rational $\Sigma$-units have logarithmic heights $O(p)$.
Since $V_k\equiv\lambda^{j_kS-p\lfloor j_k S/p\rfloor}
=\lambda^{s_k}\bmod d$, the functions
$$
 f=U-1,\qquad G=\sum_{k=1}^t a_k V_k
$$
give exactly $\log\gcd(d,C)$ in the preceding sum. Indeed
$f=d/3^p$, the denominators of $G$ are units at every prime
dividing $d$, and $G\equiv P(\lambda)\bmod d$. This compares
the full prime powers in $d$.

## 5. Restriction to a translate

Among translates of connected subtori of the $(t+1)$-dimensional
coordinate torus containing infinitely many of these tuples,
take one of least dimension $m$. The full torus is available.
The valuations of $U$ at 2 and 3 determine $S,p$, so $U$ is
nonconstant on this translate and $m\ge1$.

Base the translate at one of the retained tuples, with totals
$S_0,p_0$. Dividing by this tuple leaves a subtorus through the
identity. Its trivial characters form a saturated lattice, since
a character with finite image on a connected group is trivial.
Extend a basis of this lattice to a basis of the ambient character
lattice. The remaining $m$ coordinates and their inverse on the
subtorus are monomials with integer exponents. Applying the
Euclidean algorithm to the nonzero exponent vector of $U$ gives
a further unimodular change of coordinates with
$$
 f=\gamma z_1^b-1,\qquad
 \gamma=2^{S_0}3^{-p_0},\qquad b\ge1.
$$
Each $z_i$ on the retained tuples is a rational $\Sigma$-unit of
height at most $C_*p$, since these monomial changes and the base
point are fixed. Clear negative powers in the restriction of $G$
by multiplying by a monomial. The resulting polynomial $G_*$ has
coefficients in $\mathbb Z[1/6]$ and its outside valuations at
every retained point agree with those of $G$.

Every root of $f$ in $z_1$ has modulus $\gamma^{-1/b}$. For
a rational factor of positive degree $a$ the absolute ratio of
constant to leading coefficient is therefore $\gamma^{-a/b}$.
Rationality forces $b\mid aS_0$ and $b\mid ap_0$. The base
tuple itself has coprime totals, so $b\mid a$. This proves
irreducibility over $\mathbb Q$, which persists on adjoining
the other indeterminates.

If $f$ divides $G_*$ over $\mathbb Q$, the quotient has coefficients
in $\mathbb Z[1/6]$ by division in $z_1$ with unit leading
coefficient $\gamma$. At every retained point of the translate
this forces $v_\ell(G)\ge v_\ell(d)$ for every prime $\ell>3$.
The same holds if $G_*$ vanishes identically. Thus $d\mid C$
on the entire retained subsequence, contradicting Section 2.
Consequently $f,G_*$ are coprime.

Apply Section 3 to this fixed pair with
$\varepsilon=\delta/(1+C_*)$. All retained points on the
translate must lie in the finite exceptional union. Each
proper subgroup has finitely many connected components,
all of dimension below $m$. Under the inverse chart these
give translates of smaller connected subtori in the original
torus. One must contain infinitely many retained tuples,
contrary to minimality.

This proves $\log\gcd(d,C)=o(p)$ uniformly for fixed $T$.
Section 2 gives $S\log2-\log(1440p^{14})\le\log d\le S\log2$.
Since $p<S<2p$, division by $\log d$ proves the denominator
limit and the strict square inequalities.
