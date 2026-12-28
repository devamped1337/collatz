---
name: theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_proof
desc: |
  Match one section at a time, preserving an independent
  pair of measures before imposing each congruence.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_proof

[[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_index|..]]

***

Use [[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_index|L16224]] and
the [[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof|proof of L14501]],
in particular Sections 3, 5, and 6. All logarithms are binary.
For a word of $N=\lfloor am\rfloor$ bits the progression
index is unique modulo $2^N$. It lies in our range exactly
when the cell of width $q=2^m$ containing that residue has
index zero. Word mass means independent weights of bias $p$.

## 1. Lengths

Fix $k$ with $a-1<d+\cdots+d^k$ and choose $r<d$ so
$$
             r(1+d+\cdots+d^{k-1})=a-1 .
$$
Let $s_0=0$, $s_j=\lfloor rm(1+\cdots+d^{j-1})\rfloor$,
$D_j=2^{s_j}$ for $1\le j\le k$, and $D_0=1$. After $m$
letters add $k$ sections of lengths $s_j-s_{j-1}$. These
are all proportional to $m$, with $m+s_k=N$.
Require the first $t_0=\lceil\delta m\rceil$ letters to be
ones, where $\delta>0$ is small. Then for every $j$,
$$
                 d(m-t_0+s_{j-1})-s_j\gg m.
$$
Indeed the margin divided by $m$ tends to $d-r-d\delta$.

## 2. The two groups

Condition on that initial run. In the remaining base and
each section except the last, fix block counts as in
L14501, Section 5. Use $L_i$ almost equal blocks in section
$i$, counting the base as section zero. In the base keep a
list of counts of mass $2^{-o(m)}$ with every within-block
prefix error at most $m^{2/3}$. Assign alternate interior
blocks of each section to two groups and the two end blocks
to group one. The end blocks can be held fixed in the norm
estimate and then averaged. At fixed counts each block's
coefficient in the progression index is fixed.

For section $i\ge1$ sample independently with bias $p$
before fixing its counts. Require all prefix errors within
$\epsilon_i m$ of the mean, missing probability at most
$2^{-c_i m}$ for some $c_i>0$. For every retained count
list enlarge the section to the product of its blocks
with these counts and within-block prefix errors at most
$2\epsilon_i m$. This includes every good word on the list.
The enlarged prefix error is at most $2L_i\epsilon_i m$.
For the final section there is no need to enlarge or fix
counts. Make the sum of the error allowances smaller than
$(1-p)t_0/2$ for large $m$. The initial run then protects
the barrier everywhere, including after enlargement.

For the groups formed before addition $j$ use modulus $qD_j$.
Their contributions have the form $F_i+qY_i$, $0\le F_i<q$,
$i=1,2$. Further additions leave $F_i$ unchanged. Use
the two medians as in L14501, Section 5, to restrict the
base measures separately at constant cost and fix the
carry $b=\lfloor(F_1+F_2)/q\rfloor$. The squared counting
norm of each group on $Y_i\bmod D_j$ can be bounded by
$$
                            D_j^{-1}2^{e_j m}                       \tag{1}
$$
for small positive $e_j$ chosen below. Indeed, in every
interior block of length $l$ the increment of the odd
count since the preceding block of that group includes
the present and preceding blocks of the same section.
It is at least $2pl-O(1+m^{2/3}+\epsilon_i m)$, with
$\epsilon_0=0$, and hence at least $l/\log_2 3$.
The order and separation tests for binary width $l$ in
L14501 apply on every sublist. By equation (10) there,
summing the contributions over these sections gives weight
$d(m-t_0+s_{j-1})$ up to $O(\sum_{i<j}m/L_i)$. This exceeds
$s_j$ by a linear margin. In equation (6) of that proof
the error divided by $m$ is bounded by
$$
             O\left(\sum_{i<j}(L_i^{-1/2}+L_i\epsilon_i)\right)
$$
plus arbitrarily small separation losses and $o(1)$.
The total length is below $2m$ and the number of sections
is fixed. This proves (1) at fixed lists before any further
restrictions. Restricting either group separately only
decreases its unnormalized masses.

## 3. Restoring the product

Suppose before stage $j$ the independent group measures
of mass at most one give mass at least $D^{-1}2^{-e_j m}$
to
$$
                      Y_1+Y_2+b\equiv0\pmod D,
               \qquad D=D_{j-1}.
$$
Suppose each group atom modulo $D$ has mass at most
$D^{-1}2^{e_j m}$. Both assertions hold initially for $D=1$.

Set $R=D_j/D$ and $e=e_j$. Within each group discard atoms
modulo $D_j$ of mass above $D_j^{-1}2^{4em}$. By (1) their
total mass is at most $2^{-3em}$. Each discarded atom has
only one compatible low residue in the other group, so
the lost matching mass is at most $D^{-1}2^{-2em}$ per group.
Also discard low fibers of remaining mass below
$D^{-1}2^{-2em}$. The loss per group is at most the same,
by summing the masses of the opposite fibers.
For each compatible low pair normalize the two fibers.
Each high digit string modulo $R$ has probability at most
$R^{-1}2^{6em}$ in either fiber.

The next word contributes $qD U$. Given all preceding
counts, $U\bmod R$ is its initial word residue times
$3^{-K-J_{m+s_{j-1}}}$, an odd unit. Thus each digit
given the lower ones has both probabilities at least
$1/4$. The word is independent of the two groups.
Apply (8) of L14501 to the two high residues and $U$,
with target fixed by the carry from the low pair. The
new conditional probability of matching is at least
$R^{-1}2^{-12c'e m}$ with $c'$ the constant there.
The excluded words cost at most $R^{-1}2^{(6e-c_j)m}$
since a fixed word and one residue determine the other.
Take $(12c'+6)e_j<c_j$. The retained matching mass is
therefore at least
$$
                         \tfrac14 D_j^{-1}2^{-(1+12c')e_j m}.
$$

Unless this is the last stage, select a single list of
block counts. There are polynomially many possible lists,
so one keeps at least the displayed mass divided by a
polynomial. Make the choice over all
matching pairs together. Enlarge the section at this list,
splitting its blocks between the groups. Retain the two
separate discards, but impose no joint restriction on the
product. The congruence modulo $D_j$ itself selects the
matches. The new marginal modulo $D_j$ is a convolution
with a measure of mass at most one, so its atoms remain at
most $D_j^{-1}2^{4e_jm}$. With $e_{j+1}>(12c'+7)e_j$
the two assertions for stage $j+1$ follow.

## 4. Parameters and count

Choose the final prefix tolerance, then $e_k$ arbitrarily
small subject to the last exceptional probability. Work
backwards. Given $e_{i+1}$ choose $L_i$ large and
$\epsilon_i$ small enough for (1) at every later stage,
the width test, and the total prefix allowance. Now $c_i$
is fixed. Choose $e_i$ small enough for the two strict
inequalities in Section 3. Choose $L_0$ last and then the
separation losses. This permits arbitrarily small $e_k$
at fixed $\delta$.

Restore the initial run with probability $p^{t_0}$. Each
word in the surviving product has $pN+O(\delta m)+o(m)$
ones and therefore weight at most
$2^{-NH_2(p)+O(\delta m)+o(m)}$. Divide the retained
mass by this bound. Distinct words in cell zero give
distinct starts. Let $e_k$ and then $\delta$ tend to zero.
This gives the claimed exponent. At $p=\lambda$ the first
letter is one and each prefix slope $3^{J_i}2^{-i}$ is
at least one. The positive offset gives strict survival.
