---
name: theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_proof
desc: |
  Partition at the last odd record. Pass from finite inverse
  words to a function of real position and ternary digits.
  Differentiate on each real section to prove absolute continuity.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:28:47Z
---

# theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_proof

***

Use the notation of the [claim](_index.md). Write
$\theta=\log_2 3$ and $\sigma=1/128$. Haar probability
gives each residue class modulo $3^k$ mass $3^{-k}$.
In the proof we denote interval endpoints by $\alpha,\beta$.
We use $a$ for a normalization and $b$ for a function
on $\mathbb Z_3$.

## 1. Uniform ternary approximation of strict coefficients

For an odd target $v$, let $b_v$ denote the coefficient of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]. Use only positive odd starts in its definition.
There is a continuous bounded function $b$ on $\mathbb Z_3$,
zero on $3\mathbb Z_3$ and bounded below away from zero on
the units, such that
$$
 b_v=b(v)+O((\log v)^{-5})\qquad (v\to\infty,\ v\text{ odd}). \tag{3}
$$
Here and below an ordinary integer in a ternary expression
means its natural image in $\mathbb Z_3$.

The following derivation uses the mass estimate (8) in the proof of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] with its stated uniform constant. For inverse depth $j$
let $K_{j,v}$ be the total mass of its strict inverse row,
with $K_{0,v}=1$. Put $a=(2-\theta)\ln 2$. Since the
convolution in that estimate has mass one, testing by the
constant one gives
$$
 |K_{j+1,v}-K_{j,v}|\ll(1+j)^{-6},\qquad
 |K_{j,v}-a b_v|\ll(1+j)^{-5}.                                \tag{4}
$$
The second inequality uses summation from $j$ to infinity and
the identification of the limit in Sections 4 and 5 of
the proof of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]. These estimates hold uniformly over positive odd $v$.

For a word of $j$ inverse gaps $g_i\ge1$, set
$$
 H_i=\sum_{k\le i}g_k,\quad w_i=3^i2^{-H_i},\quad
 Y_i=\sum_{k\le i}3^{k-1}2^{-H_k},\quad D_i=1-Y_i/v .
$$
The integrality test is $v\equiv Y_j\bmod3^j$ with inverse
powers of two interpreted modulo $3^j$. Indeed one recovers
each inverse step $x_i=(2^{g_i}x_{i-1}-1)/3$ successively.
On an integral word $x_i=vD_i/w_i$ is odd and the strict
test at cut $i$ is
$$
                     D_i 2^{127H_i/128}>3^i .
$$
A strict word contributes $w_j/D_j$ to $K_{j,v}$.
Define the following function of just $j$ low trits,
$$
 b^{(j)}(u)=\frac1a
 \sum_{g_1,\ldots,g_j\ge1} w_j
   \mathbf1_{u\equiv Y_j\bmod3^j}
   \mathbf1_{\{2^{127H_i/128}>3^i\ \text{for }1\le i\le j\}}.
                                                                    \tag{5}
$$
The unrestricted sum of the $w_j$ is $3^j$ by the geometric
series. The function is constant on each residue class.

In fact the strict test in (5) agrees with the full strict
test on every integral word at once if $v\ge2^{260j+10}$,
$j\ge1$. A failed limiting test cannot become successful since
$D_i\le1$. For a successful test with $H_i\le2i$, set
$q_i=3^i 2^{-127H_i/128}<1$. Then
$$
 1-q_i\ge(1-q_i^{128})/128
       \ge 2^{-127H_i}/128\ge 2^{-254j}/128 .
$$
The second inequality uses the positive integer difference
$2^{127H_i}-3^{128i}$. For $H_i>2i$ one has
$q_i\le(3/2^{127/64})^i$ with an absolute margin. On all
words, $Y_i\le(3/2)^i-1$ since $H_k\ge k$. Thus $Y_i/v$
is smaller than the above margins, giving equivalence.
Moreover $|1/D_j-1|\ll(3/2)^j/v$ at this size of $v$.
Summing the unrestricted weights gives
$$
 |K_{j,v}-a b^{(j)}(v)|\ll(9/2)^j/v
                 \qquad(v\ge2^{260j+10}).                       \tag{6}
$$

For any $j,k\ge1$ and $u\in\mathbb Z_3$, choose arbitrarily
large positive odd $v$ congruent to $u$ modulo
$3^{\max(j,k)}$. Such representatives exist by coprimality
with two. Apply (4) and (6) at both depths to the same $v$
and send $v$ to infinity. This proves
$$
 \|b^{(j)}-b^{(k)}\|_\infty\ll j^{-5}+k^{-5}.
$$
The uniform limit $b$ is continuous. The bounds and zero
set follow by the same lifting from the upper and lower
bounds of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] on $b_v$. Finally take
$j=\lfloor(\log v-10)/260\rfloor$ in (4) and (6) and use
$\|b^{(j)}-b\|_\infty\ll j^{-5}$. This proves (3).

## 2. Partition by the last strict odd record

First use the uniform law through $X$. An arrival at an odd
$v$ is strict if, at its arrival time $i$, all earlier states
are larger than $2^{\sigma(i-h)}v$ at the corresponding dates
$0\le h<i$. Such an arrival is a first visit. For arbitrary
positive integer starts, including even ones, its probability is
$$
 \Pr(\text{strict arrival at }v)=
      (2b_v+o(1))/v \quad (X/v\to\infty),\qquad
 \Pr(\text{strict arrival at }v)\ll1/v                         \tag{7}
$$
uniformly in odd $v$. Indeed the odd-start count through $Z$
is $(b_v+o(1))Z/v$ by [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] (1) without extra digits.
It is $O(Z/v)$ also for bounded $Z/v\ge1$ by [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] (2),
and zero for $Z<v$. Arbitrary starts are obtained by initial
halvings, which preserve strictness. Sum at $Z=X/2^e$,
$e\ge0$, first at a fixed cutoff and then by the geometric
tail. This gives (7), with the factor two.

On first entrance at time $t$ take the earliest minimizer
of $2^{\sigma i}T^i x$ among **odd sites strictly before**
$t$. Call that odd site $v$. An omitted path with no such
site only halves until entry, including an immediate entry.
Its probability is $O((1+\log(X/Y))Y/X)=o(1)$, since its
initial value is $2^e y$ for $Y/2<y\le Y$ except on an
immediate entry. A miss has probability $o(1)$ by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]],
as it forces the first tilted minimum site to exceed $Y$.

A selected $v$ is greater than $Y$ and has a strict arrival.
Every earlier even site has larger score than the next odd
one. In the other direction, write $D(v)$ for first entry
from $v$ into $[1,Y]$, and require
$$
 v>Y,\quad D(v)<\infty,\quad
        2^{\sigma i}T^i v\ge v
       \quad(0\le i<D(v),\ T^i v\text{ odd}).                 \tag{8}
$$
Every strict arrival at such a $v$ selects it. Before that
arrival no entry has occurred, and any tie afterward keeps
the first minimizer. Thus (7) can be summed over the qualifying
$v$ without any correction for repeated visits or counting a
start twice.

The contribution with $D(v)>K$ has upper limit
$O((K+1)e^{-cK})$ for some $c>0$ as $Y,X/Y\to\infty$,
for any fixed positive integer $K$. Here is a direct version
of the delay argument in [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]. In $2^h\le v<2^{h+1}$
one has $D(v)\ge h-\log Y$ by halving. Take
$$
 l=\max(K,\lfloor h-\log Y\rfloor)\le h ,
$$
valid for large $Y$ with $K$ fixed. On a qualifying path
$D(v)\ge l$. The last half of the first $l$ departures either
contains no odd step or contains an odd step at some
$i\ge\lfloor l/2\rfloor$. In the latter case (8) and
$T^i v\le3^{J_i(v)}2^{-i}(v+2^i)$ force
$\theta J_i(v)\ge (1-\sigma)i-1$. This is a strict upper
binomial tail since $(1-\sigma)/\theta>1/2$. The first $l$
bits are fair over the whole shell by the parity bijection.
A union bound gives $O(2^h e^{-c l})$ possibilities in that
shell, allowing a change in $c$. Each costs $O(2^{-h})$
by (7). Sum over $h\ge\lfloor\log Y\rfloor$. This proves
the claimed delay bound, without a condition such as
$Y\le X^{0.99}$.

## 3. The entry density as a function of position and trits

Take a binary word $w$ of length $j\ge1$, beginning with one
and ending with zero. A first entrance from above must end at
an even departure. Write $k_i$ for the number of odd departures in its first $i$ steps,
$A_i=3^{k_i}2^{-i}$, and $B_i$ for the integer affine numerator,
so $2^iT^i v=3^{k_i}v+B_i$. Keep only words satisfying
$2^{\sigma i} A_i\ge1$ at every odd departure $i<j$.
For fixed $w$ this is the correct test in (8) for large $v$.
For $i>0$ equality is impossible by unique factorization.
Define
$$
 \tau_w=A_j\max_{0\le i<j}A_i^{-1},\qquad
 C_w=\{u\in\mathbb Z_3:2^j u\equiv B_j\bmod3^{k_j}\},\qquad
 v_w(u)=(2^j u-B_j)/3^{k_j}\quad(u\in C_w).
$$
We have $\tau_w\ge1/2$ by the last even step. Only words
with $\tau_w<1$ are needed. Put
$$
 F_K(r,u)=\frac{1}{r}\sum_{\substack{w\ {\rm kept}\\j\le K}}
  2 A_j\,\mathbf1_{r>\tau_w}\mathbf1_{u\in C_w}\, b(v_w(u)),
 \qquad F(r,u)=\lim_{K\to\infty} F_K(r,u).                    \tag{9}
$$
Read each term as zero off its ternary domain. The function
$v_w$ is continuous there. All terms are nonnegative.

For $y\in(Y/2,Y]$ a given word permits at most one starting
$v$, namely $v_w(y)$. On the integer congruence class this
is an odd integer, positive for large $Y$ at fixed $w$.
It follows $w$ since $3^{k_j}v+B_j\equiv0\bmod2^j$
specifies the unique input class of this word. The inequalities
on earlier sites reduce to $y/Y>\tau_w$ up to a bounded
number of endpoint exceptions per word, by
$T^iv=(A_i/A_j)y+O_w(1)$. Thus (3) and (7) prove
$$
 \limsup_{Y,X/Y\to\infty}
 \sum_{Y/2<y\le Y}
    \left|p_Y(y)-Y^{-1}F_K(y/Y,y)\right|
                 \ll(K+1)e^{-cK}.                             \tag{10}
$$
For fixed $K$ each retained target $v$ is $O_K(Y)$, hence
$X/v\to\infty$ uniformly. In converting $2b_v/v$ use
$v=y/A_j+O_w(1)$, giving $2A_j b(v_w(y))/y+o_K(1/Y)$.
The bounded endpoint exceptions cost $O_K(1/Y)$ in sum.
The omitted portion outside $(Y/2,Y]$, including absence,
has probability $o(1)$. Passing to a fixed proportional
interval in (10) uses bounded linear combinations of the
cumulative laws. Both cumulative laws have the same
$F_K$. For $(0,\beta X]$ just change the upper limit.
The errors in (10) change only by a fixed factor.

For fixed $K$ the points $(y/Y,y)$ for $Y/2<y\le Y$ counted
with weight $1/Y$ integrate $F_K$ and its continuous bounded
transforms in the limit. Indeed approximate $b$ uniformly
by its low-trit functions and use ordinary interval sums
in each of the finitely many ternary classes. The finite
real jump set costs nothing. Thus (10) and monotone
convergence imply $\int F=1$, and
$\|F-F_K\|_1\ll(K+1)e^{-cK}$. The same argument against any
fixed Lipschitz test gives (1), first taking the input limits
and then $K\to\infty$. There is no need to evaluate $F$ itself
on the diagonal of ordinary integers. The finite approximants
give uniform integrability of the discrete scaled masses too.
For the lower half of the target the probability is
$O_{\alpha,\beta}(Y/X)$ in total, since all these
entries must be immediate. Thus replacing their scaled
probabilities by zero changes the lower-half average of
a fixed Lipschitz test by $o(1)$.
In particular, for any sets $S_Y$ of $o(Y)$ sites,
$$
                        p_Y(S_Y)=o(1) .                        \tag{11}
$$
This follows directly by using bounded $F_K$ in (10) at
fixed $K$ and then letting $K$ grow.

## 4. Absolute continuity away from zero

If $u$ is a multiple of three the ternary event of each
term is impossible. In fact $B_j$ is a unit modulo three by
the last odd departure in the word. For every ternary unit
$u$ choose $g\in\{4,\dots,9\}$ with $2^g u\equiv4\bmod9$.
This is possible by the order of two modulo nine. The word
of length $g$ consisting of one and then zeros has
$\tau_w=1/2$, $u\in C_w$, and $v_w(u)$ a ternary unit.
The corresponding term in (9) is bounded below by an
absolute positive constant for every $1/2<r<1$. Hence
$F>0$ precisely on those units up to null sets. Their
product measure is $1/3$.

For almost every fixed $u$, $F(\cdot,u)$ is integrable.
On any compact subinterval of $(1/2,1)$ the function
$G(r)=rF(r,u)$ is increasing with finite variation.
Indeed choose a larger argument below one where it is
finite and use monotonicity. Its variation is a sum
of point jumps from (9). To see $G'=0$ almost everywhere,
remove the finitely many jump terms of $rF_K(r,u)$. The
remaining increasing function has variation tending to
zero on the compact interval, by summability at the larger
argument. The integral of its almost everywhere nonnegative
derivative is at most that variation, by the differentiation
theorem for monotone functions. Off the finitely many
removed jumps the derivative equals that of $G$ wherever
both exist. Take the countable intersection over $K$ and
let $K$ tend to infinity. Therefore
$$
             \partial_r F(r,u)=-F(r,u)/r
                    \quad\text{for almost every }r .
$$

This implies the pushforward is absolutely continuous on the
positive half-line. Here are the details of the null-set step.
At any differentiability point $r$ with $F(r,u)>0$ and
the displayed derivative, some integer $n\ge1$ satisfies
$$
 |F(r,u)-F(t,u)|\ge |r-t|/n\quad
       \text{whenever } |r-t|<1/n
$$
within the interval. For each fixed $n$ restrict that set
of points to an interval of length less than $1/n$.
On this piece $F$ is injective and its inverse on the image
is $n$-Lipschitz. Its inverse image of any null set has
outer measure zero by interval covers of the null set.
Use countably many such pieces and exhaust the real interval.
For a Borel null set in $(0,\infty)$, Fubini now gives
measure zero for its full preimage under $F$. This proves
absolute continuity on the positive half-line. The
lower half contributes $1/2$ at zero and the upper
half contributes $1/6$, giving the atom in the claim.
