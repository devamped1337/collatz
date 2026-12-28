---
name: theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_proof
desc: |
  Bound the cancellation by a finite graph. At late dates
  a shorter enumeration recovers the visiting labels outside
  a small exceptional set.
tags: []
sources: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]].

## 1. Restrictions on a single row

The odd part $u_i$ of $R^i y$ evolves by taking the odd part of
$3u_i+1$. The lift grows by $3+1/u_i$, so the bits are binary.
Starting at any index, $d$ bits of population $w$ require
growth strictly between $2^{2d-w-1}$ and $2^{2d-w+1}$ by the
two log floors. Two steps give more than eight, excluding
$11$. Three zeros require more than $32$, impossible if all
three odd sites are at least seven. From $1,3,5$ the bits
are all zero by iteration (powers of two do not affect bits).
Thus $0001$ is impossible.

In $001001$ the first five steps would multiply by more than
$256$. Since $(100/33)^5<256$, take the first odd site below
$33$ among those five, at relative position $i$. Its mantissa
satisfies
$$
 u_i 2^{-\lfloor\log u_i\rfloor}
 < 2(100/33)^i 2^{-2i+\mathbf1_{\{i\ge3\}}}
$$
by the preceding bits and initial mantissa below two. For each
$i$, iterate $R$ on the sixteen small odds and retain those
with the required suffix through bit five.

| $i$ | Suffix | Candidates |
| --- | --- | --- |
| 0 | 001001 | none |
| 1 | 01001 | 25, 27 |
| 2 | 1001 | 9, 19 |
| 3 | 001 | 7, 15, 29, 31 |
| 4 | 01 | 11, 23, 25, 27 |

Only nine at position two satisfies the strict bound. No odd
part after a step is divisible by three. This excludes $001001$.

## 2. All intervals

For at least two bits use the following graph, starting in
states zero to two according to the initial pair. An edge adds
the last bit of its destination.

| State | Last pair | Destinations |
| --- | --- | --- |
| 0 | 01 | 1 |
| 1 | 10 | 0, 2 |
| 2 | 00 | 3, 5 |
| 3 | 01 | 4 |
| 4 | 10 | 0, 5 |
| 5 | 00 | 5 |

States three and four record suffixes $001$ and $0010$.
A zero after either $00$ or $0010$ forces all subsequent
bits zero by the two longer exclusions. The other edges
allow every continuation avoiding $11$.

Write $Q=(U-P)/2$ for the number of negative terms. Bound
$D-2P,Q-P,D+2Q-2P$ respectively by the following matrices
indexed by the current states of the first and second row.
Each digit is one entry.

~~~text
102113   000011   112135
011113   000001   011115
001213   000201   001415
113134   002022   115156
011214   100202   211416
001224   111222   122446
~~~

Here are the finite comparisons for induction. For the nine
initial pairs the entries dominate $(d,0,d)$ with $d$ the
difference of populations. For each of the nine edges paired
with each edge, let $v$ be the difference of appended bits,
$p$ its product with the difference of the first bits of the
old pairs, $q=\max(-p,0)$. Subtracting old from new entries
gives at least $(v-2p,q-p,v+2q-2p)$ componentwise by direct
substitution. These are exactly the three increments. The
maxima are $4,2,6$. Exchange rows and substitute $2Q=U-P$
to obtain (1). Shorter intervals satisfy it directly. At
initial index zero, iteration gives $(|D|,P,U)=(4,0,2)$
for $(1033,505)$ over 26 bits and $(1,-1,1)$ for $(7,9)$
over four bits. These attain all three constants between them.

## 3. The two short tests

Call a binary word live if it avoids $11$, has positive
population in each triple and at least two ones in each
five consecutive places. Every odd site below 33 reaches
one (iterate the odd map at most 50 times per site). Thus
on a miss all odd sites exceed or equal 33. The three and
five step factors are bounded above by $(100/33)^3<32$ and
$(100/33)^5<256$ respectively. Section 1 now gives live
words on every miss. On a visit with $h$ odd departures
before arrival, the row is zero from $h$ on. Indeed
$R^{J_t(y)}y=2^t T^t y$ by induction, since at an odd
departure the lifted site has valuation $t$.

Take two live or zero words. Enumerating seven bits gives
the following live list.

~~~text
0010100 0010101 0100101 0101001 0101010
1001010 1010010 1010100 1010101
~~~

Subtract the words, multiply entries two apart, and sum.
For sums zero through five the ordered live pairs have
counts $(39,18,12,6,4,2)$ and live against zero gives
$(0,5,3,1,0,0)$. In these comparisons every negative product
is unique in its window and accompanied by at least two
positive products. Thus $S_j$ dominates the indicator of
exactly one live row and $U_j\le3S_j$, including two zeros.

For eight bits one live against zero has no adjacent marks
and neither five consecutive products can all vanish by
the preceding count. Two zeros fail the test. To check two
live rows, append each possible bit to the list, keeping
only live extensions. For each ordered pair form the
binary disagreement word $d$ and read $d_i d_{i+2}$ for
$i=0,\ldots,5$. Direct enumeration gives no pair avoiding
both $11$ and $00000$ in this reading. Thus $W_j$ detects
exactly one live row. The [[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence/_index|finite checks]]
include all comparisons in Sections 1 to 3.

## 4. Replacing visits by zero words

Work on a full octave $2^k\le x<2^{k+1}$ first. Apply
[[theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_proof|L14417, Sections 1 and 2 through (8)]]
with shift one. At $r=\lfloor\eta k\rfloor$ for the small
fixed $\eta$ there, failure $F_r$ of agreement in both
site and odd count has probability $O(k^{-1/2})$. Off
$F_r$ both labels agree since all sites through $r$ exceed
one. The lift identity gives identical bits from the common
count onward, hence zero differences throughout the window.

On $F_r$, for fixed $A\ge1$, discard a set of unconditional
probability
$$
 O(2^{-r}+k^{-1/2}(A^{-2}+e^{-cA^2}+Y_k^{-c})),
$$
with $c>0$ and $Y_k\to\infty$ chosen slowly as there.
By (6) to (8) there, for either endpoint $y$ the first
minimizer $p$ of $2^{t/128}T^t y$ satisfies
$$
 |p-k/\gamma|+|2J_p(y)-p|\ll A\sqrt k,\qquad T^p y\le Y_k.
$$
The count bound adds the centered count at $r$ and its
increment after $r$. A finite first arrival $\tau$ must
have $p\le\tau$ because later scores exceed that at one.
The choice of $Y_k$ then gives $\tau\le p+\sqrt k$.
Consequently $h=J_\tau(y)\le k/(2\gamma)+O(A\sqrt k)$.

The sample meets at most two consecutive octaves, each
with size $O(X)$, so these upper bounds on exceptional
counts transfer with a bounded factor. In either octave
$k/(2\gamma)=N/2+O(1)$. Eventually $j$ exceeds the bound
on every retained finite $h$. Taking the upper limit after
multiplication of the exceptional probability by $\sqrt N$,
then sending $A$ to infinity, gives zero. Section 3 applies
on the retained part of $F_r$. The statistics are bounded,
and vanish off $F_r$, proving (2). Under universal visitation
both words there are zero on the retained set, giving the
stronger small orders.

## 5. The limiting coefficient

Assume the stated Subspace Theorem. Apply
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409 at shift one]]
with target set $\{1\}$ and trivial quotient readings.
The label law gives natural visiting density $\rho$.
Permanent failure of simultaneous agreement in site and
odd count has probability asymptotic to
$2L\sqrt{\gamma/(\pi\log X)}$, with $L$ finite and positive
by the relative asymptotic there. Given that failure, the
label pair converges in total variation to independent
draws, giving mismatch probability $2\rho(1-\rho)+o(1)$
for the visiting indicators. A mismatch outside the failure
event has probability $o(N^{-1/2})$ by the same result.
Since $N\sim(\log X)/\gamma$, (2) gives (3).

By [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 with no prescribed trits]]
the density $\rho$ is bounded below by an absolute positive
constant. A least miss $m$ is odd by halving. The odd part
$z$ of $3m+1$ is prime to three, at most $2m$, and misses.
Every visitor to $z$ misses one since one stays on its own
cycle. The same count for this fixed target gives
$1-\rho\gg1/z\gg1/m$. Thus the limit in (3) is positive
on any failure of universal visitation. This and Section 4
give each equivalence.
