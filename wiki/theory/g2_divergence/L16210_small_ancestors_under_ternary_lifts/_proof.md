---
name: theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof
desc: |
  After K odd inversions, each further division by three
  costs a ternary digit. Stop at the first affordable slope.
  The shortcut image controls arbitrarily late arrivals.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof

[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_index|..]]

***

The proof of [[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_index|L16210]]
counts the target parameters, so one exceptionally long path
suffices to discard a parameter. The assumption $C>0$ allows
the list to be empty.

## Finitely many reference words

For $S^j y=z$,
$$
 b(w)z=y\prod_{i<j}\left(1+\frac1{3S^iy}\right).
$$
So the list uses only $y\le Cz$. Two visits from the same
start force $z$ to be periodic. Each extra lap multiplies $b$
by the same $R>1$, the product around the cycle. This proves
finiteness. For $1/2<s\le1$, subadditivity gives
$$
 \sum_{K\ge1}W_K^s
 \le \sum_{y\ {\rm odd}}\ \sum_{K\ge1:S^Ky=z} b(w)^{-2s}
 \le z^{2s}\sum_{y\ {\rm odd}} y^{-2s}
 \begin{cases}
 1& z\text{ nonperiodic},\\
 (1-R^{-2s})^{-1}& z\text{ periodic}.
 \end{cases}
$$

## Through the fixed ternary digits

Undo an odd step of exponent $g$ by $v\mapsto(2^g v-1)/3$.
An integral result at a positive odd $v$ is positive, odd, and
has precisely that exponent. After $i$ inversions with total
exponent $E_i$, the two inverse chains at $Z$ and $z$ differ by
$d2^{E_i}3^{K-i}n$. Thus integrality agrees through $K$, and
the starting residues modulo six agree through $K-1$.

Take $K$ larger than all the lengths in $\mathcal F$. Every
listed word copies, and its start $x=y+b(w)(Z-z)$ is at most
$b(w)Z\le CZ$. An arrival with $j<K$ and $b(w)>C$ requires
$$
                 C<b(w)\le CZ/(Z-z).
$$
This is impossible for large $n$ at fixed $K$, since all such
denominators divide $3^{K-1}$. Only arrivals with $j\ge K$
remain to be bounded.

## A cutoff without a time hypothesis

Fix $K$ and $1\le n\le N$. Take an integer $V\ge N$ of size
$O_{z,d,K,C}(N)$ covering both targets and allowed starts.
Let $T$ halve even inputs and take odd inputs to $(3x+1)/2$,
and put
$$
 L=\lfloor\tfrac12\log_2 N\rfloor,\qquad
 I=[1,V]\cap\mathbb Z,\qquad A=T^L I .
$$
Adding $2^i$ to a start preserves the first $i$ parities and
adds an odd number at time $i$. Induction gives one class
modulo $2^L$ per word of length $L$. With $h$ odd departures
the endpoint is at most $3^h(V/2^L+1)$ by expansion. Distinct
positive integers minimize their sum of square roots on the
initial interval. Thus
$$
 |A|^{3/2}\ll\sum_{x\in I}\sqrt{T^L x}
 \le(V/2^L+1)^{3/2}(1+\sqrt3)^L
 \ll V^{3/2}\left(\frac{1+\sqrt3}{2\sqrt2}\right)^L.
$$
The base is less than one.

Suppose an arrival takes $r\ge L$ shortcut steps. Choose the
last visit to $I$ at a time $\le r-L$. Exactly $L$ steps after
that visit the orbit is at a site of $A$. Starting there, the
target occurs among the first $L$ visits to $I$, counting the
initial site if it belongs to $I$. Indeed all intervening
sites through time $r-L$ after the chosen visit lie outside
$I$. The targets are distinct, so these arrivals cost at most
$L|A|=o(N)$ parameters. No bound on $r$ was imposed.

## First passage of the inverse slope

Discard also $n<N^{3/4}$. For any remaining word, $E(w)<L$.
Expanding the shortcut recurrence gives
$0\le b(w)Z-x<2^{E(w)}$, since each odd step at index $i$
contributes at most $2^i$ after division by the forward
power of three. Thus $b(w)<C+\epsilon$ for all sufficiently
large $N$, for each fixed $\epsilon>0$.

Read an arrival with $j\ge K$ backwards as elementary moves,
$g-1$ doublings and one move $v\mapsto(2v-1)/3$ for a gap $g$.
Cut just after the $K$th division. This part corresponds to
one summand $b_0^{-2}$ of $W_K$, and the coefficient of $n$
there is $d$ times a power of two. Stop the first time at or
after the cut when the total slope is at most $C+\epsilon$.
The cost of a continuation of length $l$ with $h$ divisions
is at most $N3^{-h}+1$ parameters, by the final congruence
modulo $3^h$ on $n$. At the stop $b_0 2^l/3^h\le C+\epsilon$,
so
$$
              3^{-h}\le(C+\epsilon)^2 b_0^{-2}3^h/4^l.
$$
For each cut the stopped continuations have no proper prefix
among themselves. Their weights $3^h/4^l$ sum to at most one
by assigning probability $3/4$ to division and $1/4$ to
doubling. This includes an immediate stop. Across all cuts
there are fewer than $2^L$ binary strings of length below
$L$, and each determines its cut. Rounding costs $o(N)$ in
total. Taking the upper limit in $N$ and then sending
$\epsilon$ to zero gives the bound $C^2W_K$. The preceding
power sum and $e_K\le1$ now give the asserted summability.

## Existence of the laws

For any fixed $K$, make the same two discards and take
$\epsilon=1$. For $j>K$ a complete word costs a proportion
at most $3^{K-j}$ before rounding. Multiply this by the
majorant $((C+1)/b(w))^{3/2}$ for $b(w)<C+1$. Summing over
all positive exponents bounds the upper density of any
arrival with $j>J\ge K$ by
$$
 3^K(C+1)^{3/2}\sum_{j>J}
 \left(\frac{\sqrt3}{2^{3/2}-1}\right)^j .
$$
The base is below one, since $1+\sqrt3<2\sqrt2$. Rounding
again costs at most $2^L$ points for the words actually counted.

For $j\le J$ the bound on $b(w)$ leaves only finitely many
words. Each one's integrality and residue conditions are
periodic in $n$, and its affine size test eventually has a
constant truth value. Hence the sets of such words with
residue marks have a limiting law on a finite space. The tail
bound makes the full laws Cauchy in total variation. Each
sample is a subset of the countable set of words with marks,
possibly infinite. The limiting law is supported on finite
sets. A word and its target fix the start uniquely. Equality
with the prescribed affine list can thus be tested on these
marks, also for the initial $K$ where a listed word may be
nonintegral. For several targets use the finite joint periods
and add the discarded proportions. This proves all assertions.
