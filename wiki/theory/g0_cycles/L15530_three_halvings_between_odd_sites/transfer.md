---
name: theory/g0_cycles/L15530_three_halvings_between_odd_sites/transfer
desc: |
  Count one word and four words with a signed carry condition.
  A translated inner product bounds the residues omitted at
  each step. Short products give certified growth rates.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15530_three_halvings_between_odd_sites/transfer

***

For [L15530](_index.md) we need the number of possible pieces
of a mark word and the second moment of the number of ways
to realize each signed difference. We bound both with weights
for the number of threes. All logs are binary.

## 1. Words and carries

Let $\omega\to\theta=\log 3$. Rotate a phase $y_i\in[0,1)$
by $y_{i+1}=\{y_i+\omega\}$ and put $f_i=\lfloor y_i+\omega\rfloor$.
Fix rational $0<\lambda<0.26$. The marks $h_i$ may be $2$ or $4$,
and also $1$ if $y_i<\lambda$. On internal transitions require
$$
 e_i=f_i+\log(h_{i+1}/h_i)\ge1 .
$$
For $\omega$ sufficiently close to $\theta$, $f_i\in\{1,2\}$.
A mark $1$ forces $f_i=1$, and $f_i=1$ implies
$y_{i+1}\ge\omega-1>\lambda$, so the next mark must be even.
Thus $e_i\le3$ throughout the enlarged alphabet.

For a word $w$ of $\ell$ marks let $k(w)$ count the internal
transitions with $e_i=3$. Put
$$
 F_i=\sum_{j<i} f_j,\qquad
 C(w)=\sum_{i=0}^{\ell-1}3^{\ell-1-i}2^{F_i}h_i .
$$
Here $F_0=0$. For positive $r,d$ write
$$
 W_r=\sum_w r^{-k(w)},\qquad
 c_d(z)=\sum_{C(w)-C(w')=z}d^{-k(w)-k(w')}.
$$
We give upper rates $c_0,L_0$ satisfying
$$
 \log W_r\le(c_0+o(1))\ell,\qquad
 \log\sum_z c_d(z)^2\le(L_0+o(1))\ell                         \tag{1}
$$
as $\ell\to\infty$ and $\omega\to\theta$, uniformly in $y_0$.

The first sum counts single words. The second counts four
ordered words weighted by $d$ with zero signed carry, after
arranging the signs as $+,+,-,-$. For an upper bound require
only zero modulo $3^\ell$. Append one final mark $4$ to every
word and include its incoming transition in the weight.
It is always legal. This multiplies each summand by a factor
bounded above and away from zero for the fixed weights, and
the final mark is outside the carry sum.

## 2. A finite list of residues

For single words propagate the weight by last mark, starting
with ones, with transition factor $r^{-\mathbf1_{e_i=3}}$.
For four words let $a,b$ be the prescribed ordered pairs of
current marks of positive and negative sign. Write
$g(a,b)=a_1+a_2-b_1-b_2$. Let $P_i(a,b,t)$ count with weights
the prefixes after $i$ transitions into these marks for which
the signed carry of the first $i$ marks divided by $2^{F_i}$
equals $t$ modulo $3^i$. Division means modular inversion.
Initially every request has value one, since the residue
group is trivial.

For prescribed next pairs and request $t'$ sum over **all**
legal predecessor pairs, with the product of the four incoming
transition factors for $d$. For a predecessor $a,b$ use
$$
                    t=(2^{f_i}t'-g(a,b))/3.                   \tag{2}
$$
If this is nonintegral the contribution is zero. Indeed the
normalized signed carry $T$ advances to $(3T+g)/2^{f_i}$.
Thus (2) is the full condition on $T$ modulo $3^i$.

For a fixed integer $B\ge0$ store requests
$$
               |t|\le B,\qquad t\equiv g(a,b)\pmod4 .
$$
The congruence restricts requests only. At $f_i=2$ the first
term of the numerator in (2) is divisible by four. At $f_i=1$
the next marks are even, so $t'$ is even and the same holds.
Thus every integral predecessor request satisfies the
congruence. The terminal request with four marks $4$ and
$t'=0$ is stored. Permuting either pair leaves the value
unchanged, and exchanging the pairs negates $t$. One can
store a representative under these symmetries while summing
the **ordered** predecessors in (2).

For every integer $t$ we have
$$
 P_i(a,b,t)\le\sqrt{P_i(a,a,0)P_i(b,b,0)}.                   \tag{3}
$$
In fact the two weighted distributions of normalized pair
sums on the residue group give a translated inner product.
The two squared norms in Cauchy–Schwarz are stored requests.
For each $|t|>B$ use (3) in the sum. After computing all new
sums, replace each by the smaller of its value and the bound
in (3) using the two new diagonal sums. Both are upper bounds.
This operation is increasing in every argument and homogeneous
of degree one. Induction from the initial ones therefore
bounds all stored counts, without any spacing assumption on
dates allowing the extra mark.

## 3. Bounding long products by short ones

Write $T_i$ for either transfer. For $i\ge N$ put
$$
 v_i=T_{i-1}\cdots T_{i-N}\mathbf1,\qquad
 q_i=\max_{j:(v_{i+1})_j>0}\frac{(T_i v_i)_j}{(v_{i+1})_j}.
$$
The all-four path keeps a coordinate positive. A zero
denominator forces a zero numerator. Indeed the same last
$N$ maps are applied to $\mathbf1$ and to the image of
$\mathbf1$ under one earlier map, bounded by a constant
multiple of $\mathbf1$. Thus $T_i v_i\le q_i v_{i+1}$.
The vector at time $N$ is $v_N$, and all $v_i$ are bounded
for fixed parameters. Iteration proves (1) using an upper
bound on the mean of $\log q_i$.

The $N+1$ maps in a comparison depend on $N+2$ consecutive
phases. The limiting cuts of the initial phase circle are
$$
        -j(\theta-1),\qquad \lambda-j(\theta-1)\pmod1,
                    \quad 0\le j\le N+1.
$$
The cuts are distinct for the rational $\lambda$ used here.
Their order persists near $\theta$. On each half-open cell
the entire comparison is constant. Take for $c_0,L_0$ the
respective upper log ratios averaged with the limiting cell
lengths. To justify this for moving $\omega$, every fixed
nonconstant Fourier character has mean tending uniformly
to zero on long intervals by the geometric sum, since its
denominator stays away from zero. Trigonometric approximation
gives the same averaging law for continuous functions.
Enclose each limiting interval by continuous bounds with
arbitrarily small extra integral, allowing small motions of
its ends. This gives (1) for any starting phase.

## 4. Rational calculation

The [program](evidence/main.py) uses these parameters. The
spread in the first column is the upper bound on the limiting
spread. The next three entries after $\lambda$ are for a
lower frequency. For an upper frequency use $r=1/7,d=1/4$.
A dash means that the [statement](_index.md) uses a bound
at a larger spread.

| Spread | $\lambda$ | $r$ | $d$ | $B$ lower | $B$ upper |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | .000001 | 18 | 8 | 2 | 2 |
| 4.05 | .018 | — | — | — | 4 |
| 4.1 | .0357 | 24 | 10 | 6 | 4 |
| 4.2 | .0704 | 32 | 14 | 6 | 4 |
| 4.3 | .1044 | 44 | 16 | 6 | 4 |
| 4.4 | .1376 | 64 | 22 | 6 | 4 |
| 4.5 | .17 | 112 | 40 | 6 | 4 |
| 4.6 | .2017 | 224 | 80 | 8 | 4 |
| 4.7 | .2327 | 768 | 256 | 8 | 4 |
| 4.73 | .242 | 4096 | 2048 | 10 | — |
| 4.74 | .245 | 16384 | 8192 | 10 | — |
| 4.75 | .24793 | 32768 | 16384 | 12 | 4 |
| 4.76 | .251 | 32768 | 16384 | 10 | — |
| 4.768 | .2534 | 65536 | 32768 | 12 | 4 |
| 4.77 | .2539894 | $2^{21}$ | $2^{20}$ | 20 | 4 |

Use the same lower parameters at $4.1$ and $4.3$ for the
second positive lower thresholds. For threshold zero at
those spreads use $r=d=65536$, $B=4$. Set $N=20$ except for
the lower bound at $4.77$, where $N=28$.

For $1\le x\le2$ and $z=(x-1)/(x+1)$ the first 24 terms
$\sum_{k=1,3,\ldots,47}z^k/k$ bound $(\ln x)/2$ from below,
with error at most $z^{49}/(49(1-z^2))$. This follows by
integrating the geometric series. Remove a power of two,
divide these bounds by the opposite bounds at two, and add
the integer exponent to enclose each binary log.

Use the lower bound $\theta_*$ on $\theta$ for the cuts.
Each cut moves by at most $(N+2)$ times the enclosure width.
Check that twice this error is less than every cell length,
including at the wrap. The cell midpoints then give the
correct transitions. If $b$ is an upper log ratio on a cell,
add twice the cut error times $|b|$ to the approximate
length times $b$.

To bound each ratio, start both vectors at scale $2^{36}$.
For a parameter $d=a/b$ in lowest terms, multiply each
four-word transfer by $a^4$. Each individual weight becomes
$b$ on a three and $a$ otherwise. The single-word calculation
uses the numerator of $r$ once. These common factors cancel
except for one extra factor in the numerator, removed on
division. Round square roots up for the longer product and
down for the shorter, using integer square roots. Monotonicity
makes these valid enclosures even through the minima.
Check that every rounded zero denominator has a zero upper
numerator. Round each maximum ratio up to a multiple of
$2^{-36}$ and its upper log up on the same grid. These
calculations provide the upper rates for the
[entropy argument](_proof.md).
