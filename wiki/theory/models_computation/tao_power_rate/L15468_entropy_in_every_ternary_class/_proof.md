---
name: theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_proof
desc: |
  Penalize dependence between blocks by giving the trits
  weight less than one. A binary entropy inequality then
  permits replacement by independent integers. The Subspace
  Theorem separates their marked sums at fixed block count.
tags: []
sources: []
created: 2026-12-26T08:03:15Z
updated: 2026-12-26T08:03:15Z
---

# theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_proof

***

For [[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_index|L15468]]
write $P(W)$ for the numerator in forward order and $R_W$ for
its residue. We use the entropy bound at one target for the
smallest slopes. For the others we adapt the separation step
in [[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_proof|L15051]].
We derive the comparison with a marked sum for arbitrary laws
and check separation with the resulting marking probabilities.

## 1. A class and its root

Let $W=BC$ be a cut into forward words of counts $k_B,k_C$.
Then
$$
 P(W)=3^{k_C}P(B)+2^{|B|}P(C).
 \tag{1}
$$
Read $W$ backwards from $y\in\mathbb Z_3$. If the ones in this
order occur at $S_1<S_2<\cdots$ starting at time one, put
$$
 U_j=\sum_{i\le J_j}3^{i-1}2^{-S_i},
 \qquad z_j=2^j3^{-J_j}(y-U_j),
$$
where $J_j$ counts ones through time $j$. These are the
successive inverse states $z_j$ by substitution, and
$2^n U_n=P(W)$. The word stays integral at three exactly when
$$
                       R_W=[2^ny]_{3^k}.
 \tag{2}
$$
Indeed $U_n-U_j$ is divisible by $3^{J_j}$ in $\mathbb Z_3$.
This also realizes any class $R_W=r$ at a common positive
target. Choose a sufficiently large positive integer congruent
to $2^{-n}r$ modulo $3^k$. All the finitely many inverse states
are then positive integers. Doubling produces an even source,
and an integral $(2z-1)/3$ is odd, so the forward parities
are the required ones.

Write $\theta=\log_2 3$, $f(u)=H_2(u)-\theta u$.
For $k/n\to p\le1/3$ apply
[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
to the law in each nonempty class. Its bound is
$\sum_i g(p_i)+o(n)$, uniformly in the target and law, where
$p_i$ are the one-site probabilities. The function $g$ is
$f$ through $1/3$ and its tangent $(1-u)\log_2(3/2)$
thereafter. It is concave, so the bound is at most
$n g(k/n)+o(n)=n f(p)+o(n)$. Average over the classes.

In what follows take $1/3\le p\le p_0$. Use
$$
 \alpha=H_2(p),\quad c=\theta p,\quad a=1-c,\quad
 A=\log_2(2\max(p,1-p)).
$$
We have $0<c\le1-A$ and $a>0$. Indeed $(1-p)3^p$ decreases
on $[1/3,1/2]$ from a value below one. On $[1/2,p_0]$ use
$p3^p\le1$, with strict inequality at $1/2$.

## 2. How much one bit can cost

Write $H$ for entropy, $D$ for relative entropy, and $I$ for
mutual information, all in bits. For independent bits $X,B$,
with $\pi$ the Bernoulli law of parameter $p$, we claim
$$
 1-H(X\oplus B)\le D(B\Vert\pi)+A(1-H(X)).
 \tag{3}
$$
The first argument of $D$ stands for the law. For any strictly
positive reference law $\nu$ on a finite alphabet,
$$
 D(\mu\Vert\nu)=\sup_h\{\mathbb E_\mu h-\log_2\mathbb E_\nu 2^h\}.
$$
Jensen applied under $\mu$ to $2^h\nu/\mu$ gives the upper
bound on the expression. For equality take $2^h=\mu/\nu$,
approximating zero values by positive ones.

Normalize $h$ by $(2^{h(0)}+2^{h(1)})/2=1$ and put
$g_j=\mathbb E h(X\oplus j)$. Jensen gives
$(2^{g_0}+2^{g_1})/2\le1$, and the formula with fair reference
gives $g_j\le u=1-H(X)$. The law $\pi$ mixes the fair law and
a point mass with the latter weight $r=|2p-1|$. Thus
$$
 \begin{aligned}
 \mathbb E h(X\oplus B)-D(B\Vert\pi)
 &\le\log_2\mathbb E_\pi 2^g\\
 &\le\log_2(1-r+r2^u)\le Au .
 \end{aligned}
$$
The logarithm on the last line lies below its chord on
$[0,1]$ by convexity. Take the supremum in $h$ for (3).
If $X$ is constant and $B$ is fixed at a symbol of maximal
reference mass, (3) is an equality. Thus $A$ is optimal.

Let $B$ now be a random forward block of length $d$ and fixed
count $m=pd+o(d)$. Let $U$ be a $d$-bit integer and $G$
finite side information with $I(B;U,G)=o(d)$. Set
$V=[U-P(B)]_{2^d}$. We claim
$$
 d-H(V\mid G)
 \le \alpha d-H(B)+A(d-H(U\mid G))+o(d).
 \tag{4}
$$
Read integer bits from the low end. Given both input prefixes
of length $i$, the first $i$ bits of $V$ are fixed. Earlier
ones have known coefficients because $m$ is fixed. A one
at position $i$ contributes $2^i$ times an odd number, and
all later terms vanish modulo $2^{i+1}$. Thus the next
output bit is the XOR of the next inputs up to a known flip.
Giving both prefixes and $G$ in the chain rule can only
decrease the sum of output entropies.

For each such conditioning, replace the next two input bits
by independent ones. Use the law of the word bit given just
its own prefix, and that of the integer bit given its own
prefix and $G$. Summed over $i$, the mean divergences from
the actual joint laws to the replacements equal
$$
 H(B)+H(U\mid G)-H(B,U\mid G)=I(B;U,G)=o(d),
$$
by expanding the two product factors in the chain rule.
Hence the summed change in the mean XOR entropies is $o(d)$.
Indeed Jensen gives
$D(\mu\Vert\nu)\ge-2\log_2\sum_x\sqrt{\mu(x)\nu(x)}$.
The sum inside the logarithm equals one only at equality
of the laws. By compactness and continuity of XOR entropy
on this finite alphabet, every fixed positive change costs
a fixed positive divergence.

Apply (3) to the replacements. The summed mean divergences
of the word bits from $\pi$ equal
$$
 -m\log_2 p-(d-m)\log_2(1-p)-H(B)
                      =\alpha d-H(B)+o(d).
$$
The integer deficits sum to $d-H(U\mid G)$. This proves (4).

## 3. Choosing a law with little dependence between blocks

Fix $0<\tau<1$ and put
$$
 F_\tau(W)=H(W)-\alpha n+\tau(cn-H(R_W)).
$$
Let $\beta$ be the supremum of the upper limits of
$F_\tau(W)/n$ over all sequences of laws at this $p$ with
fixed count at each length and uniform $o(n)$ discrepancy
on their supports. Allow subsequences of lengths tending
to infinity. The rates are bounded and the family is
nonempty by rounding $pj$ down at each cut. A diagonal
sequence attains the rate $\beta$. At stage $j$ take a
larger length with discrepancy at most $n/j$ and rate
above $\beta-1/j$.

For fixed $K$ cut at $\lfloor in/K\rfloor$, $0\le i\le K$.
On average, conditioning on the list of block counts loses
at most $K\log_2(n+1)$ in $F_\tau$, since it decreases
$H(R_W)$ on average. Keep a list with at least the average
rate. The conditioned sequence still has limiting rate
$\beta$, by its definition. This choice may depend on $K$.

For a cut $BC$ between blocks, (1) shows that $R_C$ can be
read from $R_W$, by removing the unit $2^{|B|}$ on the low
$k_C$ trits. Given $C$, knowing $R_W$ is equivalent to
knowing $R_B$. Consequently
$$
 \begin{aligned}
 H(R_W)&\ge H(R_C)+H(R_B\mid C)\\
       &\ge H(R_C)+H(R_B)-I(B;C),\\
 F_\tau(W)&\le F_\tau(B)+F_\tau(C)-(1-\tau)I(B;C).
 \end{aligned}
$$
Each block $B_i$ of length $d_i$ has discrepancy at most
twice the original one and $d_i\sim n/K$. Its marginal law
therefore has $F_\tau(B_i)\le\beta d_i+o_K(n)$. Iterating
the cut inequality gives
$$
              \sum_i H(B_i)-H(W)=o_K(n).
 \tag{5}
$$
Indeed, the sum of the mutual informations in the cuts
is the left side by the chain rule. Its product with
$1-\tau$ is at most $\sum_i F_\tau(B_i)-F_\tau(W)=o_K(n)$.
Here $o_K(n)/n\to0$ with $K$ fixed. The left side of (5) bounds
the mutual information of each block with all the others
jointly, by subadditivity. At $\tau=1$ this deduction
would lose its positive coefficient.

## 4. Replacing one block at a time

Write $l_i,r_i$ for the left and right cuts of block $i$,
$n_i$ for the count through $r_i$, and
$b_i=2^{l_i}3^{k-n_i}$. Then $P(W)=\sum_i b_i P(B_i)$.
Use independent marks with probabilities $\lambda_i\le1-A$.
Each marked block will contribute an independent uniform
$d_i$-bit integer in place of $P(B_i)$, each other block
zero. The marks and fresh integers are independent of $W$.

Fix any previous marks and let the current residue be
$S=[T+b_i P(B_i)]_{3^k}$, with $T$ the other terms including
earlier replacements. Put $d=d_i$ and take a fresh uniform
$d$-bit integer $U$. Set
$$
             G=[T+b_iU]_{3^k},\qquad V=[U-P(B_i)]_{2^d}.
$$
By (5), $I(B_i;U,G)=o_K(n)$, since $U,G$ are obtained
from the other blocks and independent randomness. Each term
in $P(B_i)$ at position $j$ is at most
$2^{j+c(d-j)+o_K(n)}$ by the count on the remaining suffix.
Since $c<1$, $Q=\lfloor P(B_i)/2^d\rfloor$ has entropy
$o_K(n)$. We have
$$
 U-P(B_i)=V-2^d(Q+e),\qquad
 e=\mathbf 1_{\{U<[P(B_i)]_{2^d}\}}.
$$
Thus $S,V,Q,e$ determine $G$. As $V$ is uniform,
$$
 H(S)\ge H(G\mid V)-o_K(n)=H(G)+H(V\mid G)-d-o_K(n).
$$
Translation at each fixed $U$ gives
$$
 d-H(U\mid G)=H(G)-H([T]_{3^k})\ge0.
$$
Insert (4) to get
$$
 H(S)\ge\lambda_i H(G)+(1-\lambda_i)H([T]_{3^k})
               -(\alpha d-H(B_i))-o_K(n).
$$
Indeed the inequality first holds at $\lambda_i=1-A$
and decreasing $\lambda_i$ only lowers the right side.

Iterate over the fixed number of blocks, averaging over
the marks. There are only finitely many branches at fixed
$K$, and the total cost is $\alpha n-H(W)+o_K(n)$ by (5).
With $M$ the set of marked indices and $U_i$ now denoting
the independent replacement integers, this gives
$$
 H(R_W)\ge
 H\left(\left[\sum_{i\in M}b_i U_i\right]_{3^k}\ \middle|\ M\right)
             -(\alpha n-H(W))-o_K(n).
 \tag{6}
$$

## 5. Separation at fixed block count

Take $0<\delta<1/2$ and $0<\epsilon<c\delta/8$. Omit the
first $\lceil\delta K\rceil$ blocks and use probability $c$
on the rest. Let $L(s)$ be the total length of unmarked
blocks ending by cut $s$, for integer $0\le s\le n$.
Except on probability $O(1/(K\epsilon^2))$,
$$
                L(s)\ge\min(s,as+c\delta n)-2\epsilon n
                \qquad(0\le s\le n).
 \tag{7}
$$
At block boundaries the mean is at least the minimum
minus one, since the omitted length is at least $\delta n-1$.
The centered sums there have independent increments and
final variance at most $\sum d_i^2=O(n^2/K)$. The chance
of ever exceeding $\epsilon n$ in absolute value is at
most this variance divided by $\epsilon^2n^2$. Indeed,
conditioning at the first crossing leaves future increments
centered. Absorb a partial block and the rounding error
for sufficiently large fixed $K$ and then large $n$.

For every mark set with the initial omission and (7), the
sum in (6) determines all its marked integers for sufficiently
large $n$.
Otherwise take collisions along an unbounded sequence,
writing each unmarked entry as zero. Subtract the lists
and divide the difference of sums by $3^k$ to obtain
$$
 D_0=\sum_i 2^{l_i}3^{-n_i}\Delta U_i\in\mathbb Z.
$$
The first differing block has a term of valuation at two
in $[l_i,r_i)$, strictly below all later valuations.
Hence $D_0\ne0$. Write $|D_0|=2^{xn}$. Then
$$
                 \delta-o(1)\le x\le a+o(1).
$$
The lower bound follows from the valuation and integrality.
For the upper bound each summand has size at most
$2^{a r_i+o(n)}$, since $n_i=p r_i+o(n)$.

Keep every maximal nonempty run of agreeing blocks with
cuts $s,t$ such that $s\le(x-\epsilon)n/a$. These include
the initial run. Subtract from $D_0$ the terms ending by
$s$ and call the result $Z_s$. In particular $Z_0=D_0$.
Writing $k_s$ for the count through $s$, we have
$$
 |Z_s-D_0|\le 2^{as+o(n)}=o(|D_0|),
 \qquad |Z_s|_3\le3^{k_s}.
$$
The second bound uses the integrality of $D_0$ and the
denominator of the discarded sum. Since $Z_s\ne0$, a
differing block follows the run. If its right cut is $r$
then $t\le\nu_2(Z_s)<r$. The next run starts at or after
$r$ and contains at least one whole block. Thus the
successive valuations differ by at least $\min_i d_i$.

Pass to a subsequence with a fixed number $m$ of retained
runs. No fixed nonzero rational linear relation among the
ordered coordinates $Z_s$ can recur. Among its nonzero
terms, the first would eventually have strictly smallest
valuation at two. Take the coordinate forms at two and
three. At infinity retain $Z_0$ and subtract $Z_0$ from
every other coordinate. These systems are fixed and
independent at each place. Use $|q|_v=v^{-\nu_v(q)}$ at
the two finite primes. The first coordinate contributes
at most $xn-t$ to the binary log of the product of the
absolute values. For $s>0$ the discarded sum is nonzero
by the same first-difference valuation argument. Each later
coordinate contributes at most
$$
              as+\theta k_s-t+o(n)=s-t+o(n).
$$
Multiplication by $3^k$ clears all denominators, preserves
the product, and gives an integer vector $w$ of sup norm
at most $2^{O(n)}$.

For $m\ge2$ invoke the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at these three places. For each fixed $\gamma>0$ the
nonzero integer vectors with product at most
$\|w\|_\infty^{-\gamma}$ lie in finitely many proper
rational subspaces. Hence the product cannot be
$2^{-\Omega(n)}$ on a subsequence. Choosing $\gamma$
small enough using the norm bound would give a recurring
relation. For $m=1$ the product is at least one directly
by integrality. Thus the total retained length is at most
$xn+o(n)$.

But all unmarked blocks ending by
$\lfloor(x-\epsilon)n/a\rfloor$ lie in these runs. This
cut lies between zero and $n$ for large $n$. By (7) their
total length divided by $n$ is at least
$$
 \min\{(x-\epsilon)/a,\ x-\epsilon+c\delta\}
                                  -2\epsilon-o(1).
$$
The excess over $x$ is at least
$\min\{(cx-\epsilon)/a-2\epsilon,c\delta-3\epsilon\}-o(1)$,
bounded away from zero by the choices above. This proves
separation.

## 6. Taking the limits

For every separated mark set the entropy of the sum is
the marked length. Over all mark sets the expected marked
length is $c(n-\lfloor\lceil\delta K\rceil n/K\rfloor)$.
The loss from bad sets is at most
$O(n/(K\epsilon^2))$. By (6) the optimizing sequence
therefore satisfies
$$
 \begin{aligned}
 F_\tau(W)
 &\le (1-\tau)(H(W)-\alpha n)\\
 &\quad +O\bigl(n(\delta+1/K+1/(K\epsilon^2))\bigr)+o_K(n).
 \end{aligned}
$$
Here $H(W)\le\alpha n+o(n)$ by comparison with independent
bits of parameter $p$. Take $n$ to infinity at fixed $K$,
then $K$ to infinity and finally $\delta$ to zero, choosing
$\epsilon$ for each $\delta$. This gives $\beta\le0$.
For any law in the statement,
$$
 H(W\mid R_W)-nf(p)=F_1(W)\le F_\tau(W)+(1-\tau)cn.
$$
Let $\tau$ increase to one after taking the upper limit
of the rates. This proves the entropy bound.

## 7. From a single class to the whole frequency set

A uniform law on one nonempty class gives its logarithmic
size as conditional entropy. The bound holds for any
choice of class at each length, hence for the maximum.
Conversely, each conditional law has entropy at most the
logarithm of its class size, giving the asserted equivalence.
Reversal increases the maximum discrepancy by at most a
factor of two, by subtracting a prefix count from $k$.
For $k/n\to p$, an allowance $C_n=o(n)$ about the line
$j k/n$ therefore meets the hypothesis in either order.
Apply (2) and the upper bound. For $C_n\to\infty$ the
minimum in [[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
gives the matching lower bound with the last bit, unit,
and offset restrictions. Indeed $f(p)>0$ throughout
our range. At $p_0$ the entropy strictly exceeds
$-\log_2 p_0=\theta p_0$, and $f$ is strictly concave
with $f(0)=0$. Thus $k/n$ stays in a compact subinterval
below the positive zero of $f$.

For each $\xi>0$ some fixed $\rho>0$ gives the count bound
$2^{n(f(p)+\xi)}$ in each class for inverse discrepancy
at most $\rho n$ from $pj$, for all sufficiently large $n$.
Otherwise a sequence of violations at increasing lengths
and $\rho\to0$ contradicts the maximum bound. At any root
the union over counts costs a factor of at most $n+1$.

For each path of limiting frequency $p$ the discrepancy
test holds for all large $n$. Indeed the errors past some
fixed date are bounded by $\rho j$, and the earlier errors
are fixed. At each threshold $N$ the paths passing the test
for every $n\ge N$ have covers at each depth $n\ge N$ by
the cylinders just counted, of diameter at most $2^{-n}$.
Each such part thus has upper box dimension at most
$f(p)+\xi$. Use packing dimension in the form of the
infimum, over countable covers, of the supremum of their
upper box dimensions. It dominates Hausdorff dimension
since the latter is countably stable and bounded by upper
box dimension on each part. The countable cover over $N$
and then $\xi\downarrow0$ give both upper bounds. At each
unit root L15041 supplies the Hausdorff lower bound already
on the subset with bounded discrepancy, unit states, and
the prescribed offset bound.
