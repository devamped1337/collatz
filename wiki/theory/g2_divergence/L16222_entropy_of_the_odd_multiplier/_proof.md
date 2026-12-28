---
name: theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_proof
desc: |
  Typical prefixes distinguish almost all competing slopes.
  A binary entropy inequality bounds the information retained
  by the common input.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_proof

[[theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_index|..]]

***

Use [[theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_index|L16222]]
and write $h$ for binary entropy. Let $e_i$ be the departure
parities of $z_V$, and $Z_i$ the bits of $Z$, low end first.
Given $V$ and $Z_{<i}$ the next parity flips with $Z_i$.
Indeed for $Z=Z_0^*+2^i R$, $0\le Z_0^*<2^i$,
$$
 T^i z_v=d_v+9v3^{k_v} R
$$
where $d_v$ is the site for $Z_0^*$ and $k_v$ counts the
odd departures through the prefix of length $i$. This
follows by induction on $i$. Hence we may draw the $e_i$
independently of $V$ with probability $3/4$ of one and
solve for the input bits successively.

## How much a block identifies

Let $H_s=\mathcal H(V\mid Z_{<s})$ and $l=\lceil5b/4\rceil$.
The first $b$ input bits and first $b$ parities identify
$V$, because two candidate sites differ by
$9(v-w)(1+8Z)/8$, which for $v\ne w$ is nonzero modulo
$2^b$. Thus
$$
                        H_b\le b h(3/4)<0.812 b.
$$
At each of the next ten block starts $s=b+jl$, $0\le j<10$,
we claim
$$
       \mathcal H(V\mid Z_{<s+l},e_s,\ldots,e_{s+l-1})=o(b).
$$
Condition on the past input and on $V=v$. A competitor $w$
with slope difference of valuation $h_0<b$ matches the
word only if the sites agree modulo $2^l$. That congruence
specifies at most one value of the next $r=l-h_0$ input bits.
These in turn specify the next $r$ parities for $v$.

With probability $1-o(1)$ every prefix of this block of
length at least $b/4$ has at most $0.755r$ ones at length
$r$. Indeed for fixed $a>1$ near one the upper tail is
at most $[(1+3a)/(4a^{0.755})]^r$, whose base has negative
derivative at one. Sum over the lengths. The intersection
of this typical event with any one specified prefix has
probability at most
$$
            3^{0.755r}/4^r=2^{-\sigma r},\qquad
                   \sigma=2-0.755\log_2 3>4/5 .
$$
For fixed $k_w$, congruence of slopes modulo $2^{h_0}$
leaves at most $2^{b-h_0}$ competitors. The probability
of any such match on the typical event is at most
$$
 (s+1)\sum_{h_0<b} 2^{b-h_0-\sigma(l-h_0)}
            \ll b\,2^{b-\sigma l}=o(1),
$$
summing over nonnegative valuations. Among all other
matches the slopes are equal modulo $B$, leaving at most
one multiplier per $k_w$. Thus, given the observations,
the number of possible multipliers is at most $s+1$ with
probability $1-o(1)$ and always at most $B$. Average the
logarithm of this bound to obtain the claim.

## Entropy retained by the observed digits

Write $Z_i=e_i\mathbin{\oplus}F_i$ with $F_i$ determined
by $V$ and $Z_{<i}$. Put $\xi_i=\Pr(F_i=1\mid Z_{<i})$.
Since $e_i$ is fresh and independent of $V,Z_{<i}$,
$$
 H_i-H_{i+1}
 =\mathbb E\big[h(1/4+\xi_i/2)-h(1/4)\big].
$$
Here the conditional probability of a one is $3/4-\xi_i/2$,
and we used symmetry. Now reveal both $F_i$ and $Z_i$ in
order over the block. They give the same information as
the input and parity word. Each $F_i$ reduces the remaining
entropy by at most $\mathbb E h(\xi_i)$ since further
conditioning only lowers entropy on average. The bit $Z_i$
then gives no more information about $V$ since its noise
$e_i$ is independent of all observations so far. Thus
$$
           H_s\le\sum_{i=s}^{s+l-1}\mathbb E h(\xi_i)+o(b).
$$

For $x\in[0,1]$ we use
$$
           h(1/4+x/2)-h(1/4)\ge h(x)/6-0.0105 .
$$
The derivative of $f(x)=h(x)/6-h(1/4+x/2)+h(1/4)$ has
the sign of $(1-2x)(1-20x+20x^2)$. By symmetry a maximum
is at $1/2-1/\sqrt5$. Substitution gives
$2^{12\max f}=2^{26}/(5^5 3^9)<2^{0.126}$.
Consequently
$$
            H_{s+l}\le(5/6)H_s+0.0105l+o(b).
$$
With $r=(5/6)^{10}$ we get
$$
 H_t/b\le0.812r+6(0.0105)(5/4)(1-r)+o(1)<0.198.
$$

## How many inputs give an excursion

Choose all the indicated multipliers. Write
$g=\log_2(3/2)$, $\theta=\log_2 3$, and
$\mu=1-h(3/4)=3\theta/4-1$. Take
$$
 b=\lfloor4d/5\rfloor,\quad D=d+b+1,\quad
 K=2\cdot3^D/B,\quad
 t=\left\lceil(\log_2 K+d^{2/3})/\mu\right\rceil .
$$
As $d$ grows, $(b+10l)/d\to10.8$ and
$t/d\to(\theta+4g/5)/\mu\in(10.8,11)$. Let $\mathcal E$
be the set of input strings for which some multiplier has
$3^{k_v}/2^t\ge K$, using $k_v$ at date $t$. Under the joint
law the log multiplier of $V$ has mean $\mu t$ and variance
$O(t)$. Therefore $\Pr(Z\in\mathcal E)=1-o(1)$ by Chebyshev.
By conditioning on this event,
$$
 \begin{aligned}
 1+\log_2\#\mathcal E+o(d)&\ge\mathcal H(Z)\\
 &=t h(3/4)+\mathcal H(V)-H_t
 \ge t h(3/4)+0.802b-O(1).
 \end{aligned}
$$
Here $\mathcal H(V)=b-O(1)$, and the conditional entropy
of the input is that of the parity bits by bijectivity.
Consequently the log fraction of successful inputs
under the uniform law is at least
$$
 -\theta d+(0.802-g)b-o(d)>-\theta d+11d/64
$$
with a strict linear margin. All the decimal margins above
follow from $1.5849<\theta<1.5850$ and the integer test
for $\max f$.

As in [[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_proof|L16219]],
restrict to $N$ in the last half of the given interval with
$q=N-D$ even. Then $q\ge2$, and $(3^q-1)/8$ runs uniformly
modulo $2^t$ since there are $2^{11d-1}$ eligible indices
and $t\le11d-1$ eventually. A successful input yields
a visit above $3^N$ from $v2^q-1$. This gives the stated
size and delay. The margin absorbs the factor of four.
For the means set $d=\lfloor(\log_2 H-1)/11\rfloor$.
The selected subinterval has length comparable to $H$,
and each successful index contributes $\gg 3^d$ as in
L16219. This gives the three lower bounds.
