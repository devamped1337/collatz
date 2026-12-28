---
name: theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_proof
desc: |
  On a dyadic shell of shifts the two parity words are
  independent. Markov's inequality over the shifts bounds how
  many have few moves with sizeable probability. The others
  are compared with a simple walk of fixed length.
tags: []
sources: []
created: 2026-12-24T10:32:11Z
updated: 2026-12-24T10:32:11Z
---

# theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_index|L14666]].
The proof uses
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
(d) and Sections 3 and 4 of the proof of
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]],
whose displays (8) to (10) are cited by their numbers there.

## 1. A lower bound for one shift

Fix $k\ge1$ and $w\ge0$. Take $x$ uniform modulo $2^w$ and put
$D_j=J_j(x+k)-J_j(x)$ for $j\le w$. Let $Q$ be the number of dates
$j<w$ at which the parities of $T^jx$ and $T^j(x+k)$ differ. These
are the moves of $D$ before $w$. By L14558 (d),
$$
 L(0,k)\ge\mathbb E|D_w| .                                         \tag{2}
$$
By Section 3 of the proof of L14664, used with the fixed date $w$
in place of the collapse date, $D_w=S_Q$ for a simple symmetric
walk $S$ with stopping time $Q\le w$. Let $\ell(i)$ count the $l$
with $0\le l<i$ and $S_l=0$. For an integer $m\ge0$ let
$p=\Pr(Q<m)$. Since $\ell$ is nondecreasing, (8) and (9) there give
$$
 \mathbb E|D_w|=\mathbb E\ell(Q)
  \ge\mathbb E\ell(m)-\mathbb E[\ell(m);\,Q<m]
  \ge\mathbb E|S_m|-\bigl(4m\,p\bigr)^{1/2} .                      \tag{3}
$$

## 2. All shifts of one shell

Let $K$ be uniform on the integers of $[2^w,2^{w+1})$ and $x$
uniform modulo $2^w$, independently. These integers are a complete
residue system modulo $2^w$, so $x$ and $x+K$ are independent
uniform residues modulo $2^w$. The first $w$ parities of a start
are a bijective function of its residue modulo $2^w$. So the two
parity words of length $w$ are independent and uniform, and over
the pair $(x,K)$ the number $Q$ is binomial with parameters $w$ and
$1/2$.

Fix $0<\mu\le\tfrac12$ and $r\ge1$ and put
$m=\lceil\mu r\rceil\le r$. Call $k$ *poor* if
$\Pr(Q<m)>1/r$ for the shift $k$, where $w$ is defined by
$2^w\le k<2^{w+1}$. By Markov's inequality over $K$, the shell of
$w$ contains at most
$$
 r\,2^w\,\Pr\bigl(\mathrm{Bin}(w,\tfrac12)<m\bigr)
    =r\sum_{0\le i<m}\binom wi
    \le r\sum_{0\le i\le\mu r}\binom ri
    \le r\,2^{rH(\mu)}
$$
poor shifts for $w<r$, since $i<m$ means $i<\mu r$. The last step is
the usual entropy bound for $\mu\le\tfrac12$ (`lem_binomial_estimates`
(i) in `paper/parts/p07_machinery/probability_and_analysis.tex`).
The shells $w=0,\ldots,r-1$ cover $[1,2^r)$. So at most
$r^2\,2^{rH(\mu)}$ integers in $[1,2^r)$ are poor.

If $k<2^r$ is not poor, then (2), (3), the bound
$\mathbb E|S_m|\ge\sqrt{2m/\pi}-1$ of (10) there and $m\le r$ give
$$
 L(0,k)\ge\sqrt{2m/\pi}-1-\sqrt{4m/r}\ge\sqrt{2\mu r/\pi}-3 .
$$
This proves (a).

## 3. Two choices of the proportion

Take $\mu=\tfrac14$. Then
$(1-H(\tfrac14))\ln2=\tfrac34\ln3-\ln2=0.1308\ldots$, so the bound
in (1) divided by $2^r$ is at most $r^2e^{-0.1308r}$. This is at
most $e^{-r/16}$ when $2\ln r\le0.0683\,r$. At $r=150$ the two
sides are $10.02\ldots$ and $10.24\ldots$, and the difference grows
with $r$ from there on.

Take $\mu=\tfrac12-r^{-2/5}$ with $r$ large. Taylor's formula and
$H''(\mu)=-1/(\mu(1-\mu)\ln2)\le-4/\ln2$ give
$H(\tfrac12-x)\le1-2x^2/\ln2$ for $0\le x\le\tfrac12$. The
proportion in (1) is therefore at most $r^2e^{-2r^{1/5}}$, which is
at most $e^{-r^{1/5}}$ for large $r$. Since $\sqrt{1-y}\ge1-y$ for
$0\le y\le1$,
$$
 \sqrt{2\mu r/\pi}-3\ge\sqrt{r/\pi}\,\bigl(1-2r^{-2/5}\bigr)-3
     \ge\sqrt{r/\pi}-5r^{1/10} .
$$
This proves (b).

## 4. A fixed distance

Let $\rho>0$, $c=\pi(\rho+3)^2/2$ and let $r$ be the integer with
$2^{r-1}\le X<2^r$. Suppose $r\ge2c$ and put $\mu=c/r\le\tfrac12$.
Then $\sqrt{2\mu r/\pi}-3=\rho$. From
$-(1-\mu)\ln(1-\mu)\le\mu$ it follows that
$H(\mu)\ln2\le\mu\ln(e/\mu)$. So
by (a) at most
$$
 r^2\,2^{rH(\mu)}\le r^2(e/\mu)^{\mu r}=r^2(er/c)^c
$$
integers $1\le k\le X$ have $L(0,k)<\rho$. Since $r\le2+2\log X$,
this is at most $C_\rho(\log X)^{c+2}$ for $X\ge2$. For $r<2c$ the
number of all $k\le X$ is bounded in terms of $\rho$. This proves
(c).
