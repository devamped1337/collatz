---
name: theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_proof
desc: |
  Sum two potential inequalities over odd parents. The error
  for a general set is controlled by the weight of edges
  crossing its boundary. Count distinct inputs by octave to
  pass to the limit on escape.
tags: []
sources: []
created: 2026-12-25T05:54:07Z
updated: 2026-12-25T05:54:07Z
---

# theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|L15300]].
The only computational inputs are the two residual bounds
and the descent range checked by the
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/_index|integer verifier]].

## 1. Inequalities on residues

For a bounded real function $v$ on the positive odds write
$$
 Kv(y)=\sum_{\substack{g\ge1\\2^g y\equiv1\pmod3}}
        (3/2^g)^s v((2^g y-1)/3).
$$
These are precisely the odd parents of $y$. Indeed
the congruence gives a positive odd integer $x$, and
$3x+1=2^g y$ gives its exact halving count. The series
converges absolutely and uniformly in $y$.

For each row below there exists $v$ depending only on the
residue modulo $M=3^{10}$, with $|v|\le16$, such that
$$
 d\sigma(y)+Kv(y)-v(y)\ge c_d,\qquad
 \begin{array}{c|r}
 d & c_d\\ \hline
 1 & .01601063\\
 -1 & -.042993
 \end{array}                                                       \tag{4}
$$
The functions for the two rows may differ.

Here is the complete finite reduction. The
[program](evidence/main.py) constructs integer vectors
$V=10^8v$ by the iteration specified on the evidence page.
Only their size, norm, and residuals enter the proof.
Changing $y$ by a multiple of $3M$ leaves every parent
unchanged modulo $M$. The $3M$ odd integers from $1$
through $6M-1$ therefore suffice. Residue 0 modulo three
has no parent. For residues 1 and 2 the gaps start at
2 and 1, respectively, and increase by two.

For each nonempty list keep its first 18 gaps. With
$P=10^{20}$ determine the integer $a_g$ by
$$
 a_g^7 2^{8g}\le P^7 3^8 <(a_g+1)^7 2^{8g}.
$$
Lower bound the contribution at $x=(2^g y-1)/3$ in units
of $1/(10^8P)$ by $a_g V(x)$ if $V(x)\ge0$ and
$(a_g+1)V(x)$ otherwise. The first coefficient is
at most $(3/2)^s<2$ and the successive ratio
$4^{-s}<1/4$. Thus the omitted contribution in absolute
value is at most
$$
 16\cdot2\cdot4^{-18}/(1-1/4).
$$
Subtract this bound rounded up in the same units.
The minimum of the resulting lower endpoints for the
left side meets the indicated threshold in each row.
The verifier also checks that each odd $x$ from 3
through $10^6$ has a smaller odd iterate within 1000
returns. By induction from $S1=1$, all those starts
reach one.

## 2. The mass identity and the boundary error

Splitting off the first or last odd return gives
$$
 C_n(x)=x\prod_{i<n}\left(1+\frac1{3S^ix}\right),\qquad
 C_{n+1}(x)=\frac{2^{g(x)}}3 C_n(Sx).
$$
In particular $w_n(x)\le x^{-s}$ and all sums below
converge absolutely. Summing over parents therefore gives
$$
 \sum_{y\in A} w_n(y)Kv(y)=
 \sum_x 1_A(Sx)w_{n+1}(x)v(x).                                    \tag{5}
$$
For $t\ge0$, $0\le1-(1+t)^{-s}\le st$. Consequently
$$
 0\le w_n(x)-w_{n+1}(x)\le\frac{s}{3S^nx}w_n(x).                 \tag{6}
$$

For invariant $F$ excluding one, let $m=\min F$.
Induction and invariance give $m>10^6$, and $S^nx\ge m$
for every $x\in F$. In (5) replace $1_F(Sx)$ by $1_F(x)$.
By (6) the $w_n$ mean of $Kv-v$ on $F$ has absolute
value at most $16s/(3m)<7\cdot10^{-6}$. Taking weighted
means in (4) gives the strict signed inequalities of (1).

At date zero for arbitrary nonempty $A$, subtract
$\sum_{x\in A}w_0(x)v(x)$ from (5). The result is
$$
 \sum_x (1_A(Sx)-1_A(x))w_1(x)v(x)
 +\sum_{x\in A}(w_1(x)-w_0(x))v(x).
$$
Its absolute value is at most
$16 B(A)+16s W(A)/(3\min A)$ by (6).
For instance, if $y$ never returns to itself and $A$
consists of all starts visiting $y$ (including $y$),
the first sum is exactly $-w_1(y)v(y)$. Indeed the
sole edge changing membership starts at $y$.
This proves the lower bound on $R_0(A)$ in (2)
using the first row of (4).

Pair each positive term $x=6k+5\in A$ whose partner
$x-2$ belongs to $A$ with the distinct negative term
there. Since $(x-2)^{-s}>x^{-s}$ each such pair has
negative sum. The remaining positives have total
$W(D_A)$, so $W(D_A)\ge R_0(A)W(A)$. This proves (2)
and finishes (1).

## 3. The limiting weights

For every eventually periodic start the product defining
$C_n(x)$ diverges since each lap multiplies it by a
fixed factor greater than one. On escape the product
converges to a finite positive number. We give the
count needed for this last assertion.

Between odd returns insert the even steps of the shortcut
$T(2u)=u$, $T(2u+1)=3u+2$. No site on this path repeats,
since a repeated site would give a repeated odd site.
Fix $b\ge1$ and consider its sites $y$ in $[2^b,2^{b+1})$.
Let $J$ be the number of odd departures in the next $b$
shortcut steps. The first $b$ departure bits determine
$y$ modulo $2^b$. Indeed, equal bits for two inputs
give a difference after $b$ steps of $3^J$ times
their initial difference divided by $2^b$. Thus each
word occurs at most once among the sites in this interval.

The number with $J>3b/5$ is at most
$(5/2)^b(3/2)^{-3b/5}$, by weighting all binary words
by $(3/2)^J$. For the others, expansion of the recurrence
gives $T^b y\le3^J(2^{-b}y+1)<3\cdot3^{3b/5}$.
Indeed each additive half at step $i$, numbered from
zero, contributes at most $3^J 2^{i-b}$ at the end.
These endpoints are all distinct. Both exponential
bases $(5/2)(3/2)^{-3/5}$ and $3^{3/5}$ are less than
two, as seen by taking fifth powers. Multiplying the
counts by $2^{-b}$ and summing proves
$\sum_i1/S^ix<\infty$, which suffices for the product.

Write $w_\infty(x)=\lim_n w_n(x)$. It is positive exactly
on escape. If $F$ contains an escaping start, domination by
$x^{-s}$ gives a positive limiting denominator and a
limit for $R_n(F)$. The mean of $Kv-v$ tends to zero
by (5), since its numerator is bounded in absolute value
by $16(Z_n(F)-Z_{n+1}(F))$. Both rows of (4) now give
the stated closed interval.

Finally the terms of $U_n$ in (3) approach
$\sigma(x)x^{-s}$ on misses and zero elsewhere, since
one is fixed. For either cutoff the terms of $V_n$
approach $\sigma(x)w_\infty(x)$. Indeed each escaping
start eventually passes either cutoff, and all other
weights tend to zero. All terms are bounded in absolute
value by $x^{-s}$. Sum the limits by domination and
apply (1) to the set of misses at date zero and the
limiting comparison to the escaping set. Both sets
are invariant. An empty set contributes zero.

## 4. Early tilted minima

The tilted values tend to infinity. An even site is
followed by a strictly smaller tilted value, so the
first minimum $z=T^t x$ is odd. For $x\in D_F$ we
therefore have $z\in F$. Write $a_k$ for the parity
at date $t-k$ and $u_k$ for the linear multiplier of
the last $k$ steps, with $u_0=1$. For $1\le k\le t$
the additive terms are nonnegative, so
$$
 u_k\le z/T^{t-k}x<2^{-k/8}.
$$
Thus for $t>0$ and $j$ odd departures,
$R=1/u_t=2^t/3^j>2^{t/8}$. The claimed cutoffs on $j$
follow from $3^{8\cdot556}>2^{7\cdot1007}$ and
$3^{8\cdot742}>2^{7\cdot1343}$. At $t=0$ we have $j=0$.

For $t\ge1008$ the additive correction is
$$
 z-x/R=\sum_{k=1}^t a_k u_k/3
 =\frac12\sum_{k=1}^t(u_k-u_{k-1}/2)
 =\frac14\left(\sum_{k=1}^t u_k-1+u_t\right)<2.55.
$$
Indeed $u_k/u_{k-1}$ is $3/2$ or $1/2$ according to
$a_k$, $\sum_{k=1}^t u_k<1/(2^{1/8}-1)<11.1$, and
$u_t<2^{-126}$. For fixed $z,t,j$ the interval for $x$
has length at most $2.55R$. At most $2.55R/6+1$
integers in it are $5$ modulo six. Each has weight
at most $1.001(Rz)^{-s}$ since $z>10^6$. Their total
weight is below $.43 R^{-1/7} z^{-s}$.

For fixed $t$ sum downwards from the largest allowed
$j$. The geometric factor is $1/(1-3^{-1/7})<7$,
and $R^{-1/7}<2^{-t/56}$. Summing over $t\ge H\ge1008$
costs a factor below $82\cdot2^{-H/56}$ because
$1/(1-2^{-1/56})<82$. Each possible $z$ belongs to
$F$, so the part of $D_F$ with $t\ge H$ has weight
below $.43\cdot7\cdot82\cdot2^{-H/56}W(F)$.
The coefficient is below $.001$ at $H=1008$ and below
$.000015$ at $H=1344$. Subtract these tails from (1).
