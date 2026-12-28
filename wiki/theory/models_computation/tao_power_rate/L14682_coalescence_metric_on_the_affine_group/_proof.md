---
name: theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_proof
desc: |
  A bounded number of fair steps makes the intercept an
  integer, so the one-step relations define the constant at
  each state as a finite mean of integral ones. The failure
  probabilities and the mean gaps obey the same relations at
  every date, which gives the tail and the lower bounds.
tags: []
sources: []
created: 2026-12-24T10:28:28Z
updated: 2026-12-24T10:28:28Z
---

# theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]].
The proof uses
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
at integral intercepts: its clauses (c), (d) and (e). From
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
it takes the metric $d$ on $G$ as the limit of the mean absolute
difference of adjusted counts, with its symmetry and its right
invariance. Below, a function $L$ is first defined at every state by a
finite sum, in (3). Section 5 shows that $L(a,I)$ is the limit of the
mean of $|D_m|$, and Section 3 concludes that it is
$d(\mathrm{id},(a,I))$, the $L$ of the statement.

**The group.** The composition of $x\mapsto3^cx+r$ after
$x\mapsto3^{c'}x+r'$ is $x\mapsto3^{c+c'}x+3^cr'+r$, and the inverse of
$(c,r)$ is $(-c,-3^{-c}r)$. So $G$ is a group and $\deg$ is a
homomorphism. Let $s=(0,1)$ and $t=(1,0)$. Then
$t^{-j}s^kt^j=(0,3^{-j}k)$, and $(c,r)=(0,r)\circ t^c$, so $s$ and $t$
generate $G$. Each $\alpha\in G$ is a bijection of $\mathbb Z_2$,
because $3$ is a unit there. It maps residue classes modulo $2^n$ onto
residue classes modulo $2^n$ and so preserves Haar measure.

**States.** A *state* is a pair $(a,I)$ with an integer $a\ge0$ and
$I\in\mathbb Z[1/3]$. It is *integral* if $I\in\mathbb Z$. For a state
$z\ne(0,0)$ let $z_0,z_1$ be its two successors in the one-step
relations:
$$
\begin{array}{c|cc}
 & z_0 & z_1\\ \hline
 I\text{ even} & (a,\ I/2) & (a,\ (3I+1-3^a)/2)\\
 I\text{ odd},\ a\ge1 & (a+1,\ (3I+1)/2) & (a-1,\ (I-3^{a-1})/2)\\
 I\text{ odd},\ a=0 & (1,\ (3I+1)/2) & (1,\ (1-3I)/2)
\end{array}                                                      \tag{2}
$$
The numerators are even, so the successors are states. Successors of
integral states are integral.

## 1. Clearing the denominator

Let $(a,I)$ be a state that is not integral and let $3^b$, $b\ge1$, be
the denominator of $I$. In (2) the entries that contain $3I$ have a
denominator dividing $3^{b-1}$. So only two kinds of step can keep the
denominator $3^b$: the step to $z_0$ at even $I$, and the step to $z_1$
at odd $I$ with $a\ge1$. Both do keep it, since $1/2$ and $3^{a-1}/2$
have no factor three in the denominator. Hence at most one of the two
successors keeps the denominator.

Follow from $(a,I)$ the steps that keep it. This is one path. At even
$I$ the step halves $I$, which is not zero, so after $\nu_2(I)$ such
steps the intercept is odd. At odd $I$ the step lowers $a$ by one, and
none is available at $a=0$. So the path has finitely many steps, and
there are finitely many ways to reach the first step that lowers the
denominator. By induction on $b$, the tree of successors of $(a,I)$,
stopped at the first integral state, is finite. Let $N(a,I)$ be its
depth, with $N=0$ at integral states.

The stopped tree is binary. Give a leaf at depth $l$ the weight
$2^{-l}$. The weights have sum one. Let the leaves be the integral
states $(a_i,I_i)$ at depths $l_i$. No state inside the stopped tree is
$(0,0)$, since $(0,0)$ is integral.

**Proof of (a).** Define
$$
 L(a,I)=\sum_i2^{-l_i}L(a_i,I_i).                                 \tag{3}
$$
At integral $I$ this is the given value. At a state that is not
integral the leaves are those of the two successors, one step deeper,
so (3) satisfies the one-step relation there. Conversely let $L'$ equal
$L$ at integral states and satisfy the relations at the others. If
$N(a,I)\ge1$ both successors have smaller $N$, so induction on $N$
gives $L'=L$. For $(0,1/3)$ the intercept is odd and the successors are
$(1,1)$ and $(1,0)$, both integral.

By L14558 (e) the relations hold at every integral state other than
$(0,0)$ too. So they hold at every state other than $(0,0)$.

## 2. Agreement of two maps

For $\alpha\in G$ and $u\in\mathbb Z_2$ call
$\deg\alpha+J_j(\alpha(u))$ the adjusted count at date $j$. Let
$A_j(\alpha,\beta)$ be the set of $u$ at which the sites
$T^j\alpha(u)$ and $T^j\beta(u)$ are equal and the adjusted counts are
equal.

**Persistence.** $A_j(\alpha,\beta)\subseteq A_{j+1}(\alpha,\beta)$,
because equal sites have equal parities and equal images. So
$\sigma_{\alpha,\beta}(u)\le m$ exactly when $u\in A_m(\alpha,\beta)$.

**Lifts.** Membership in $A_j(\alpha,\beta)$ depends only on $u$ modulo
$2^j$. Replace $u$ by $u+2^jh$ with $h\in\mathbb Z_2$. Then $\alpha(u)$
changes by $3^{\deg\alpha}2^jh$, and $3^{\deg\alpha}$ is a unit. So the
first $j$ parities do not change, and at date $j$ the site has changed
by $3^{\deg\alpha+J_j(\alpha(u))}h$. The same holds for $\beta$. At
equal adjusted counts the two changes are equal, so equality of the
sites is kept or lost together.

In particular, for $\alpha,\beta\in M$ and Haar $u$ the probability
$\Pr(\sigma_{\alpha,\beta}>m)$ is the one of L14558, where $u$ is
uniform modulo $2^m$.

**One step.** For a state $z=(a,I)$ let $u$ have Haar law, put
$v=3^au+I$ and $D_j=a+J_j(v)-J_j(u)$, and let
$$
 p_m(z)=\Pr(\sigma_{\mathrm{id},(a,I)}>m),\qquad
 g_m(z)=\mathbb E|D_m| .
$$
Then $p_m(0,0)=g_m(0,0)=0$ and $g_0(a,I)=a$. For $z\ne(0,0)$ and
$m\ge1$,
$$
 p_m(z)=\tfrac12p_{m-1}(z_0)+\tfrac12p_{m-1}(z_1),\qquad
 g_m(z)=\tfrac12g_{m-1}(z_0)+\tfrac12g_{m-1}(z_1).               \tag{4}
$$
To see this write $u=2w+e$ with $e\in\{0,1\}$ fair and $w$ independent
with Haar law.

* $I$ even, $e=0$: both sites are even, $T(u)=w=:y$ and
  $T(v)=3^ay+I/2$.
* $I$ even, $e=1$: both are odd, $T(u)=3w+2=:y$ and
  $T(v)=3^ay+(3I+1-3^a)/2$.
* $I$ odd, $e=0$: only $v$ is odd, $T(u)=w=:y$ and
  $T(v)=3^{a+1}y+(3I+1)/2$.
* $I$ odd, $e=1$, $a\ge1$: only $u$ is odd, $T(u)=3w+2=:y$ and
  $T(v)=3^{a-1}y+(I-3^{a-1})/2$.
* $I$ odd, $e=1$, $a=0$: only $u$ is odd, $T(v)=w+(1+I)/2=:y$ and
  $T(u)=3w+2=3y+(1-3I)/2$.

For each value of $e$ the point $y$ has Haar law. The two sites after
the step are $y$ and $3^{a'}y+I'$, where $(a',I')$ is $z_e$ in (2). The
new difference of adjusted counts at date $m-1$ is $D_m$ in the first
four cases. In the last case the two paths have changed places and it
is $-D_m$. The pair $z\ne(0,0)$ has not coalesced at date zero: if
$a\ge1$ the adjusted counts differ, and if $a=0$ the sites differ. So
the original pair has not coalesced by date $m$ exactly when the new
one has not coalesced by date $m-1$. This proves (4).

## 3. The tail

Let $z=(a,I)\ne(0,0)$ and $m\ge N(z)$. Iterate the first relation of
(4) along the stopped tree of Section 1:
$$
 p_m(z)=\sum_i2^{-l_i}\,p_{m-l_i}(a_i,I_i).
$$
At an integral state other than $(0,0)$, L14558 (c) gives
$\sqrt j\,p_j\to2L/\sqrt\pi$. At $(0,0)$ both sides are zero. The sum is
finite and $\sqrt m/\sqrt{m-l_i}\to1$, so by (3)
$$
 \sqrt m\,p_m(z)\longrightarrow2L(z)/\sqrt\pi .                   \tag{5}
$$

Now let $\alpha,\beta\in G$ with $\deg\alpha\le\deg\beta$ and
$\delta=\beta\alpha^{-1}$. Then $\delta$ has degree at least zero, so
it is a state. Put $w=\alpha(u)$, which has Haar law. Then
$\beta(u)=\delta(w)$, and the difference of the adjusted counts of
$\beta$ and $\alpha$ at $u$ is $\deg\delta+J_j(\delta(w))-J_j(w)$.
Hence
$$
 \Pr(\sigma_{\alpha,\beta}>m)=p_m(\beta\alpha^{-1}).              \tag{6}
$$

**The metric of L14563.** The same change of variable gives, at every
date $m$,
$$
 \mathbb E\,\bigl|\deg\alpha+J_m(\alpha(u))-\deg\beta-J_m(\beta(u))\bigr|
   =g_m(\beta\alpha^{-1}).
$$
By Section 5, $g_m(z)\to L(z)$ at every state $z$. The left side tends
to $d(\alpha,\beta)$, by the definition of $d$ in L14563. So
$$
 d(\alpha,\beta)=L(\beta\alpha^{-1})\qquad(\deg\alpha\le\deg\beta), \tag{7}
$$
and $L(a,I)=d(\mathrm{id},(a,I))$: the function defined by (3) is the
$L$ of the statement. With (5) and (6) this proves (c) when
$\deg\alpha\le\deg\beta$, and both $\sigma_{\alpha,\beta}$ and $d$ are
symmetric in $\alpha,\beta$. For
$\alpha=(a,I)$, $\beta=(b,K)$ in $M$ with $a\le b$ the quotient
$\beta\alpha^{-1}$ is $(b-a,\ K-3^{b-a}I)$, the pair in the definition
of the metric of L14558, and it is integral. So $d$ equals that metric
on $M$.

## 4. Uniqueness

**Uniqueness in (b).** Let $F$ be symmetric and right-invariant, equal
to the metric of L14558 on $M$, and put $L'(a,I)=F(\mathrm{id},(a,I))$
at every state. For integral $I$ both maps lie in $M$ and $L'(a,I)=
L(a,I)$. By hypothesis $L'$ satisfies the one-step relations at the
other states. So $L'=L$ by (a). For $\deg\alpha\le\deg\beta$ right
invariance gives
$F(\alpha,\beta)=F(\mathrm{id},\beta\alpha^{-1})=L(\beta\alpha^{-1})$.
With symmetry and (7), $F=d$. This proves (b).

## 5. The lower bounds and the mean gap

**Degree.** By (2) the mean of the degrees of $z_0$ and $z_1$ is $a$,
except that it is $1$ at $a=0$ and odd $I$. So it is at least $a$. This
says $g_1(z)\ge g_0(z)$ for every state, also at $(0,0)$ where both are
zero. If $g_{m}\ge g_{m-1}$ at every state, then (4) gives
$g_{m+1}\ge g_m$. So $g_m(z)$ is nondecreasing in $m$.

For $m\ge N(z)$ iterate the second relation of (4) along the stopped
tree. By L14558 (d) the means at integral states tend to $L$, so with
(3)
$$
 g_m(z)=\sum_i2^{-l_i}g_{m-l_i}(a_i,I_i)\longrightarrow L(z).
$$
Hence $L(a,I)\ge g_0(a,I)=a$.

**Degree zero.** Let $I\ne0$. If $I$ is odd, $L(0,I)$ is the mean of two
values at states of degree one, so it is at least one. If $I$ is even
the two successors of $(0,I)$ are $(0,I/2)$ and $(0,3I/2)$. Their
intercepts are not zero and have a smaller power of two. Induction on
$\nu_2(I)$ gives $L(0,I)\ge1$.

For $\alpha\ne\beta$ with $\deg\alpha\le\deg\beta$ the state
$\beta\alpha^{-1}$ is not $(0,0)$ and has degree
$\deg\beta-\deg\alpha$. So
$d(\alpha,\beta)=L(\beta\alpha^{-1})\ge\max(1,|\deg\alpha-\deg\beta|)$,
and by symmetry the same holds when $\deg\alpha>\deg\beta$. With the
monotone means above this proves (d).
