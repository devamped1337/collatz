---
name: theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/_proof
desc: |
  Group maps by binary lengths and slope. Count the
  events of small binary cost for convergence and use
  equal-count words for divergence.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/_proof

***

We prove both estimates on the [card](_index.md).
The upper bound uses the binary moment twice, at
different word lengths. The lower bound counts many
pairs whose ordinary integer numerators lie in a
common short interval.

## 1. One scalar law

By [[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/_index|L15812]], for fixed input and output dimensions there
are finitely many ways to assign distinct columns to
the rows of any map contributing positive affinity.
Each such assignment requires equal biases along its
matched rows. The affinity is then the product of the
scalar affinities. Thus a uniform scalar bound $C$ on
the sum of $r$th powers will give the bound $C^l$
times the number of injections for $l$ output rows.
All positive terms form a countable family by [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]].

Fix $p\in I$ and a map $f(y)=ay+b$ contributing
positive affinity $R(f)$ from $\mu_p$ to itself.
Write $P(u)$ for the word probability and $J_u$
for the number of ones. By [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]], $a\ne0$ and $a,b$
are rational. At the minimal lengths
$$
  t=\max(0,-v_2(a),-v_2(b)),\qquad h=t+v_2(a),
$$
the matches $f g_u=g_v$ give
$$
 R(f)=\sum_{|u|=h,\ |v|=t,\ f g_u=g_v}\sqrt{P(u)P(v)}.          \tag{1}
$$
Here $g_u(z)=(3^{J_u}z+C_u)/2^{|u|}$, as in [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]].
Write $k=\min(h,t)$, $n=\max(h,t)$, $s=n-k$.
Every match has
$$
        a=2^{h-t}3^d,\qquad j=J_v,\qquad J_u=j-d.
$$
At fixed $h,t,d$ the possible counts $j$ lie in an
interval of length at most $k$. Denote the part of
(1) with given $j$ by $R_j(f)$.

Let $A_k(1,B)$ be the sum over binary residues $z$
modulo $2^k$ of the geometric means of the word
probabilities on $z,z+B$ under the forward shortcut
parity bijection. Use $A_0(1,0)=1$. From [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]](a)
take an integer $Q\ge2$ with
$$
                  \sum_B A_k(1,B)^Q\ll_I 1.                    \tag{2}
$$
Each affinity is at most one, so increasing $Q$ is
allowed. By (13) in the proof of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] we can use
this same $Q$ in
$$
                     R(f)\ll_I(1+n)^{-1/(2Q)}.                 \tag{3}
$$

## 2. Summing the maps at one pair of lengths

Fix $h,t,d,j$. Group maps by
$B=-2^t b\,3^{-j}\bmod 2^k$. The reversed words
of a match are forward words on binary inputs $z,y$
with $y=z+B\bmod 2^k$ by (10) in the proof of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]].
A shorter word thus prescribes the first $k$ forward
bits of the longer word. Either orientation works.

For a single map each shorter word has at most
one matching extension on the other side, since the
matching is partial one-to-one. Its remaining $s$
bits have probability at most $p^s$, so
$$
                     R_j(f)\le p^{s/2} A_k(1,B).                \tag{4}
$$
Across all maps in this group, a completed pair
determines $f=g_v g_u^{-1}$ uniquely. Sum over every
possible extension, dropping the total count condition.
This gives
$$
             \sum_{f\text{ in group}} R_j(f)
                \le(\sqrt p+\sqrt{1-p})^s A_k(1,B).             \tag{5}
$$
These inequalities include the empty shorter word.

Choose an integer $D\ge Q$ large enough that
$$
              p^{(D-1)/2}(\sqrt p+\sqrt{1-p})\le e^{-c}
$$
for some $c>0$ throughout $I$. This is possible by
compactness and $p<1$. Multiply (5) by the bound
in (4) to power $D-1$ and sum over $B$. By (2)
$$
                    \sum_f R_j(f)^D\ll_I e^{-cs}               \tag{6}
$$
at the fixed $h,t,d,j$. Returning to $R(f)$ costs
at most $(k+1)^D$ by the power mean inequality and
summation over $j$. There are at most $2n+1$ possible
$d$. For each $s$ there are at most two orientations.
At fixed $n$ summing (6) therefore gives
$$
                   \sum_{f:\max(h,t)=n} R(f)^D
                                \ll_I(1+n)^{D+1}.
$$
Using (3) for the remaining powers, the sum over
$n$ converges for every integer $r>D+2Q(D+2)$.
The reduction to rows completes the upper bound.
The common mass is at most the affinity, giving
the stated estimate on the number of maps.

## 3. Many translations

Use a scalar law at fixed $p$. Fix an auxiliary bias
$x\in(0,1)$ and write
$$
 \theta=\log_2 3,\qquad \alpha=\max(1,x\theta),\qquad
 B=2H_2(x)+x\log_2 p+(1-x)\log_2(1-p).
$$
For large $n$ take $j=\lfloor xn\rfloor$. Make two
lists of words of length $n$ with $j$ ones. For the
first require last bit zero and for the second last
bit one. On both lists require
$$
          |J_{u_1\ldots u_i}-xi|\le n^{2/3}
                           \qquad(1\le i\le n).
$$
Each list has size $2^{n H_2(x)+o(n)}$. Indeed under
bias $x$ the prescribed count and last bit have
probability comparable with $n^{-1/2}$ by Stirling,
and failure of any prefix test has probability at
most $2n\exp(-2n^{1/3})$ by the exponential bound
for independent bits. All words with that count
have the same weight.

For either list, by the numerator formula in [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]],
$$
          C_u=\sum_{i:u_i=1}3^{J_{u_1\ldots u_{i-1}}}2^{n-i}
                      \le 2^{\alpha n+o(n)}.                  \tag{7}
$$
Every pair $u,v$ in the two lists gives translation
by $b=(C_v-C_u)/2^n$. Its numerator is odd because
the last letters differ. Thus its minimal lengths
are $n,n$, and the pair contributes exactly
$p^j(1-p)^{n-j}$ to the common mass at that translation.
Contributions of different pairs at the same map
add by the exact scalar formula. Summing these masses
over the distinct translations constructed gives
at least $2^{Bn+o(n)}$. There are at most
$2^{\alpha n+o(n)}$ different translations by (7).

For real $r\ge1$, convexity now gives a sum of $r$th
powers at least
$$
                    2^{(rB-(r-1)\alpha)n+o(n)}.
$$
The families for different $n$ are disjoint by the
reduced denominator. This proves divergence when
$rB>(r-1)\alpha$.

## 4. Two integer comparisons

For $x=a/b$ and $p=c/d$ define
$$
 U=b^{2b}c^a(d-c)^{b-a},\qquad
 V=a^{2a}(b-a)^{2(b-a)}d^b .
$$
Then $2^{bB}=U/V$. With $r=R/S$, both rows of the
table satisfy $3^a<2^b$ and $U^R>2^{(R-S)b}V^R$
by integer arithmetic.

| $a$ | $b$ | $c$ | $d$ | $R$ | $S$ |
| --- | --- | --- | --- | --- | --- |
| 41 | 65 | 3 | 4 | 999 | 100 |
| 5 | 9 | 67 | 110 | 5719 | 100 |

We have $5/9<p_*<67/110$. The lower inequality follows
from $9^9>3^5 5^5 4^4$ and the upper from
$110^{110}<3^{67}67^{67}43^{43}$. For the first row,
$B$ is concave in $p$ and its value at $5/9$ exceeds
its value at $3/4$ by $20^{41}16^{24}>27^{41}9^{24}$.
The strict bound thus holds for $p_*\le p\le 3/4$.
In the second row $B$ decreases in $p$ for $p>5/9$
by differentiation. This gives the bound on the whole
interval from $p_*$ to $67/110$. Every smaller positive
power works by $0\le M\le1$.
The [program](evidence/main.py) reproduces the integer
comparisons.

For a fixed $p$ one can optimize this test. The maximum
of $B/\alpha$ occurs at the middle of the three numbers
$$
  1-\sqrt{1-p},\qquad 1/\theta,\qquad
               \frac{\sqrt p}{\sqrt p+\sqrt{1-p}}.
$$
Indeed the first is at most the last. Below $1/\theta$
one maximizes $B$, whose unconstrained maximum is at
the last number. Above $1/\theta$ one maximizes $B/x$,
and
$$
        x\frac{\partial B}{\partial x}-B
                 =2\log_2(1-x)-\log_2(1-p)
$$
changes from positive to negative at the first number.
This optimization concerns only the lower bound.
