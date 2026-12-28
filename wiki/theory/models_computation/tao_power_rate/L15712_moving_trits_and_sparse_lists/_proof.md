---
name: theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/_proof
desc: |
  Exclude low entropy after averaging a cut over the
  first gap. Quantify the weighted block argument and
  resample compatible transitions to predict the gaps.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/_proof

***

For [[theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/_index|L15712]]
write $\log=\log_2$, $\theta=\log 3$. Denote the record
of $k$ gaps by $Y_k=Z\bmod 3^k$. Part (a) uses entropy
and circle rigidity. Part (b) starts afresh in §3.

## 1. Lists above a moving cut

Write $b=\mathbb E G_1$, $h$ for the entropy rate, and
$d_0=\min(h,\theta)>0$. The one-symbol entropy is at
most $b$ by comparison with probabilities $2^{-g}$.
Take a two-sided stationary version. For a block $W$
of $k$ gaps following its full past $P$, let $Y$ be
its own record. Then
$$
 H(W\mid P)=kh,\quad I(W;P)=o(k),\quad
 H(Y\mid P)=kd_0+o(k).
$$
The last identity uses
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
and data processing.

For $0<c<d_0$ any list of at most $2^{ck}$ records
chosen from $P$ has probability $o(1)$ uniformly in
the choice. Indeed for $h\ge\theta$, encoding membership
first bounds the entropy by
$1+k\theta-pk(\theta-c)$ for list probability $p$.
For $h<\theta$, the realized information
$-\log\Pr(W\mid P)$ divided by $k$ tends to $h$ by
the ergodic theorem on one-step conditional information.
The information $-\log\Pr(W\mid Y,P)$ is nonnegative
of mean $o(k)$, so the same normalized limit in
probability holds for $-\log\Pr(Y\mid P)$ by subtraction.
Outside vanishing probability each realized record has
conditional mass at most $2^{-k(c+h)/2}$.

This works for every block of $k$ trits of $AZ$ above
position $l\ge0$ with $A$ any deterministic ternary
unit. Given the gaps through $l$ these trits are an
affine permutation of the fresh record with slope
$A2^{-\sum_{i\le l}G_i}$ modulo $3^k$. Stationarity
makes the bound uniform in $l$ and $A$.

## 2. Two circle maps

Allow varying units $A$ on intervals $I$ of $n$ consecutive
positive depths, $n\to\infty$, provided
$$
 n^{-1}\sum_{l\in I}\|u_l(A)\|_{\mathbb R/\mathbb Z}\to0.
 \tag{1}
$$
Consider the probability
$$
 \lambda_I=(bn)^{-1}\sum_{l\in I}
 \mathbb E\sum_{v=0}^{G_1-1}\delta_{2^v u_l(AZ)}.
$$
Tripling shifts the depth down one. Doubling telescopes
in $v$ since, with $Z'$ the shifted record and $u_0=0$,
$$
 2^{G_1}u_l(AZ)=u_l(A)+u_{l-1}(AZ')\pmod1.
$$
By stationarity and (1) on Lipschitz tests, every
weak limit is invariant under both maps.

For $0<c<c'<d_0$ such a limit gives vanishing mass,
as $k\to\infty$, to any list of $2^{ck}$ trit intervals
of depth $k$. Cover them by the interiors of their
enlargements by one cell at each end. For each $v<V$
the preimages under $2^v$ meet $O(2^v)$ cells per
interval. Use §1 with $c'$ for $l\ge k$, discarding
the condition $v<G_1$ in this upper bound. Smaller
cuts cost at most $k/n$ and the tail costs at most
$\mathbb E(G_1-V)_+/b$. Apply the open-set inequality
for weak convergence at fixed $k,V$, then increase $k$
and finally $V$.

By [[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Rudolph's circle statement]]
every non-Lebesgue component ergodic for the joint action
has zero tripling entropy. If they had positive total
weight, their normalized mixture would also have zero
tripling entropy by affinity of entropy under invariant
decomposition. The depth-$k$ partition into half-open
trit intervals would have entropy $o(k)$ under this
mixture. Markov's inequality on information gives lists
of size at most $2^{ck}$ carrying mass tending to one
there, contradicting the limit bound. Thus every limit
is Lebesgue.

Omitting the sum over $v$ and using only $v=0$ with
normalization $1/n$ gives a measure dominated by
$b\lambda_I$. Its limits are tripling invariant and
absolutely continuous, hence Lebesgue by ergodicity.
For a progression of length $L$ and fixed stride $q$
use a full interval of length $qL$ beginning at the
same cut in (1). The progression mean is dominated by
$q$ times the full mean and invariant in the limit
under $3^q$, so has the same limit. For the random
empirical measures before expectation, every limit in
distribution is supported on $3^q$-invariant laws by
the deterministic endpoint bound. Its barycenter is
Lebesgue, extreme among these laws. This proves
convergence in probability and in mean on continuous
tests. For $A=1$ condition (1) holds uniformly.

For a nonzero integer character $(k_i)$ ignore zero
entries. A single entry is covered by the last result.
Otherwise put $B=\max b_i$ over active indices and
$A_0=\sum_i k_i3^{B-b_i}$. The character is the exponential
at depth $B+qj$ for $A_0 Z$. By separation $B\to\infty$
and $a=v_3(A_0)$ eventually equals the valuation of
the coefficient at $B$, hence is bounded. Use depths
$B-a+qj$ and $A=A_0/3^a$. The leading coefficient after
division is integral and the other powers have nonnegative
exponents for large $L$. Each term contributes a bounded
geometric sum to the numerator in (1). Fourier approximation
proves (a).

## 3. A quantitative block bound

Here $k$ is the gap count of each block. Each has a
finite menu of words of common total duration $e_i$,
possibly different between blocks. Put $d=\sum_i(k+e_i)$.
Let $F$ count concatenations at each record, with weights
the products of nonnegative menu weights $w_i$. For all
sufficiently small $\epsilon>0$, uniformly in $k$, we claim
$$
 \begin{aligned}
 d/k&\ge B(k,\epsilon)
 =T(\log^* k+\lceil\epsilon^{-10}\rceil),
 \qquad \log^* k=\min\{j:k\le T(j)\}\\
 &\Longrightarrow\quad
 \|F\|_\infty\le 2^{4\epsilon d}
 \prod_i\max(\|w_i\|_\infty,3^{-k}\|w_i\|_1).
 \end{aligned}                                                   \tag{2}
$$

Ignore zero products and normalize the weights to probabilities.
Code each gap by $E^g O$ as in the
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof|proof of L14301]].
Set $q=\lceil1/\epsilon\rceil$. For a consecutive piece $J$
let $\mu_J$ be its record law starting afresh and put
$$
 c_J=\prod_{i\in J}\max(\|w_i\|_q^q,3^{-(q-1)k}),\qquad
 P_J=\frac{\log(\|\mu_J\|_q^q/c_J)}{q-1}.
$$
By the cut inequality $P$ is subadditive and
$P_J\le\theta k|J|$. Write $f(m)$ for the supremum
of $P/d$ with $d/k\ge m$ at this $k,q$. It decreases
weakly and belongs to $[0,2]$ by singleton menus.

For an integer $m\ge1$ set
$$
 \ell=\lceil100m/\epsilon\rceil,\quad
 \rho=2^{-(k\ell q/\epsilon)^{10}},\quad
 m_i=\lceil\ell\rho^{-2i}\rceil,\quad M=m_{\lceil4/\rho\rceil}.
$$
We show that if $f(M)>\epsilon$, then
$f(M)\le f(m)-\epsilon^6$. Suppose the drop fails.
Choose adjacent $m_i,m_{i+1}$ with decrease at most $\rho$.
Put $\beta=f(m_i)$ and take $d/k\ge m_{i+1}$ with
$P/d\ge\beta-2\rho$. For every piece
$$
 \beta d_J-O(\rho d)\le P_J\le\beta d_J+O(\rho^2d).
$$
For the upper bound use the definition or $d_J<km_i$.
For the lower bound cut on both sides. Thus each block
has length $O(\rho d/\epsilon)$ since $P_i\le\theta k$.
Split into pieces 1 and 2 with
$d_1/d=\epsilon/16+O(\rho/\epsilon)$. Then
$\theta k|J_2|\ge P_2>e_{J_1}=\sum_{i\in J_1}e_i$.

We detail the finite estimates from the cut and change
of law in L14301. Given low cell $u$ of the first
piece, multiply the upper trits by $2^{e_{J_1}}$.
Their law is $\nu_u*\mu_2$, with $\nu_u$ the conditional
translation law. The shifts are distinct by the last
strict inequality and binary valuation. Put
$h_u=\mu_1(u)^q/c_1$ and
$b_u=\|\nu_u*\mu_2\|_q^q/\|\mu_2\|_q^q$. Then
$$
 \sum h_u\|\nu_u\|_q^q\le1,\quad
 \sum h_u=2^{(q-1)P_1},\quad
 \sum h_ub_u=2^{(q-1)(P-P_2)},\quad b_u\le1.
$$
Discarding classes with $\|\nu_u\|_\infty>2^{-\epsilon^2d/100}$
costs at most $2^{q\epsilon^2d/100}$ in each of the last
two sums. Both original log sums equal
$(q-1)(\beta d_1+O(\rho d))$, so some remaining class
has $\log b_u\ge-O(q\rho d)$.

Tilt the product of $\nu_u,\mu_2$ by
$(\nu_u*\mu_2)(X+Z')^{q-1}$, using $X,Z'$ for the
two draws and $V=X+Z'$. The entropy identity in
L14301 gives
$$
 I(X;Z')+I(X;V)\ll q\rho d,\qquad
 H(X\mid Z')\ge\epsilon^2d/200 .
$$
Indeed both deficits from $-\mathbb E\log\nu_u(X)$
are nonnegative and their weighted sum costs at most
$-\log b_u$. For each window $J$ of $\ell$ blocks
in piece 2 condition on lower digits $G$ of both draws.
Let $A,B',F'$ be the window digits in $X,Z',V$ and
$Q$ the original $\mu_2$ law of this window given only
its own lower digits. Write
$$
 D=\frac{-\log c_J+H_G(B')+q\mathbb E_G\log Q(B')}{q-1}
 \le\min(P_J,\theta k\ell-H_G(B')).
$$
The window inequalities of L14301, summed over all
$\ell$ partition offsets, give
$$
 \begin{aligned}
 \sum\mathbb E D&\ge\ell P_2-O(q\ell\rho d+k\ell^2),\\
 \sum\mathbb E\big(I_G(A;B')+I_G(A;F')\big)&\ll q\ell\rho d .
 \end{aligned}
$$
The sums are over full windows. For the first inequality
the log factors add to $\log\mu_2(Z')$ per partition,
the entropies pay at least $H(Z'\mid X)$, and the two
end pieces cost $O(k\ell)$ from above. For the second
use the chain rule on both pairs, dropping end terms.

Let $t_G$ be the entropy of the first $k$ trits of $A$
given $G$, divided by $\theta k$. Counting first blocks
gives $\theta k\sum\mathbb E t_G\ge H(X\mid Z')-O(k\ell)$.
Thus $\sum\mathbb E t_G\ge\epsilon^2d/(500k)$.
For $t_G\ge\epsilon^4$ and conditional mutual information
sum at most $\sqrt\rho$, we have $D\le3k$. In fact two
atoms of $A$ differing in their first block each have
probability at least $3^{-2k\ell}$, since otherwise all
but $3^{-k\ell}$ of the mass has one first block, violating
the entropy bound. At each atom Pinsker gives total
variation $O(3^{k\ell}\rho^{1/4})$ from the respective
marginals of $B',F'$ given $G$. As $F'=A+B'+c$ with
fixed carry, the law of $B'$ changes by this order under
translation by the difference. Averaging over the subgroup
it generates costs $O(3^{2k\ell}\rho^{1/4})$ and gives
entropy at least $\theta(k\ell-k)$. Entropy changes by
less than one bit, since at distance $\delta$ the cost
is bounded by binary entropy plus $\delta\theta k\ell$.

There are at most $d/k$ full windows. Discarding smaller
$t_G$ and larger mutual information therefore leaves
expected count at least $\epsilon^2d/(1000k)$. On all
full windows $D\le f(m)d_J$ and on these we save at least
$\epsilon k\ell/2$ since $f(m)>\epsilon$. Consequently
$$
 \ell P_2\le\ell f(m)d_2-\epsilon^3 d\ell/2000
                      +O(k\ell^2+q\ell\rho d).
$$
This contradicts $P_2\ge\beta d_2-O(\rho d)$ and
$f(m)-\beta<\epsilon^6$.

Iterate from one at most $\lceil3\epsilon^{-6}\rceil$
times. If $k,m,1/\epsilon\le T(a)$, then $\ell,q\le
T(a+1)$, $\rho^{-1}\le T(a+3)$, and
$M\le T(a+6)$ for small $\epsilon$. Thus $B(k,\epsilon)$
suffices to make $P\le\epsilon d$. Use
$c_{\{i\}}\le\max(\|w_i\|_\infty,3^{-k})^{q-1}$.
Taking $q$th roots costs at most $\theta d/q$ more bits,
proving (2).

## 4. Estimating the list of gap words

Put $\epsilon=L^{-35}$ and start at the least even
$k_0\ge L^{100}$. From the preceding depth $k$, starting
with $k_0$, choose $s=s_i$ the least even multiple of
$k$ at least $kB(k,\epsilon)$. This adds at most
$\lceil L^{350}\rceil+2$ tower levels per depth,
giving the claimed height after $N$ choices.

Take any stationary law of mean at most three. For a
length $s$ word $W'$ of law $p_s$ put
$I_s=-s^{-1}\log p_s(W')$, $h_s=\mathbb E I_s\le3$.
Write $Z_j=-k^{-1}\log p_k(W'_j)$ for its successive
disjoint blocks of length $k$, using bars for averages
over blocks. Under the product comparison $Q=p_k^{\otimes s/k}$
we have
$$
 D(p_s\Vert Q)=s(h_k-h_s),\qquad
 \mathbb E|I_s-\overline Z|\le h_k-h_s+O(1/s)
$$
since $\Pr(I_s-\overline Z>t)\le2^{-st}$ under $p_s$.
For $M=L^{10}$ take $f(x)=x^2$ on $[0,M]$ continued
linearly with slope $2M$. The Jensen gap
$\Delta=\overline{f(Z)}-f(\overline Z)$ dominates
$\overline{(\min(Z,M)-\min(\overline Z,M))^2}$ by
subtracting the tangent at $\overline Z$. Moreover
$$
 \mathbb E\Delta\le
 (\mathbb E f(I_k)+2Mh_k)-(\mathbb E f(I_s)+2Mh_s)+O(M/s).
$$
Telescope this and $h_k-h_s$ over the chosen depths.
The initial potential is $O(M)$, so outside an
$O(L^{-20})$ fraction of scales both $\mathbb E\Delta$
and $h_k-h_s$ are at most $L^{-60}$.

At each remaining scale, except with probability
$O(L^{-10})$,
$$
 \overline{|Z-\overline Z|}\le L^{-16},\qquad
 \overline Z\le M,\qquad \sum_{i=1}^sG_i\le Ms.               \tag{3}
$$
Indeed compare $p_k$ with independent geometric gaps
of mean $2^{M/4}$. Their code costs $M/4+O(g2^{-M/4})$
per gap $g$. The probability that $I_k$ exceeds their
average cost by $t$ is at most $2^{-kt}$. Hence
$\mathbb E(I_k-M)_+\ll2^{-M/4}+2^{-kM/2}/k$.
Use this for the truncated tails, Cauchy on the Jensen
gap, and Markov on the three bounds.

Given any set $\mathcal U$ of at most
$2^{(\theta-1/(4L))s}$ length-$s$ records, outside
probability $O(L^{-10})$ every hit has its true word
on a list of size at most $2^{s L^{-14}}$ at that
record. These lists can depend on the law. To prove
this, group blocks by duration and $\lfloor kZ_j\rfloor$.
Under (3) there are $2^{O((s/k)\log(kL))}$ group
sequences by counting weak compositions of totals at
most $Ms$. For one sequence set $z_j=\lfloor kZ_j\rfloor/k$.
The menus have sizes at most $2^{kz_j+1}$. At any
record (2) with unit weights bounds the count by
$$
 2^{s(\overline{(z-\theta)_+}+O(L^{-25}))}.
$$
Here $d\le(1+M)s$. Thus the $Q$ mass is at most
$2^{s(-\overline{\min(z,\theta)}+O(L^{-25}))}$.
If $\overline Z>\theta$, (3) makes the averaged
minimum at least $\theta-L^{-16}-1/k$. Summing over
all groups and $\mathcal U$ costs at most $2^{-s/(5L)}$
under $Q$. Under $p_s$ this event has probability at
most $5L(h_k-h_s+1/s)$ by binary relative entropy.
Otherwise $\overline{(z-\theta)_+}\le L^{-16}$, so
the count summed over the groups fits the word list.

## 5. A common prediction rule

Set $r=s_N$. At each state $y$ of $r$ trits, draw
a gap by its conditional law given $Y_r=y$, then
the shifted state by its conditional law given this
state and gap. Use fresh randomness at each step,
starting in the stationary state law. The new process
is stationary with unchanged one-step data. Its next
state agrees with $(2^g y-1)/3$ through $r-1$ trits,
so the first $s\le r$ generated gaps give exactly the
initial $s$ trits. Apply §4 to this generated gap law.

Temporarily allow lists of size $2^{(\theta-1/L)s/2}$
at depth $s/2$. Write $A_i$ for a hit at step $i$
starting at zero. Put $m=\lfloor sL^{-8}\rfloor$.
Except with probability $O(L^{-7})$ the first $m$
gaps total at most $s/(16L)$ by Markov. Then a hit
among $0\le i<m$ puts the initial $s$ trits in a set
$\mathcal U$ as in §4. Indeed there are at most
$2^{s/(16L)+1}$ possible prefixes by compositions,
and given a prefix and a listed residue there are at
most $3^{s/2}$ lifts of the initial record. At a good
scale a hit therefore puts the full word on the short
list except for probability $O(L^{-7})$.

Write $p_i$ for the probability assigned by the state
to the gap drawn. For fixed initial state and fixed
word of $s$ gaps, the expectation of $\prod_{i<s}p_i^{-1}$
on drawing that word, with zero elsewhere, is at most
one. The gap factors cancel and the remaining transition
probabilities sum to at most one. Sum over the list and
integrate the resulting exponential tail to obtain
$$
 \mathbb E\left[\mathbf 1_{\{W'\text{ listed}\}}\sum_{i<s}(-\log p_i)\right]
 \le sL^{-14}+O(1).
$$
Averaging the losses truncated at one over the first
$m$ steps and using stationarity thus gives
$\mathbb E[\mathbf 1_{A_0}\min(1,-\log p_0)]\ll L^{-6}$.
Averaging over scales absorbs the bad scales as well.
This last estimate uses only the original one-step data.

Use one-gap outputs through $K=L^8$. For each law the
best predictor has error weighted by the fraction of
lists hit of order at most $L^{-6}$, since
$1-p\le\min(1,-\log p)$ and the mass beyond $K$ is
at most $3/K$. Indeed even sampling from the conditional
law and replacing oversized outputs has this bound.

Consider the finite polytope of stationary transition
flows with gaps at most $K+2\cdot3^r$, mean at most
three, and $2^gy\equiv1+3y'\bmod 3^r$ on transitions.
Each generates such a stationary gap process. In any
original law reduce larger gaps into the interval
$(K,K+2\cdot3^r]$ modulo $2\cdot3^r$. This preserves
compatibility and error for restricted outputs and only
decreases the mean. Finite minimax applied to weighted
error gives one randomized predictor for every law.
Take its modal output with fixed ties at each state.
A mistake then costs the randomized predictor at least
one half, so this loses at most a factor two.

Finally enlarge each original list by reversing up to
$L$ legal gaps through $K$, including all lifts of
the missing trits. The factor at most $(L+1)(3K)^L$
fits the temporary size bound. Apply the resulting
one-step predictor successively with $r$ remaining
trits at each step, stopping on an illegal prediction.
The $L$ extra trits suffice. Up to the first mistake
each original hit remains a hit in its enlarged list
unless a true gap exceeds $K$. By stationarity summing
the weighted errors costs $O(L\cdot L^{-6})$, and
oversized true gaps cost at most $3L/K$. This proves (b).
