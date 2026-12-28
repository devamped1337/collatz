---
name: theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_proof
desc: |
  Match an explicit rival by tracking a dyadic affine relation.
  Force arbitrary tails by inverting at a negative rational.
  Recover winning prefixes from short parity windows.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_index|statement's]]
unit convention, including repeated visits.

## 1. Recovering a winner

We recall the [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof|adjacent-depth argument of L15335]].
Given $z=z_{i-1}(y)$ with duration $H$, its least unit
parent is $(2^b z-1)/3$ with the first $b\ge1$ giving
$2^b z\equiv4,7\pmod9$. For $z\equiv1,2,4,5,7,8$ the
gaps are $2,1,2,3,4,1$. Any source $x$ as good as that
parent at depth $i$ must satisfy, with $e=H_i(x)-H$,
$$
 2^{e-b}\le 2^e z-3x\le1,\qquad i-H\le e\le b.       \tag{1}
$$
Indeed the left inequality compares with that parent,
the right with $z$ using $Sx$. This leaves just
$\lfloor 2^e z/3\rfloor$ to test for each increment.
Check its unit status, endpoint and duration. The minimum
exists, starting with $z_0(y)=y$, and is unique by oddness.
For $e\ge0$ the middle expression must be one. Parity
excludes zero increment and minimality forces $e=b$.
Appending a common suffix multiplies both costs by the
same positive factor, so every prefix of a winning path
also wins.

## 2. An explicit competitor

Write $a=g(p)$ and start the two paths at $(x,v)=(p,u)$.
The initial gap of $q$ in $W$ exceeds two, so $3q+1=4(9u+1)$
forces $u$ odd. Hence $u$ is a unit under the ternary
condition. Use states $(r,c)$ meaning
$$
 v=(D x+c)/F,\qquad D=2^{\max(r,0)},\quad F=2^{\max(-r,0)}.
$$
For gaps $b,t$ on the two sides, substitution gives
$$
 r'=r+b-t,\qquad c'=\frac{3c+F-D}{\min(D2^b,F2^t)}.        \tag{2}
$$
Initially the state is $(-a-2,-(2^a-1)/3)$ by the formula
for $p$. Consume $a$ and enter column $P$ according to
the next digit, three or four. The table gives the state
before each digit and the next column.

| Gap | $P$ | $A$ |
|---|---|---|
| 1 | unavailable | $(-2,1)$ to $P$ |
| 2 | $(-2,3)$ to $P$ | $(-1,1)$ to $A$ |
| 3 | $(-4,3)$ to $P$ | $(-1,1)$ to $B$ |
| 4 | $(-3,3)$ to $A$ | $(-1,1)$ to $E$ |

State $B=(1,1)$ consumes a one to itself or a two to
$E=(2,1)$. From $E$ consume any one further gap, going
to $(0,0)$. These transitions consume exactly $W$ between
the initial and final steps. In each case set $t=r+b-r'$.
To check (2), the initial numerator is $3\cdot2^a$ and
the divisor is $2^a$. In $P$ the numerators are
$12,24,16$ and the divisors $4,8,16$. In $A$ they are
$6,4,4,4$ and the divisors $2,4,4,4$. In $B$ divide two
by two and in $E$ the numerator vanishes. The next
state always gives $t\ge1$.

The shared endpoint is odd. Going back, each rival site
is both dyadic by its state and an odd numerator divided
by three by inverse iteration. Thus it is odd integral.
All sites are positive by forward iteration, with the
prescribed gaps. For a word of length $l$ we obtain
$$
 H_{l+2}(p)-H_{l+2}(u)=a+2,\qquad
 2^{a+2}u=p-(2^a-1)/3<p.
$$
This is a strict loss for $p$.

For instance $u=32441$ gives $p=2076229$, $q=389293$
and prefix $3,2,2,4,4$. At depth six the endpoint is
$2887$ and (1) gives successive winners at depths four
through six of $145985,389293,2076229$. At $4331$ the
first two still win at depths five and six. At depth
seven $u$ beats $p$ with duration fourteen against twenty.

Each finite list of gaps specifies one odd class modulo
$2^{1+\sum b}$ by affine inversion. Indeed solving for the
start from a terminal odd residue forces this class, and
lifting back through each gap gives the exact valuations.
The relative weights among odd starts therefore multiply,
with weight $2^{-b}$ per letter. Parsing from the left is
unique, with no accepted word extending another. The three
weights are
$$
 P_*=\frac{1/16}{1-1/4-1/8}=\frac1{10},\qquad
 A_*=\frac{1/16+(1/8)(1/4)/(1-1/2)}
             {1-1/4-P_*/2}=\frac5{28},
$$
$$
 W_*=(1/16+P_*/8)A_*=\frac3{224}.
$$
Unfinished prefixes of length $k$ have total weight
at most $(15/16)^k$ since every digit is at most four.
All hits have $q\equiv1\pmod4$. In $q=12u+1$ the odd
density doubles and the independent restriction on $u$
modulo three multiplies by $2/3$, by the Chinese remainder
theorem. The resulting density is $1/56$.

## 3. Prescribing the final gaps

Take $E,L,m,D,N,h,w$ as in (b). Choose $x\equiv1\pmod{27}$
with the word $1^h\,2\,1^L w$ and an additional final
gap of one. The binary class above permits arbitrarily
large such $x$. Writing $x=1+27v$ gives
$q=(4x-1)/3=1+36v$ and $p=(4q-1)/3=1+48v$, the two
successive least unit parents. All sites through the extra
return can be made distinct. As affine functions of $p$
their slopes $3^i/2^{H_i}$ are pairwise different, so
only finitely many choices cause any equality.

For a length $n$ path put $d_i=g_i-1$ in chronological
order and $\alpha=2/3$. At fixed endpoint the cost is
minimized by maximizing the additive part of the forward
affine formula. Dividing this part by $(3/2)^n$ gives
$$
 \frac13\sum_{i=1}^n \alpha^{i-1}
       2^{-\sum_{j=i}^n d_j}.                               \tag{3}
$$
Use $n=N+s$ with $s=0,1,2$ prepended twos. After scaling
(3) by $2^E$ the last $N$ terms contribute at least
$\alpha^s-\alpha^n$. Including the first $s$ terms gives
lower bounds $1,5/6,23/36$, respectively, minus $\alpha^n$.
Write $t=N-2E-5$. A challenger spending more than $E$
excess bits on its final $t$ gaps scores at most
$$
 \tfrac12+2^E\alpha^{n-t}
 \le\tfrac12+256/2187<23/36-\alpha^{10}.
$$
Here $2\alpha^2<1$ and $E\ge1$. Thus any winner spends
at most $E$ there.

Evaluate the unprepended word formally at $-1$ and call
the terminal $r$. The first $h$ steps fix $-1$, the two
gives $-1/2$, and each later step increases the reduced
denominator exponent by its gap. Thus the denominator is
$2^D$. Both the slope and additive part of the final $m$
steps are in $[0,(3/2)^m]$ by (3), giving $|r|\le(3/2)^m$.
Also $r$ agrees with the actual terminal modulo $3^N$.

Invert the winner's last $t$ steps from $r$. After $j$
steps the formal value agrees with the corresponding unit
modulo $3^{N-j}$. Indeed each inverse $(2^g z-1)/3$ loses
just one power in the congruence, so introduces no factor
of three in the reduced denominator. Each value is nonzero
and dyadic. After $D$ steps it is integral. If $B$ excess
bits have been spent by then, the affine expansion bounds
the magnitude by
$$
 2^B\left(\alpha^D|r|+\tfrac13\sum_{i=0}^{D-1}\alpha^i\right)
 \le 2^{B+1}.
$$
Until reaching $-1$, an integral inverse step multiplies
the magnitude by at most $(3/4)2^{g-1}$. Positive sites
give the stronger factor $\alpha 2^{g-1}$. At negative
sites $2^{g-1}|z|\ge4$ since $-3$ is excluded and $-2$
with $g=1$ has nonintegral inverse. Without a hit, after
$3(E+1)$ more steps the magnitude is at most
$2^{E+1}(3/4)^{3(E+1)}<1$, impossible. These steps fit
since $t\ge D+3(E+1)$.

Trim initial ones from the forward segment from that
$-1$ to $r$. It is nonempty. Its first gap $g$ contributes
$g-1$ to the denominator
exponent, and all later gaps contribute in full.
Thus its length $m'$ and excess $E'\le E$ satisfy
$m'+E'=m+E$. For the constructed last $m$ steps,
renumbering the digits there, iteration gives
$$
 r+1=(3/2)^{m-1}2^{-E}
 \sum_{i=1}^m\alpha^{i-1}2^{\sum_{j<i}d_j}(2^{d_i}-1).
$$
The marker contributes one. Subsequent terms sum to at
most $\alpha^{L+1}(2^E-2)<1$ by telescoping the powers
of two. The primed sum is at least one, and its prefactor
is $3^{E-E'}$ times the original. Thus $E'=E$ and $m'=m$.
At fixed length and duration the word is unique. In
$$
 2^{m+E}r=-3^m+\sum_{i=1}^m 3^{m-i}2^{g_1+\cdots+g_{i-1}}
$$
a first differing prefix duration would give a unique
lowest power of two in the difference.

Inverting the common suffix fixes its initial site $S^h x$.
For the remaining prefix the $h$ ones maximize (3) term
by term. The two extensions by least parents are forced
by (1), since the previous durations $h,h+2$ give lower
bounds $1,0$ on the increment. This proves all three
wins and the extra distinctness test.

## 4. Stopping windows

Let $m$ be the bit length of $X$, $\rho=1/\log_2 3$.
Starting at a unit $x\le X$, use the following rule at
each current unit $y$ of bit length $n$. Write $r=m-n$,
$b=r+1$, and $j$ for the odd departures in the next
$n$ shortcut steps. Stop at $y$ if
$$
 2^{b+1}3^j\ge2^n.                                          \tag{4}
$$
Otherwise take those steps and strip any factors of two.
This gives $S^j y$. The affine expansion has $j$ offset
terms, bounded by $3^i$ for $0\le i<j$ in reverse order.
Since $y\ge2^{n-1}$,
$$
 T^n y\le3^j y/2^n+(3^j-1)/2<2\cdot3^j y/2^n<y/2^b.
$$
The bit length drops by at least $b$, doubling $b$ or
better. At most $\lfloor\log_2 m\rfloor$ blocks are taken,
each consuming fewer than $\rho m$ odd returns. Hence
the elapsed depth $i$ is at most the threshold in (c).
One can use a smaller integer bound. At each $n$ let $j_n$
be the largest positive $j$ failing (4), or zero if none.
Starting at $B_0=0$, take
$$
 B_n=\max(B_{n-1},j_n+B_{n-b})
$$
with the second argument omitted if $j_n=0$. This bounds
the elapsed depth starting with at most $n$ bits, by
induction. Every chain of terms $j_n$ in the recursion
satisfies the same doubling estimate. Use $B_m$ to avoid
any rounding of real logs.

Enumerate combinations of $j$ odd positions containing
the first, only for $1\le n\le m$ and $j$ satisfying
(4). Each word determines one start modulo $2^n$. After
$k$ prescribed letters, adding $2^k$ to the start keeps
the old word and adds $3^{J_k}$ to the current value,
where $J_k$ counts odd letters. This toggles the next
parity. Lift one bit at a time and retain units $y\le X$
of exactly $n$ bits. For each $i$ through $B_m$ recover
$z_i(y)$ by (1). If within range, rerun the stopping rule
on it and require exactly the pair $(y,i)$. Finally test
the recovered source at its own depth $d$ by (1).
This lists every winner once, since a winner must also
win at its stopping point. To list the middles check
the neighboring depths and, for $E_{d+1}$, distinctness
through one more odd return.

Let $H=H_2(\rho)$ and $c=\rho\log_2(\rho/(1-\rho))$.
A word satisfying (4) has Bernoulli mass
$$
 \rho^j(1-\rho)^{n-j}\ge2^{-nH-c(b+1)}
$$
by $j\ge\rho(n-b-1)$ and $\rho>1/2$. Since $\rho<2/3$,
$c<2/3<H$ by concavity of entropy and its value at $2/3$.
Thus even before lifting there are at most
$2^{mH-(H-c)r+2c}$ words at each $r$. Sum geometrically.

By (1) the optimal duration is at most $4i$ at depth $i$.
The candidates at each depth have polynomial bit length
since they are bounded by the terminal times $2^{4i}$.
Forward steps at most double a positive site. Thus all
operations per word have polynomial bit cost in $m+d$.
Streaming the combinations needs only polynomial working
space. For the decimal exponent, $H<0.949956$ by the
rational check in the evidence. It bounds $\ln x$ by
the first 32 terms of
$2\sum_{k\ge0}v^{2k+1}/(2k+1)$, $v=(x-1)/(x+1)$,
and a geometric remainder. Use a lower bound on $\rho$
above $1/2$ and monotonicity there. The strict margin
absorbs polynomial factors for polynomial depths.

## 5. Counting outputs and bounding reciprocal sums

Use [[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440(a)]]
only for the sharper asymptotic estimates, with offset
one, initial shift zero, the single zero schedule and
the interval $[1,2^m]$ of integers. For large $m$, at
most $2^{sm}$ pairs $(J_{Km},T^{Km}x)$ occur for its
constants $K$ and $s<0.905947$. At depth $d\ge m^2\ge Km$,
equal pairs give equal odd terminals. Strip factors of
two at the common image and take $d-J_{Km}$ more returns.
Uniqueness allows at most one winner per pair. This
also bounds the number of middles since $q$ itself wins
at depth $d$.

For the effective calculation, the shell estimate in
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_products|L15335, The reciprocal sum]]
gives $h_m\le2\lambda^m$, since $m^2\ge m$.
Now $100(\lambda^{4d}-\lambda^{4d+4})$ equals the sum
of $2\lambda^m$ over the four new shells from $4d$.
Hence $T_d-T_{d+1}\ge h_d$. By nesting the only possible
additions below the new cutoff are in shell $d$, of
mass at most $h_d$. The upper bounds decrease and converge
to the specified sum by stabilization on fixed shells
and the summable majorant. Each sum is rational and
computable. The enumeration cost above concerns listing
sources, excluding the cost of adding rational outputs.

Finally, applying the pair count with bit length $m+1$
and depth $m^2\ge K(m+1)$ for large $m$ gives
$h_m=O(2^{-(1-s)m})$. Since $2\lambda^{40}<1$, the
geometric reserve also decays faster than
$2^{-0.094053d}$. This proves the stated little-oh
estimate on $T_d$ alone.
