---
name: theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof
desc: |
  Separate large ternary valuations by the exact binary
  denominators of path sums. Charge them to descendants
  with budget left. A finite upper table treats the one
  positive cost at distance two by a second such charge.
tags: []
sources: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof

***

For [[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|L15640]]
use integer arithmetic and the
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/_index|two finite tables]].
All rounding in the proof tables can be checked by integer powers.

## 1. One level for each even departure

Use $U(2v)=v$ and $U(2v+1)=3v+1$ on positive integers.
Let $A(d,j)$ count starts whose first visit to one uses $d$
even and at most $j$ odd departures. Allow the empty visit
and $j=\infty$. Undo one even step from $y$ and then $i$
odd steps. The new site is $1+(2/3)^i(2y-1)$. Write
$w=2y-1$ and $b$ for the remaining odd budget. In these
coordinates the children are
$$
  (1+2(2/3)^i w,b-i),\qquad
  0\le i\le u(w,b)=\min(v_3(w),b).                       \tag{1}
$$
We use $\infty-i=\infty$. Divisibility by $3^i$ is exactly
the condition for the $i$ odd steps, and all nonempty paths
stay above one. The last step into one at a first visit of
positive duration is even. Each start recovers its parent
and $i$ from its first even departure. Thus the level of
depth $d$ from $(1,j)$ counts $A(d,j)$ exactly. Every site
at that depth is at most $2^d$ since a block at most doubles
the site. In particular every level is finite.

The first three levels have sizes $1,1,1+[j>0]$.
At depth $d$ the sum of $u$ is $A(d+1,j)-A(d,j)$.
We will control large $u$ by comparing the numbers
$$
 \begin{aligned}
 Z(w,b)&=[w\equiv1\bmod3,\ b>0],&
 Z_d&=\sum_{\text{depth }d} Z(w,b),\\
 N_t(d)&=\#\{\text{nodes at depth }d\text{ with }u\ge t\}.
 \end{aligned}
$$
A node with $w\equiv2\bmod3$ has one child of the same
residue. Call the other two residues live.

## 2. Spacing within one subtree

Fix an ancestor and a distance $\ell\ge1$. Write
$h=\lfloor\ell\log_3 2\rfloor$. For an integer $t>h$
there are at most
$$
                 1+\ell\lceil h/(t-h)\rceil                 \tag{2}
$$
paths to terminals with $v_3(w)\ge t$. The proof works with
either sign of $w$ whenever terminal sites determine their paths.

Let $I_r$ be the total number of odd steps used through
level $r$ on a path. By (1),
$$
 P_r=\sum_{a=1}^r 2^{-a}(3/2)^{I_a},\qquad
 w_0+P_r=2^{-r}(3/2)^{I_r}w_r .
$$
We have $0\le P_r<(3/2)^{I_r}$. For $r>0$ the exact
denominator is $2^{r+I_r}$ since only the last term has
an odd numerator over that denominator. Distinct paths
have different $P_\ell$ by the denominator and the terminal
identity. For high terminals of totals $I\le J$ multiply
their difference of sums by $2^{\ell+J}$. This gives a
nonzero multiple of $3^{I+t}$ of magnitude below $2^\ell3^J$.
Thus $J-I\ge t-h$.

If a high terminal exists, choose one of maximal total and
denote its prefix counts and sums by $K_r,Q_r$. For each
other total $I$ take the last $r$ with $K_r\le I$. Then
$r<\ell$ and $P_\ell\ne Q_r$ by the denominators, including
when $r=0$. The next gap on the chosen path requires
$3^{K_{r+1}-K_r}\mid w_r$ on that path. Applying the terminal
identity at $\ell$ and $r$ shows that
$2^{\ell+I}(P_\ell-Q_r)$ is a multiple of
$3^{\min(I+t,K_{r+1})}$ of magnitude below $2^\ell3^I$.
Since $t>h$, necessarily $1\le K_{r+1}-I\le h$.
For each $r$ this allows $h$ consecutive integers with
spacing at least $t-h$. Including the maximal path gives (2).

## 3. Charging high valuations

For $d\ge\ell$ a terminal with $u\ge t$ comes from a live
ancestor at distance $\ell$ with remaining budget at least
$t$. Suppose every such ancestor yields at least $G$ paths
of length $\ell$ ending with $Z=1$. Their descendants in
different subtrees are disjoint. Hence
$$
             N_t(d)\le\frac{1+\ell\lceil h/(t-h)\rceil}{G} Z_d .
                                                               \tag{3}
$$
For $d<\ell$ this holds too at our root because
$0<w<2^{d+1}\le2^\ell<3^t$. We use (3) separately at each $t$.

Here is the finite lower table. Use $q=3^7$ and
$0\le B\le23$. Let $L_{r,B}(w)$ be a lower bound for the
number of paths ending at residue one modulo three after
$r$ levels with at most $B$ odd steps. Set
$L_{0,B}(w)=[w\equiv1\bmod3]$. For each
$0\le i\le\min(6,B)$ with $3^i\mid w$, add
$$
   \min_{v\equiv1+2^{i+1}w/3^i\bmod q/3^i} L_{r-1,B-i}(v)
$$
to form $L_{r,B}(w)$, taking the lifts modulo $q$. The
true child has one of those residues. Dropping larger $i$
and minimizing separately preserves a lower bound.
Use the minimum $G$ over live inputs at $(r,B)=(\ell,B)$.
Since $B<t$, positive budget remains at the counted outputs.
The last column sums the numerators of (3) in each row.
$$
\begin{array}{c|r|r|r|r|r}
 t&\ell& h&B&G&\text{sum}\\ \hline
 14&19&11&13&268&77\\
 15&22&13&14&866&155\\
 16&23&14&15&1283&162\\
 17&25&15&16&2795&201\\
 18&25&15&17&2804&126\\
 19\text{--}21&30&18&18&19429&993\\
 22\text{--}23&33&20&21&62601&563\\
 24\text{--}37&38&23&23&437223&3054
\end{array}                                                   \tag{4}
$$

For $38+17a\le t\le54+17a$, $a\ge0$ integral, concatenate
$a$ blocks $(\ell,B)=(25,17)$ and one block $(38,23)$.
Each output remains live and the total allowance is below $t$.
Thus $\ell=38+25a$, $G=437223\cdot2804^a$, and $h\le23+16a$
by $2^{38}<3^{24}$ and $2^{25}<3^{16}$.
The ceiling in (3) is at most two at $a=0$ and at most
sixteen thereafter since $(23+16a)/(15+a)\le16$.
The sum of these further coefficients is at most
$$
 \frac{17}{437223}\left(77+\frac{609}{2803}
                   +\frac{400\cdot2804}{2803^2}\right).
$$
Adding the appropriate rows of (4) divided by their respective
$G$ gives, with $x_+=\max(x,0)$,
$$
 \begin{aligned}
 \sum_{\text{depth }d}(u-17)_+
  &=\sum_{t\ge18} N_t(d)\le (116/1000) Z_d,\\
 \sum_{\text{depth }d}(u-13)_+
  &=\sum_{t\ge14} N_t(d)\le (780/1000) Z_d .
 \end{aligned}                                                \tag{5}
$$
This includes $Z_d=0$.

## 4. A score for the comparison

Let $P$ sum over the children (1). Define
$$
 \begin{aligned}
 V_0 &= 40\min(u,17)-35+5Z,\qquad V_1=P V_0,\\
 V_2 &= P V_1-5(u-13)_++4Z,\qquad V_r=P V_{r-1}\quad(r\ge3).
 \end{aligned}                                                \tag{6}
$$
For $d\ge2$,
$$
 \begin{aligned}
 V_d(1,j)
    &=\sum_{\text{depth }d} V_0
       -5\sum_{\text{depth }d-2}(u-13)_++4 Z_{d-2}\\
    &\ge 40 A(d+1,j)-75 A(d,j).                              \tag{7}
 \end{aligned}
$$
Indeed the first line of (5) at depth $d$ pays for truncating
$u$ since $40(116/1000)<5$. The second line at depth $d-2$
pays for the correction since $5(780/1000)<4$.

We show $V_r(1,j)\le0$ for $2\le r\le24$ and $V_{24}(w,b)\le-35$
for **every nonzero integer** $w$ and every budget $b$. This
last bound applies also to auxiliary coordinates of either parity.
Formula (1) maps nonzero integers to nonzero integers since each
new coordinate is odd. Nonpositivity therefore persists for all
larger $r$ by (6). This will finish the proof by (7).

## 5. Upper tables and exit from residue zero

Keep exact $V_r$ tables at each budget $0\le b\le m=6$
modulo $3^b$. Every choice $i$ in (1) determines its child
modulo $3^{b-i}$, so this precision suffices even at $b=0$.
Keep one upper table $H_r$ modulo $Q=3^k$, $k=13$, for all
$b>m$. At $r=0$ use the exact score with the valuation
capped at seventeen and budget seventeen for this upper table.
At residue zero take valuation seventeen, hence score $645$.

At distance $r\ge1$ put $W_r=P V_{r-1}$, before the
correction in (6). Splitting off $i=0$ gives, for $b>0$,
$$
 W_r(w,b)=V_{r-1}(1+2w,b)+[3\mid w] W_r(2w/3,b-1).         \tag{8}
$$
For $b=0$ use just the first term. The exact tables for
$W_r$ follow in increasing budget order.

For the upper table start with $F(w)=H_{r-1}(1+2w)$.
At nonzero residues divisible by three work in increasing
valuation. Put $S=Q/3$, $z=2w/3\bmod S$. Add to $F(w)$
the maximum of
$$
             W_r(z,m),\quad F(z),\quad F(z+S),\quad F(z+2S).
$$
The first term covers a decrease to exact budget $m$.
Otherwise all three possible lifts have valuation one less.
Thus (8) proves the upper bound by induction, with no
correction to any entry yet.

At residue zero and $r\ne2$, check $H_{r-1}(1)\le0$ and put
$$
 F(0)=H_{r-1}(1)+\max\{W_r(0,m),F(S),F(2S)\}.
$$
For a true argument divisible by $Q$, iterate (8) while
the valuation is at least $k$ and the budget exceeds $m$.
Each first term is at most $H_{r-1}(1)$. At least one occurs,
so one suffices for an upper bound. The exit has valuation
at least $k-1\ge m$ and either exact budget $m$ or valuation
$k-1$. The true argument is nonzero, so the iteration ends
even for infinite budget.

At $r=2$, $H_1(1)=5$. This time use
$$
             F(0)=5+\max\{5k-35,F(S),F(2S)\}                \tag{9}
$$
for the **corrected** value $V_2$. To verify it, let the
true valuation be $a\ge k$. If $b\le k$, each of the first
$b$ children, indexed by $i<b$, is one modulo three with
budget left. Its only child has coordinate
$3+2^{i+2}w/3^i$, of valuation one when $i\le a-2$.
For $i=a-1$ the remaining budget is one, so the capped
valuation is again one. Each of the $b$ terms gives $5$.
The last child has budget zero and contributes $-35$.
Thus $W_2=V_2=5b-35\le5k-35$.

When $b>k$ iterate (8) until the valuation drops to $k-1$
or the budget to $k$. There are $n=\min(a-k+1,b-k)$ first
terms, each bounded by five. The residual is bounded by
the maximum in (9) by the preceding calculation or the
nonzero table. Since $n-1\le(u-k)_+$, the penalty in (6)
covers all but one of the first terms. This proves (9).

The penalty vanishes on every nonzero residue and at all
exact budgets. At $r=2$ add $4Z$ there **after** computing
all of (8) and (9). The resulting $F$ gives $H_r$.

The certificate checks $H_r(1)$ and the exact root entries
are nonpositive for $2\le r\le24$. At $r=24$ it gives
$H_{24}(1)=-26456$ and the maximum over all tables is $-35$.
These are the bounds required after (7). The stated ratio
follows since $75/40=15/8$.
