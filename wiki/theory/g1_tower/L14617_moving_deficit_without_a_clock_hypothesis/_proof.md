---
name: theory/g1_tower/L14617_moving_deficit_without_a_clock_hypothesis/_proof
desc: |
  If every three-clock window were a fixed fraction of the
  elapsed clock, k windows would multiply it beyond the
  factor a that L12063 allows. Hence the windows are small
  on an infinite set, where L12064 applies.
tags: []
sources: []
created: 2026-12-24T10:48:54Z
updated: 2026-12-24T10:48:54Z
---

# theory/g1_tower/L14617_moving_deficit_without_a_clock_hypothesis/_proof

***

This is the proof of [L14617](_index.md). It uses
[[theory/g1_tower/L12063_toll_one_fixed_window_clock/_index|L12063]],
which assumes Evertse (1984), Theorem 2, and
[[theory/g1_tower/L12064_complete_prefix_moving_deficit/_index|L12064]].
Both are stated for the chain of the statement. L12063 does not require
$M$ odd, and L12064 does.

Put $s_J=r_J+r_{J+1}+r_{J+2}=\sigma_{J+2}-\sigma_{J-1}$ for $J\ge1$.

**Step 1.** The claim is $\liminf_{J\to\infty}s_J/\sigma_{J-1}=0$. Suppose
not. Then there are $c>0$ and $J_1$ with $s_J\ge c\,\sigma_{J-1}$, that
is $\sigma_{J+2}\ge(1+c)\sigma_{J-1}$, for every $J\ge J_1$. Applying
this at $J,J+3,\ldots,J+3(k-1)$ gives
$$
       \sigma_{J-1+3k}\ge(1+c)^k\sigma_{J-1}
       \qquad(J\ge J_1,\ k\ge1).
$$
Choose $k$ with $(1+c)^k>a$ and put $r=3k-1\ge2$. Then
$\sigma_{J+r}/\sigma_{J-1}\ge(1+c)^k$ for every $J\ge J_1$, so
$\limsup_J\sigma_{J+r}/\sigma_{J-1}\ge(1+c)^k>a$. This contradicts
L12063, display (4), at this fixed $r$.

**Step 2.** By step 1 there is an infinite set $I$ along which
$s_i/\sigma_{i-1}\to0$. Since $r_j\ge1$, $\sigma_{i-1}\ge i$, so
$\sigma_{i-1}\to\infty$. Also $N_i=\sigma_i-r_0+i\ge\sigma_{i-1}-r_0$.
Hence $N_i/\sigma_{i-1}$ is at least $1-r_0/\sigma_{i-1}$, which tends
to one, and
$$
     \frac{s_i}{N_i}\le\frac{s_i}{\sigma_{i-1}}\cdot
                    \frac{\sigma_{i-1}}{N_i}\to0\qquad(i\in I).
$$

**Step 3.** On $I$ the hypothesis of L12064 holds. Its conclusions give
the three asymptotic formulas along $I$. Since $h_i=aN_i+o(N_i)$ with
$a>0$, the ratios tend to $(2a+1)/a=2+1/a$ and $(a+2)/a=1+2/a$. Both are
below $3$ because $a>1$.
