---
name: theory/models_computation/tao_power_rate/L14621_three_sites_under_the_subspace_theorem_alone/_proof
desc: |
  The cube sum in (U) is the number of cubes times the cube
  average of L14164. Estimate (S) is the normal averaging of
  rows in the manuscript at mean zero, after the floor at
  nonpositive arguments is accounted for.
tags: []
sources: []
created: 2026-12-24T10:59:04Z
updated: 2026-12-24T10:59:04Z
---

# theory/models_computation/tao_power_rate/L14621_three_sites_under_the_subspace_theorem_alone/_proof

***

This is the proof of [L14621](_index.md). Use the notation of the card.
Part 3 is the statement of
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]],
whose proof assumes the Subspace Theorem and the estimates (S) and (U)
for each fixed label $D$. Once parts 1 and 2 are proved, part 3 follows.

## 1. The indicator is a mark of known mean

Write $g_D=\mathbf 1_{\{C=D\}}$ on positive integers and $g_D(n)=0$ for
$n\le0$. The starts $n$ and $Tn$ meet, since $T^1n=T^0(Tn)$, so
$C(Tn)=C(n)$ for every $n\ge1$. Thus $\{C=D\}$ is an invariant set and
$g_D$ is a mark with no defects: a bounded real function with
$g_D(Tn)=g_D(n)$ for all $n\ge1$. The map of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
sends odd $n$ to $(3n+1)/2$, which equals $3m+2$ for $n=2m+1$, so it is
the same $T$. By L13778(b) every invariant set has a natural density.
Hence
$$
 \lim_{X\to\infty}\frac1X\sum_{1\le n\le X}g_D(n)=\mu(D),
$$
and $f_D=g_D-\mu(D)$ on positive integers is a mark of natural mean zero.

## 2. Estimate (U)

Fix real $L\ge1$. The function $D_L=f_D\mathbf 1_{[1,L]}$ vanishes off
the integers of $[1,L]$. A term of the sum in (U) is therefore zero
unless every vertex $n+\omega\cdot h$, $\omega\in\{0,1\}^3$, lies in
$[1,L]$. Write $x_A=n+\sum_{i\in A}h_i$ for $A\subseteq\{1,2,3\}$, so
that $x_A=n+\omega\cdot h$ when $\omega$ is the indicator of $A$. Let
$\mathcal T_L$ be the set of integer tuples $(n,h_1,h_2,h_3)$ with
every $x_A\in[1,L]$. This is the sample space of
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
at $s=3$ and $N=L$. On $\mathcal T_L$ each factor equals $f_D(x_A)$, so
$$
 \sum_{n\in\mathbb Z,\ h\in\mathbb Z^3}
   \prod_{\omega}D_L(n+\omega\cdot h)
 =|\mathcal T_L|\;\mathbb E_{\mathcal T_L}\prod_{A}f_D(x_A).
$$
The map $(n,h)\mapsto(x_\varnothing,x_{\{1\}},x_{\{2\}},x_{\{3\}})$ is
injective, since $h_i=x_{\{i\}}-x_\varnothing$, and takes values in
$([1,L]\cap\mathbb Z)^4$. Hence $|\mathcal T_L|\le L^4$. By §1, $f_D$
satisfies the hypotheses of L14164, so the expectation tends to zero as
$L\to\infty$. The sum is $o(L^4)$, which is (U).

## 3. Estimate (S)

**The proposition.** `tracks_normal_averages` in
`paper/parts/p02_two_starts/several_tracks.tex` uses the rows
$F_b(u)=f(\lfloor2^bu\rfloor)$, $u\ge0$, of a mark $f$ extended by zero
at nonpositive integers. Let $\psi$ be a normal density of fixed mean
$\mu_0$ and variance $v_0>0$, and let $w(N,\delta)$ satisfy
$w/N\to\delta$ as $N\to\infty$ for each fixed $\delta>0$. The
proposition states
$$
 \lim_{\delta\downarrow0}\limsup_{N\to\infty}
 \left\|\int_{\mathbb R}\psi(z)F_{w+\theta\lfloor z\sqrt N\rfloor}\,dz
          -d(f)\right\|_{L^2}=0
$$
on every fixed bounded interval of positive arguments, $d(f)$ being the
natural mean of $f$.

**Matching the notation.** Take $f=g_D$, so $d(f)=\mu(D)$ by §1, and
$\mu_0=0$, $v_0=1/(4\gamma)$. The proposition's $N$ is the $w$ of (S)
and its $w$ is the $M$ of (S). Since $2^{\theta m}=3^m$,
$$
 \int_{\mathbb R}\psi(z)F_{M+\theta\lfloor z\sqrt w\rfloor}(u)\,dz
 =\mathbb E_Z\,g_D\bigl(\lfloor2^M3^{\lfloor Z\sqrt w\rfloor}u\rfloor\bigr).
$$

**Real heights.** The proposition takes $N$ through the integers. Let
$w_n\to\infty$ be real with $M_n=M(w_n,\delta)$, and pass to a
subsequence with strictly increasing $N_n=\lfloor w_n\rfloor$. Put
$Z_n'=Z\sqrt{w_n/N_n}$, so that
$\lfloor Z\sqrt{w_n}\rfloor=\lfloor Z_n'\sqrt{N_n}\rfloor$. The law of
$Z_n'$ is centered normal of variance $v_0w_n/N_n\to v_0$, so its
densities converge pointwise to $\psi$, and by Scheffé's lemma its total
variation distance $\tau_n$ from $\psi$ tends to zero. The integrand is
bounded by one in absolute value, so replacing $Z_n'$ by a variable of
density $\psi$ changes the $L^2(J)$ norm by at most $2\tau_n|J|^{1/2}$.
Define $w(N,\delta)=M_n$ at $N=N_n$ and $w(N,\delta)=\delta N$ at the
other integers. Then $w(N,\delta)/N\to\delta$, and the proposition
bounds the upper limit along the subsequence. Every sequence of real
heights has such a subsequence, so the upper limit over real $w$ obeys
the same bound.

**Centering.** For $u$ in a fixed compact $J\subset[u_0,u_1]$,
$0<u_0$, the argument $y=\lfloor2^M3^{\lfloor Z\sqrt w\rfloor}u\rfloor$
is a nonnegative integer. Both $g_D$ and $f_D$ vanish at $y=0$, and
$f_D=g_D-\mu(D)$ at $y\ge1$. Hence
$$
 \mathbb E_Zf_D(y)=\bigl(\mathbb E_Zg_D(y)-\mu(D)\bigr)
                    +\mu(D)\Pr_Z(y=0).
$$
The event $y=0$ requires $M+\theta\lfloor Z\sqrt w\rfloor+\log_2u<0$,
so $Z\sqrt w<1-(M+\log_2u_0)/\theta$. For large $w$ at fixed $\delta$,
$M\ge\delta w/2$, and the event forces
$Z<-\delta\sqrt w/(3\theta)$. Its probability tends to zero uniformly
on $J$. The first term tends to zero in $L^2(J)$ in the order of limits
of (S) by the proposition, so (S) holds.

## 4. Conclusion

By §§2 and 3, the estimates (S) and (U) of L14121 hold for every fixed
label $D$. The other inputs of the L14121 proof are the Subspace
Theorem, assumed here, and the filed claims L13744, L13778 and L14102.
So the statement of L14121 holds under the Subspace Theorem alone, which
is part 3.

Neither section used more about $g_D$ than §1 records. Section 3 applies
to every fixed mark centered at its natural mean, and §2 to every fixed
mark of mean zero.
