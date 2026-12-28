---
name: theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof
desc: |
  Compare true columns with weighted inverse levels. The slow
  shift selects multiples of three. A geometric bound on the
  even-edge error recovers the true columns from unit row bounds.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_index|L15475]].
Section 2 uses the maximum in
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]].
Sections 3–5 and [[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/shifts|the block decomposition]]
prove the similarity criterion. The
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/components|reducing subspace argument]]
is independent of the criterion.

## 1. Squared column norms

Use the indices $x\ge1$ or $x\ge3$, restricted to a nonempty
union $E$ of components as on the card. Write $U$ for the
indices prime to three and $M$ for the remaining indices.
All preimages of a retained target are retained. In particular
if $y\ge3$ and $y\equiv2\bmod3$, then $y\ge5$ and
$(2y-1)/3\ge3$. Each component contains a unit. Starting at a
multiple of three, halve to its odd part and take the next step.
Starting at a unit $u$, all $2^k u$ belong to the component.
They reach every unit class modulo $3^n$ arbitrarily far out,
since $4$ has order $3^{n-1}$ modulo $3^n$ by successive cubing
and two interchanges the two unit classes modulo three.

Put
$$
 t=3^{-\alpha},\quad r^2=2^\alpha,\quad
 p=\frac{t}{3+t},\quad q=1-p,\quad
 R^2=r^2/q,\qquad D^2=\max(R^2,r^2t).
$$
All radii are positive. In the orthonormal monomials
$e_x=(x+1)^{\alpha/2}z^x$ put $B=P^*/R$. Then
$$
 (B f)(x)=R^{-1}\left(\frac{x+1}{Tx+1}\right)^{\alpha/2} f(Tx)
$$
with $f=0$ outside $E$. This is bounded since the ratio lies in
$[2/3,2]$ and each target has at most two preimages. The columns
of $B^n$ have disjoint supports for each $n$. The operator of
their one-step squared weights is
$$
\begin{aligned}
 A'_\alpha g(y)
 &=R^{-2}\sum_{Tx=y}\left(\frac{x+1}{y+1}\right)^\alpha g(x)\\
 &=q\left(1-\frac1{2(y+1)}\right)^\alpha g(2y)
      +3p\mathbf1_{y\equiv2\bmod3}\,g((2y-1)/3).
\end{aligned}                                                   \tag{1}
$$
The odd term is included only in the indicated class. Write
$A_p$ for the same formula with the even parenthesis replaced
by one. Define
$$
       C_n(y)=(A'_\alpha)^n1(y),\qquad U_n(y)=A_p^n1(y).
$$
Thus $\|B^n e_y\|^2=C_n(y)$ and $\|B^n\|^2=\sup_{y\in E} C_n(y)$.
The uncorrected rows $U_n$ are defined on all of $\mathbb Z_3$
and depend only on the target modulo $3^n$ by the inverse rule.
On positive targets,
$$
       U_n(y)=q^n\sum_{T^n x=y}t^{J_n(x)},
$$
where $J_n$ counts odd departures. On multiples of three the
sum is one, a contribution present at every target.

## 2. Radius at every real exponent

For fixed $n$, take $y$ arbitrarily large in any fixed unit class
modulo $3^n$ within $E$. The admitted inverse words stay fixed,
and each site of each such word tends to infinity by its affine
formula. Therefore
$$
 C_n(y)-U_n(y)\longrightarrow0,\qquad
 \sup_{y\in E} C_n(y)\ge K_n:=\max_{\mathbb Z_3}U_n.           \tag{2}
$$
For $\alpha\ge0$ equality holds since each even correction is
at most one. The maximum assertion in L14177 applied at this $t>0$ gives
$$
               K_n^{1/n}\longrightarrow
          q\max(1+t/3,t)=\max(1,3p)=D^2/R^2.                 \tag{3}
$$

For $\alpha<0$ consider first a path ending at its first visit to
$y$ at time $m$. All its sites are distinct. For the targets $z$
of its even edges, the product of the unpowered parentheses in
(1) is at least
$$
             \prod_z\frac{z}{z+1}\ \ge\
             \prod_{j=1}^m\frac{j}{j+1}=\frac1{m+1}.
$$
Here the $z$ are distinct positive integers of either parity.
Consequently the corrected first-visit sum is at most
$(m+1)^{-\alpha}K_m$. To end again at $y$ after $k=n-m$
further steps requires $k=0$ or a whole number of laps at a
periodic $y$. The weight for these steps is $R^{-2k}$ by
the first line of (1) and telescoping. Hence
$$
             C_n(y)\le\sum_{m=0}^n
                   R^{-2(n-m)}(m+1)^{-\alpha}K_m.             \tag{4}
$$
We have $D>1$ for every $\alpha$. For $\alpha\ge0$ use
$R^2=2^\alpha(1+t/3)>1$, and for $\alpha<0$ use
$r^2t=(2/3)^\alpha>1$. Thus $R^{-2}<D^2/R^2$. By (3), for
each $a>D^2/R^2$ the summands in (4) are bounded by a constant
times $R^{-2(n-m)}a^m$. Summing geometrically and using (2)
gives the same rate (3) for $\sup_E C_n$ for both signs.
The spectral radius formula yields radius $D$ for $P$.

## 3. What similarity forces

Suppose $P$ is similar by a bounded invertible operator to a
backward unilateral shift times a scalar or to a sum of two
such operators, allowing arbitrary nonzero multiplicities.
The adjoint is then similar to the corresponding forward shifts
with conjugate scales. Their maximum scale in modulus is $D$.
The approximate eigenvalues of a forward shift times a scalar
of modulus $a$ form the circle $|\lambda|=a$. The reverse
triangle inequality gives the lower bound $|a-|\lambda||$
away from the circle. On it, strings with the requisite phase,
constant modulus on the first $n$ sites and zero elsewhere,
have relative error at most $a\sqrt{2/n}$. At $a=0$ the
conclusion is immediate.

On the subspace of indices $M$, $P^*$ sends a basis vector at
$y$ only to its double. Conjugation by the bounded invertible
diagonal with entries $(x/(x+1))^{\alpha/2}$ makes this weight
exactly $r$. The subspace is nonempty because any component has
targets $y\equiv5\bmod9$ and thus odd predecessors divisible by
three. Its doubling chains start at odd multiples of three.
The full adjoint therefore has approximate eigenvalues of
modulus $r$. Similarity preserves approximate eigenvalues since
the norms before and after the change are comparable. As $r<D$,
there must be two distinct scale moduli $D,r$.

Put $G=P^*/D$. Its stable subspace
$H_0=\{f:\|G^nf\|\to0\}$ corresponds to the slower summand.
Conjugating the direct sum estimates gives, for all $n$,
$$
 \|G^n\|\le C,\qquad
 \|G^n f\|\ge c\,\operatorname{dist}(f,H_0),\qquad
 \|G^n|_{H_0}\|\le C(r/D)^n.                                  \tag{5}
$$
Indeed the faster summand is an isometry, so the distance to
the slower one is preserved before conjugation.

No vector of $H_0$ has a nonzero unit coordinate. For a unit $y$
there are at least $\lfloor n/6\rfloor$ inverse paths of length
$n$ with a single odd step. Double $k$ times for $0\le k<n$
with $2^k y\equiv2\bmod9$, take the odd predecessor, and pad
with doublings. Exactly one $k$ in each six consecutive positions
works. Distinct choices give distinct sources by determinism.
For a run of $j$ doublings from $z$, the unpowered correction
is $(2^j z+1)/(2^j(z+1))\ge1/2$. The odd step has squared
weight $t(r/D)^2$ and there are at most two even runs. Hence
$$
 \|G^n e_y\|^2\ge
       \lfloor n/6\rfloor t\min(1,2^{-\alpha})^2(r/D)^{2n}.
$$
Disjoint column supports and (5) prove the assertion.
Every $e_y$ with $y\in U$ therefore has distance one from $H_0$.

Using (2) on each unit class for each $n$, we obtain
$$
            c^2\le (R/D)^{2n} U_n(y)\le C^2
            \qquad(y\in\mathbb Z_3^\times).                   \tag{6}
$$
If $p\ge1/3$, the operator $(R/D)^2A_p$ has odd coefficient one.
At $y=-1$ the odd branch returns to $-1$ while the even branch
visits the unit $-2$. Since $-2$ is a unit, (6) forces growth of
at least $(R/D)^2q c^2$ per step at $-1$, contradicting (6).
Thus $p<1/3$, $D=R$, and the required unit bounds hold for
$U_n$ itself. The same argument at $-1$ excludes these unscaled
bounds for $p\ge1/3$, since then the unscaled odd coefficient
is at least one.

## 4. Equivalence with the offset density

On $\mathbb Z_3$, $A_p$ sends a density to the density after a
random affine step $v\mapsto v/2$ or $v\mapsto(1+3v)/2$, with
probabilities $q,p$. In particular $U_n$ is the density of
$$
          \sum_{s_j\le n}3^{j-1}2^{-s_j}+3^J2^{-n}Z,
$$
where $s_j$ are the one positions of independent bits of bias
$p$, $J$ counts the ones through $n$, and $Z$ is independently
Haar distributed. Compose the affine maps with the first bit
outermost. Since $J\to\infty$ almost surely, the law converges
weakly to that of the infinite offset, supported on the units.
Two-sided unit bounds pass to every unit ball, since balls are
clopen. Finite unions and then monotone limits give comparison
with Haar on all Borel subsets of the units. This proves the
claimed density bounds.

Conversely a density $F$ with these bounds satisfies $A_p F=F$
almost everywhere by the first bit. The inequalities between
$F$ and positive constant multiples of the unit indicator hold
almost everywhere. They are preserved by $A_p$, which is positive
and preserves Haar integrals. Thus $A_p^n\mathbf1_{\mathbb Z_3^\times}$
is bounded above and below on the units almost everywhere,
uniformly in $n$. For the other trit class,
$$
       A_p\mathbf1_{3\mathbb Z_3}
         =q\mathbf1_{3\mathbb Z_3}+3p\mathbf1_{5+9\mathbb Z_3}.
$$
Iteration gives a uniform upper bound by the geometric series
in $q$, since the second indicator is supported on units.
Together these yield two-sided bounds on $U_n$ almost everywhere
on the units, hence everywhere there by local constancy.

## 5. Restoring the even-edge correction

Assume the two-sided unit bounds for $U_n$. They imply $p<1/3$
by Section 3. Thus $D=R$ and $\alpha>\log_3(2/3)$.
Choose $0<\delta\le1$ with $\beta=\alpha-\delta>\log_3(2/3)$,
and denote the radii at the two parameters by $R_\beta,R_\alpha$.
For $V_\delta(y)=(y+1)^{-\delta}$, (1) gives exactly
$$
 (A'_\alpha)^k V_\delta(y)=V_\delta(y)
       (R_\beta/R_\alpha)^{2k}(A'_\beta)^k1(y).
$$
The logarithmic derivative of $R_\alpha^2$ is $\ln2-p\ln3>0$
throughout the interval, so $R_\beta<R_\alpha$. Section 2 at
$\beta$ gives $k$th root limit one for the supremum of the last
factor. Hence the expression is at most $C\theta^k V_\delta(y)$
for some $\theta<1$.

Now $|(A'_\alpha-A_p)g|\le C_\alpha\|g\|_\infty V_\delta$
by the mean value theorem. All $U_n$ are uniformly bounded,
since $U_n=q^n$ on multiples of three. Write
$$
 C_n-U_n=\sum_{k=0}^{n-1}
       (A'_\alpha)^k(A'_\alpha-A_p)U_{n-1-k}.                  \tag{7}
$$
The terms are bounded by $C\theta^k V_\delta$. This gives
a uniform upper bound for $C_n$ and a positive lower bound
at sufficiently large units, both independent of $n$.
At each smaller unit force enough initial doublings to reach
the large range. The product for those finitely many steps is
positive. Taking the minimum also over the finitely many
shorter lengths proves a uniform positive lower bound on $U$.

Take a pointwise convergent subsequence of the Cesàro means
of $C_n$ on the countable set $E$. The limit $h$ is bounded,
positive with a uniform lower bound on $U$, and zero on $M$.
Indeed on $M$ the only inverse path consists of doublings,
so $C_n\le q^n\max(1,2^{-\alpha})$. Since (1) uses finitely
many values at each site, $A'_\alpha h=h$ by telescoping the
means. These are the inputs to
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/shifts|the proof of similarity]].

## 6. Convergence and the two sufficient ranges

If $U_n$ converges uniformly to a continuous $F$, each summand
in (7) converges uniformly for fixed $k$. The summable bound
gives uniform convergence $C_n\to h$, with
$$
    h=F+\sum_{k\ge0}(A'_\alpha)^k(A'_\alpha-A_p)F,\qquad
    |h(y)-F(y)|\le C_{\alpha,\delta}(y+1)^{-\delta}.
$$
Thus $\|P^n/R^n\|^2\to\sup_E h$. For $\alpha\ge0$ the supremum
is $\max_{\mathbb Z_3}F$ by the finite-level equality in (2).
For $\alpha<0$ the correction has the other sign.

For both specializations assume the rational Subspace Theorem at
infinity, two, and three. At $0<p<1/5$ apply
[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_index|L15474]] with one phase.
At $0<p<p_2$ apply
[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|L15476(a)]]
to the constant function one, on a compact interval inside that
range containing $p$. Both give a continuous limit with a positive
lower bound on the units. This gives the uniform lower bound
for $U_n$ at all large $n$, and $U_n\ge q^n$ handles finitely
many earlier levels. Only the wider sufficient range uses the
second input.
