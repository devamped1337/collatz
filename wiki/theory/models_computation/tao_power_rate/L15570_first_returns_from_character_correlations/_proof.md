---
name: theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_proof
desc: |
  Test word counts on overlapping pieces after strict records.
  Use independent character directions and separate long
  classes by looking both forward and backward. Compare the
  remaining matrix with the sum over first returns.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_proof

***

In the notation of the [claim](_index.md), apply [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]]
with $\epsilon=1/2$. We work on its good paths starting
at or above $R$. The end site and all earlier sites are
at least $R/2$. Hence every $x_t-r$ used here is positive.

## 1. Uniform word frequencies on sliding intervals

Put $U=\log X$, $M=\log U$. In this proof we use
$m=N/M$ for the interval under consideration, at least
the quantity $N_0/M$ in the statement. We claim that
outside $o(X)$ further exceptions, for all integers
$1\le h\le 20M+100$ and the word sets $W$ below,
$$
 |f_h(W)-p|\ll \sqrt{hp/m}+h^2/m,\qquad p=2^{-h}|W| .           \tag{4}
$$
Here $f_h(W)$ counts dates in $I$ at which the departure
word of length $h$ belongs to $W$ and the date $h$ later
is still in $I$, divided by $N$. We use every single word
and every set $W^-_{q,h}$ of words ending at a specified
integer $q$ from an integer input. The latter sets depend
only on $q\bmod 3^h$. Indeed each inverse step either
doubles the site or uses $(2q-1)/3$, costing at most one
power of three of precision. The number of tests is
therefore polynomial in $U$.

Use the records $y=x_s$ of Section 1 of the proof of
[[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]], so $x_i>2^{(s-i)/16}y$ for $i<s$.
At every record before entry in a dyadic interval
$[2^u,2^{u+1})$ with $u\ge C M$, put $b=\lfloor u/4\rfloor$.
Choose $C$ large enough for $b\ge20M+100$. Require that
from each offset $0,\ldots,b$ and for every $1\le l\le2b$
consecutive word starts, the number of occurrences of $W$
differs from $lp$ by at most
$$
                       C_1(\sqrt{lhpM}+hM).
$$
The $b+2b+h$ letters needed are fair over the full dyadic
interval by the parity bijection. Split word starts by
residue modulo $h$. Within each group the indicators are
independent. For $n$ such trials and $|t|\le1$ the natural log
moment generating function of the centered count is at
most $np(e^t-1-t)\le np t^2$. Applying this at both
signs with $|t|=\min(1,\sqrt{D_0 M/(np)})$ gives a tail
at most $2e^{-D_0 M}$ for deviation greater than
$2\sqrt{npD_0 M}+2D_0 M$. Empty or zero-probability groups
are immediate. Sum over groups by Cauchy. Since all
numbers of tests, intervals and offsets are polynomial
in $U$, the record bound $O(X/2^u)$ per record value
from [[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]](b) shows that a sufficiently large absolute
$D_0$ and then $C_1$ suffice. Here $D_0$ is just a tail
parameter, unrelated to the set of shifts.

Starting at the left endpoint, partition the $N-h$
eligible dates into consecutive pieces. Use the last
record before or at the current date with value at
least $R$. At a high scale $u\ge CM$ the date is at
distance at most $A(2^u)\le b$ from that record in
the notation of [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]]. Take $2b$ dates or all that
remain. On reaching a lower scale stop with at most
$O(M)$ dates left. Indeed a record below $R$ follows
by iteration of the record test in [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]], and two
records at distance $l$ have later value at most
$2^{-l/16}$ times the first. All sites are positive.

The scales of successive full pieces decrease
geometrically. With following scale $u'\le u$, the
record dates are at least $2b-\lfloor u'/4\rfloor\ge b$
apart, so $u'\le u+1-b/16$. Thus the lengths also
decrease by at least a fixed proportion for large $M$.
One final truncated piece causes no difficulty. The
square-root errors sum to $O(\sqrt{NhpM})$. On pieces
of length at least $hM/p$ they absorb the linear errors.
There are $O(1+h)$ pieces of lengths in $[hM,hM/p)$
since $p\ge2^{-h}$ for a nonempty set. All shorter
pieces cost $O(hM)$ by their total length. Including
the final $h$ dates and dividing by $N$ proves (4).

## 2. Computing a correlation at one lag

For $j=i+h$, $h\ge0$, let $C$ and $J$ satisfy
$2^h x_j=3^J x_i+C$ on the actual word. The functions
for $x_i-r$ and $x_j-q$ are proportional precisely when
$$
                          3^Jr+C=2^h q.                         \tag{5}
$$
By the parity bijection this requires the intervening
word to be the length-$h$ word of $r$. Indeed the
congruence modulo $2^h$ specifies its unique input
class since $3^J$ is odd. The remaining requirement is
$T^h r=q$. This reasoning also holds at negative integer
shifts. At $h=0$ it just says $r=q$.

When (5) holds the ratio of the two positive marks,
later over earlier, is $3^J/2^h$. Otherwise a prime
above $H$ occurs in just the earlier value of the two.
Integrating over that prime makes the expectation of
the cross term zero. Equivalently, partition all pairs
$(i,r)$ by their proportionality class. The Gram matrix
is a sum of positive semidefinite matrices, one for
each class. In one class each term equals a common
unit phase times its own known phase from $2,3$ and
time. A class has at most one occurrence at any date.

## 3. The return matrix

For $h\ge1$ put
$$
   U_h(r,q)=2^{-h}\mathbf1_{\{T^h r=q\}}
                         \chi(3^{J_h(r)}/2^h),\quad r,q\in D .
$$
Its maximum absolute row sum is at most $2^{-h}$ and
the maximum absolute column sum is at most one, since a
site has at most two predecessors. Thus
$\|U_h\|_{\rm op}\le2^{-h/2}$ by Cauchy.

Rows of $B$ have at most one nonzero entry, so $B^*B$
is diagonal. In the backward tree from $q$, stop each
branch at its first positive depth with a value in $D$.
Give each child half its parent's weight, starting with
one at the root. Each first return $r\to q$ gives one
stopped branch, and the sum of their weights is at most
one. Truncating the tree first justifies this also for
unbounded return times. Hence
$$
        (B^*B)_{qq}=\sum_{r\to q}4^{-h_r}
                 \le \tfrac12\sum_{r\to q}2^{-h_r}\le\tfrac12.
$$
Decomposing each positive visit to $D$ into its successive
first returns gives
$$
    \sum_{h\ge1} z^h U_h=\sum_{j\ge1}B^j,\qquad
    K=\mathrm{Id}+\sum_{h\ge1}(z^h U_h+\bar z^h U_h^*).
$$
Time, counts and powers of two add in this decomposition,
and both series converge absolutely in operator norm.
Multiplication gives
$$
    K=(\mathrm{Id}-B)^{-*}
           (\mathrm{Id}-B^*B)(\mathrm{Id}-B)^{-1}.
$$
This proves the bound for $K$ since
$(1/2)/(1+1/\sqrt2)^2=3-2\sqrt2$.

## 4. Long classes

Use $\lambda=\sqrt3/2$. A value $q$ has predecessors
$2q$ and, only if $q\equiv2\bmod3$, $(2q-1)/3$. When
both exist, $2q\equiv1\bmod3$ has just one predecessor.
Thus there are at most three choices per two backward
steps, also for negative integers. In particular
$2^{-h}|W^-_{q,h}|\le 2\lambda^h$.

Set $L=\lceil8\log m\rceil$. For large $X$ we have
$2L\le20M+100$ since $N\le16U+1$. Truncate $G$ and
$K$ to lags of magnitude at most $2L$, writing the
resulting matrices as $G_0,K_0$. At positive lag $h$
the difference of their coefficients has at most one
entry per row by (5). Its operator norm is therefore
the largest Euclidean norm of its columns. Each entry
has absolute value $|f-p|$ with $p=2^{-h}$ and $f$
the corresponding single-word frequency. By (4),
$$
                         |f-p|^2\ll(h^2/m)(f+p).
$$
If $p\ge h^2/m$ this follows by squaring (4), and
otherwise $f+p\ll h^2/m$. Within one column the words
are distinct since the word and endpoint determine
the input. Sum $f+p$ over that column and apply (4)
to $W^-_{q,h}$ to bound the sum by
$O(\lambda^h+h^2/m)$. Consequently the operator
error at this lag is $O(h\lambda^{h/2}/\sqrt m+h^2/m)$.
Summing and using the tail estimate for $K$ gives
$$
     \|G_0-K_0\|_{\rm op}\ll 1/\sqrt m,\qquad
     \|K-K_0\|_{\rm op}\ll 2^{-L}.                              \tag{6}
$$

Now remove from $G$ the whole contribution $E$ from
classes of temporal diameter greater than $2L$. This
matrix $E$ is positive semidefinite. Each removed
occurrence at date $i$ of shift $r$ has a partner at
distance at least $L$ in the future or the past. In
the first case its next $L$ departures match the
word of $r$. In the second its preceding $L$ departures
belong to $W^-_{r,L}$. By (4) the removed fraction
for **each** shift is
$$
           O(\lambda^L+L^2/m)=O(L^2/m).
$$
At any given lag a fixed occurrence has at most one
partner in its class at that date. Thus the truncation
$E_0$ to lags of magnitude at most $2L$ has absolute
row sums $O(L^3/m)$, also bounding its operator norm
by Hermitian symmetry. The identity $G-E=G_0-E_0$ and
(6) give
$$
                    \|G-E-K\|_{\rm op}\ll 1/\sqrt m.            \tag{7}
$$
Positivity of $E$ proves (1). Integration in $z$ retains
just equal dates and shifts, so $\int E$ is diagonal
with entries $O(L^2/m)$. In particular
$\int\|E\|_1=\int\operatorname{tr}E\ll k L^2/m$.
The trace norm is at most $k$ times the operator norm.
This proves the first part of (2). Also, for any unit
column $v$ independent of $z$, (7) gives
$$
                 \int|v^*(G-K)v|\ll1/\sqrt m.                  \tag{8}
$$

### A bound at every frequency on longer intervals

Put $t=\lceil\log(2H+1)+10 M\rceil$. At record scales
$u\ge2t$ disallow all words of length $t$ of roots in
$[-H,H]$ starting at offsets $0,\ldots,A(2^u)$. The
tested letters fit in $u$ positions, and each offset
costs probability at most $(2H+1)2^{-t}$. The usual
record bound and $O(U^2)$ choices of scales and
offsets cost $o(X)$ further exceptions. Thus a link
starting at such a scale has length less than $t$.
At lower scales at most $64t$ further dates are
possible, by decay between positive records. Each
removed class therefore has at most $1+64t$ members.
Its contribution summed over removed occurrences gives
absolute row sums of $E$ at most $O(t L^2/m)$.
Together with (7) this proves the stated uniform
upper estimate. For the entire interval through
entry, take $x\ge X^{3/4}$ by discarding $o(X)$
more starts. Then $N\ge U/4$ since no step decreases
a site by a factor greater than two, and
$\log H=O(\sqrt{UM})$. The error is $O(M^{7/2}/\sqrt U)$.

## 5. Determinants and the pair with one

For large $m$ the matrices between $G$ and $K$ on their
line segment have smallest eigenvalue at least $1/12$
by (1). Differentiating the log determinant along the
segment gives the trace of the inverse times $G-K$.
Its absolute value is at most $12\|G-K\|_1$, by expanding
in an eigenbasis of $G-K$. Consequently the integral of
$\ln\det G$ differs from that of $\ln\det K$ by at most
$O(km^{-1/2})$. By Section 3,
$$
        \ln\det K=\ln\det(\mathrm{Id}-B^*B)
                           -2\ln|\det(\mathrm{Id}-B)|.
$$
The second term has mean zero. For instance, expand
$\ln|\det(\mathrm{Id}-B)|$ as the real part of
$-\sum_{j\ge1}\operatorname{tr}(B^j)/j$, using the
eigenvalues of $B$. This converges absolutely and
uniformly in $z$ at fixed $k$, and each term has
strictly positive time powers only. The diagonal formula
for $B^*B$ gives (2).

For $D=\{1,r\}$ with $r\ge3$, the return from one is to
itself in two steps. The integral for either diagonal
entry of $G$ uses the corresponding singleton set, with
no dependence on the other shift. If $r$ misses one the
two first-return systems are disjoint, so their log
determinants add in the limit. If $r$ first hits one
in $h$ steps it never returns to $r$, even before that
hit since such a return would be periodic. The ratio of
the limiting geometric means is
$$
                 \frac{1-4^{-2}-4^{-h}}{1-4^{-2}} .
$$
This proves (3). The equivalence with Collatz follows
since $1,2$ already belong to the cycle of one.
