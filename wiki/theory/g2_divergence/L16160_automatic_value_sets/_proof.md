---
name: theory/g2_divergence/L16160_automatic_value_sets/_proof
desc: |
  Repeated suffixes fix low bits while the leading digits vary.
  Translations of the limiting logarithms force a whole interval
  of possible leading digits. Count parity words to bound injective
  sets, then test the predecessor identity by linear algebra.
tags: []
sources: []
created: 2026-12-27T09:56:05Z
updated: 2026-12-27T09:56:05Z
---

# theory/g2_divergence/L16160_automatic_value_sets/_proof

***

For [[theory/g2_divergence/L16160_automatic_value_sets/_index|L16160]]
we use the shortcut branches, compactness and measure theory on
the circle, and finite-dimensional linear algebra. We first prove
a fact about sets with gaps at every small scale.

## 1. Translating parts of a compact set

Let $K$ be a nonempty compact subset of $\mathbb R/\mathbb Z$.
Suppose finitely many compact subsets $E$ cover $K$, each with
infinitely many distinct $t$ such that $E+t\subseteq K$. For
every fixed integer $L\ge1$, $K$ contains progressions of
$L+1$ points with arbitrarily small nonzero step.

Write $K_r,E_r$ for open $r$-neighborhoods and $m$ for circle
length. Since the $E_r$ cover $K_r$, some fixed $E$ has
$m(E_r)/m(K_r)$ bounded below by a positive constant along a
sequence $r\downarrow0$. Take a subsequence giving simultaneous
weak limits
$$
 \frac{1_{K_r}m}{m(K_r)}\longrightarrow\mu,\qquad
 \frac{1_{E_r}m}{m(K_r)}\longrightarrow\nu .
$$
Both are supported on $K$ and $\nu$ has positive mass. For
translation of measures by $t$ write $\tau_t$. Whenever
$E+t\subseteq K$ we have $E_r+t\subseteq K_r$, hence
$\tau_t\nu\le\mu$ by testing against nonnegative continuous
functions.

Take distinct such translations $t_i$ tending to $t$, omitting
$t$ itself. By continuity, $\sigma=\tau_t\nu\le\mu$, and for
$h_i=t_i-t$ we also have $\tau_{h_i}\sigma\le\mu$. Choose
$c>0$ so that on the Borel set
$B=\{d\sigma/d\mu\ge c\}\cap K$ the measure
$\eta=1_B\sigma$ has positive mass. Now
$$
 e_i=(\tau_{h_i}\eta)(B^c)\longrightarrow0,\qquad
 1_B\tau_{h_i}\eta\le 1_B\mu\le c^{-1}\eta .
$$
For the limit, $\tau_{h_i}\eta$ converges weakly to $\eta$.
Both are dominated by $\mu$, so continuous approximation of
$1_{B^c}$ in $L^1(\mu)$ suffices.

Start with $\eta$, repeatedly translate by $h_i$, and after
each step discard the mass outside $B$. The displayed domination
bounds the surviving measure after $j$ steps by $c^{-j}\eta$,
by induction. The loss at the next step is at most $c^{-j}e_i$.
The sum of losses through $L$ steps tends to zero. Some point
therefore stays in $B$ through all $L$ translations. The points
are distinct once $0<|h_i|<1/L$, using small real representatives.

## 2. Prefixes and low bits

Assume the hypotheses of (a). Call a state live if arbitrarily
long words from it end in acceptance, and a prefix live if it
leads to a live state. Let $K$ now denote all limits of
$\log_b x$ modulo one along $x\in V$ tending to infinity.
It is nonempty and compact. It is exactly the image under
$\log_b$ modulo one of the mantissas
$$
 d_1+\sum_{i\ge2}d_i b^{1-i}
$$
of infinite digit strings with $d_1>0$ and every prefix live.
Indeed extract a subsequence with each fixed prefix eventually
constant. Conversely extend longer and longer prefixes to accepted
words. The logarithm identifies the endpoints $1,b$ on the circle.

Suppose no reachable state has every continuation live. From
each live state one can reach a nonlive state in at most $q$
digits by deleting loops from a shortest path. Thus inside
each interval of mantissas specified by a prefix there is a
subinterval of relative length at least $b^{-q}$ whose interior
contains no such mantissa. A nonlive prefix already excludes
the entire interior. Endpoint ambiguities do not matter.

Consequently each sufficiently short arc contains a gap in $K$
of at least a fixed positive proportion of its length. Indeed
retain at least half the arc on one side of the cut at zero and
undo the logarithm, whose derivative on $[1,b]$ is bounded above
and below by positive constants. An interval of small length $u$
contains a full grid cell of width $b^{-j}$ with
$u/(2b)<b^{-j}\le u/2$. Apply the preceding subinterval bound to
this cell. If the resulting proportion is $\delta>0$, take
$L>1/\delta$. An arc spanned by $L$ successive steps of sufficiently
small nonzero size would then have a gap longer than one step.
This forbids the progressions in Section 1.

Extend $T$ by parity to $\mathbb Z_2$, the compatible systems of
residues modulo powers of two. Write $J_t(u)$ for the count of
odd departures before date $t$. For $v\in\mathbb Z_2$,
$$
 T^t(u+2^t v)=T^t u+3^{J_t(u)}v.                    \tag{1}
$$
The difference stays even before the last step, so the paths
use the same branches. In particular $T^t$ takes every class
modulo $2^t$ onto $\mathbb Z_2$.

If accepted integers tending to infinity have limiting log point
$z$ and tend to $u$ in $\mathbb Z_2$, then for every $t\ge0$,
$$
 z+J_t(u)\log_b3-t\log_b2\in K.                      \tag{2}
$$
Indeed for each fixed $t$ the first $t$ branches eventually
agree with those of $u$. All intervening sites are at least
$2^{-t}x$ from a start $x$, so eventual closure applies. The
affine formula for $T^t x$ has slope $3^{J_t(u)}2^{-t}$ and
bounded additive term for fixed $t$, giving (2).

## 3. Even bases

First let $b$ be even with an odd prime factor. For each state
$s$ visited infinitely often on some infinite live string, take
the closure $E_s$ of the log points of all such strings visiting
$s$ infinitely often. These compact sets cover $K$. Fix at $s$
a nonempty return word and a word leading to acceptance. After
successively longer prefixes ending at $s$, append successively
more copies of the return word and then the accepting word.
The leading digits give the prescribed log limit. The common
suffixes give one binary limit $u_s$ for the whole piece since
$b$ is even. This holds on the closure too, by taking approximants
within $1/n$ of the required log point, agreeing with $u_s$
modulo $2^n$, and exceeding $n$.

Thus (2) translates $E_s$ into $K$ at infinitely many distinct
shifts. Equality of two shifts would give $3^j/2^d=b^r$ with
integers $j\ge0$, $d>0$, and $r$. The left side is nonintegral,
and its reduced denominator has no odd factor, excluding both
$r\ge0$ and $r<0$. Sections 1 and 2 now force a reachable
state from which all continuations are live.

For $b=2^d$ we instead have an escape contained in $V$. At
successive odd sites $y,y'$ of that escape,
$$
 \log_2 y'-\log_2 y
 \equiv\log_2 3+\log_2(1+1/(3y))\pmod1 .
$$
There are infinitely many odd sites, since repeated halving
cannot continue forever. On any fixed number of late odd steps
the errors tend to zero. Starting along a subsequence with
converging binary log point gives a whole forward irrational
rotation in the compact image of $K$ under multiplication by
$d$. This image is the circle. Hence the $d$ translates of $K$
by $j/d$ for $0\le j<d$ cover the circle. One has interior,
since finitely many dense open complements would have dense
intersection. Thus $K$ has interior, which again forces a
reachable state with every continuation live by Section 2.

In either even case choose a prefix $P$ reaching such a state.
It starts with a nonzero digit since an initial zero forbids
acceptance. We show $K$ is the full circle. Choose
$v\in\mathbb Z_2$ so that
$$
 b^h v+c,\qquad 0\le h<q,\quad 0\le c<b^h,
$$
all have arbitrarily long runs of odd departures. To do this,
start with $\mathbb Z_2$ and successively restrict $v$ to nested
residue classes, treating each triple of $h,c$ and desired run
length $l\ge1$ in turn. The current class maps under $v\mapsto
b^h v+c$ onto some class modulo $2^j$, since the odd factor of
$b^h$ is a binary unit. By (1) we can arrange that after $j$
steps the image is $-1$ modulo $2^l$. This holds on a nonempty
subclass and forces $l$ odd steps since $T(-1)=-1$. Compactness
gives the required $v$.

Append to $P$ exactly $n$ digits spelling the least nonnegative
residue of $v$ modulo $2^n$ in base $b$, padding with zeros.
It fits since $2^n\le b^n$. The resulting integer agrees with
$v$ modulo $2^n$. Append a shortest accepting tail, of length
less than $q$, and pass to a subsequence fixing its length $h$
and value $c$ and giving a limiting log point. Its binary limit
is $b^h v+c$. By (2), $K$ contains arbitrarily long rotation
segments of step $\log_b(3/2)$, irrational since no positive
power of $3/2$ is integral. Taking a convergent subsequence of
the initial points gives a dense forward rotation inside $K$.

## 4. Odd bases and the prefix count

For odd $b$, take an accepted word long enough to repeat a state
after the first digit. Repeat the intervening loop of length
$l>0$ exactly $2n$ times, keeping the initial prefix and final
suffix. The resulting integers are
$$
 x_n=A b^{2ln}+B,\qquad A,B\in\mathbb Q,\quad A>0,
$$
by summing the geometric series for the repeated digits. The
leading prefix gives positivity of $A$. All have a common limiting
log point as $n$ tends to infinity.

Put $c=v_2(b^{2l}-1)\ge3$. Repeated squaring gives
$v_2(b^{2l\cdot 2^i}-1)=c+i$, since each new factor from the
sum with one has valuation one. Thus $b^{2l}$ has order $2^i$
modulo $2^{c+i}$, exhausting the $2^i$ residues equal to one
modulo $2^c$. Each recurs infinitely often. The binary limit set
of the $x_n$ is therefore
$$
 A+B+2^{c+v_2(A)}\mathbb Z_2 .
$$
Indeed one can approximate any point before the affine change
to arbitrarily many bits, allowing for the fixed valuation of
$A$. The entire ball lies in $\mathbb Z_2$ since the approximants
are integers. With $j=c+v_2(A)\ge0$, choose a limit $u$ with
$T^j u=0$ by (1). From time $j$ on, (2) gives a rotation of step
$-\log_b2$, irrational for odd $b$. Again $K$ is the circle.

Now every canonical prefix has an interior mantissa point in
the limit set, hence arbitrarily long accepted extensions.
Each of the $(b-1)b^{k-1}$ canonical prefixes of length $k$
reaches acceptance in at most $q-1$ further digits. These give
distinct integers below $b^{k+q-1}$. For large $X$ take $k$
maximal with $b^{k+q-1}\le X$. Then $X<b^{k+q}$, proving (a).

## 5. Injective sets

The $n$ departure bits through date $n-1$ are bijective on
classes modulo $2^n$. Indeed changing bit $i$ of the start
preserves the first $i$ bits of the itinerary and toggles
the next by (1). The integers from one through $2^n$ give
one representative each.

Put $p=3/5$. Each word with $j>pn$ ones has weight
$p^j(1-p)^{n-j}\ge 2^{-nH_2(p)}$ under independent bits of
bias $p$, so there are at most $2^{nH_2(p)}$ such starts.
For the other starts $x\le2^n$,
$$
 T^n x\le 3^{pn}2^{-n}x+\frac12\sum_{i=0}^{n-1}(3/2)^i
 <3^{pn}+(3/2)^n.
$$
The first term uses the slope of the whole word. Each additive
term is at most $1/2$ times the product of the remaining slopes.
On $U$ the endpoints are distinct since $T$ preserves $U$ and
is injective there. This proves the bound in (b). It gives zero
density since $H_2(p)<1$ and $3^3<2^5$, rounding the cutoff up
to a power of two.

An escape has no repeated site, so $T$ is injective on its value
set. More generally no recognizable set containing such a path
can be closed under $T$ with $T$ injective there, by (a) and
the bound just proved.

## 6. Testing a finite interval

For (c) let $f$ be the indicator of $V$, extended by zero off
the positive integers. For integers $0\le x\le X/2$,
$$
 f(x)-f(2x)-f((2x-1)/3)-[x=a]=0.                    \tag{3}
$$
At zero all terms vanish. At positive $x$ the indicated positive
integer arguments of the two subtracted functions give exactly
the predecessors. Both lie within the tested range when integral.
A visited site other than $a$ has exactly one visited predecessor,
and $a$ and unvisited sites have none.

Represent a function on digit strings by an initial row, one
square matrix per digit multiplied in reading order, and a final
column, over the rationals. Allow leading zeros and read the
empty word as zero. For $f$ this takes dimension at most $q$.
The state reached on an initial zero has no accepting continuation.
Delete all states with no accepting continuation, using zero
rows for transitions into them. The initial state survives
since $f(a)=1$. Add one nonaccepting initial state which skips
zeros and on the first nonzero digit takes the original initial
transition for that digit.

To represent $f((2x-e)/d)$ for $(d,e)=(1,0),(3,1)$, prepend
one extra zero to the input and sum over output digits encoding
$y$. The extra digit suffices since $2x<b^{n+1}$ for $n$ input
digits, and its matrix can be absorbed in the initial row.
For input and output prefixes of values $X_i,Y_i$, track
$r_i=2X_i-dY_i$, starting at zero. On digits $u,v$ update to
$br_i+2u-dv$. Require final remainder $e$. With $k$ digits
remaining a successful path satisfies
$$
 -2<\frac{e-2(b^k-1)}{b^k}\le r_i
 \le\frac{e+d(b^k-1)}{b^k}<d .
$$
Thus only $d+1$ integer remainders are needed. Pair them with
the states for $f$ on the output and add the transition matrices
over the choices of $v$, dropping invalid remainders. A successful
output is unique because $2x-dy=e$ fixes its value and the
padded length is fixed. A negative or nonintegral quotient
has no output. These two terms take dimensions at most $2q,4q$.

The singleton test skips zeros and then matches the $m$ digits
of $a$, with zero transitions on a mismatch or after a complete
match. It takes $m+1$ states. Direct sum with the indicated
signs represents (3)'s left side in dimension at most
$D=7q+m+1$.

A representation of dimension at most $D$ vanishing on all
words of lengths at most $D-1$ vanishes identically. For a
nonzero initial row, let $W_j$ span all rows reached with at
most $j$ digits. Then $W_0$ has dimension one. Equality at consecutive
lengths makes the span invariant under each digit matrix.
Thus by $D-1$ the span includes every reachable row, and the
final column annihilates that span. A zero initial row is immediate.

If (c) failed, $b^{D-1}\le X/2$, so (3) would hold on all these
words and hence globally. At $x=Ty$ with $f(y)=1$ the identity
forces $f(x)=1$ and excludes any second accepted predecessor.
Thus $V$ is closed under $T$, contains the full path from $a$,
and has $T$ injective on it. This contradicts Section 5.
