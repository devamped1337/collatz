---
name: theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof
desc: |
  Control the drift of reciprocal mass by a finite measure
  on the tree. Each inverse gap list selects one progression.
  Remove that progression before summing over lists. A law of
  large numbers on rays gives the available credit.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023]].
For the shortcut $T(2x)=x$, $T(2x+1)=3x+2$, let $J_t$ count
the odd departures in $t$ steps. We use the residue comparison
of L13897 and the ordinary shortcut conclusions of L16020.

## 1. Reciprocal mass along a random ray

For a child $x$ of $y$, write $3x+1=2^g y$, $g\ge1$.
There is at most one child for each $g$, and
$y/x=(3+1/x)2^{-g}\le4\cdot2^{-g}$. Thus $K1\le4$.
Write $B_n=\sum_{L_n}w$.

Here are the inputs from
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]].
Use the first minimum of $2^{t/16}T^t x$ over integers $t\ge0$.
Its site $z$ is a head, meaning its own first minimum occurs
at zero. Write $t_z$ for the odd depth of a head in the tree.
At any odd unit $v$, the sum of $1/x$ over odd starts arriving
at $v$ with $j$ odd departures and a strictly smaller tilted
value there than at all earlier dates tends to $r(v)/v$,
where $r(v)\asymp1$ uniformly. We have
$$
 B_n\longrightarrow b=
 \sum_{z\ \mathrm{unit\ head\ in\ the\ tree}}r(z)/z
 \le\tfrac12\ln(4/3).
$$
In particular $b>0$ since $1$ is a unit head.

We need convergence at varying ancestors as well. First extend
$P$ to all positive odd sites, still deleting the loop. A mass
at $x$ moves by $U$ and is killed on departure from $1$.
Write $D=Pw-w$. Summing the permitted gaps gives
$$
 D(x)=(s(x)-1)/x+O(x^{-2}),\qquad
 (s(0),s(1),s(2))=(0,1,2)\quad\bmod 3 .                       \tag{4}
$$
Indeed $Pw(x)$ sums $3/(2^g x-1)$, with the loop omitted.
Replace the denominator by $2^g x$ and sum over even $g$
for $x\equiv1$ and odd $g$ for $x\equiv2$.

Write $D_m$ for the part in $2^m\le x<2^{m+1}$, $m\ge0$,
and $k_m=\lfloor m/8\rfloor$. For every $A>0$,
$$
 \|P^j D_m\|_1\ll_A (1+j)^{-A}\qquad(1\le j\le k_m),           \tag{5}
$$
where the norm sums absolute masses. For large $j$, split the
odd sites of the octave into blocks of $2^h$ consecutive odds
with $h=\lfloor j/2\rfloor$. The pair $(T^h x,J_h(x))$
determines the output at odd step $j$, including killing.
Indeed $T^h x\ge2^{m-h}>1$, no earlier hit is possible, and
$J_h<j$. Skip any remaining halvings, then count the remaining
odd departures. By
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
with progression step two, modulus three, and time $h$, the
joint law on each uniform block differs by $O_A(h^{-A})$
in sum norm from that with an independent uniform starting
trit. Multiplication by two and translation permute the trits.
Freezing $1/x$ within each block costs $O(2^{h-m})$ overall.
Now (4) proves (5) since $s-1$ has mean zero, and the
$O(x^{-2})$ terms cost $O(2^{-m})$. Bounded $j$ use the
bounded octave mass of $|D|$.

Restrict to the tree, which contains every preimage of its
vertices. The measure $\nu=\sum_m |P^{k_m}D_m|$ is finite
by (5), including the finitely many terms with $k_m=0$.
For the descendant subtree $\mathcal T_v$ including $v$,
$$
 \sum_m\sum_{j\ge k_m}|P^jD_m(v)|\le\nu(\mathcal T_v).
$$
A mass visits $v$ at most once. These bounds sum to at most
$\nu(\mathcal T_1)$ over any one level.

For the remaining terms at level $l$,
$$
 \sum_{m:k_m>j}\|P^jD_m\|_{1,L_l}
 \ll_A (1+l+j)(1+j)^{-A}+2^{-l-j}.                            \tag{6}
$$
Use (5) or the trivial bound at $j=0$ up to $m=C_0(l+j+1)$.
Above this use $|D|\ll w$ and
$\sum_{x\in L_s}x^{-1/2}\le C_1^s$, obtained by summing
$\sqrt{y/x}\le2\cdot2^{-g/2}$ at each step. The mass from
octave $m$ is $O(2^{-m/2}C_1^{l+j})$. Choose $C_0$ large.

Thus $P^n w=w+\sum_{j<n}P^j D$ converges in sum norm on
each level to $F$, and $PF=F$ since $P$ contracts sum norm
from the next level. Its mass per level is $b$.
At a unit $v$, strict arrivals cannot have visited $v$ before,
so $F(v)\ge r(v)/v$. At leaves $F=0$. The transitions
$F(x)/F(y)$ from a unit $y$ to its unit children $x$ give
the ray law in the statement.

If $l=l_i\sim i$ and $j=j_i\ge i^{1/3}/2$ are deterministic,
then almost surely
$$
                  \frac{P^j w(X_l)}{F(X_l)}\longrightarrow1.    \tag{7}
$$
In the error series starting at $j$, the tail from (6) divided
by $F(X_l)$ is summable in expectation over $i$, taking $A=12$.
The rest is bounded by $\nu(\mathcal T_{X_l})/F(X_l)$. For
$t>0$ stop at the first depth at least $N$ where this ratio
exceeds $t$. The possible stopping subtrees are disjoint, so
the chance of stopping is at most
$\nu(\bigcup_{s\ge N}L_s)/(bt)\to0$. This proves (7).

Also $X_i\ge2^{i/32}$ eventually almost surely. Sample $x\in L_n$
with probability $1/(xB_n)$ and follow its ancestors. For each
fixed unit head $z$ in the tree the probability of cutting at
$z$ tends to $r(z)/(zb)$, by the strict row at count $n-t_z$.
The first minimum is reached by the first hit of one, since
the tilted values afterwards are larger. Conversely every
strict arrival at $z$ concatenates with its suffix to one.
These limiting probabilities sum to one. On $t_z\le H$ every
site at depth $i>2H$ on this path exceeds $2^{(i-H)/16}$ by
strictness before the cut. On any fixed finite range of
depths the sampled path converges in law to the ray, by the
level convergence at the deepest site. Pass first to this
limit, then exhaust $i>2H$ by finite ranges. The probability
of any violation there tends to zero as $H\to\infty$.

## 2. Removing the initial binary digits

Here is the arithmetic of a list of $d\ge1$ inverse gaps in
order from a site $y$ to a start $x$. Write $G$ for their
sum. The list is integral on exactly one class of $y$ modulo
$3^d$. After $k$ gaps each admissible $y$ has produced an
integer of the form $(2^{G_k}y-c_k)/3^k$, with $G_k$ the
partial sum and $c_k$ an integer. Increasing $y$ by $3^k$
adds $2^{G_k}$, so the next division by three selects exactly
one lift. All intermediate sites are positive odd integers
for admissible positive odd $y$, allowing the loop here.
Moving along the odd members of the class changes $x$ by
$2^{G+1}$ per step. In particular $x\bmod 2^d$ is fixed,
and $x\bmod q$ runs uniformly for any odd $q$.

For a table $A$ on odd classes modulo $2^d q$ define its
periodic average over inverse lists by
$$
 \mathcal A_d A(y)=
 \sum_{\text{admissible lists at }y}3^d2^{-G} A(x).            \tag{8}
$$
Here admissibility includes the loop. This function on odd
$y$ has period $3^d q$ in the sense of depending only on
$y\bmod 3^d q$. Indeed increasing $y$ by $2\cdot3^d q$
changes $x$ by $2^{G+1}q$. It vanishes on multiples of three.
Its uniform mean over this odd modulus is the uniform mean
of $A$ over its odd classes. The factor $3^d$ pays for the
probability $3^{-d}$ of admission. The weights $2^{-G}$ over
all lists sum to one. They give the uniform law of $x\bmod2^d$:
read a list in forward order, from $x$ to $y$. It prescribes
$G$ shortcut parities beginning with a one and also a one at
time $G$. This is one odd class modulo $2^{G+1}$, of relative
mass $2^{-G}$. Indeed adding $2^k$ preserves the first $k$
parities and toggles the next, by the odd multiplier
$3^{J_k}$. These disjoint classes give the uniform binary
marginal since they have total mass one. The progression in
$x$ gives the uniform odd-modulus marginal for each list.

For fixed $d$ and $0\le A\le1$,
$$
 K^d A(y)=\mathcal A_d A(y)+O_d(1/y) .                          \tag{9}
$$
More precisely if $y>2^d$, all intervening sites exceed one
since $Ux\le2x$. Every site is at least $y/2^d$.
The true coefficient is the ideal one in (8) times
$\prod_u(1+1/(3u))$ over the $d$ children. The relative
error is $O(d2^d/y)$ when $d2^d/y\le1$.
For the remaining bounded sites at fixed $d$, use $K1\le4$
and $\mathcal A_d1\le3^d$.

We now take $i$ large and write $r=r_i$, $d=d_i$, $q=q_i$,
$l=i-r$, $j=r-d$. For $v\in L_l$ with $v\ge2^{l/32}$ every
start $y$ reaching $v$ in $j$ odd steps satisfies
$y\ge v/2^j$. Thus its octave index $m$ exceeds $8r$
eventually, and (9) has exponentially small relative error
in $i$ for the nonnegative table $Q_{i,v}$. We claim
$$
 \sum_{\substack{v\in L_l\\v\ge2^{l/32}}}
  \left|P^r(w Q)(v)-\beta_i P^j w(v)\right|
        \ll_A i(1+j)^{-A}+2^{-c_2 i}                            \tag{10}
$$
for every fixed $A>0$ and some $c_2>0$, for all sufficiently
large $i$ depending on $A$ and the chosen sequences.

To see this, write the first term as the sum of
$K^d Q(y)/y$ over the indicated starts $y$. In octaves
$m>C_0(i+1)$ both sums cost exponentially little by the
half-power bound used in (6), enlarging $C_0$ to absorb
$K^d1\le4^d$. In the other octaves use (8) in place of
$K^d$. The relative error bound and the bounded level mass
$B_i$ justify the total error. Fix one list. In each block of
$2^h$ consecutive odd $y$, $h=\lfloor j/2\rfloor$, condition
on its admission class modulo $3^d$. The following two uses
of L13897 are uniform over the list and the block.

First, L13897 (1) with step two and modulus $3^d$ gives the
unconditioned law of $U^j y$ up to $O_A(j^{-A})$ in sum norm
for that conditional law. Second, the admitted sites form
a progression of step $2\cdot3^d$ and length
$D'=2^h/3^d+O(1)$. By L13897 (2) their progression index
modulo $q$ can be made independent uniform jointly with
$U^j y$, with the same order of error. In both uses the
shortcut time is $h$ and at least the binary log of the
block length. Step times modulus has logarithm $o(h)$ and
$\log_2 D'\sim h$, so the hypotheses hold with $c=1$ there.
As for (5), the endpoint is determined by the recorded pair.

The index mark yields $x\bmod q$ by an invertible affine map.
The table may depend on the output $v=U^j y$, because the
estimate is joint with this output. Multiply the conditional
comparison by $3^d$ times the admission probability, which
is $1+O(3^d2^{-h})$. The sum-norm error for this list on
the uniform block is now $O_A(j^{-A})$ before the factor
$2^{-G}$. Weighting by $1/y$ costs an additional relative
variation $O(2^{h-m})$, since the block mean of the scaled
admission indicator is bounded. Sum the geometric list weights.
For each output the comparison gives precisely $\beta_i$ by
the binary marginal in (8). Restricting outputs to the
indicated $v$ only decreases the error. The unmarked reciprocal
mass of each octave is bounded, and there are $O(i)$ octaves
in the range. This proves (10).

## 3. The payments on the ray

Attribute the two parts of level $i$ to the ray by setting
$$
 Z_i=\frac{(wQ)(X_i)}{F(X_i)}
     +\frac{P(wQ\mathbf1_{3\mid\cdot})(X_{i-1})}{F(X_{i-1})}
 \qquad(i\ge1).
$$
These variables are uniformly bounded by $F\gg w$ on units
and $Pw\le4w$. Given the ray through depth $l=i-r_i$, their
conditional mean is $P^{r_i}(wQ)(X_l)/F(X_l)$. Indeed a unit
at level $i$ has conditional mass $F(x)/F(X_l)$ if it descends
from $X_l$, and a leaf contributes through its parent's mass.
Equation (10) divided by $F(X_l)$ has summable expected error
on the indicated large sites, taking $A=12$. Almost surely
$X_l$ is eventually large enough, and (7) applies to
$j=r_i-d_i$. Thus the conditional mean differs from $\beta_i$
by $o(1)$ almost surely.

Subtract these conditional means to obtain $Y_i$, $|Y_i|\le M$.
Ignore finitely many terms. Up to $n$, group indices into
progressions modulo $R=\max_{i\le n}r_i$. Within each
progression the variables are martingale differences, since
the preceding variable is known by depth $i-r_i$. Convexity
on $[-M,M]$ bounds the conditional exponential moment at
$u$ by $\cosh(Mu)\le e^{M^2u^2/2}$. Apply Hölder with
exponent $R$ to the progression products and iterate within
each progression, giving
$$
 \mathbb E e^{u\sum_{i\le n}Y_i}\le e^{M^2u^2 Rn/2}.
$$
For $\eta>0$ the probability that the absolute sum exceeds
$\eta n$ is at most $2\exp(-\eta^2 n/(2M^2 R))$, by using
both signs of $u=\eta/(M^2 R)$. This is summable along
$n=\lfloor(1+1/k)^s\rfloor$ for each positive integer $k$,
since $n/R\gg(\ln\ln n)^{1+\epsilon}$. Apply this for a
sequence of $\eta$ decreasing to zero. Boundedness fills
the intervening dates with error $O(M/k)$ in the averages.
Let $k$ tend to infinity. The $Z_i$ therefore have average
$\beta$ almost surely. Charging each leaf at the date of
its parent changes the partial sums by $O(1)$, proving (1).

## 4. Paying the flow

Write $R(y)=w(y)C(y)/F(y)$ on units. Bounded convergence
in (1) gives
$$
 \sum_{i<n}\sum_{y\in L_i} w(y)C(y)=(\beta b+o(1))n.
$$
Sum the budget after multiplication by $w$ over these levels.
The $wg$ terms telescope, leaving at most $g(1)$ on the
right in addition to the displayed cost. All level sums
are finite inductively from the budget and nonnegativity.
The level masses of $wh$ are nondecreasing by $Kh\ge h$,
so $nh(1)$ is a lower bound for their sum. This proves
the upper bound in (2).

For $0<t<\beta$ and $D>0$ put
$$
 S_i=D+\sum_{k<i}(R(X_k)-t),\qquad E_D=\{S_i\ge0\ \forall i\}.
$$
By (1) these events increase to full probability as $D$
increases. At $y\in L_i$ set
$$
 w(y)h(y)=tb\Pr(E_D,\ X_i=y),\qquad
 w(y)g(y)=b\,\mathbb E(S_i\mathbf1_{E_D,\ X_i=y}).
$$
Both are finite at each site and vanish on leaves.
Summation over children conserves $wh$ and gives
$$
 w(y)(h+Kg-g)(y)=b\Pr(E_D,\ X_i=y)R(y)\le w(y)C(y)
$$
on units. This follows by subtracting the successive balances,
which are bounded at each fixed depth. Now $h(1)\to tb$.
Let $t\uparrow\beta$. If $\beta=0$ use the zero pair.

Finally $h=0$ at every leaf. In (3) set $g=-\phi$ there.
This only helps the parent and respects the leaf inequality.
Removing the leaf values now gives the transferred budget
$C$ for $Q=\mathbf1_{3\nmid\cdot}+\phi$. This fixed table
has mean $2/3+\bar\phi$, so (2) gives the lower bound
with nonnegative unit credits. Allowing $g\ge-a$ on units
adds at most $a B_n$ to the telescoping upper bound, which
is $O(1)$. The level sums are again finite by shifting
the unit credits up by $a$ in the budget and using $K1\le4$.
This proves (3).
