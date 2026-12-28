---
name: theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/_proof
desc: |
  Apply the prefix argument to the even counts and transfer
  the resulting boundary by rational identities. A solution
  of a first-order algebraic differential equation must continue
  across some arc of its circle.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/_proof

***

The [claim](_index.md) uses
[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_index|the prefix lemma of L15478(b)]]
and the exact corrections of
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|L13563(a)]].

## 1. The series

Write $x_n$ for a nonrepeating positive shortcut orbit and $t_j$
for its even departure dates numbered from zero. Put
$E_n=\#\{j:t_j<n\}$, $l=\liminf E_n/n$, and $u=\limsup E_n/n$.
Let
$$
 G=\sum_{n\ge0}3^{E_n}z^n,\quad
 D=\sum_{j\ge0}3^{j+1}z^{t_j},\quad F=x_0+1+D/3,\quad
 W=\sum_{n\ge0}3^{E_n}(x_n+1)z^n.
$$
A jump of $3^{E_n}$ at $n=t_j$ is $2\cdot3^j$.
By L13563(a) the corresponding correction to twice the next
coefficient of $W$ relative to three times the current one is
$3^{j+1}$, and there is no correction at other steps. Thus
$$
 (1-z)G=1+(2/3)zD,\qquad (2-3z)W=2(x_0+1)+zD . \tag{1}
$$
Also
$$
 \log(x_n+1)=\log(x_0+1)+n\log(3/2)-E_n\log 3
             +\sum_{t_j<n}\log(1+1/(x_{t_j}+1)).
$$
Indeed $x_n+1$ is multiplied by $3/2$ on odd departures and by
$(1+1/(x_n+1))/2$ on even departures. Since $x_n\to\infty$ the
last sum is $o(n)$. Hence $u\le1-\log_3 2$ and the complex
convergence radius of $W$ is $2/3$.

## 2. At all places

The increments of $E_n$ cannot be eventually periodic. They would
make the branch prescription periodic on a tail, contrary to
[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_proof|the repeated-run bound in L15478, §2]].
In particular even times occur infinitely often. Now $0\le E_n\le n$,
so L15478(b) with $q=3$ and $J_n=E_n$ applies to $G$. Its convergence
and centered meromorphic radii are
$$
 R=3^{-u}\ge2/3\quad\text{over }\mathbb C,\qquad
 3^l\quad\text{at }3,\qquad 1\quad\text{at }p\ne3.
$$
The complex circle is a natural boundary. The transfer lemma used
in L15478(b) sees only ratios $1/3^u$ and $3/3^u$ after rescaling
to radius one. It never needs $l=u$.

The rational identities (1) give identical centered meromorphic
radii for all four series. Also $D$ and $F$ converge throughout
the same open discs as $G$, as is seen by solving the first
identity for $D$. Their complex circles are natural boundaries.
Indeed, any continuation through an arc would carry over to $G$
on a subarc avoiding the zeros of the denominators.

At $p\ne3$, the integer coefficients of $W$ give convergence on
the open unit disc, including cancellation of the apparent pole
at $2/3$ over $\mathbb Q_2$. At 3 the zero of $2-3z$ has norm 3,
above $3^l$. Hence all finite-prime convergence radii for $W$
equal its centered meromorphic radii. Over $\mathbb C$ the
meromorphic function $W$ has a simple pole at $2/3$ if $R>2/3$
by positivity in (1), and the outer circle $|z|=R$ admits no
meromorphic continuation through any arc, again by (1).

## 3. An implicit differential equation of order one

Let $f$ be holomorphic in $|z|<R$ with $0<R<\infty$ and natural
boundary $|z|=R$. We prove that no nonzero polynomial over
$\mathbb C$ satisfies
$$
 P(z,f(z),f'(z))=0. \tag{2}
$$
The algebraic case, with $P$ independent of its third argument,
is impossible. Taking an irreducible factor, away from the finitely
many zeros of its leading coefficient and discriminant in the
dependent variable, the roots form finitely many distinct local
holomorphic branches. On the connected part of a sufficiently small
disc inside the circle, $f$ agrees with one of these, giving
continuation.

For (2), take an irreducible factor vanishing identically along
the solution. We may now assume it has positive degree in its
last argument. Let $\Delta(z,w)$ be the product of its leading
coefficient and discriminant in that argument. This polynomial is
nonzero by separability over $\mathbb C(z,w)$. Exclude the finitely
many points $\zeta$ on the circle at which $\Delta(\zeta,w)$ vanishes
identically in $w$.

Suppose $f(z_i)\to w_0$ finite as $z_i\to\zeta$ from within the disc,
and $\Delta(\zeta,w_0)\ne0$. In a bidisc about $(\zeta,w_0)$ the
roots of $P(z,w,v)$ in $v$ are distinct holomorphic functions
$B_j(z,w)$. Near each late $z_i$, continuity separates the branches
and $f'=B_j(z,f)$ for one $j$. All these local solutions extend
to discs of the same positive radius about $z_i$. Indeed, on a
slightly smaller closed bidisc let $M$ and $L$ bound $|B_j|$ and
$|\partial_w B_j|$ for all $j$. The late initial pairs have a
common positive margin $\eta$ to both boundaries. Take $\rho<\eta$
with $\rho M<\eta$ and $\rho L<1$. On the closed disc of radius
$\rho$ about $z_i$ the integral operator
$$
 g(z)\longmapsto f(z_i)+\int_{z_i}^z B_j(t,g(t))\,dt
$$
is a contraction in the supremum norm on functions continuous
there, holomorphic inside, and within $\eta$ of $f(z_i)$. Its
fixed point agrees with $f$ locally by the same uniqueness on a
smaller disc. By connectedness of the intersection of the two
open discs it agrees throughout that intersection. This gives
continuation at $\zeta$ for $i$ large, a contradiction.

Thus at every remaining $\zeta$ the cluster set in the Riemann
sphere lies in the finite set consisting of infinity and the roots
of $\Delta(\zeta,w)$. It is connected, being the intersection of
nested nonempty compact connected sets, the closures of the images
of the intersections of the open disc with shrinking discs about
$\zeta$. It is a singleton. Therefore $f$ has a limit at each such
point.

If one limit is finite, $f$ is bounded in a small neighborhood on
the inside. On a smaller open arc all limits are finite, hence
$\Delta(z,f(z))$ extends continuously to that arc with value zero.
It must vanish identically, contradicting the algebraic case. If
all limits are infinite, apply the same argument to $1/f$ on a
neighborhood of an arc where $|f|>1$. The zero-boundary argument
in both cases follows by straightening the arc and extending by
zero across it. The continuous extension is holomorphic by Morera's
theorem, splitting triangles at the line and approaching it from
each side. It is zero on an open set.

Apply this conclusion to $G$. All the other series have the form
$f_1=A(z)G+B(z)$ with $A,B\in\mathbb C(z)$ and $A\ne0$.
The substitution
$$
 (G,G')\longmapsto(AG+B,\,AG'+A'G+B')
$$
is invertible over $\mathbb C(z)$, so a nontrivial polynomial
relation for $f_1,f_1'$ would give one for $G,G'$ after clearing
denominators. This argument works for germs at zero even if $W$
has an interior pole.
