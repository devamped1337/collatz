---
name: fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/section_3_3
title: "Section 3.3 on the half-line Gaussian gap"
desc: |
  The finite Poisson kernel fixes the sign of the half-line
  limit. Theorems 1 and 3 give the same Gaussian gap rate
  at the edge and in the bulk. Their probability ratio tends
  to the square root of the deletion probability.
tags: []
sources: []
created: 2026-12-27T07:50:11Z
updated: 2026-12-27T07:50:11Z
---

# Section 3.3 on the half-line Gaussian gap

***

**Source.** [[fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/_index|FitzGerald, Tribe and Zaboronski]],
arXiv v2. Use (8) on p. 8, (10)–(11) on p. 9, Theorem 3
on p. 12, the Poisson model (29) on p. 18 and Section 3.3
on pp. 19–21. The symbols $\mathcal D,r_t,K_b,k_t(p),b(p)$
are defined on the [[fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/corollary_7|Corollary 7 page]].

## Poisson comparison and sign

The authors state the following probabilistic assertion at (29).
Start from a Poisson process on the line with bounded nonnegative
intensity function $\lambda$. Use standard Brownian motions. At
each collision independently annihilate the two particles with
probability $\theta\in[0,1]$ and otherwise coalesce them. At each
fixed $t>0$ the point process has Pfaffian kernel
$(1+\theta)^{-1}\mathcal D S_\lambda$, where, writing
$$
 D_t(x,y;u,v)=r_t(x-u)r_t(y-v)-r_t(x-v)r_t(y-u),
$$
the scalar is
$$
 S_\lambda(x,y)=
 \int_{u<v}
  \left(\exp\left(-(1+\theta)\int_u^v\lambda(w)\,dw\right)-1\right)
   D_t(x,y;u,v)\,du\,dv .
$$
The authors discuss related derivations below (31) on p. 18
and refer to the analogous exit-measure argument in Section 6.
For comparison, take the limit of the displayed formula.
This calculation does not require its probabilistic interpretation.

For $\lambda(w)=\mu\,1_{\{w\le0\}}$ let $\mu\to\infty$.
Write $R_t(a)=\int_{-\infty}^a r_t(z)\,dz$. Dominated convergence
gives
$$
 \begin{aligned}
 S_e(x,y)
   &=-\int_{u<v,\ u\le0}D_t(x,y;u,v)\,du\,dv\\
   &=\int_{-\infty}^{0}\big(
       R_t(x-u) r_t(y-u)-R_t(y-u) r_t(x-u)\big)\,du .
 \end{aligned}
$$
The second equality integrates $v$ first. The Gaussian and its
derivatives furnish integrable bounds locally uniformly in $x,y$,
so the needed derivatives have the same limit. This is exactly
(10) with density $r_t$. At $\theta=0$ the unthinned limiting
kernel is $K_e=\mathcal D S_e$. The parameter $p$ below multiplies
this kernel. It may be any fixed independent retention probability
strictly between zero and one.

## Theorem 3 and the constant difference

Put $I_L=\{x:x\ge-L\}$. For $0<p<1$ fixed and $L\to+\infty$,
$$
 \begin{aligned}
 \ln\operatorname{Pf}_{I_L}(J-pK_e)
    &=-k_t(p)L+b(p)+\tfrac12\ln(1-p)+o(1),\\
 \frac{\operatorname{Pf}_{I_L}(J-pK_e)}
      {\operatorname{Pf}_{[0,L]}(J-pK_b)}
    &\longrightarrow \sqrt{1-p}.
 \end{aligned}
$$
Here the half-line notation means the limit of the finite-interval
Pfaffians at fixed $L$ as the right endpoint tends to infinity.
The same comparison appears after (38) on p. 20. It can be read
directly from the two theorems as follows.

Theorem 3 requires a bounded probability density
$\rho\in C^1(\mathbb R)\cap H^1(\mathbb R)$. With $\rho=r_t$,
its correlation $\widetilde\rho(z)=\int\rho(w)\rho(w-z)\,dw$
is $r_{2t}$. The absolute first and fourth moments required in
parts (i) and (ii) respectively are finite. In (iii) use
$a=4p(1-p)$ and $\phi=\sqrt{-\ln(a)/t}$ for $p>1/2$.
Then $a\int e^{\phi x}\widetilde\rho(x)\,dx=1$ and both
$\int |x|e^{\phi x}\widetilde\rho(x)\,dx$ and
$\int e^{\phi|x|}\rho(x)\,dx$ are finite.

Compare Theorem 1 on pp. 9–10 at density $\widetilde\rho$
with Theorem 3 on p. 12 at density $\rho$. The rates agree
term by term. In the constants, each extra integral
$\int_{\mathbb R}x(\rho^{*n}(x))^2\,dx$ vanishes by symmetry.
The terms involving convolutions of $\widetilde\rho$ are
identical, including the common subtraction in the series at
$p=1/2$. After these cancellations the edge constant minus the
bulk constant is
$$
 \begin{cases}
  \displaystyle
  \tfrac12\ln\frac{1-2p}{1-p}
       -\ln\frac{\sqrt{1-2p}}{1-p}, & 0<p<1/2,\\[4pt]
  -\tfrac12\ln 2, &p=1/2,\\[4pt]
  \displaystyle
  -\ln(2\sqrt p)-\ln\int_{\mathbb R} e^{\phi x}\rho(x)\,dx,
       &1/2<p<1 .
 \end{cases}
$$
In the last line the first logarithm comes from the ratio of
the prefactors with denominators $16p^{3/2}(1-p)^2$ at the
edge and $8p(1-p)^2$ in the bulk. The remaining Gaussian
integral is $e^{t\phi^2/2}=a^{-1/2}$. All three lines reduce
to $\tfrac12\ln(1-p)$. This gives the positive square root in
the ratio. The endpoint $p=1$ is outside Theorems 1 and 3.

## Reading the displays

Three apparent misprints in v2 matter for this use.

- The remark after Theorem 3 on p. 13 pairs the prefactor
  $(2\pi t)^{-1/2}$ with $e^{-x^2/(4t)}$. Their product has
  integral $\sqrt2$. Page 20 identifies the density for (10)
  as the Brownian transition density $r_t$, whose exponent is
  $-x^2/(2t)$. The variance $2t$ belongs to its correlation.
- Equation (36) on p. 19 has a positive determinant integral.
  The parenthetical factor in (29) tends to $-1$ where $u<0$
  and zero where $u>0$. With the printed determinant order,
  the negative integral above is the one consistent with (10).
- Equation (37) on p. 20 prints $L\to-\infty$ for the interval
  to the right of $-L$. Theorem 3 on p. 12 and Remark 2 on
  p. 21 use $L\to+\infty$. The former direction would send
  the displayed leading term to positive infinity for $0<p<1$,
  impossible for a log probability.

## Proof and use

The analytic proof of Theorem 3 begins on p. 40. The
[[../wiki/theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_index|earliest-visit tail]]
uses the half-line kernel at $t=1$ and independent marking after
pure coalescence. It obtains the kernel by duality directly
for the Brownian image of a dense set of starts.

**Read status.** Claims checked against the indicated pages of v2.
The sign and the subtraction of constants are calculated here.
The analytic theorems are assumed. The finite Poisson assertion
is included for comparison only. The inconsistent displays are
not used as inputs.
