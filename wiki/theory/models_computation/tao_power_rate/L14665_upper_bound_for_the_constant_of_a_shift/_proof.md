---
name: theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_proof
desc: |
  Iterate the halving relation. Bound the time a simple walk
  spends at zero before the collapse date by its value at one
  fixed date, then average the bound over the powers of three.
tags: []
sources: []
created: 2026-12-24T10:30:51Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665]].
The proof uses
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
(e) for the halving relation and
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]]
for the collapse date and the walk of the moves. Displays (8) to
(10) of the proof of L14664 are cited by their numbers there.
Constants $C$ are absolute, and $C_\delta$ depends on $\delta$
only.

## 1. Halving

For even $I\ne0$ and $a=0$, L14558 (e) reads
$$
 L(0,I)=\tfrac12L(0,I/2)+\tfrac12L(0,3I/2) .                       \tag{3}
$$
Prove (1) by induction on $v$. It is clear for $v=0$. For
$v\ge1$ apply (3) to $I=2^vq$. The two shifts on the right are
$2^{v-1}q$ and $2^{v-1}(3q)$. By induction
$$
 L(0,2^vq)=2^{-v}\sum_{b=0}^{v-1}\binom{v-1}b
     \bigl(L(0,3^bq)+L(0,3^{b+1}q)\bigr),
$$
and Pascal's rule gives (1). This proves (a).

## 2. The bound without the power of two

Let $q\ne0$ be an integer. The claim is that for every $\epsilon>0$
$$
 L(0,q)\le(1+\epsilon)\sqrt{\frac{2\log_2|q|}{\gamma\pi}}
        +C_\epsilon .                                              \tag{4}
$$
For $|q|=1$ this holds once $C_\epsilon\ge L(0,1)=L(0,-1)$. Let
$|q|\ge2$ and $h=\log_2|q|\ge1$. Let $\chi$, $M$ and $S$ belong to
the pair $(0,q)$ as in L14664, and let $\ell(i)$ be the number of
$l$ with $0\le l<i$ and $S_l=0$. Fix $0<\delta\le1$ and put
$n=\lceil(1+\delta)h/\gamma\rceil$. The function $\ell$ is
nondecreasing, so
$$
 \mathbb E|S_M|=\mathbb E\ell(M)
   \le\mathbb E\ell(n)+\mathbb E[\ell(M);\,M>n]
   \le\mathbb E|S_n|+\bigl(\mathbb E\ell(M)^2\,\Pr(M>n)\bigr)^{1/2} .
$$
By L14664 (a) and (b), $M\le\chi$, $\mathbb EM\le C(1+h)$ and
$\Pr(M>n)\le C_\delta/h$. By (9) there,
$\mathbb E\ell(M)^2\le4\mathbb EM$. So the last term is at most
$C_\delta$. By (10) there,
$$
 \mathbb E|S_n|\le\sqrt{2(n+1)/\pi}
     \le\sqrt{\frac{2(1+\delta)h}{\gamma\pi}}+C .
$$
Finally $L(0,q)\le\mathbb E|S_M|+C$ by L14664 (b). Choose $\delta$
with $\sqrt{1+\delta}\le1+\epsilon$. This proves (4).

In the comparison chain the expected binary logarithm of the
multiplier is $-\gamma$. The tail bound of L14664 (a) accounts
for the additive term and the fixed collapse threshold $5$.

## 3. The power of two

Let $k=2^vq$ with $q$ odd, and let $B$ be binomial with parameters
$v$ and $1/2$. By (1) and (4), with
$h_B=\log_2|q|+B\log_23$,
$$
 L(0,k)=\mathbb EL(0,3^Bq)
   \le(1+\epsilon)\sqrt{\frac2{\gamma\pi}}\;\mathbb E\sqrt{h_B}
       +C_\epsilon
   \le(1+\epsilon)\sqrt{\frac{2\,\mathbb Eh_B}{\gamma\pi}}+C_\epsilon ,
$$
because the square root is concave. Since
$\tfrac12\log_23=1-\gamma$,
$$
 \mathbb Eh_B=\log_2|q|+(1-\gamma)v
    =\log_2|k|-v+(1-\gamma)v=\log_2|k|-\gamma v=H(k) .
$$
The first expression shows $H(k)\ge0$. This proves (b).

## 4. An interval inside a ball

Given $0<\epsilon<1$ choose $\epsilon'>0$ with
$(1+\epsilon')\sqrt{1-\epsilon}<1$. If
$0<|k|\le2^{(1-\epsilon)\gamma\pi\rho^2/2}$, then
$H(k)\le\log_2|k|\le(1-\epsilon)\gamma\pi\rho^2/2$, and (b) gives
$$
 L(0,k)\le(1+\epsilon')\sqrt{1-\epsilon}\;\rho+C_{\epsilon'} .
$$
This is at most $\rho$ for all $\rho$ above some $\rho_\epsilon$,
which proves (c).
