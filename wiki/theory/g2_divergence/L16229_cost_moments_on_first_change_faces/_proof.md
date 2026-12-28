---
name: theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_proof
desc: |
  Moment inequalities, the additive selection rule, and
  an exact example at the first unread digit.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_proof

[[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_index|..]]

***

## A zero and the cost moments

For $z$ zeros and $N-z$ remaining entries, the deviations
of the latter sum to $z\mu$. Convexity gives
$$
 \sum |C-\mu|^{2p}\ge
 \mu^{2p}\left(z+\frac{z^{2p}}{(N-z)^{2p-1}}\right).
$$
At $z=1$ equality holds with all remaining entries
equal. With the mean fixed the maximum is attained at
a permutation of $(N\mu,0,\ldots,0)$, by convexity on
the simplex. Moving continuously to this vertex with
one entry held at zero realizes all intermediate values.
For $p=1$ the strict test is
$(\sum C)^2>(N-1)\sum C^2$. Parseval on the free bits
and Cauchy–Schwarz then bound the sum of the absolute
nonconstant Walsh coefficients by
$\sqrt{(N-1)\operatorname{Var}(C)}<\mu$.

Sharpness has a qualification for integer tables. At
$k=8,n=9$ the face $000001$ has costs $30,6,30,6$
in suffix order $00,10,01,11$. Variance fails, yet
evenness and the same first two moments exclude a zero.
The half-costs have sum 36 and square sum 468. With
at most three nonzero entries this last sum modulo four
forces all entries even. Halving again gives sum 18 and
square sum 117, inconsistent modulo two.

In the independent model the one-date variable
$d(d-1)$ has mean 14 and variance 210 by summing over
the eight digits. Substituting the population moments
of the sum gives $15(N-1)/(14T)$. For $N=2^{k-2}$
and $n\sim c2^{k-1}$ this tends to $15/(28c)$.
The empirical ratio would require control of correlations.

## Forbidden dates

Take $g_i=3$ at a legal date and $-1$ otherwise.
Then $P(H)$ is the sum of $\prod_{i\in S}g_i$ over
all subsets of size at most $p$, by expanding
$\prod(1+zg_i)$. Every survivor contributes $K^2$ to
the sum of squares. The two constant words both survive.
Adding them back changes the threshold in (1) to $3K^2$.

Under the comparison law these products are orthogonal,
with squared norms $3^{|S|}$ equal to their values at
the all-legal pattern. Evaluation there is therefore
inner product with $P(H)$. Its squared norm is $K$.
Cauchy–Schwarz proves optimality, since each polynomial
of degree at most $p$ in $H$ lies in the span by
$4H=3T-\sum g_i$ and $g_i^2=3+2g_i$. The generating
polynomial shows $P$ has degree at most $p$ in $H$.

With $D=2^k-2$ and $p=1$, condition (1) reads
$$
 4\sum_{\rm mixed}\sum_i g_i+
 2\sum_{\rm mixed}\sum_{i<j}g_i g_j < K(K-D).
$$
At $n=2^{k-1}$ we have $D/K\to2/3$. For fixed $p$
and $T\sim a2^{k/p}$ we have $K/D\to(3a)^p/p!$.
If this limit exceeds one, an upper estimate
$(1+o(1))DK$ would suffice. For $T=k$ and
$p=\lfloor k/3\rfloor$ use $K\ge3^p(k/p)^p\ge9^p$
and $9^{1/3}>2$. The rate claims follow by monotonicity.
For example if $n(k)\le A2^{k/p}$ works for all large
$k$, take $k=\lfloor p\log_2(n/A)\rfloor$ to get
$E(n)\ge8^k>(n/A)^{3p}/8$.

The variance test on faces and (1) at $p=1$ do not
imply each other. At $k=4,T=3$ the numbers of mixed
words for $H=0,1,2,3$ are $0,1,4,9$, giving $88<100$.
The costs $74,96,14,28$ on $01$ fail variance. At
$k=7,T=37$ all faces pass variance, yet the square sum
is $17440>12544$.

## Additive expansion and the last active date

Set $Q=8^n$, $B=8^k$, $b_i=[8^i9^{-i-1}]_Q$, with
inverses modulo $Q$ and least nonnegative residues.
Unrolling $8f(x)=9x-d_0$ gives
$$
                 x\equiv\sum_{i<n}b_i d_i\pmod Q.
$$
Conversely reduction modulo eight recovers $d_0$,
and applying $f$ gives the shorter congruence. This
proves the marking bijection. It is inverse coding
which is linear in the digits.

Let $e(t)=\exp(2\pi\mathrm i t)$, and let $A_i$ be a
singleton or the free pair $\{0,1\}$ before $k$.
For arbitrary functions $h_i$ on the octal alphabet,
$$
\begin{aligned}
 \mathbb E_F\prod_{i=k}^{n-1} h_i(d_i)
 &=\sum_{\xi\bmod Q}D_B(-\xi)
    \prod_{i<k}\frac{\sum_{d\in A_i} e(\xi b_i d/Q)}{|A_i|}\\
 &\hspace{25mm}{}\cdot
    \prod_{i=k}^{n-1}\left(\frac18\sum_{d=0}^7 h_i(d)e(\xi b_i d/Q)\right),\\
 D_B(-\xi)&=B^{-1}\sum_{x=0}^{B-1}e(-\xi x/Q).
\end{aligned}
$$
Orthogonality enforces
the congruence with $0\le x<B$. Each prefix admits
exactly one such completion, and $B8^{n-k}/Q=1$.
With a Walsh weight, insert $(-1)^d$ in the corresponding
free sums. Products at repeated dates are combined
before applying the formula.

At zero frequency we obtain the independent uniform
digit model for the unweighted average. For $0<\xi<Q$
write $\xi=8^s u$, $8\nmid u$, and $t=n-1-s$.
The interval factor vanishes exactly when $t<k$.
At date $t$ the phase is $ud/8$ modulo one, and
later phases are integral. Hence $h_t=1$ kills this
frequency, as does any centered later factor. A product
of centered factors on selected dates, with ones
elsewhere, can use only the band $t$ equal to the
last selected date.

This rule need not eliminate most frequencies. Let
$n>k$ and take just $h_{n-1}(d)=d(d-1)$. All $7Q/8$
frequencies with $8\nmid \xi$ survive. Indeed, the
free phases have order at least 16 and at the last
date $z=e(\xi/8)\ne1$ gives
$$
 \frac18\sum_{d=0}^7d(d-1)z^d=\frac{-7+5z}{(1-z)^2}\ne0,
$$
by twice differentiating the geometric sum before
substitution. This also works after centering.

Precise phases matter. For instance replace $f$ at
odd dates by $f-2$, keeping $f$ at even dates.
The inverse residue of every word changes by the same
translate modulo $Q$, since the recurrence has simply
added $-16$ at odd dates in the formula for $8x_{i+1}$.
This preserves every Fourier term's modulus. Yet
$8,9,8,\ldots$ now survives on $01$ at every horizon.

## The first harmonic at 24

Complementary mixed words have marks summing to $8^k+1$.
Indeed their combined inverse residue is one modulo $8^k$,
and neither is constant. Since their first $k$ digits
add to one at each date, their images at date $k$
sum to $9^k+1$. Thus the first unread digits are
paired by $d\mapsto2-d\bmod8$. In particular the real
and imaginary parts of the first harmonic on all mixed
words are equal.

At $k=24$ the histogram of the first unread digit on
mixed words in increasing digit order is
$$
\begin{array}{rrrr}
2104271&2107458&2104271&2097266\\
2090019&2086644&2090019&2097266 .
\end{array}
$$
To check the numbers, form the inverse sum of only the
first $k$ digits modulo $8^{k+1}$. Its negative quotient
by $8^k$, rounding the quotient down before negation
and reducing modulo eight, gives the digit to append.
This follows from $b_k=8^k\bmod8^{k+1}$. Sort the sums
for the last twelve bits. Each sum for the first twelve
then needs eight interval counts, with wrap around.
Subtract the words marking 0 and 1.

Writing $D=2^{24}-2$, we obtain
$$
 \sum_{\rm mixed} e(d_k/8)
       =(1+\mathrm i)(14252+20814/\sqrt2).
$$
The real part divided by $\sqrt D$ is between 7.07
and 7.08. This normalization is distinct from counting
standard deviations in a model. In a model with independent
complementary pairs and one uniform digit per pair the
real part has variance $D/2$: each pair contributes
$\cos(2\pi d/8)+\sin(2\pi d/8)$ of variance one.
The normalized real part there is between 10.00 and
10.01. No probability estimate for the actual map follows.

## Finite costs

An integer with first $i$ digits fixed can be lifted
by adding $b8^i$, which adds $b9^i$ to the image at
date $i$. Choosing $0\le b<8$ fixes any desired digit
since $9^i\equiv1\bmod8$. After the prefix use six
dates at a time: for $x=8^6 q+r$, $0\le r<8^6$, the
cost for six dates depends only on $r$ and the image
is $9^6 q+f^6(r)$. Direct steps finish any shorter
interval. The evidence computes all words and uses
integer comparisons for the reported decimals.
