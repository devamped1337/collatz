---
name: theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_proof
desc: |
  Compare digit entropies after linearization. Recover
  coefficients by interpolation at separated prefixes
  and bound exceptional changes of the original law.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_proof

***

For the [claim](_index.md) we first prove an entropy
estimate that allows a small change of the input law.
We then read a polynomial from its values at several
short prefixes. Those values provide extra randomness
in the output digits if the coefficients have entropy
of positive rate.

## 1. Entropy one trit at a time

Use binary logs and set $\theta=\log_2 3$. The reference
gap law is $\pi$, with a finite exponential moment
and $0<s=H(\pi)<\theta$. Let $G=(g_1,\ldots,g_n)$ and
$$
 X=\sum_{i=1}^n 3^{i-1}2^{-(g_1+\cdots+g_i)}
                     \pmod{3^n}.
$$
Index trits from zero, least significant first.
Use $X_{<i}$ for all trits below index $i$.
Write $\mu_n$ for the law of $X$ under $\pi^n$.

Suppose $G$ has a possibly different law and $T$
is a finite auxiliary variable with
$$
          \mathbb E_T D(\mathcal L(G\mid T)\Vert\pi^n)=o(n).     \tag{1}
$$
The divergence is in bits. Both $D(\mathcal L(G)\Vert\pi^n)$
and $I(T;G)$ are then $o(n)$ since their sum is the
left side. We will use
$$
 \sum_{i<n}\mathbb E_T\left|
       H(X_i\mid X_{<i},T=t)-s\right|=o(n),                    \tag{2}
$$
where the expectation is over the values $t$ of $T$.
The entropy inside the absolute value averages over
the earlier trits under that conditional law.

Under the reference measure let $h_m$ be the conditional
entropy of trit $m-1$ given the earlier trits.
Revealing the first gap when computing $h_{m+1}$
can only decrease entropy. Given the gap, the next
$m$ trits are an invertible affine transformation of
the offset on the remaining $m$ gaps. Its multiplier
is a power of two, a unit at three. This permutation
respects every lower precision, so $h_{m+1}\ge h_m$.
By [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] on lists of one gap, $H(\mu_n)/n\to s$.
The count in its record is deterministic here. Hence
$h_m\uparrow s$.

Fix $m$. For $i\ge m-1$ give the actual first $i+1-m$
gaps as well as $T$ and $X_{<i}$. With the preceding
gap prefix fixed the next $m$ trits are again an
invertible affine transformation of those from the
next $m$ gaps. By the chain rule, the sum over $i$
of the expected divergences of these gap blocks
given the preceding gaps and $T$, relative to $\pi^m$,
is at most $m$ times the left side of (1). Each
single-gap term is counted at most $m$ times.
Pinsker's inequality and Cauchy give total expected
variation $o_m(n)$. Passing to the $m$ trits and
using continuity of conditional entropy on the
fixed finite alphabet gives
$$
 \sum_{m-1\le i<n}\mathbb E_T
       (h_m-H(X_i\mid X_{<i},T=t))_+=o_m(n).
$$
Indeed giving those preceding gaps only lowers the
entropy, and the positive part is convex. First take
$n\to\infty$, then $m\to\infty$. This bounds the
total negative part relative to $s$ by $o(n)$.

For the opposite bound note that $-\log_2\pi(g)$
under $\pi$ has a finite exponential moment, since
$\pi(k)$ decays exponentially. Values with zero mass
are omitted. For any sufficiently small fixed $a>0$,
if $V$ denotes the sum of the $n$ centered information
values, then
$$
 a\mathbb E V\le D(\mathcal L(G)\Vert\pi^n)
                 +\log_2\mathbb E_{\pi^n}2^{aV}
                 \le o(n)+O(a^2 n).
$$
The first inequality follows by taking divergence
against the reweighted probability proportional to
$2^{aV}\pi^n$, or first truncating $V$ from above.
Let $a$ tend to zero after taking the limit in $n$.
Thus $H(X\mid T)\le H(G)\le sn+o(n)$ by the bound
on cross entropy. This gives the positive part in
(2). It also gives
$$
                  H(G\mid X)=o(n),\qquad
                 \mathbb E\sum_{i=1}^n g_i=O(n),               \tag{3}
$$
using the lower bound for $H(X)$, and for the second
assertion the same divergence inequality with the
sum of the gaps.

## 2. Two elementary concentration estimates

There is $c_0>0$ such that the largest atom of $\mu_n$
is $O(2^{-c_0 n})$. Indeed extend the reference law
to an infinite string. Its code has a first nonconstant
trit, at some one-based position $b$, by the positive
entropy rate. Let the largest probability for that
trit be $q<1$. At every position $m\ge b$ reveal the
first $m-b$ gaps. These determine all earlier trits
because the first $b-1$ trits of a fresh code are
constant. The next trit is a permutation of the
nonconstant one. Conditioning just on the earlier
trits gives a mixture and the same upper bound $q$.
Multiply the bounds to obtain $q^{n-b+1}$ for $n\ge b$.

More generally let $Z_1,\ldots,Z_a$ be independent
ternary residues at precision $n$ with largest atom
at every precision $h\le n$ bounded by $C2^{-\lambda h}$
for fixed $C,\lambda>0$. For every polynomial $P$
of bounded degree with coefficients integral at three,
at least one a unit, we have uniformly
$$
          \Pr(P(Z_1,\ldots,Z_a)=0\bmod3^h)
                       \le C'2^{-c' h}\qquad(1\le h\le n).     \tag{4}
$$
The constants depend on the degree bound, number of
variables and the stated atom bounds. Use induction on
the dimension, with the unit constant case immediate.
For degree bound $D\ge1$ choose a coefficient in the
last variable whose polynomial on the earlier variables
has a unit coefficient. Its evaluated valuation is less
than $h/2$ except with exponentially small probability
by induction. Fix such earlier variables. There cannot
be $D+1$ solutions in distinct classes modulo $3^u$
with $u=\lfloor h/(2D)\rfloor$ for large $h$. Lagrange
interpolation at such points would give coefficients
of valuation at least $h-D(u-1)>h/2$, since all the
denominators have valuation at most $D(u-1)$.
The at most $D$ classes cost exponentially little
by independence. Bounded $h$ is absorbed in $C'$.

## 3. A digit comparison

Here is the entropy argument used for both kinds of map.
Use a gap word satisfying (1). Take finite data $C,R$
determined by $T$, with $R$ a vector of a fixed number
of trit strings of length $n$. Use $R_{<i}$ for all
their earlier digits. Consider one output $Y$ with the
following description outside an event specified by $C$
of probability $o(1)$.

For all but $o(n)$ initial output trits, use a position
$j=i-r$ on $X$ with $r\ge0$ fixed by $C$, $r=o(n)$.
The past $C,R_{<i},X_{<j}$ determines $Y_{<i}$. At
the current position the output trit is a Latin square
in $X_j$ and one fixed coordinate of $R_i$, with
the square determined by that past. This means that
fixing either argument gives a permutation of the
other. We show that
$$
 H(Y)\le sn+o(n)\quad\Longrightarrow\quad
       \sum_{i<n} H(R_{h,i}\mid C,R_{<i})=o(n)                  \tag{5}
$$
for the selected coordinate $h$.

Write $Q_i=\mathcal L(R_i\mid C,R_{<i})$ and
$P_j=\mathcal L(X_j\mid T,X_{<j})$. In the lower
bound on $H(Y)$ obtained by conditioning each trit on
the displayed past, we can lower bound using $Q_i\otimes P_j$ for
the current pair at total expected entropy cost $o(n)$.
The comparison averages also over $T$ given the past.
To check the lower bound, fix $C=c$ outside the
exceptional event and one tested pair. Write
$B=(C,R_{<i},X_{<j})$ and
$P'_j=\mathcal L(X_j\mid B)$. The expected divergence
at this $c$ of the actual conditional law of
$(R_i,X_j)$ given $B$ from $Q_i\otimes P'_j$ is
$$
 I(R_i;X_{\le j}\mid R_{<i},C=c)
             \le I(R_i;X\mid R_{<i},C=c).
$$
This is the divergence chain rule, first comparing
the law of $R_i$ with $Q_i$, then giving $X_j$.
Sum over tested positions and average over $C$.
The result is at most $I(R;X\mid C)\le I(T;G)=o(n)$.
By Pinsker, Cauchy and continuity of trit entropy
the total expected entropy error is $o(n)$. Finally
$P'_j=\mathbb E[P_j\mid B]$ since $T$ fixes $C,R_{<i}$.
Concavity bounds the output entropy for
$Q_i\otimes P'_j$ below by the conditional average of
the corresponding entropies for $Q_i\otimes P_j$.
This gives the required lower bound.

The independent Latin square output has entropy at
least $H(P_j)$ by concavity. It has a uniform positive
gain whenever $H(P_j)\le(s+\theta)/2$ and the marginal
of $Q_i$ on coordinate $h$ has entropy at least any
chosen $\eta>0$. Indeed distinct columns act by
permutations whose relative permutation has no fixed
point, hence is a three-cycle. Equality in concavity
would force $P_j$ uniform. Compactness gives the
uniform gain, since there are finitely many squares.

By (2) the sum of the expected $H(P_j)$ over tested
positions is at least $sn-o(n)$. If the sum on the
right in (5) were at least a fixed positive multiple
of $n$ on a subsequence, a positive proportion of
the pairs $(i,T)$, weighted by their probabilities,
would have the specified marginal entropy at least
some fixed $\eta>0$. It depends only on $i,T$.
Except on total weight $o(n)$ the mean of $H(P_j)$
given $i,T$ is at most $s+(\theta-s)/4$ by (2),
since the position shift at fixed $T$ is constant.
For each such pair a fixed positive fraction of input
pasts has $H(P_j)\le(s+\theta)/2$. The gain would
be linear in $n$, contradicting the entropy bound
on $Y$. This proves (5).

## 4. Values at several short prefixes

Let $M$ be the random vector of $D+1$ coefficients
on the [card](_index.md). At least one nonconstant
coefficient has valuation $o(n)$ uniformly, with
valuation of zero set to infinity. Assume (1) with
$T=M$ and $H(M(X))\le sn+o(n)$. Given $M$, take
$D+1$ conditionally independent samples of the gap
word with the stated conditional law. Use $G_h,X_h,Y_h$
for the word, offset and output on track $h$.
Each track retains the original entropy bound on
its output. The joint conditional divergence from
independent reference words is $o(n)$ by additivity.

Choose $L\to\infty$ with $L=o(n)$ so this divergence
and the uniform bound on the least nonconstant
valuation are both $o(L)$. Take $x_h$ the least
residue of $X_h$ modulo $3^L$. With probability
$1-o(1)$,
$$
  v=\sum_{h<h'} v_3(x_h-x_{h'})<L,\qquad
                    r_h=v_3(M'(x_h))<L
                              \quad\text{for every }h.         \tag{6}
$$
To see this keep the actual law of $M$ and first
use independent reference words. A large pair
valuation costs exponentially little in $L$ by
Section 2, and there are boundedly many pairs.
For $M'$ divide out the common power of three from
the coefficients. Its exponent is at most the
original bound plus $\log_3 D$, since differentiation
multiplies by an integer from one through $D$.
Apply (4) at precision $L-o(L)$ to the remaining
polynomial. Thus the reference failure probability
is at most $2^{-cL}$ for large $L$. If the actual
failure probability is $a$, the binary divergence
is at least $acL-1$. This proves (6).

Let $C$ consist of the anchors $x_h$, the success flag
in (6) and the $r_h$ on success. Its entropy is $o(n)$.
Use $T=(M,C)$ in (1) for each track. This adds at
most $H(C)$ to the original conditional divergence.
Let $R_h=M(x_h)\bmod3^n$ and $R$ be their vector.
On (6), given $C,R_{<i}$ for $i\ge L$, the Vandermonde
system fixes all coefficients modulo $3^{i-v}$ by
the adjugate identity. At $i=n$ the residual entropy
is at most $(D+1)L\theta$ on this event and at most
$(D+1)n\theta$ on the exceptional event. Hence
$$
                         H(R\mid C)\ge H(M)-o(n).              \tag{7}
$$

Fix a track $h$. For $2L\le i<n$ use $j=i-r_h$ on
that input. The history $C,R_{<i},X_{h,<j}$ determines
the earlier output digits. The next digit satisfies
$$
          Y_{h,i}=R_{h,i}+u X_{h,j}+
                    \text{known carry}\pmod3,\qquad u\ne0.      \tag{8}
$$
Indeed the difference $M(z)-M(x_h)$ for a given
$z\equiv x_h\bmod3^L$ is determined modulo $3^{i+1}$
by the known coefficients modulo $3^{i-v}$, since
$L>v$. Take $z$ the truncation before $j$. The
derivative there has valuation $r_h$ and its leading
unit digit is known, since $i-v>L>r_h$ and $j>L$.
The unknown increment of the input contributes its
first trit times this unit at position $i$, with the
remainder zero modulo $3^{i+1}$ since $2j\ge i+1$.
This proves (8), including the determination of the
earlier digits.

Apply (5) to each track. The sum of the separate
conditional entropies on the right of (5) over all
tracks bounds $H(R\mid C)$ from above by the chain
rule. This gives $H(R\mid C)=o(n)$, so (7) proves
$H(M)=o(n)$.

## 5. Isometries in two variables

For the separate isometry assertion, $M$ is a single
residue. Take $C$ empty, $T=R=M$ with one track and
$j=i$. The two lower prefixes determine the lower
output, since either argument can be changed by a
multiple of $3^i$ without changing the output there.
At a fixed history each of the two current trits,
with the other fixed, permutes the output trit by
preservation of the valuation of differences.
This is the Latin square property. Equation (5)
gives $H(M)=o(n)$.

## 6. Counting the exceptional maps

For any fixed $\epsilon>0$ it suffices to exclude
contrary sequences with $n\to\infty$ and the proposed
constant $c$ tending to zero. This gives a positive
constant by choosing $c$ successively smaller and
$n$ arbitrarily large if none works.

If at least $2^{\epsilon n}$ coefficient vectors put
probability $2^{-o(n)}$ or more in the same set of
size $2^{sn+o(n)}$, choose $M$ uniformly from them.
Given $M$, use the original gap law conditioned on
that event. The conditional divergence is $o(n)$ and
the output entropy is at most $sn+o(n)$. With the
stated nonconstant coefficient restriction Section 4
contradicts $H(M)\ge\epsilon n$.

For the overlap count the nonconstant coefficient
restriction is automatic along a contrary sequence.
If all nonconstant coefficients vanish modulo $3^h$,
the output is in one class modulo $3^h$. By Section 2
overlap $2^{-o(n)}$ requires the maximal such $h\le n$
to be $o(n)$ uniformly on the chosen list. There is
one common target set as above. Indeed the gap
information sum $-\sum_i\log_2\pi(g_i)$ exceeds
$(s+\delta)n$ with exponentially small probability
for each fixed $\delta>0$, by its exponential moment.
The remaining words number at most $2^{(s+\delta)n}$
and determine their output residues for the original
code $X$. Choose $\delta$ decreasing to zero sufficiently
slowly that the omitted mass is less than half the
common mass lower bound. Every candidate then puts
at least $2^{-o(n)}$ of its image law in this same
set of residues. The previous argument applies.

Finally for the isometry estimate, condition independent
$G,M$ on a contrary hit of probability $2^{-o(n)}$.
The total divergence is $o(n)$, giving (1) with
$T=M$. Under conditioning every atom of $M$ is at
most $2^{-\epsilon n+o(n)}$, so $H(M)\ge\epsilon n-o(n)$.
The target size gives $H(F(X,M))\le sn+o(n)$,
contradicting Section 5. Taking a smaller common
$c>0$ if necessary proves all the stated bounds.
