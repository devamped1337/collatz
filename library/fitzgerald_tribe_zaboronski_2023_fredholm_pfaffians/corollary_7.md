---
name: fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/corollary_7
title: "Corollary 7 on the bulk Gaussian gap"
desc: |
  At fixed time and fixed retention below one, the logarithm
  of the bulk gap has a linear term and a finite constant.
  Above one half the rate includes a positive square root.
tags: []
sources: []
created: 2026-12-27T07:50:11Z
updated: 2026-12-27T07:50:11Z
---

# Corollary 7 on the bulk Gaussian gap

***

**Source.** [[fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/_index|FitzGerald, Tribe and Zaboronski]],
arXiv v2, (7)–(9) on p. 8, Theorem 1 on pp. 9–10 and
Corollary 7, (32)–(35), on pp. 18–19.

## Normalization

For a twice continuously differentiable antisymmetric scalar
$S(x,y)$ write the matrix kernel of (8) as
$$
 \mathcal D S(x,y)=
 \begin{pmatrix}
  \operatorname{sgn}(y-x)+S(x,y)&-\partial_y S(x,y)\\
  -\partial_x S(x,y)&\partial_x\partial_y S(x,y)
 \end{pmatrix},
 \qquad \operatorname{sgn}(0)=0.
$$
Only $S$ is differentiated. On a bounded interval $I$ the convention
of (7) for a bounded skew kernel $K$ is
$$
 \operatorname{Pf}_{I}(J-pK)=
 \sum_{n=0}^{\infty}\frac{(-p)^n}{n!}
 \int_{I^n}\operatorname{pf}\big(K(x_i,x_j)\big)_{i,j=1}^n
           \,dx_1\cdots dx_n .
$$
The empty term is one and $J$ sends $(u,v)$ to $(v,-u)$.
For a Pfaffian point process this is the empty-interval
probability after independent retention with probability $p$.
For a right half-line use the limit as the upper endpoint tends
to infinity when it exists.

Fix $t>0$. Write $r_t$ for the density of $N(0,t)$, of variance
$t$. The bulk density in (9) is $r_{2t}$, so the kernel is
$$
       K_b=\mathcal D S_b,\qquad
       S_b(x,y)=-2\int_0^{y-x}r_{2t}(z)\,dz.
$$
For $x<y$ write $g(v)=\operatorname{erfc}(v/(2\sqrt t))$.
At $v=y-x$ the two rows are $(g,-g')$ and $(g',-g'')$.
The diagonal block has upper entry $1/\sqrt{\pi t}$.

## Statement

Use natural logarithms. For $0<p<1$ fixed, put $a=4p(1-p)$ and
$$
 \begin{aligned}
  k_t(p)&=\frac{\operatorname{Li}_{3/2}(a)}{4\sqrt{\pi t}}
       +\begin{cases}
          0 & p\le1/2,\\
          \sqrt{-\ln(a)/t} & p>1/2,
        \end{cases}\\
  \operatorname{Li}_{3/2}(a)&=\sum_{n\ge1}a^n n^{-3/2}.
 \end{aligned}
$$
There is a finite real $b(p)$ independent of $t$ such that
$$
  \ln\operatorname{Pf}_{[0,L]}(J-pK_b)=-k_t(p)L+b(p)+o(1)
           \qquad (L\to+\infty).
$$
Equations (33), (34), (35) give $b(p)$ below, at and above
$1/2$ respectively. At $p=0$ the Pfaffian is one and both
coefficients are zero. The expansion excludes $p=1$. It takes
$t,p$ fixed throughout the length limit.

## Proof and use

The proof on p. 19 specializes Theorem 1. Its hypotheses include
an even bounded continuously differentiable density. The absolute
first moment for $p<1/2$ and fourth moment for $p=1/2$ are finite.
For $p>1/2$ take $\phi=\sqrt{-\ln(a)/t}>0$. Then
$a\int e^{\phi x}r_{2t}(x)\,dx=1$ and the corresponding absolute
first moment with exponential weight is finite. The common
convolution sum for the rate is
$\sum_{n\ge1}a^n r_{2nt}(0)/(2n)$. Theorem 1(iii) adds $\phi$.
The proof of Theorem 1 begins on p. 26.

The [[../wiki/theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_index|marked endpoint tails]]
use $t=1$. A test with conditional factor $s$ per point has
retention $p=1-s$ in this formula. The
[[fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/section_3_3|edge calculation]]
compares the constants before exponentiating.

**Read status.** Claims checked against the indicated pages of the
preprint. The analytic theorems and the existence of the constant
are assumed. The formulas for its full value are not required here.
