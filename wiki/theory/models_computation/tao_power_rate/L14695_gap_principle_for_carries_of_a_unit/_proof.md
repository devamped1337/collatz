---
name: theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_proof
desc: |
  In a run of zero carries the balanced residue is multiplied by
  four at each step and stays below half a power of three. The
  units 4^(-p) start a run from the residue one, so the bound is
  attained.
tags: []
sources: []
created: 2026-12-24T10:38:15Z
updated: 2026-12-24T10:38:15Z
---

# theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_index|L14695]].
The proof uses
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
(a) for $c_0(u)=\pm1$ and L14694 (b) for the last clause. Write
$\lambda=\ln3/\ln(4/3)$. Then
$1+\lambda=\ln4/\ln(4/3)=1/\gamma$, since
$\gamma=1-\frac12\log_23=\frac12\log_2(4/3)$.

## 1. The bound

Let $u$ be a 3-adic unit, $S_p=S_p(u)$ and $c_p=c_p(u)$. By
definition
$$
 S_{p+1}=4S_p+3^pc_p .                                         \tag{2}
$$
For $p\ge1$, $S_p\equiv u4^p\not\equiv0$ modulo 3, so
$|S_p|\ge1$. Suppose $c_p=\cdots=c_{p+\ell-1}=0$ with $p,\ell\ge1$.
By (2), $S_{p+\ell}=4^\ell S_p$. Therefore
$$
 4^\ell\le4^\ell|S_p|=|S_{p+\ell}|<\tfrac12 3^{p+\ell}.
$$
This is $2\cdot4^\ell<3^{p+\ell}$. Taking logarithms gives
$\ell\ln(4/3)<p\ln3-\ln2$. This proves (a).

## 2. The extremal units

Fix $p\ge1$ and $u=4^{-p}$. The inequality $2\cdot4^\ell<3^{p+\ell}$
is $2(4/3)^\ell<3^p$. It holds at $\ell=0$, and it holds exactly
for $0\le\ell\le\ell_p$ with some $\ell_p\ge0$. In fact $\ell_p\ge1$,
since $8<9\le3^{p+1}$.

For $0\le\ell\le\ell_p$ the integer $4^\ell$ is congruent to
$u4^{p+\ell}$ modulo $3^{p+\ell}$ and is less than $\frac12 3^{p+\ell}$.
So $S_{p+\ell}=4^\ell$. By (2), $c_{p+\ell}=0$ for
$0\le\ell<\ell_p$. If $c_{p+\ell_p}$ were also zero, (a) with
$\ell=\ell_p+1$ would contradict the choice of $\ell_p$.

At $p-1$ equation (2) reads $1=S_p=4S_{p-1}+3^{p-1}c_{p-1}$. If
$c_{p-1}=0$, then $4$ divides $1$. So $c_{p-1}\ne0$. This proves (b).

## 3. Windows and the count

Let $1\le x\le y$ and suppose $c_x=\cdots=c_y=0$. By (a) with $p=x$
and $\ell=y-x+1$,
$$
 y+1<x+\lambda x-\frac{\ln2}{\ln(4/3)}
    =\frac x\gamma-\frac{\ln2}{\ln(4/3)} .                      \tag{3}
$$
In particular $y<x/\gamma$. This proves the first part of (c).

By L14694 (a), $c_0\ne0$. By (a) no run of zeros is infinite, so
the positions of the nonzero carries form an infinite sequence
$0=z_0<z_1<z_2<\cdots$. They satisfy
$$
 z_{k+1}+1\le(z_k+1)/\gamma .                                   \tag{4}
$$
Put $x=z_k+1\ge1$. If $z_{k+1}=x$, then $z_{k+1}+1=x+1\le2x<x/\gamma$.
Otherwise $c_x,\ldots,c_y$ vanish for $y=z_{k+1}-1\ge x$. By (3)
and $\ln2/\ln(4/3)>2$, $z_{k+1}=y+1<x/\gamma-2$. The bound on
the logarithms is $(4/3)^2=16/9<2$. This proves (4).

By induction $z_k\le\gamma^{-k}-1$. So $z_k<L$ for every
$k\ge0$ with $\gamma^{-k}\le L$. There are
$1+\lfloor\ln L/\ln(1/\gamma)\rfloor$ such $k$. This proves (c).

## 4. Low frequencies

Let $r$ be low modulo $2^n$, $j=\nu_3(r)$ and $u=2^{-n}4^jr/3^j$. Let
$1\le x\le y$ with $y\ge x/\gamma$ and $2y+3<(2/\theta)n^{4/5}$. Put
$L=y+1$. Then $2L+1<(2/\theta)n^{4/5}$, and L14694 (b) gives
$\delta_{j+i}(r)=c_i(u)$ for $0\le i\le y$. By (c) one of these with
$x\le i\le y$ is nonzero. This proves (d).
