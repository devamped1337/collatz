---
name: theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss
desc: |
  Above a moving lower level, the binary loss at a
  single date converges to a Gaussian fraction of the
  terminal law, uniformly in the phase and in bounded
  terminal tests. The lower level can recede at a rate
  set by a convergent denominator.
tags: []
sources: []
id: L15897
statement: |
  Use the positive shortcut T, theta=log_2 3, gamma=1-theta/2,
  J_n, Z_n and lambda of L15647 and R(y) of L15646. For
  positive odd y take all x with T^n x=y and b=2^(k+s),
  k integral, Z_n(x)<=b<Z_(n+1)(x). Let H_n(s,u;y) sum 1/b
  over these pairs with log_2 b>=gamma n-u sqrt(n).
  Let C_n(s,u;y) instead require J_n(x)<=n/2+u sqrt(n).
  Write mu(y)=R(y)/(y(3y+1) ln 2), of total mass lambda,
  and Phi for the standard normal distribution function.
  For each fixed real U, uniformly in phases s and real
  u<=U, H_n(s,u) and C_n(s,u) differ from Phi(2u/theta) mu
  and Phi(2u) mu respectively by o(1) in the sum of absolute
  differences over y. Along any sequence of n tending to
  infinity with convergent denominators q=q(n) of theta,
  q<=sqrt(n), q tending to infinity, take A_n tending to
  infinity with A_n=o(q). Both measures with u=A_n converge
  to mu in the same norm uniformly in s. In particular one
  may take any such A_n=o(sqrt(n)) along convergent squares,
  or A_n=n^(5/133-epsilon) at all dates for any fixed
  0<epsilon<5/133. [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L13897, L15646, L15647]
created: 2026-12-27T03:51:07Z
updated: 2026-12-27T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/_proof|_proof]]: Truncate a binomial rotation at a fixed endpoint.
To sum over endpoints, retain the level in the
first-step recursion and count central indices in
complete blocks of a convergent denominator.

[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence/_index|evidence/]]: Compare the full marked expansion with forward
crossings at bounded dates and terminal sites.
Retain the exact threshold and total odd count.

***

**A sharp lower cutoff on the crossed level leaves a
Gaussian fraction of the loss at each terminal site.
The total error over the sites vanishes even when the
phase changes with the date.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers,
$\theta=\log_2 3$, and $\gamma=1-\theta/2$.
Let $J_n(x)$ count odd departures before $n$, and
$Z_n(x)=2^n3^{-J_n(x)}T^nx$. For phase $s\bmod1$ use
the crossings of
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]].
At each positive odd $y$ sum over pairs
$$
 T^nx=y,\quad b=2^{k+s},\quad k\in\mathbb Z,\qquad
                        Z_n(x)\le b<Z_{n+1}(x).
$$
For real $u$ form the two measures
$$
 \begin{aligned}
 H_n(s,u;y)&=\sum_{x,b}\frac1b
                 [\log_2 b\ge\gamma n-u\sqrt n],\\
 C_n(s,u;y)&=\sum_{x,b}\frac1b[J_n(x)\le n/2+u\sqrt n].
 \end{aligned}
$$
Use $R(y)$ of
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]]
and the limiting phase mean $\lambda$ of L15647. Put
$$
 \mu(y)=\frac{R(y)}{y(3y+1)\ln 2},\qquad
 \sum_y\mu(y)=\lambda,\qquad \|f\|_1=\sum_y|f(y)|.
$$
Let $\Phi$ be the standard normal distribution function.
For every fixed real $U$,
$$
 \begin{aligned}
 \sup_{s,\ u\le U}\|H_n(s,u)-\Phi(2u/\theta)\mu\|_1&\to0,\\
 \sup_{s,\ u\le U}\|C_n(s,u)-\Phi(2u)\mu\|_1&\to0.
 \end{aligned}                                                \tag{1}
$$
Along any sequence of dates tending to infinity take
convergent denominators $q=q(n)$ of $\theta$ with
$q\le\sqrt n$ and $q\to\infty$. If $A_n\to\infty$ and
$A_n=o(q)$, then
$$
 \sup_s\big(\|H_n(s,A_n)-\mu\|_1+
                  \|C_n(s,A_n)-\mu\|_1\big)\to0.              \tag{2}
$$
Thus on dates $n=q^2$ one can take any diverging
$A_n=o(\sqrt n)$. At all dates one can take
$A_n=n^{5/133-\epsilon}$ for $0<\epsilon<5/133$.

## What it says

A terminal test of absolute value at most one can be
chosen separately at every date, phase, and cutoff.
For the constant test one, the two limits in (1) have
masses $\lambda\Phi(2u/\theta)$ and $\lambda\Phi(2u)$.
For the height test in (2) any persistent excess above
$\lambda$ must come from levels below the cutoff.

## What it does not give

The growing cutoff in (2) has a restriction on its
distance below the center. The result leaves convergence
of the full loss at phase zero open.

## What was on file and what is new

L15646 controls the phase integral with terminal marks.
L15647 controls a fixed terminal site uniformly in phase
and treats the full sum in a time average. Here the lower
level permits a uniform bound on the large terminal sites
at individual dates.

**Search scope.** On 2026-12-27 the ledger, related
theory, research, library cards, and proposed results
on binary loss were checked for moving cutoffs, terminal
loss, and binomial rotations. No external priority search
was made.

## Standing

Proved, tier 0. The statement and argument come from
working notes on the forced rotation. The card author
(GPT-6) derived the marked expansion, the fixed-site
limit, and the uniform tail estimate. The inputs below
were read at the indicated scope and taken as given.
No verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646 (4)–(5)]]
gives the terminal masses and the approximation at a
fixed site.
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]]
gives the phase convention, recursion, and early absolute
bound in its proof.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
controls the first trit after grouping by site and count.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 supplies the denominator bound only for the
explicit choice at all dates. It uses
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition on p. 160]],
whose statement the library checked. The proof of that
published input is unverified.

## How to verify

Check the level shift in Section 2 of the [proof](_proof.md).
In the block estimate pad the indices only after removing
the sign. The
[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence/_index|finite tests]]
keep all three marks through every term of the expansion.

## Roadmap

The limits hold in the indicated ranges. Control of
the excluded lower levels remains open.
