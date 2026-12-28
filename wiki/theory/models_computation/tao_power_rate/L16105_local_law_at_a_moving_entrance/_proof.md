---
name: theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/_proof
desc: |
  Cut before the last halving at the first maximum of a penalized
  inverse multiplier. Average the ternary factor of short suffixes
  and count the long ones by parity or by images.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/_proof

***

Use the notation and inputs of the [claim](_index.md).
The last step into $[1,R]$ from above is even, so its start
is $2Y$ with $Y\in B$.

## 1. The prefix

Choose a small rational $a>0$ with $p=(1-a)/\theta>1/2$
and $H_2(p)<b$. In the optional case we replace the second
inequality in Section 4. Put $x_i=T^i x$,
$A_i=2^i3^{-J_i(x)}$, $D_i=\log A_i-ai$. Then
$$
 A_i x_i=x+\tfrac13\sum_{j<i,\ x_j\ {\rm odd}} A_j .          \tag{3}
$$
Say $t$ is a record if $D_t>D_i$ for every $i<t$, including
$t=0$ by convention. For $x_t=z$, $J_t=q$ a record confines
$x$ to
$$
 A(z-C)\le x\le Az,\qquad A=2^t3^{-q},\qquad
 C=1/(3(2^a-1)).
$$
Indeed $A_i/A_t<2^{-a(t-i)}$ for $i<t$. The same bound on
each tail gives $x_i>2^{a(t-i)}(z-C)>z$ for $i<t$ and
sufficiently large $z$. Hence records at such $z$ are first
visits.

Let $L_z(t,q)$ be the number of records at $z,t,q$ divided
by $A$, zero outside $0\le q\le t$. Let $P$ denote convolution
by equal masses at $(1,0),(1,1)$, and $e_z=L_z-P L_z$.
Uniformly in sufficiently large $z$,
$$
 \sum_q |e_z(t,q)|\ll_{a,N}(1+t)^{-N}                         \tag{4}
$$
for every fixed $N$. First consider positive $D_t$. Prepending
a step to a record preserves all comparisons except the one
with date zero, which is exactly $D_t>0$. The even inverse
gives weight $1/2$, the odd inverse weight $3/2$ on starts
in class two modulo three. Thus we need the discrepancy
of $3\mathbf1_{x\equiv2\bmod3}-1$ on each preceding record
cell, in its normalized units.

For a cell of length $t$ large and $D_t>0$ use the enclosing
interval above, of length $\asymp_a A$ with $A\ge2^{at}$.
Take $l=\lfloor at/4\rfloor$. Dropping comparisons at $i<l$
makes membership a test on $Z_l$. A false inclusion has
$D_i\ge D_t>D_{2l}$ for some $i<l$, so more than a fraction
$p$ of departures from $i$ to $2l$ are odd. In a complete
period of $2^{2l}$ consecutive starts all the parity words
occur once. This follows by induction since a shift by $2^j$
fixes the first $j$ bits and shifts $x_j$ by the odd $3^{J_j}$.
A union of binomial tails and one residual block cost
$O_a(A e^{-c_a t}+2^{2l})$ starts. Apply L13897 with step
one, modulus three, and $l$ at least a fixed positive multiple
of the log length. It gives discrepancy $O_{a,N}(A(1+t)^{-N})$
including the end rounding. We may increase $N$ before summing
the $O(t+1)$ cells. At bounded dates the counts are bounded
uniformly in $z$ by counting words.

At positive dates with $D_t\le0$ we have $e_z=-P L_z\le0$.
The bound $L_z\le\sum_{j\ge0}P^j(e_z)_+$ holds by iteration.
From every positive source of this last sum, including the
origin, reaching $D\le0$ in $j\ge1$ further steps costs
$O_a(e^{-c_a j})$ by the binomial tail. Convolving with
the preceding estimate proves (4).

Each inverse word with $q$ odd moves is legal on exactly
one class of $z\bmod 3^q$. The odd inverse $(2z-1)/3$
requires class two and then yields a positive odd integer.
After $j$ such moves, shifting the root by $3^j$ shifts the
current site by a power of two. Thus the next condition fixes
one more trit. The record test depends only on the word.
Consequently
$$
 B(z)=\sum_{t,q} e_z(t,q)
$$
is uniformly approximable on large $z$ by functions periodic
modulo fixed powers of three. Their means tend to
$B_*=\Pr(S_i>ai\text{ for all }i\ge1)$. Indeed the truncation
through $t$ telescopes to $\sum_q L_z(t,q)$. Each legal word
averages to $3^{-q}/A=2^{-t}$ and reversal turns the record
test into positivity of every tilted partial sum.

## 2. Summing over dates

Let $U_z(X,H)$ be the probability through $X$ of a record
at $z$ by $H$, including date zero. We have uniformly
$z U_z(X,H)\ll_a1$, also without deadline, and
$$
 z U_z(X,H)=B(z)/\kappa+o(1)
 \quad\text{if }z,w=\log(X/z)\to\infty,\quad
 H\ge(1/\gamma+\epsilon)w.                                  \tag{5}
$$
Put $K(r)=2^{-r}\mathbf1_{r\ge0}$. The sum
$\sum_{t\le H,q}L_z(t,q)K(w-t+\theta q)$ bounds $z U_z$
from below by Section 1 and disjointness. For an upper
bound replace $w$ by $w-\log(1-C/z)$ and multiply by
$(1-C/z)^{-1}$. Expand $L_z=\sum_{j\ge0}P^j e_z$ and use
(4). It suffices to show a uniform bound for
$\sum_{j=0}^H\mathbb E K(w-S_j)$ and limit $1/\kappa$
in (5). Each fixed translation of $H,w$ preserves this limit
with slightly smaller slack.

After first hitting a unit interval, a return $j$ steps
later requires a fresh $S_j\le1$. The sum of these probabilities
is finite by positive drift and binomial tails. This gives
the bound, and truncation to $0\le w-S_j\le M$ costs
$O(2^{-M})$. For fixed $M$, the binomial bound
$O(j^{-1/2}\exp(-c(q-j/2)^2/j))$ at count $q$ follows
from Stirling in the middle half and exponential tails
elsewhere. On the truncated strip $j\ge w-M$ and
$q-j/2=(\gamma j-w+O(M))/\theta$. Thus dates outside
$|j-w/\gamma|\le D\sqrt w$ cost a vanishing tail as
$D\to\infty$, summing a Gaussian for $j\le2w/\gamma$ and
an exponential beyond. Inside, Stirling gives
$$
 \sqrt{2/(\pi j)}
 \exp\left(-2(\gamma j-w)^2/(\theta^2 j)\right)
 +o_{D,M}(w^{-1/2}).
$$
The sum over $q$ of the truncated kernel is periodic in $w-j$
with period $\theta$ and mean $\theta^{-1}\int_0^M K$.
Freeze the Gaussian on blocks of $\lfloor w^{1/4}\rfloor$
dates. Its relative change there is $o_D(1)$. On each block
the kernel average tends uniformly to its mean by irrationality
of $\theta$ (bounded geometric sums for each nonconstant
character, then continuous upper and lower approximation).
The Gaussian sum tends to $\theta/\gamma$ after $D\to\infty$
by the change $j=w/\gamma+t\sqrt w$. Let $M\to\infty$
to get (5).

## 3. Long suffixes

Take the first maximum of $D_i$ through date $\tau-1$,
with site $z$. The prefix is a record. The following $r$
steps to $2Y$ stay above $R$ and have $D_i(z)\le0$
through $r$. Conversely these conditions suffice since
all earlier sites exceed $z$. Each $z$ determines at most
one such suffix by the first-entry condition.

For $q=J_r(z)$, $A=2^r3^{-q}$, and $y=Y$, (3) gives
$$
 R<z\le 2Ay,\quad 1/2<A\le2^{ar},\qquad
 0\le 2Ay-z\le2Ar/3 .                                       \tag{6}
$$
Indeed each partial $A_i$ is at most $2Ay/R$. Also
$z\gg AR$, even for very long suffixes. The ratio $2Ay/z$
is the product of $1+1/(3v)$ over odd departures $v$.
On any path of distinct positive sites the sum of reciprocals
is bounded. To see this, in $[2^k,2^{k+1})$ omit at most
$k$ final sites lacking $k$ further steps. A fraction
$O(e^{-ck})$ of the entire shell has $J_k>3k/5$.
The other images after $k$ steps are distinct and
$O(3^{3k/5})$ by (3) and $A_i\le2^i$. The resulting bound
divided by $2^k$ is summable. A first entrance path is distinct.

For $y$ in $m$ consecutive sites, (6) restricts $z$ to length
$O(A(m+r))$. Put $l=\min(r,\lceil\log(4A(m+r))\rceil)$.
A possible $z$ has $J_l(z)\ge pl$. Covering by complete
binary periods and using $\sum_{j\ge pl}\binom lj\ll 2^{bl}$
gives at most
$$
 O_b\big(A(m+r)2^{-gr}+(A(m+r))^b\big)
$$
choices. Each costs $O_b(1/(AR))$ by (5). Sum over $q$,
using $\sum_{q:A>1/2}A^{-g}\ll_g1$ by the geometric ratio.
For each $r$ the total is at most
$$
 O_b\left(R^{-1}\big((1+r)(m+r)2^{-gr}+(m+r)^b\big)\right).   \tag{7}
$$
All costs allow the separate suprema in (2). Taking $m=1$
and summing proves the first bound there.

Summed over all sites, the cost of $r>L$ is
$$
 O_b\left((1+L)2^{-gL}+R^{-g}\right).                         \tag{8}
$$
For $z$ in shell $k$ and $r\ge k$, test the first $k$ bits
and count each $z$ just once, giving $O_b(2^{-gk})$ per shell
from $\lfloor\log R\rfloor$ on. For $r<k$, test the $r$ bits
to get $O_b(2^{-gr})$ per shell. Only $O(1+r)$ shells occur
at this $r$ by (6). Use (7) at each site through
$L=\lceil(2/g)\log(2/d)\rceil$ and then (8) to prove the
second bound of (2).

For (1), $h=o(m^g)$ gives $h<m$ eventually. Sum (7) over
$L<r<h$ and divide by $m/R$. The result is
$O_b((1+L)^2 2^{-gL}+h m^{-g})$, tending to zero as $L$
grows after the main limit.

## 4. Optional image estimate

For $b=0.906311$ use L15072 with its stated premises to
take $k_0\ge1$, $b_0<b$ such that $Z_{k_0 l}$ has at most
$2^{b_0 l}$ values on any interval of $2^l$ integers for
large $l$. Choose $a$ rational with $b_0+k_0a<b$ and
$p>1/2$. For a given value of this pair and $D_i\le0$
through $k_0 l$, (3) confines $z$ to length
$O(1+k_0l 2^{ak_0l})$. Thus only $O_b(2^{bl})$ starts
qualify in that interval. In (7) use
$l=\lceil\log(4A(m+r))\rceil$. When $r\ge k_0l$ this
gives the second term by covering with boundedly many
intervals. Otherwise test $\lfloor r/k_0\rfloor$ bits
by the ordinary binomial tail, giving $O_b(2^{-c r})$
as a fraction of the enclosing length for some $c>0$.
In (8) split instead at $r=k_0 k$ on shell $k$ and apply
the two tests there. Hence (7)–(8) hold with $2^{-gr}$
and $2^{-gL}$ replaced by $2^{-cr}$ and $2^{-cL}$,
keeping $R^{-g}$. Enlarge the factor in the logarithmic
choice of $L$. These bounds give the asserted lengths
since $11g>1$ in this case and $20g>1$ at $b=0.94999$
in Section 3. For the latter, $H_2(1/\theta)<0.94999$
follows for example by the series
$\ln t=2\sum_{j\ge0}u^{2j+1}/(2j+1)$, $u=(t-1)/(t+1)$,
through $j=30$ with remaining absolute error at most
$2|u|^{63}/(1-u^2)$.

## 5. Fixed suffixes

For $r\le L$ fixed, read one word backwards from $2y$,
with partial sums $S_i=i-\theta C_i$ in this order.
Legality selects one class of $y\bmod3^q$. On it
$z=2Ay+O_L(1)$, increasing by $2^{r+1}$ when $y$
increases by $3^q$. The suffix condition $D_i(z)\le0$
says $r$ minimizes $S_i-ai$ over $0\le i\le r$. The
height condition says
$$
 S_i>-\log(2y/R)\qquad (1\le i\le r)
$$
apart from $O_L(1)$ exceptional $y$ at the boundaries
because the inverse affine offsets are bounded. Each
exception costs $O_L(1/R)$. Apply (5) with deadline
$h-r-1$ or infinity, since $\log(X/z)=v+O_L(1)$.

On the legal class the periodic approximants to $B(z)$
sample every ternary residue by the power-of-two step.
Extended by zero they have limiting mean $3^{-q}B_*$
as functions of $y$. This mean still applies against
$f(y)R/y$ on the allowed interval. For each fixed approximant
use blocks of $D=\min(\lfloor\sqrt m\rfloor,2^s)$ sites.
Freeze $R/y$ at error $O(D/R)$ and use L13897 at time
$s\ge\log D$ for the fixed modulus. The incomplete blocks
cost $O(D/m)$ in the mean. Both errors vanish, and we can
then let the uniform approximation error tend to zero.
The contribution at this word therefore has weight
$3^{-q}B_* /(2\kappa Ay)=2^{-r}B_* /(2\kappa y)$.

The walk $S_i-ai$ tends to infinity and has a unique
minimum by irrationality and rational $a$. Conditional on
the first $r$ bits, the probability of remaining strictly
above its value at $r$ thereafter is $B_*$. On this event
the later $S_i$ exceed $S_r$. Summing the weights over
minimum dates therefore gives exactly $G(y/R)/R$ with
tail $O(e^{-c L}/R)$ by the binomial bound on $S_r\le ar$.
This proves (1). The survival factor in $G$ is monotone
and positive uniformly, as a sufficiently long initial
run of positive steps makes the chance of any later loss
of that lead less than one by summing exponential tails.
Thus $G$ is bounded, bounded away from zero, and of bounded
variation.

For a partition use (8) just once, then sum the fixed-word
errors, uniform as the minimum size grows. Replacing $G$
by its mean on each part costs $O(\max |I|/R)$ in total
by bounded variation. Testing all part-dependent masks,
also with $f=1$ to recover part masses, proves the replacement
claim. Finally, from $B$ every path remains above $Q$
through $s=\lfloor\tfrac12\log(R/Q)\rfloor$ for large $R/Q$,
since it at most halves per step. The exact later entrance
record is then a function of $Z_s$.

## 6. The lower example

Take $L=\lfloor(\log R)/2\rfloor$. Prescribe a backward
word from $y$ by cumulative odd counts
$q_i=\max(0,\lfloor(i-2)/\theta\rfloor)$ for $0\le i\le L$.
Its one legal class modulo $3^{q_L}$ contains $\gg\sqrt R$
integers in $(3R/4,R]$. The first inverse site is $2y$.
For $i\ge2$ the multiplier lies in $[4,12)$ and the total
subtraction is at most $L$, since each $1/3$ subtraction
at an odd move is subsequently multiplied by at most three.
Hence all inverse sites lie in $(R,12R]$.

At each odd inverse move from $v$ use also the other
predecessor $2v$, a unit modulo three in $(R,24R]$.
These alternatives enter at $y$ in distinct times through
$L$. None occurs on the path from another before entry,
since at the same remaining time the prescribed predecessor
is odd. L14134 with modulus one, starting fraction $1/2$,
window parameters $0,1$, and target $2v$ supplies $\gg X/R$
starts per alternative whose earlier sites exceed it.
Their arrival date is at most
$(\log R)/\gamma+\sqrt{\log R}$ for $X=R^2$. Even after
adding $L$ this is less than $6\log R$ for large $R$.
The families are disjoint by the path observation, and
$q_L\gg\log R$. This proves the obstruction.
