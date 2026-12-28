---
name: theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/_proof
desc: |
  Specialize the auxiliary variables and bound the
  concentration of a resulting coefficient. Transfer
  the estimate to uniform draws from finite gap classes.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/_proof

***

The [claim](_index.md) follows by viewing the polynomial
as a random univariate polynomial in the gap offset. The
second input gives its coefficients positive entropy rate.

## 1. The polynomial estimate

Suppose the conclusion fails. By taking the constant
$c$ arbitrarily small and $n$ arbitrarily large, obtain
a sequence with the selected valuations $o(n)$, a target
of size at most $2^{sn+o(n)}$ and a hit of probability
$2^{-o(n)}$. Use
$$
             F(x,z)=\sum_{d=0}^D M_d(z)x^d
$$
and reduce all coefficients modulo $3^n$. Let $M$ be
the random vector $(M_d(Z))_{d=0}^D$.

By the restriction on the monomials involving $z$,
some $M_e$ has a nonconstant coefficient of valuation
$o(n)$. Subtracting any prescribed target leaves that
coefficient unchanged. Divide out the common power
of three and use (4) of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] at precision $n-o(n)$.
This bounds every atom of $M_e(Z)$ by $2^{-\beta n}$
for some fixed $\beta>0$ and all large $n$.
In particular this bounds every atom of the vector $M$.

Take the polynomial counting constant $c_0<1$ from
[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] with $\epsilon=\beta/2$, decreasing it if necessary.
By the restriction on the monomials involving $x$,
for some $d\ge1$ the polynomial $M_d$ has a coefficient
of valuation $o(n)$. Divide out this polynomial's
common power of three and apply (4) of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] at
precision $\lfloor c_0n\rfloor-o(n)$, subtracting
the exponent just removed. This gives
$$
             \Pr(v_3(M_d(Z))>c_0n)\le 2^{-\Omega(n)}.
$$
The cases $e=0$ and $e=d$ are both allowed.

For the remaining maps at most $2^{\beta n/2}$ vectors
can put probability at least $2^{-c_0 n}$ in the
prescribed target by [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]]. Their total probability
is at most $2^{-\beta n/2}$. Since $X$ and $M$ are
independent, the entire hit has probability at most
$$
                2^{-\Omega(n)}+2^{-\beta n/2}+2^{-c_0 n}.
$$
This contradicts the assumed probability $2^{-o(n)}$
and proves the uniform estimate.

## 2. Consequences for the output

If $W=F(X,Z)\bmod3^n$ under the original laws, its atoms
of mass greater than $2^{-(s+c)n}$ comprise at most
$2^{(s+c)n}$ classes, so their total probability is
at most $2^{-cn}$. Thus the lower limit of $H(W)/n$
is at least $s+c$. For outputs at successive depths
on any common probability space, summability gives
the same almost sure lower bound on the lower limit
of $-n^{-1}\log_2\Pr(W=w)$ at the observed values $w$.

The first $n$ gaps have an information sum with an
exponentially small upper tail above $(s+c/2)n$,
as in Section 6 of the proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]]. Thus the
original offset is concentrated up to exponentially
small error on a set of at most $2^{(s+c/2)n}$ classes.
Inside that set the output has exponentially small
mass. This proves the exponential bound on the common
mass with the original offset. For fixed infinite
inputs and polynomial this also gives mutual singularity,
since every common measure projects to common measures
of the same mass at all depths.

## 3. Finite geometric gap classes

Take $\pi(k)=p(1-p)^{k-1}$ with $p_*<p<1$.
Then $s=H_2(p)/p<\log_2 3$. For
$N=\lfloor n/p\rfloor$, each residue in $A_n$ has
probability at least
$$
                 p^n(1-p)^{N-n}\ge 2^{-sn}.
$$
Indeed a single witnessing word suffices. Hence
$|A_n|\le2^{sn}$. The event that the first $N$
inverse bits contain exactly $n$ ones has probability
$\gg_p n^{-1/2}$ by Stirling. On it the first $n$
gaps have total duration at most $N$. Conditioning
on this event changes the law of the first $n$
gaps by divergence at most $O(\log n)$. Section 1
of the proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] implies that the conditioned
offset has entropy at least $sn-o(n)$. Its support
is in $A_n$, proving the required size.

For $B_n\subset A_n$ of size $2^{sn+o(n)}$, its
uniform probability is bounded pointwise by $2^{o(n)}$
times the offset law. Use independently $a+1$ copies
of that offset in Section 1, which is allowed by
the atom bound of Section 2 of the proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]].
Changing all inputs to uniform draws from $B_n$
costs at most $2^{o(n)}$ at fixed dimension. Decrease
$c$ to obtain the same conclusion, for sufficiently
large $n$ along the given sequence.

Apply the bound to the sum and product of two variables,
taking degree bound at least two when needed. A support
of size at most $2^{(s+c)n}$ would give probability one,
which proves both size assertions. For each fixed third
element $z\in B_n$, the target $z+B_n$ or $z B_n$ is
small enough for the same bound. Given the first three
elements, at most one fourth element gives equal sums
or equal products, since all elements are units at
three. Summing over $z$ gives both energy bounds.
