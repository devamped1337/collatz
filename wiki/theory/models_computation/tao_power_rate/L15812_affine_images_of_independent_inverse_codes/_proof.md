---
name: theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/_proof
desc: |
  Determine the output parity bias of a mixed row and
  compare it with the size constraint forced by changing
  a late pair of bits. Compute the common measure.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/_proof

***

We prove the [claim](_index.md). We first look at
one output. In a mixed row the binary comparison
requires its bias to be smaller than every input
bias. A change of two late bits forces the opposite
comparison with a large input bias.

## 1. The coefficients of a row

Project a nonzero common part to a row with target
law $\mu_q$. A constant row is excluded by absence
of atoms. Discard unused inputs in this row and
write
$$
 f(x)=b+\sum_{i=1}^m a_i x_i,\qquad
 \nu=\bigotimes_i\mu_{p_i},\qquad a_i\ne0.
$$
Here $m$ counts the active inputs. For $m=1$ use
[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]]. Suppose $m\ge2$. A common part of $f_*\nu$
and $\mu_q$ gives a set $A$ of positive $\nu$ measure
with
$$
                       f_*(\nu|_A)\le C\mu_q.                   \tag{2}
$$
Indeed take its density with respect to $f_*\nu$,
restrict to a positive level and take the preimage.
This does not require $f$ to be injective.

Vary the length $n$ prefix in a single coordinate
$i$ while keeping its tail and all other inputs
fixed. For any prefix $u$, take the set of remaining
variables for which the resulting input belongs to
$A$. For some pair $u,v$ of distinct words of equal
count these sets have intersection of positive measure.
Otherwise at most one prefix per count is possible
almost everywhere and $\nu(A)\le(n+1)p_i^n$, impossible
for large $n$.

On this intersection the two outputs differ by
$a_i(C_v-C_u)/2^n$, using
$g_u(z)=2^{-n}(3^{J_u}z+C_u)$ with $J_u$ the number
of ones. Each pushforward of the unnormalized restriction to
that intersection is dominated by a fixed multiple
of $\mu_q$, at most $C/P_{p_i}(u)$ for the first,
by (2) and the prefix decomposition.
A fixed translation thus takes positive mass of
$\mu_q$ to a measure overlapping $\mu_q$. By [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]]
the translation is rational. The equal-count words
have distinct integer constants by the binary parity
bijection, so $a_i$ is rational.

To handle $b$, vary prefixes of length $n$ simultaneously
in all coordinates and keep the tails fixed. There
are two tuples $u,v$ sharing positive tail mass in
$A$ and satisfying
$$
                    J_{v_i}-J_{u_i}=d\ne0
                     \quad\text{for every }i.                   \tag{3}
$$
Indeed discard counts outside
$p_i n\pm\sqrt n\log n$, at cost $o(1)$ by the variance
bound. In the absence of (3), almost every tail
tuple allows at most one count vector per vector of
differences from the first count. There are at most
$O_m((\sqrt n\log n)^{m-1})$ such difference vectors,
since their centers are $(p_i-p_1)n$. Each count
vector has probability $O(n^{-m/2})$ by independence
and the binomial maximum. The total could not account
for $\nu(A)>0$. The two outputs in (3) are related by
$$
        y\mapsto 3^d y+(1-3^d)b+
                     2^{-n}\sum_i a_i(C_{v_i}-3^d C_{u_i}).
$$
The two marginal bounds as before and [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] make
the intercept rational. Thus $b$ is rational too.

## 2. Normalization and the list of possible tail maps

Choose $t\ge\max(0,-v_2(b),\max_i(-v_2(a_i)))$ integral.
Cut the output at $t$ and each input at $h_i=t+v_2(a_i)$.
Some pair of components of the two finite mixtures
has positive overlap. Pull this pair back by the
corresponding output prefix map. Each new coefficient
is $a_i2^{t-h_i}$ times a power of three, a unit at two.
The intercept is integral at two, since the terms
contributed by the input prefixes have unit coefficients
times integer constants and $2^t b$ is integral at two.
Use this new row as $f$, taking a fresh set $A$ in (2).
All biases are unchanged.

Use a common length $n$ now. With input prefixes $u_i$
and output prefix $v$, the map $K$ from the input
tails to the output tail is
$$
 \begin{aligned}
 K(z)&=\sum_i a_i3^{r_i}z_i+D,\qquad r_i=J_{u_i}-J_v,\\
 D&=3^{-J_v}\left(\sum_i a_i C_{u_i}+2^n b-C_v\right).
 \end{aligned}                                                  \tag{4}
$$
Here $D$ is integral at two and lies in
$Q_0^{-1}\mathbb Z[1/3]$, with $Q_0$ the common
denominator of $a_i,b$ stripped of powers of three.

By (2) the output on $A$ has the decoder of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]]
and all its tails in the full set separated under
translations in $\mathbb Z[1/3]$. For a given input
tail tuple $z$ keep the possible maps (4) with
$K(z)$ in that set. For fixed $(r_i)$ there is at
most one $D$ per class modulo $\mathbb Z[1/3]$,
since otherwise the two output tails violate separation.
This gives a list of length at most $Q_0(2n+1)^m$
depending only on $z$.

## 3. A necessary bias inequality

Condition under the original input law on the input
tails, **before** imposing membership in $A$. For
each fixed $K$ in the list, reverse the input words.
These are independent forward Bernoulli parity words.
For every tuple of these words take the trial output
to be the forward word on $K(x)$, with $x_i$ the binary
residues giving the input words. Whenever the tuple
realizes this candidate $K$, the trial output is the
true reversed output word. Indeed
$$
 3^{J_v}K(x)+C_v
    =\sum_i a_i(3^{J_{u_i}}x_i+C_{u_i})+2^n b
                     \equiv 0\pmod{2^n}
$$
by the binary prefix formula. The right side uses
only quantities integral at two.

At each step the current output is affine in the
current inputs. Its coefficients are the original
ones of $K$ multiplied by powers of three. This
follows on substituting
$x_i=(2T(x_i)-e_i)/3^{e_i}$ and then applying the
output step, with $T(x)=(3^e x+e)/2$ for parity $e$.
Its intercept is still integral at two since the
actual states are integral. Thus the output bit
is the sum of the input bits modulo two, up to
a flip determined by the past. Its conditional
probability of one is at most
$$
               u=\frac{1+\prod_i(2p_i-1)}{2}
                       < \min_i p_i .                          \tag{5}
$$
For each $\epsilon>0$ the probability of output
proportion above $u+\epsilon$ is exponentially small,
uniformly in $K$. Iterate the conditional exponential
moment bound $1-u+u e^\lambda$ for each bit and take
$\lambda>0$ sufficiently small. A union bound over
the polynomial list and integration over the tails
give the same conclusion with a smaller exponent.

On $A$ a typical output count has proportion tending
to $q$ in probability, by (2) and the decoding law.
Thus $q\le u$. We conclude
$$
               p=\max_i p_i>\max(q,1/\log_2 3).                \tag{6}
$$
In fact $p>q$ follows from (5). If $p\le1/\log_2 3<2/3$,
the product in (5) is at most $1/9$, giving $q\le5/9$.
But $5/9<p_*$ by $9^9>3^5 5^5 4^4$ and the decreasing
ratio $H_2(x)/x$.

## 4. Changing two late bits

Use a coordinate $i$ with bias $p$ in (6). Pull $A$
back to the product bit space and let $\tau_n$ swap
bits $n-1,n$ in this coordinate. This involution
preserves probability. For the event $E_n$ of distinct
bits at these positions,
$$
       \Pr(A\cap\tau_n A\cap E_n)
                   \longrightarrow 2p(1-p)\Pr(A)>0.            \tag{7}
$$
Indeed this is eventually exact for a cylinder
depending on finitely many initial bits, and any
measurable $A$ can be approximated in probability by
finite unions of prefix cylinders. The two membership
conditions cost at most twice the approximation error.

Choose a pair in (7) with the count $J$ through
$n-2$ on coordinate $i$ equal to $pn+o(n)$. Require
both outputs to belong to the full set of Section 4
of the proof of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]], with all tails separated
under every normalized rational map. Require both
decoded words to have counts $qk+o(n)$ uniformly for
$0\le k\le n$. The count errors may be taken at most
$2n^{2/3}$ by exponential binomial bounds and a union
bound. All exclusions have probability $o(1)$ by
(2) on each side of (7) and invariance under $\tau_n$.

The words $01,10$ have the same slope and their
constants differ by one. The two outputs therefore
differ by $\pm a_i3^J/2^n$. This translation has
prescribed lengths $n,n$ since $a_i$ is a binary
unit. After removing the two output prefixes $v,w$
of length $n$, the rational map between the two
tails has unit slope and integral intercept at two.
By separation it must be the identity. Hence
$J_v=J_w$ and, in the ordinary absolute value,
$$
              |C_w-C_v|=|a_i|3^J=3^{pn+o(n)}.                  \tag{8}
$$
On the other hand the actual numerator of either
typical output word satisfies
$$
 C_v=\sum_{k:v_k=1}3^{J_{v_1\ldots v_{k-1}}}2^{n-k}
             \le n\,3^{\max(q,1/\log_2 3)n+o(n)} .
$$
This contradicts (6) and (8). Thus no mixed row
is possible.

## 5. The product formula

A pair of rows using the same single column is
supported on the graph of an affine function.
The target product gives this graph zero mass by
absence of atoms. The remaining possibility has
distinct columns, so the output laws are independent.
Apply [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] to each row. A simultaneous match has
the two product weights in (1) of the card. Distinct
common components are mutually singular, and any
unmatched pair is singular in at least one coordinate.
This proves the formula with the lesser product
weight and the affinity formula with the geometric
mean. Equivalence follows exactly for the stated
identity rows, by projection and independence.

The [projection argument](projections.md) treats
biases across the threshold.
