---
name: theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/_proof
desc: |
  Split the count through 2X+1 by parity. A start n that is
  separated from 2n+1 by an invariant set never coalesces with
  3n+2, and the number of such starts is known. The product law
  of the two components gives the cancellation.
tags: []
sources: []
created: 2026-12-24T10:46:02Z
updated: 2026-12-24T10:46:02Z
---

# theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/_index|L14674]].
The proof uses
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (f)]]
for one pair of maps and, in Section 3,
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311 (3)]]
for the same pair.

## 1. The identity

Let $n\in B$ if and only if $2n\in B$. The even members of $B$
through $2X+1$ are the numbers $2n$ with $1\le n\le X$ and
$n\in B$. There are $B(X)$ of them. The odd members are the numbers
$2n+1\in B$ with $0\le n\le X$. Hence
$$
 \begin{aligned}
 B(2X+1)-2B(X)-[1\in B]
  &=\#\{1\le n\le X:2n+1\in B\}-\#\{1\le n\le X:n\in B\}\\
  &=\mathrm{Up}(X)-\mathrm{Lo}(X),
 \end{aligned}
$$
since the $n$ with both $n$ and $2n+1$ in $B$ cancel. This proves
(a).

## 2. The bound

Let $B$ be invariant. Since $T(2n)=n$, the hypothesis of (a) holds.
Let $W(X)$ be the number of $1\le n\le X$ for which there is no
date $j\ge0$ with
$$
 T^jn=T^j(3n+2)\quad\text{and}\quad J_j(n)=1+J_j(3n+2),
$$
where $J_j(x)$ counts the odd inputs $T^ix$ for $0\le i<j$. This is
the count of L14558 (f) for the maps $\alpha(x)=x$ and
$\beta(x)=3x+2$. Their distance is $d(\alpha,\beta)=L(1,2)$ by the
definition in L14558. So
$$
 W(X)=\bigl(2L(1,2)\sqrt{\gamma/\pi}+o(1)\bigr)
        \frac{X}{\sqrt{\log_2X}} .                               \tag{1}
$$

Let $n$ be counted in $\mathrm{Lo}(X)$ or $\mathrm{Up}(X)$. Then
exactly one of $n$ and $2n+1$ is in $B$. As $T(2n+1)=3n+2$, exactly
one of $n$ and $3n+2$ is in $B$. If $T^jn=T^j(3n+2)$ for some $j$,
then by invariance both or neither would be in $B$. So $n$ is
counted in $W(X)$. No $n$ is counted in both $\mathrm{Lo}$ and
$\mathrm{Up}$. With (a),
$$
 |B(2X+1)-2B(X)|\le1+\mathrm{Lo}(X)+\mathrm{Up}(X)\le1+W(X).    \tag{2}
$$
The right side does not depend on $B$, and $1=o(X/\sqrt{\log X})$.
By (1) this proves (b).

## 3. The cancellation

Assume the finite-place rational Subspace Theorem. Let $C(x)$ be
the component of $x$, where $x,y$ are in one component if
$T^ix=T^jy$ for some $i,j\ge0$. An invariant set $B$ is a union of
components. Let $\mathcal B$ be the set of these components, so that
$x\in B$ if and only if $C(x)\in\mathcal B$. Let $\mu$ be the law on
components in L14311.

Let $u$ be uniform on $1,\ldots,X$ and $v=3u+2$. The time $\tau$ of
L14311 for $(a,I)=(1,2)$ is infinite exactly when $u$ is counted in
$W(X)$. For large $X$, $W(X)>0$ by (1). Let $Q_X$ be the law
of $(C(u),C(v))$ given $\tau=\infty$, and let $\delta(X)$ be its
total variation distance from $\mu\otimes\mu$, the supremum over
events of the difference of the probabilities. By L14311 (3),
$\delta(X)\to0$, and $\delta(X)$ does not depend on $B$.

By Section 2 every $u$ counted in $\mathrm{Lo}(X)$ has
$\tau=\infty$, and it is characterized by $C(u)\in\mathcal B$ and
$C(v)\notin\mathcal B$, since $2u+1$ and $v$ are in one component.
The same holds for $\mathrm{Up}(X)$ with the two conditions
exchanged. Hence
$$
 \mathrm{Lo}(X)=W(X)\,Q_X(\mathcal B\times\mathcal B^c),\qquad
 \mathrm{Up}(X)=W(X)\,Q_X(\mathcal B^c\times\mathcal B).
$$
Under $\mu\otimes\mu$ both events have probability
$\mu(\mathcal B)(1-\mu(\mathcal B))$. So
$|\mathrm{Up}(X)-\mathrm{Lo}(X)|\le2\,\delta(X)\,W(X)$, and by (a)
$$
 |B(2X+1)-2B(X)|\le1+2\,\delta(X)\,W(X)
     =o\bigl(X/\sqrt{\log X}\bigr)
$$
uniformly in $B$. This proves (c). $\square$
