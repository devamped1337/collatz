---
name: theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_proof
desc: |
  Reduce the last residue class to two tripling differences.
  Match shifted powers by counting odd departures. Pad each
  inverse step to six departures to obtain a common endpoint.
tags: []
sources: []
created: 2026-12-26T19:32:13Z
updated: 2026-12-26T19:35:51Z
---

# theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_proof

***

For [[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index|L15660]]
use $T(2v)=v$ and $T(2v+1)=3v+2$. On positive integers $1,2$
form a cycle, so the indicator $B$ of ever reaching one is invariant
even at one.

## 1. The table and the direction of the change

Take $x>1$. For even $x$ the table uses $y=Tx$. For
$x\equiv1\pmod4$ it uses $y=T^2x=(3x+1)/4$. In the third row
$(2x-1)/3$ is a positive odd integer mapping to $x$. In all three
cases $f(x)-f(y)=0$. In the fourth row $x$ is odd and divisible by
three, so $f(x)-f(x/3)=e(x/3)$.

What remains is $x\equiv3\pmod4$ and $x\equiv1\pmod3$. Write
$x=12t+7$ and $a=(2x+1)/3=8t+5$. Then $a$ is odd, $a<x$, and
$$
        T(a)=x+1,\quad T^2(a)=(x+1)/2,\quad
        T(9a)=9x+5=4T^2(x).
$$
Indeed $Tx$ is odd and $T^2x=(9x+5)/4$. Two halvings give
$T^3(9a)=T^2(x)$. Thus
$$
 f(x)-f((x+1)/2)=f(9a)-f(a)
     =\big(f(9a)-f(3a)\big)+\big(f(3a)-f(a)\big)=e(3a)+e(a).
$$
All the indices of $e$ are odd and at most $2x+1$.

The second row has $(3x+1)/4\le4x/5$ because $x\ge5$. The other
four rows have $y\le4x/5$ directly, using $x\ge7$ in the last.
After at most $\lceil\log_{5/4}x\rceil$ reductions the positive
integer left is one. Summing the rows proves the term and index
bounds, including the empty sum at $x=1$.

Let $m$ be the first change from $f(1)$. The first three rows would
give the same change at a smaller site. In the fourth and fifth rows
some term is nonzero since $f(y)=f(1)$. Every odd $s<m/3$ has
$s,3s<m$, so $e(s)=0$. This proves the bounds on the first nonzero
index $p$.

For Boolean $f$ take $n=m/3$ in the fourth row. In the fifth use
$a=(2m+1)/3$. The three sites $a,3a,9a$ begin with label $f(1)$
and end with $f(m)$. If $f(3a)=f(m)$ take $n=a$, and otherwise
take $n=3a$. Both choices lie in $[m/3,2m+1]$ and give the stated
direction. In particular if any positive start misses one we may
take $f=B$ and use the least such start for $m$. Then $B(n)=1$
and $B(3n)=0$.

The indicator of meeting the orbit of $m$ is also invariant. A
meeting at time zero persists after one simultaneous step, and any
meeting starting from $Tx$ is accessible from $x$. No smaller
start can meet that orbit since every smaller start reaches the
cycle of one. The same $m$ is therefore the first change for this
indicator. Its transition goes into the component of $m$ and may
start outside the component of one.

## 2. The two matching identities

Extend the two arithmetic branches of $T$ to all integers for this
calculation only. For integers $s,u$ and $t\ge0$,
$$
                  T^t(2^t u+s)=3^{J_t(s)}u+T^t s .               \tag{3}
$$
In fact at date $i\le t$ the two paths from $2^t u+s$ and $s$
differ by $2^{t-i}3^{J_i(s)}u$, with the first path minus the
second. This holds at zero. For $i<t$ the difference is even, so
the two departures use the same branch. The difference is halved
on an even departure and multiplied by $3/2$ on an odd one, proving
the formula by induction.

If $s>0$ and $T^{2j}s$ is one or two, the next two steps return
there with one more odd departure. Apply (3) with $(t,u)=(2j+2,n)$
and $(2j,3n)$ to get (1). This includes $s=1$ at every $j$, and
all $1\le s<m$ once $2j$ covers their first hits of one. This
maximum is finite by the minimality of $m$.

For (2) take $s=-1$. Then $T(-1)=-1$ and $J_t(-1)=t$. The choices
$(t,u)=(j+1,n)$ and $(j,3n)$ give the same value $3^{j+1}n-1$.
Both starts are positive since even at $j=0$ they are $2n-1$ and
$3n-1$. Every use of $f$ or $B$ is on positive integers.

In either match, denote the common label by $b$. Halving shows that
the centers have labels $B(n)$ and $B(3n)$. For the chosen pair the
two discrepancies therefore sum to $|b-1|+|b-0|=1$.

For odd $u$ and $j\ge1$, (3) at $s=1$ sends $4^j u+1$ to $3^j u+1$
in $2j$ steps. Now
$$
             T(3^j u+1)=(3^j u+1)/2=T(3^{j-1}u).
$$
This proves the identity for $f$ at the single positive offset.

## 3. Exactly two children per parent

Put $S_0=\{1\}$. For each $y\in S_{k-1}$ take every integer $h$
with $1\le h\le6$ and $2^h y\equiv4$ or $7\pmod9$. Include in
$S_k$ the child
$$
           s=2^{6-h}z,\qquad z=(2^h y-1)/3 .
$$
Inductively $y$ is positive and prime to three. The powers $2^h$
run through $2,4,8,7,5,1$ modulo nine. Consequently there are
exactly two choices of $h$. The integer $z$ is positive, odd and
congruent to one or two modulo three. Thus $s$ is prime to three
and
$$
                    0<s=(64y-2^{6-h})/3<64y/3 .
$$

The first $6-h$ departures from $s$ are even. Then $Tz=2^{h-1}y$
and the next $h-1$ departures are even. In particular $T^6s=y$,
and the sole odd departure is at date $6-h$. This date separates
the two children of one parent. The value of $T^6s$ separates
children of different parents. Induction gives $|S_k|=2^k$, the
size bound on $s$, and $(T^{6k}s,J_{6k}(s))=(1,k)$. These dates
need not be first hits. For $\ell>k$, continuing from one gives
$J_{6\ell}(s)=k+3(\ell-k)>\ell$, separating the levels.

For $j\ge3k$ there are $j-3k$ additional turns around the cycle
from date $6k$ to date $2j$. Hence $T^{2j}s=1$ and
$J_{2j}(s)=j-2k$ for every $s\in S_k$. Formula (1) gives the common
endpoint $3^{j-2k+1}n+1$. When $n$ is odd its next step is also
the next step of $3^{j-2k}n$. All $2^k$ pairs thus have the same
label on both sides. Opposite center labels give the asserted exact
count. Also $s<64^k/3^k\le4^j/3^k<4^j n$, proving disjointness
of the two lists.

## 4. The strict half bounds

For the positive test let $D_j(u)=d^+_j(u,1)$ and $r=0$.
For the negative test let $D_j(u)=d^-_j(u)$ and $r=1$, avoiding
the undefined site $2^0\cdot1-1$. In either case set
$$
              A_N(u)=\frac1N\sum_{j=r}^{r+N-1}D_j(u).
$$
If any start misses one, the fixed odd pair above satisfies
$D_{j+1}(n)+D_j(3n)=1$ for all $j\ge r$. Summing and shifting
one index gives
$$
       A_N(n)+A_N(3n)=1+\frac{D_r(n)-D_{r+N}(n)}N .
$$
The last fraction has absolute value at most $1/N$. The two upper
limits cannot both be strictly below $1/2$. Conversely if every
positive start reaches one, every summand vanishes for both tests.
This proves each equivalence separately.
