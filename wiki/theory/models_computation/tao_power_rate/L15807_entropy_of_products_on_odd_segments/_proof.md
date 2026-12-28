---
name: theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/_proof
desc: |
  Read return gaps with a bounded mean cost, apply a
  count of products to shifted pairs and transfer the
  entropy estimate to a uniform draw on a shortcut segment.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/_proof

***

We first prove a decomposition for one selection in the
[statement](_index.md). It will be used independently
on each factor. Use binary logarithms throughout, with
$\ln$ for the natural logarithm.

## The cost of selected gaps

Write one original segment as $x_i$, $0\le i<N$, with
$2^{a_i}x_{i+1}=3x_i+1$ on the internal edges. A gap
runs from a selected index to the next selected index.
Its word is the ordered list of $a_i$ along it.
The claim below bounds the sum of these letters outside
of a few exceptional types of gap. Bounded $N$ may be
absorbed into the absolute constants of the entropy
bounds, since conditioning on $X$ gives $H(X^aZ)\ge H(Z)$.

Use the high prefix before the first site at most $2^{6N}$, or the
whole segment if all sites are higher. For all edges starting in the suffix,
telescoping gives
$$
  \sum_{\text{suffix}}a_i
   =\log (x_{\rm first}/x_{N-1})
                +\sum_{\text{suffix}}\log(3+1/x_i)\le8N
$$
whenever the suffix is nonempty. Set aside the edge leaving the prefix if there is one.

For prefix sites define
$$
 v_i=\log(1+1/(3x_i)),\qquad
 R_i=\sum_{t<i}v_t,\qquad
 t_i=\log(1+R_i/v_i).
$$
A product equality between two pairs of prefix sites forces equality
of the corresponding sums of $R_i$. Indeed
$\log x_i=\log x_0+i\log3-\sum_{j<i}a_j+R_i$ with
$0\le R_i\le N2^{-6N}$. If the difference $d$ of index sums is
nonzero then $1\le |d|\le2N$. Its distance $\|d\log3\|$ to an integer
is at least $1/(2\cdot3^{2N})$ by comparing $3^{|d|}$ to the nearest
power of two in logarithm. These are different positive integers bounded
by $2\cdot3^{2N}$, and $|\log(A/B)|\ge |A-B|/\max(A,B)$.
This distance exceeds the allowed error for large $N$. With $d=0$
the valuation sums must agree by integrality, as claimed.

On each prefix-internal edge
$v_{i+1}/v_i\ge 2^{a_i-3}$ since
$1/(4x)\le\ln(1+1/(3x))\le1/(3x)$.
It follows that $t_{i+1}\le\log(1+2^{t_i+3-a_i})\le t_i+3$.
Call such an edge ordinary when $R_{i+1}>v_{i+1}/3$. On these edges
$$
 t_{i+1}\le\log(4R_{i+1}/v_{i+1})\le t_i+5-a_i .
$$
The sum of the $a_i$ on these edges is at most $5N+3N$, as the
nonnegative sequence $t_i$ starts at zero and has total downward
variation at most $3N$. Together with the suffix this costs at most $16N$.

Call a prefix-internal edge *special* when its target $k$
has $v_k\ge3R_k$. All other edges except the one leaving
the prefix cost at most $16N$ in total.

List the $m-1$ gaps between consecutive selected indices. There is at
most one gap containing the crossing edge. Give that gap its own
singleton piece. Among the other gaps containing at least one special
edge, split into two pieces according to the parity of their order in
the list of such gaps alone. On either piece both the sources and
the targets separately form multiplicative Sidon sets. In fact,
between any two of its gaps $[i,i']$ and $[j,j']$ there is a third
gap containing a special edge with target $k$ satisfying
$i'<k\le j$. Consequently $R_{j+1}\ge4R_{i'}$.
For the source labels $R_j\ge4R_i$ also holds because the *first*
gap contains a special edge with target $k_0\le i'<j$, so
$R_j\ge R_{k_0+1}\ge4R_{k_0}\ge4R_i$. The target labels satisfy
$R_{j'}\ge R_{j+1}\ge4R_{i'}$. All these endpoints are in the
high prefix, so the labels in either list are strictly increasing
and grow at least fourfold. Two sums of two labels can be equal
only with the same multiset. Cancel common terms and compare
the largest remaining term with two smaller ones. The argument
allows the first label to be zero. By the product implication
just proved, unordered pair products determine the multiset of
their two factors. In particular each ratio other than one has
at most one ordered representation in the list. We call such a
list multiplicative Sidon.

Split every remaining gap by its full valuation word
$w=(a_1,\ldots,a_d)$ of positive integers, one piece per word.
Its cost is $E=\sum a_i$. The total of these costs over all such
gaps is at most $16N$. For a uniformly chosen gap let $J$ be its
piece label. The entropy of this label satisfies
$$
                    H(J)\le 2+\frac{32N}{m-1}.
$$
Indeed spend two initial bits on the four types consisting of the
singleton, the two Sidon pieces and the word type. For a word, encode
each $a_i$ by $a_i-1$ ones and a zero, followed by a continuation
bit. This prefix code costs $E+d\le2E$ further bits. By the elementary
coding bound its expected length bounds the entropy. In particular
for piece sizes $n_J$ we have
$\mathbb E\log((m-1)/n_J)=H(J)$.

### Spacing on a word piece

On a word piece the return is
$$
                   x'=(3^d x+C)/2^E,\qquad 0<C<3^d 2^{E-d}.
$$
Indeed applying the word to zero gives an offset at most
$(3/2)^d-1$. The difference identity gives $2^E\mid(x-\tilde x)$
for sources with the same word. Thus after normalization
$z=3^d x/C$ the possible $z$ are separated by at least $2^d\ge2$,
and $z+1=2^E x'/C$. They are positive reals. A normalized source
below one is possible, but there can be at most one in a piece.

## Two independent selections

Choose independently one of the $m-1$ gaps in each
selection, uniformly. Condition on both labels. Use $n_1,n_2$
for the numbers of gaps in the corresponding pieces, and
$q_*=\min(n_1,n_2)$. Consider the four products with
exponents $a,b$ formed by using either endpoint of each
gap. Their average entropy is at least
$$
                     (1+c)\log q_*-O(1).                         \tag{4}
$$

For two word pieces, use the preceding normalizations.
On raising each product to power $1/a$ and rescaling each
one by a fixed positive constant, we obtain the four values
$(x+i)(y+j)^{b/a}$, $i,j=0,1$, for independent uniform
normalized sources $x,y$. The [four-product argument](corners.md)
gives exactly (4).

If one piece has both endpoint lists multiplicative Sidon,
this property survives any nonzero real power. For one
corner let its Sidon factor have size $n$ and the other
size $l$. Among ordered pairs of representations of equal
products there are $nl$ diagonal choices. Each ordered
pair of different factors from the second set permits at
most one pair from the first set, by the unique nonunit
ratio. The collision probability is at most
$$
                  \frac{nl+l(l-1)}{n^2 l^2}\le 2/q_*^2.
$$
By Jensen's inequality its negative binary log bounds the
entropy from below. This proves (4), including singleton
pieces.

Average over the labels. Since
$$
          \log((m-1)/q_*)\le\sum_{i=1}^2\log((m-1)/n_i),
$$
the expected loss from using $q_*$ in place of $m-1$ is
$O((N_1+N_2)/m)$. For either choice of endpoint in one
selection the uniform site law is the mixture of the
uniform endpoint law of weight $1-1/m$ and the remaining
single site of weight $1/m$. Entropy is concave, so we
may retain just the paired weight $(1-1/m)^2$ in each
of the four mixtures and average. This costs at most
$O(1)$ further bits in the main term, proving (1).

## One arbitrary multiplier

Replacing $Z$ by $Z^{1/a}$ and taking a $1/a$ power of
the product preserves both entropies. Thus take $a=1$.
Write $h=H(Z)$. On each piece of size $n$ the mean of
the two endpoint product entropies is at least
$$
                      \log n+\tfrac12 h-O(1).                    \tag{5}
$$

On a word piece rescale as above. The products become
$A=xZ$ and $B=(x+1)Z$. Their joint entropy is
$\log n+h$ since they recover $x,Z$ by subtraction
and division. For every $t$, conditioning on $Z$ and
using the spacing of $x$ gives
$$
          \Pr(A<t\le B)\le1/n,\qquad \Pr(A=t)\le1/n.
$$
For the cumulative distribution $F$ of $A$, put
$L=\lfloor nF(A)\rfloor$. Each bin has mass at most
$2/n$ by the atom bound. Testing the first inequality
at an independent copy of $A$ gives
$\mathbb E(F(B)-F(A))\le1/n$. The nonnegative integer
$\lfloor n F(B)\rfloor-L$ has mean at most two, and
entropy at most three by comparison with masses $2^{-j-1}$,
$j\ge0$. Thus $H(L)\ge\log n-1$ and $H(L\mid B)\le3$.
Since $L$ is a function of $A$, the mutual information
of $A,B$ is at least $\log n-O(1)$. Adding the joint
entropy proves (5).

For a multiplicative Sidon endpoint list let $V_1,V_2$
be independent uniform draws on it, independent of $Z$.
Then
$$
   2\log n-1\le H(V_1V_2)\le H(ZV_1V_2)
          \le h+2(H(ZV_1)-h).
$$
The first bound uses at most two representations, and
the second follows by conditioning on $Z$. For the last,
the increase on adjoining $V_2$ is the mutual information
of $V_2$ with $ZV_2V_1$. It is at most the information
with $ZV_2$ by independent multiplication by $V_1$.
This proves (5) for each endpoint separately.

On conditioning on the piece and then restoring the missing
site in both mixtures, we have
$$
 H(XZ)\ge(1-1/m)\big(\log(m-1)+\tfrac12 h-O(N_1/m)\big)+h/m.
$$
The positive final term absorbs the lost portion of $h$,
however large it is. This proves (2).

## Including even sites

Condition on the parities of $U,V$. The odd sites of a
shortcut segment form a consecutive segment for $S$.
When both draws are odd, use (1) with $m=N\min(p,q)$.
On the larger segment average over all $m$-element
subsets and use concavity. The cost after weighting by
$pq$ is bounded absolutely since
$pq(p+q)/\min(p,q)\le2$ and
$pq|\log\min(p,q)|$ is bounded. If $m=1$ the weighted
main term itself is bounded. Empty cases have weight
zero.

With just one odd draw use (2) on its full odd segment
with the power of the even draw as multiplier. A singleton
odd segment also satisfies (2) with an absolute loss by
conditioning. With both even use the entropy of the first
factor by conditioning on the second. Replacing each
nonempty log size by $\log N$ costs a bounded amount in
the weighted sum since $-s\log s$ is bounded on $[0,1]$.
The resulting coefficient is
$$
       (1+c)pq+\tfrac32(p(1-q)+q(1-p))+(1-p)(1-q),
$$
as in (3).

Finally, multiplying the shortcut step ratios over $N$
departures gives
$$
 \log(x_N/x_0)=pN\log 3-N+
     \sum_{i<N,\ x_i\ {\rm odd}}\log(1+1/(3x_i)).
$$
The sum is $O(1+\log N)$ by distinctness. If $x_N\ge x_0$
this gives $p\ge1/\log 3-O((1+\log N)/N)$ and similarly
for $q$ on the other segment. The coefficient in (3)
increases in both fractions because $c>1/2$, with bounded
partial derivatives. This proves the last assertion.
