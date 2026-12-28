---
name: theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/landing_comparison
desc: |
  Count the binary classes stopped at the largest threshold
  on one octave. The length of the stopped word pays for
  refinement of both binary tests and gives a power bound
  for the discrepancy on actual odd integers.
tags: []
sources: []
created: 2026-12-26T10:16:07Z
updated: 2026-12-26T10:16:07Z
---

# theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/landing_comparison

***

We compare the integer sum in
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_index|L15380]]
with a function of an independent gap walk. All parameters
and tests are fixed. Write $\ell=\ln 2$, $h=\ln 3$, and
$\theta=h/\ell$. Use $d=1-\gamma$ and
$I=1-H_2(\gamma/\theta)$ as on the card.

## The proposed crossing

For each $g\ge1$ use the inverse binary branch and the two
forward affine coordinates
$$
 h_g(x)=(2^g x-1)/3,\qquad
 B_g(z,y)=2^{-g}(3z+1,3y+1).
$$
On the odd binary space $X_2$ the sets $h_g X_2$ are disjoint
and cover all but $-1/3$. Indeed the gap at $u$ is $g$ just
when $v_2(3u+1)=g$. The branch scales distance and Haar
probability by $2^{-g}$. For a chronological word
$v=(g_1,\ldots,g_k)$ use the orders
$$
 h_v=h_{g_1}\circ\cdots\circ h_{g_k},\qquad
 B_v=B_{g_k}\circ\cdots\circ B_{g_1}.
$$
Writing $L_i=\sum_{r=1}^i g_r$, the set $h_v X_2$ is one
odd class modulo $2^{L_k+1}$. Its probability under odd
Haar measure $m_2$ is $2^{-L_k}$. This is exactly the word
probability for independent gaps of masses $2^{-g}$.

In this independent model put $W_i=\ell L_i-hi$ with
$W_0=0$, and for $u\ge0$ take
$$
 j(u)=\min\{i\ge1:W_i>u\},\qquad
 M_3(p)=\mathbb E e^{-pW_1}=\frac{3^p}{2^{1+p}-1}
 \quad(\Re p>-1).
$$
The function $M_3$ is strictly convex on the real interval
of convergence and equals one at 0 and 1. Since
$\Pr(W_i\le u)\le e^{u/2}M_3(1/2)^i$, the crossing is finite
almost surely. For $v$ the word through $j=j(u)$, set
$$
 A_v=\int_{X_2}a_0(h_v x)b_0(x)\,dm_2(x),\qquad o=(0,0),
$$
$$
 \Phi_q(u)=\mathbb E\left[
 e^{-q(W_j-u)}\phi(B_v o) A_v\right].                      \tag{5}
$$
This scalar function is bounded and measurable
by splitting over the countably many crossing words.

For the marked summand $f$ on the card we will show
$$
 \sum_{\substack{n\le X\\ n\ {\rm odd}}} f(n)
 =\frac12\int_1^X \Phi_q(d\ln t)\,dt
 +O\left(X^{1-I}(1+\ln X)^2+X^{1-d/2}\right).             \tag{6}
$$
The last error term may be dropped if $\phi$ is independent
of its ternary coordinate, in particular for the unmarked
sum. The factor $1/2$ counts odd starts.

## How many bits the word uses

Take $Z\ge2$, $B=\log_2 Z$. Read a full word up to
$m=j(d\ln(2Z))$. Its total gap $L=L_m$ is a random integer.
Use
$$
 a=\gamma/\theta,\qquad r=a/(1-a),\qquad
 D_*=\frac{\log_2 r}{\theta}-\log_2\frac{1+r}{2}.
$$
Then $1/2<a<1/\theta$ and $r>1$. Substitution gives
$$
 D_*=I+d(\log_2 r)/\theta,\qquad 0<I<D_*<1/3.
$$
Indeed the function of $r$ defining $D_*$ increases up to
$r=1/(\theta-1)$ by differentiation. There it equals
$1-H_2(1/\theta)<1-H_2(2/3)<1/3$, since $\theta>3/2$.

Realize the gaps as waiting times between successive ones
of independent fair bits. Let $J_v$ count ones in the first
$v$ bits. If $L>k$ and the last one through position $k$
occurs at $v$, then
$$
 v-\theta J_v\le d(B+1)
$$
and the remaining $k-v$ bits are zero. Use $v=0$ if there
is no one. Discarding the requirement that bit $v$ be one
and bounding the event about $J_v$ by its $r^{J_v}$ moment,
we obtain
$$
 \begin{aligned}
 \Pr(L>k)
 &\le\sum_{v=0}^k 2^{v-k}\left(\frac{1+r}{2}\right)^v
       r^{(d(B+1)-v)/\theta}\\
 &\ll 2^{-D_* k+(D_*-I)B}.
 \end{aligned}                                             \tag{7}
$$
The geometric sum is bounded by a constant times its last
term. In particular
$$
 \Pr(L>B)+
 \mathbb E[1_{\{L\le B\}}2^{-(B-L)/3}]\ll Z^{-I}.            \tag{8}
$$
For the expectation use (7) at $k=L-1$ separately for each
possible length and sum $2^{-(1/3-D_*)(B-L)}$.

## Comparison on an interval

Fix $Z\le Z'\le2Z$. Retain the full words with $L\le B$.
Their binary classes are disjoint since each word ends at
the first crossing of the same height. A retained class has
$O(Z2^{-L})$ starts in $(Z,Z']$. Its count differs from
$(Z'-Z)2^{-L-1}$ by at most one. For any nonnegative cost
$c(L)$, the sum of $c(L)$ over retained words equals
$\mathbb E[1_{\{L\le B\}}2^L c(L)]$. Thus (8) bounds the
number of these words by $O(Z^{1-I})$. Subtracting their
counts from the number of odds bounds the number of omitted
starts by $O(Z^{1-I})$. This covers all long gaps and
requires no information about eventual descent.

For a retained full word and a start $n$ in its class let
$j=j(d\ln n)\le m\le B$. On the given word,
$$
 S^i n=n e^{-W_i}+Y_i,\qquad
 Y_i=\tfrac13\sum_{r=0}^{i-1}e^{W_r-W_i}.
$$
Each affine step adds one third of its slope. In particular
$S^i n\ge n^\gamma$ for $0\le i<j$. Iterating the ratio to
the multiplicative prediction gives
$$
 \frac{S^j n}{n e^{-W_j}}
   =\prod_{i<j}\left(1+\frac1{3S^i n}\right)
   \le e^{B/(3Z^\gamma)}.
$$
Actual descent is therefore at $j$ unless
$0<W_j-d\ln n\le B/(3Z^\gamma)$. Equality at the lower
boundary is excluded by the strict proposed crossing.
Each possible $j$ removes an interval of length
$O_d(BZ^{1-\gamma})$. The progression count, summed first
over $j$ and then over full words, gives a total cost
$$
 O_d(B^2 Z^{1-\gamma}+B Z^{1-I}).
$$
The true and proposed summands are bounded even on that
exceptional set. Elsewhere replacing the ratio to power $q$
by $e^{-q(W_j-d\ln n)}$ costs $O_q(BZ^{-\gamma})$ per start,
because the latter is at most one. This works for $0<q<1$
as well.

The real offset is already the second coordinate of $B_v o$
for $v$ the word through $j$. Replacing the input $n$ in the
ternary coordinate by zero costs at most a constant times
$3^{-j}$, by the common prefix of branches. Since
$j\ge j(d\ln Z)$, the class count bound gives total cost
$O(Z^{1-d/2})$. Indeed
$$
 \begin{aligned}
 \mathbb E\,3^{-j(d\ln Z)}
 &\le \sum_{k\ge1}3^{-k}\Pr(W_k>d\ln Z)\\
 &\le Z^{-d/2}\sum_{k\ge1}(M_3(-1/2)/3)^k
 \ll Z^{-d/2},
 \end{aligned}
$$
as $M_3(-1/2)/3<1$. This step is unnecessary for a test
independent of the ternary coordinate.

## Binary tests and removal of the full-word restriction

Split $(Z,Z']$ at the thresholds of the full word $w$ where
$j(d\ln t)$ can change. There are at most $B+1$ pieces, with
half-open endpoints assigned by the strict crossing rule.
On a piece write $w=vu$ where $v$ ends at that crossing.
In terms of the odd binary tail $x$ after $w$ the product
of the two binary tests is
$$
 a_0(h_w x)b_0(h_u x).
$$
Its supremum and half-Hölder seminorm are bounded uniformly.
Use one value on each class modulo $2^{b_L+1}$ with
$b_L=\lfloor2(B-L)/3\rfloor$. On the integer points and
in the corresponding Haar integral the error summed over
the whole class costs $O(Z2^{-L}2^{-b_L/2})$.

A refined tail class selects one input class modulo
$2^{L+b_L+1}$, since $h_w$ has binary scale $2^{-L}$ and
unit odd factor. The real weight $e^{-qW_j}t^{dq}$ is
monotone and bounded by one on the piece. Partial summation
of the progression discrepancy thus costs $O(1)$ per refined
class per piece, including any endpoints. Dividing both
error bounds for $w$ by $Z2^{-L}$ gives in total
$$
 O\left(2^{-b_L/2}+(1+B)2^{L+b_L-B}\right)
 \ll(1+B)2^{-(B-L)/3}.
$$
Summing by (8) gives $O((1+B)Z^{1-I})$.

The main integral now has weights $2^{-L-1}$ for the full
words and a Haar integral in the tail after each word.
Restore all omitted words in this integral at cost
$O(Z^{1-I})$ by (8). At fixed $t$, conditional on its
crossing word $v$, the remaining words $u$ to the higher
threshold partition the binary tail up to a null set.
Indeed the unread bits have the original independent law,
and that later crossing is almost surely finite. The suffix
can be empty. The maps $h_u$ scale Haar measure by exactly
the suffix probabilities. Integrating the terminal tail and
summing these probabilities therefore gives $A_v$ in (5).
Conditioning on $L\le B$ during this step could change that
law, which is why the omitted words were restored first.

This proves (6) on the interval, since $I<1/3<\gamma$.
Summing dyadic intervals and absorbing bounded initial
values gives (6) for every real $X\ge2$.
