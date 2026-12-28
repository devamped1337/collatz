---
name: theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_proof
desc: |
  Replace the L328 separation in the proof of L10772 by
  Corollary 6.2 of L13505 or by L14700, at either sign. For two
  drops at floor one, L328 bounds the period, the quadratic form
  excludes each depth up to 999, and L328 alone does the rest.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T04:14:58Z
---

# theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_proof

***

Use the notation of
[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_index|L14704]]
and of the
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_proof|proof of L10772]],
whose equations (1) to (10) are cited by number. Put $B=Q-A$,
$y_i=Bm_i+s$, $N=\sum_iK_i$ and $\Lambda=N\ln2-dt\ln3$. That proof
shows, without any approximation bound: $R\ge1$; the run starts
$b_j$, one for each of the $R$ letters above $h$, satisfy
$y_{b_j}\ge A^{r_j}$; by (5), $0<\Lambda<\sum_j1/(Bm_{b_j})$ for
$s=1$; by (6), $0<-\Lambda<\sum_j1/y_{b_j}$ for $s=-1$; and by (8),
if some run start has $\log_2y_{b_j}<M$, then
$t<(M/h)\sum_{j<R}\rho^j$.

## 1. Clause (a)

*The separation.* If $dt\le2^{8192}$, Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
applied to $N/(dt)$ (it holds for every integer numerator, reduced
or not, and at either sign), gives $|\theta-N/(dt)|>1/(8230(dt)^2)$,
so
$$
 |\Lambda|=dt\ln2\,\Bigl|\frac N{dt}-\theta\Bigr|>\frac{\ln2}{8230\,dt}.
$$
For every $d$ and $t$,
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] (b)
gives $|\Lambda|>2^{-53}(dt)^{-25/6}$. In both cases
$|\Lambda|>R/(C(dt)^\alpha)$ with the stated $C$ and $\alpha$.

*Toll $+1$.* By (5) some run start has
$Bm_{b_j}<R/|\Lambda|<C(dt)^\alpha$. Since $m_{b_j}\ge1$,
$Q-A<C(dt)^\alpha$, and $y_{b_j}=Bm_{b_j}+1<1+C(dt)^\alpha$, so
$\log_2y_{b_j}<M(t)$.

*Toll $-1$.* By (6) some run start has
$y_{b_j}<R/|\Lambda|<C(dt)^\alpha$. Since $y_{b_j}=Bm_{b_j}-1\ge B-1$,
$Q-A-1<C(dt)^\alpha$, and $\log_2y_{b_j}<M(t)$.

In both cases (8) gives $t<(M(t)/h)\sum_{j<R}\rho^j$. ∎

## 2. A period ceiling

Let $h=1$. Then $A=2$, $\rho=d\theta$ and
$Q-A-[s=-1]\ge3^d-3$ at either sign. For $R\in\{1,2\}$ put
$S=1+d\theta$ and let $(C_2,\alpha)$ be the constants for $R=2$.
For $R=1$ the constant $C$ is half as large and the sum is $1$, so
in both cases
$$
 t<S\,M_2(t),\qquad 3^d-3<C_2(dt)^\alpha,\qquad
 M_2(t)=\log_2\bigl(1+C_2(dt)^\alpha\bigr). \tag{1}
$$

**Lemma.** Let $T\ge1$ with $dT\ge3$, and suppose that
$2^L>1+C_+(dT)^\alpha$ for an integer $L\le T/S_+$, where
$C_2\ge1$, $C_+\ge C_2$ and $S_+\ge S$. Then (1) forces $t<T$.

*Proof.* $M_2(T)<L\le T/S_+\le T/S$. For $t\ge T$, $M_2(t)\ge
\alpha\log_2(dT)\ge\alpha\log_23>\alpha/\ln2$, while
$tM_2'(t)=\alpha C_2(dt)^\alpha/((1+C_2(dt)^\alpha)\ln2)<\alpha/\ln2$.
So $M_2(t)/t$ decreases on $[T,\infty)$, and for $t\ge T$,
$SM_2(t)\le SM_2(T)t/T<t$, against (1). ∎

The evidence uses $S_+=1+317d/200$, from $3^{200}<2^{317}$, and
$C_+$ with $693/1000$ in place of $\ln2$, from
$\ln2>2(1/3+1/81+1/1215)>693/1000$.

## 3. Clause (b) for 18 <= d <= 999

Fix $d$ with $18\le d\le999$.

*Under L328.* L10772, with
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], gives
(1) with $C_2=720/\ln2$ and $\alpha=133/10$. **Certificate.** For
each such $d$ there is a $T_1(d)$ satisfying the Lemma for these
constants, with $dT_1(d)\le2^{8192}$; the power $133/10$ is compared
through tenth powers. So $t<T_1(d)$ and $dt\le2^{8192}$.

*Under Corollary 6.2.* Then clause (a) gives (1) with
$C_2=16460/\ln2$ and $\alpha=1$. **Certificate.** For each such $d$
there is a $T_2(d)$ satisfying the Lemma for these constants, with
$3^d-3\ge(16460\cdot1000/693)\,dT_2(d)$. So $t<T_2(d)$ and
$$
 3^d-3<C_2dt<\frac{16460\cdot1000}{693}dT_2(d)\le3^d-3,
$$
a contradiction.

## 4. Clause (b) for d >= 1000

Use (1) under L328, with $C_2=720/\ln2<1039$ and $\alpha=133/10$.

*The period.* Take $T=d^2$. Since
$C_2+1<2^{10.03}$ and $d^{39.9}\ge1$,
$$
 M_2(d^2)=\log_2(1+C_2d^{39.9})<10.03+39.9\log_2d .
$$
For $d\ge1000$, $S\le1+317d/200\le1.6d$, and
$d>16.05+63.84\log_2d$: this holds at $d=1000$ since
$2^{983.95}>1000^{63.84}$, and $d-63.84\log_2d$ increases for
$d>63.84/\ln2$. As $16.05\ge1.6\cdot10.03$ and $63.84=1.6\cdot39.9$,
$$
 SM_2(d^2)<1.6d(10.03+39.9\log_2d)\le d(16.05+63.84\log_2d)<d^2 .
$$
The monotonicity argument of the Lemma (with $dT\ge3$) then gives
$t<d^2$.

*The depth.* By (1), $3^d-3<C_2(dt)^{133/10}<1039d^{39.9}$. But
$(3^{1000}-3)^{10}>1039^{10}\cdot1000^{399}$, and for $d\ge1000$,
$3^d-3\ge3^{d-1000}(3^{1000}-3)$ while
$(d/1000)^{39.9}\le e^{39.9(d-1000)/1000}\le3^{d-1000}$, since
$39.9/1000<\ln3$. So $3^d-3>1039d^{39.9}$, a contradiction. ∎

## 5. Remarks

The order of the two steps for $d\le999$ matters: Corollary 6.2
needs $dt\le2^{8192}$, which only the L328 period bound supplies
before the cycle is excluded. L14700 is not needed for (b).
At $d=17$ the quadratic period ceiling with the constant $8230$
is too large for the comparison with $3^{17}-3$. Under L328
alone the same computation excludes $d=213$ but not $d=212$, which
is the cutoff of L10772.
