---
name: theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_proof
desc: |
  Test alternating residues in the reflected tree. A
  charge for high valuations gives finite upper tables.
  Only one possible lift per depth can lose positive
  mass at the specified cuts.
tags: []
sources: []
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_proof

***

For [[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_index|L15854]]
we use the layer bound in
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof|L15640, proof (5)]]
and the exact endpoint signs in
[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|L15642]].
The [[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence/_index|full calculation]]
supplies the finite inequalities below.

## 1. The last odd inverse

Use $T(2v)=v$, $T(2v+1)=3v+2$ and let $J_p(x)$ count
odd departures. Over $1\le x\le2^p$ let $s_p(r)$ count
odd starts minus even starts with $r=T^p x/3^{J_p(x)}$.
The denominator is reduced because any odd step gives a
unit modulo three and halving preserves units. In particular,
at $r=(b3^{k-1}-1)/3^k$ for $b=1,2$ and $k\ge2$ we must
have $J_p=k$. Every inverse word of this count from the
target $b3^{k-1}-1$ yields a start in the block. Indeed
both legal inverses preserve positivity and $r\ge x/2^p$
by the forward steps.

Put $p=d+k$, $d\ge0$, and write $M_{d,k}(b)=s_p(r)$.
Negate the orbit, using $U(v)=-T(-v)$, so $U(2v)=v$
and $U(2v+1)=3v+1$. Before the last inverse odd step,
let the inverse word have used $e$ even and $k-1$ odd
steps. Replacing the actual target $1-b3^{k-1}$ by one
preserves legality up to this point. After any prefix
with $a$ even and $j$ odd steps, the actual site minus
the replacement site is $-b2^{a+j}3^{k-1-j}$, integral
and divisible by three when another of these odd steps
is needed.

At target one these prefixes correspond exactly to
depth $e$ of the reflected first-visit tree with odd
budget $k-1$. Initial inverse odd steps at one fill
unused budget. Every nonempty first-visit path starts
in reverse with a doubling. Writing $u$ for the site
at depth $e$, the actual site is $u-b2^{e+k-1}$.
The next odd inverse $(2z+1)/3$ is legal precisely when
$$
                  u\equiv1+b2^{e+k-1}\pmod3.
$$
The remaining $d-e$ doublings are unrestricted. The
start is odd exactly at $e=d$. Thus, if $n_e$ counts
the indicated residues at depth $e$,
$$
                  M_{d,k}(b)=n_d-\sum_{e<d}n_e .              \tag{1}
$$
The residue alternates between zero and two. Set $t=0$
if the **terminal** test is zero and $t=1$ if it is two.
Then $t=1$ exactly when $b2^{d+k-1}\equiv1\bmod3$.

## 2. Upper bounds for the alternating sum

Use $w=2u-1$, remaining budget $B$, and
$a=\min(v_3(w),B)$. The children, one for each possible
number of odd steps after a doubling, are
$$
     (1+2(2/3)^i w,B-i),\qquad 0\le i\le a .
$$
Write $P$ for summation over children,
$Z=[w\equiv1\bmod3,\ B>0]$, and
$$
 f_r(w)=
 \begin{cases}
   500[w\equiv2\bmod3],&t+r\ \text{even},\\
   500[w\equiv0\bmod3],&t+r\ \text{odd}.
 \end{cases}
$$
For nonnegative integers $c_r$ specified below put
$$
 V_0=f_0,\qquad
 V_r=PV_{r-1}-f_r-c_r(a-17)_+
                      +\lceil58c_r/500\rceil Z.               \tag{2}
$$
At each actual depth the sum of $(a-17)_+$ is at most
$58/500$ times the sum of $Z$ by L15640, proof (5).
Thus the last two terms together have nonnegative
sum at every depth. Expanding (2), the test at depth
$e$ uses $r=d-e$, exactly the phase in (1). It follows
that $V_d(1,k-1)\ge500 M_{d,k}(b)$.

Keep exact arrays for $0\le B\le10$ modulo $3^{B+1}$.
One trit remains necessary even at zero budget, and
using $i$ odd moves costs at most $i$ trits of precision.
For all larger budgets keep a common upper array $H$
modulo $Q=3^{12}$. Set $q=Q/3$. Initialize all arrays
with $f_0$. At step $r$ take $c_r=\max(0,H(1))$ from
the previous array. First compute $W=PV_{r-1}$ by
$$
 W(w,B)=V_{r-1}(1+2w,B)+[B>0,\ 3\mid w]W(2w/3,B-1).          \tag{3}
$$
The expression is defined for all nonzero integer
coordinates, including even auxiliary arguments.
The identity splits off $i=0$.

Compute $W$ exactly in increasing order of small budgets.
At large budgets start $F(w)=H(1+2w)$ with $H$ still
from the previous step. For a nonzero residue divisible
by three, put $z=2w/3\bmod q$ and add to $F(w)$ the maximum
of the exact $W(z,10)$ and $F(z),F(z+q),F(z+2q)$.
The latter entries are available in increasing order
of valuation, since all three lifts have valuation one
less. The penalty in (2) vanishes at these residues and
at small budgets.

For a true coordinate of valuation $v\ge12$, iterate (3)
until valuation eleven or budget ten. There are
$l=\min(v-11,B-10)\ge1$ first terms bounded by $H(1)$
each. Since $a\ge l+10$,
$$
           lH(1)-c_r(a-17)_+\le H(1)+6c_r .
$$
For a nonpositive $H(1)$ keep just one term. Otherwise
$(a-17)_+\ge(l-7)_+$ pays for all but seven terms.
The exit either uses exact budget ten at a multiple of
$q$ or has residue $q$ or $2q$ modulo $Q$. Consequently
the entry including the penalty is bounded by
$$
          F(0)=H(1)+6c_r+\max\{W(0,10),F(q),F(2q)\}.
$$
Only now add $-f_r+\lceil58c_r/500\rceil Z$ to all
arrays, retaining $F$ as the next upper array.

The full calculation gives the following bounds,
with maxima taken over all arrays.
$$
 \begin{array}{c|r|r|r}
 t&\text{last distance }R&
 \max V_R\ \text{in the tables}&
 \text{largest absolute entry through }R\\ \hline
 0&14&0&187404\\
 1&28&0&15862684
 \end{array}
$$
Every root entry is nonpositive from distance five
through $R$. After $R$ take $c_r=0$. Nonpositivity
persists by (2) at every coordinate and budget.

For $0\le d\le4$ enumerate the tree in (1) for budgets
one through seven. These suffice because any first visit
to one from a start at least two with $e$ even steps
has fewer than $2e$ odd steps. Indeed each odd multiplier
is at least $\sqrt2$ except at three, five, or seven.
Five and seven stay in the cycle with ten. Three occurs
at most once, with multiplier $4/3$. Even with that
exception the starting factor two more than compensates.
The empty visit needs zero budget. Enumeration for
the two terminal phases now gives, together with the
upper bounds for $d\ge5$,
$$
 (M_{d,k}(b))_+ =
 [d=1,\ b2^{d+k-1}\equiv1\bmod3]
 +[d=3,\ b2^{d+k-1}\equiv2\bmod3].                            \tag{4}
$$
At fixed date $d+k$ and fixed $b$ the two residues are
incompatible. Thus the sum of these positive parts over
$k\ge2$ at that date is at most one.

## 3. Loss in the last few steps

Take $t=b/(2^h3^m)\in(0,1)$ in lowest terms, with
$1\le h\le3$, $m=0,1$, and
$\{b/2^h\}\in\{1/8,1/4,3/8,1/2,3/4\}$. Here $t,b$ denote
the cut and its numerator. Put $L=2^h$ and $n=p-h$.
First suppose $n\ge5$. Let $S_p(t)$ sum the net masses
through $t$. For $D_p(t)$ first move positive net masses
right by one reciprocal of their reduced denominator.

Each signed group at $v/3^k$ at date $n$ gives $L$
groups at date $p$, since lifting a start by $i2^n$,
$0\le i<L$, preserves its parity and increases its
site at date $n$ by $i3^k$. Put
$$
 A=v+i3^k,\quad J=J_h(A),\quad d_h(A)=L3^{-J}T^h(A)-A .
$$
The new location is $(A+d_h(A))/(L3^k)$ and its shift
is $3^{-k-J}$. The pair $(d_h(A),J)$ depends only
on $A\bmod L$ by the same lifting identity.
For every integer $A$,
$$
                 0\le d_h(A),\qquad d_h(A)+L3^{-J}\le L .
$$
Indeed the offset starts at zero. At each step the width
$2^i3^{-J_i}$ doubles for an even step, with no offset
change. For an odd step it is multiplied by $2/3$ and
the offset gains one third of the old width. The bound
follows by induction.

Moving positive groups separately before final cancellation
can only increase the loss $S_p(t)-D_p(t)$ since the shift
at a common location is the same. At $k>m$ a group can
lose mass only when
$$
            d_h(A)\le y<d_h(A)+L3^{-J},\qquad
            y=b3^{k-m}-A.                                    \tag{5}
$$
Here $y$ is a unit since $A$ is one, so $1\le y<L$.
For $c=b3^{k-m}\bmod L$ the pairs $(h,c)$ are
$(1,1),(2,1),(2,3),(3,1),(3,3)$, by tripling.
Substitution at $A=c-y$ for each pair gives
$$
 \begin{aligned}
 d_h(A)&\le2/3,\quad d_h(A)+L3^{-J}>1 &&(y=1),\\
 d_h(A)+L3^{-J}&\le y-1/3 &&(y=2,4,5,7,8).
 \end{aligned}                                                \tag{6}
$$
These are the thirty exact tests in the calculation.
Only $y=1$ can contribute. It determines $A$, hence at
most one lift and one original group per $k$.

For $m=0$ this group is at $1-3^{-k}$. By L15642 its
mass is nonpositive except for the single unit of mass
at $k=n$. For $m=1$ its numerator is
$(b\bmod3)3^{k-1}-1$, so (4) gives total loss at most
one here too. At $k=0$ the root has negative mass.
At $k=1$ the inverse histories at each unit target use
one gap of prescribed parity in $[1,n]$. There are at
least $\lfloor n/2\rfloor$ choices and at most one odd
start, from gap $n$. Thus for $n\ge5$ there is no
positive mass there. We have proved $S_p(t)-D_p(t)\le1$.

## 4. A crossing pays for the loss

The quantity $2^i3^{-J_i(x)}T^i x$ starts at $x$ and
increases by $2^i3^{-J_i(x)-1}$ on odd steps only.
Compute $S_p(t)$ by starting with the alternating sum
through $2^pt$ and subtracting the signed starts at
their first crossing strictly above this value. A
crossing at step $i+1$ with $j$ previous odd steps requires
and suffices that
$$
       T^i x=\lfloor u\rfloor\ \text{odd},\qquad
       \{u\}<1/3,\qquad u=2^{p-i}3^jt .
$$
All such starts are in range by monotonicity. The initial
sum pays for any crossing at $i=0$, since it then equals
one. For $i\ge1$ a crossing with $j=0$ gives one even
start and hence contributes one.

For $j>m$ and $p-i\ge h$ the target is divisible by three,
impossible after an odd step. For $p-i<h$ and $j>m$
the possible odd residues of $b3^{j-m}$ are those in (6).
Reducing the denominator by the factor $2^{p-i}$ leaves
a half, three quarters, or a quarter with even integer
part. None allows a crossing. For $m=1,j=1$ any crossing
has at least $\lfloor i/2\rfloor$ starts and at most one
odd start by the one-gap count. Moreover $p-i\le h$
since otherwise $u$ is even. Thus $i\ge n\ge5$.
At $i=n,j=m$ a crossing always occurs, with odd target
$b$ prime to three if $m=1$. In the latter case write
$C_i$ for the one-gap count at this target. Its net
contribution is
$$
     2C_{n-1}-C_n
        \ge 2\lfloor(n-1)/2\rfloor-\lceil n/2\rceil\ge1,
$$
since the even starts correspond to removing one halving.
For $m=0$ this crossing contributes one directly. Hence
$S_p(t)\ge1$ in either case and (5) gives $D_p(t)\ge0$.

The remaining dates have $p\le7$. Direct iteration on
each full block verifies the shifted inequality at all
twenty-fourths through date seven, covering these cases.
