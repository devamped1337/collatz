---
name: theory/models_computation/tao_power_rate/L16100_linear_cap_loss/_proof
desc: |
  Transfer a terminal reward through a capped odd tree.
  Bound the initial credit by a maximal sum along rays
  and stop competitors using the same response curve.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16100_linear_cap_loss/_proof

***

Use the [[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/_index|notation of the statement]]. Write
$w(y)=1/y$, $P(wf)=wKf$, so $P$ sums over children.
On an edge $3z+1=2^r y$ the weight $y/z=(3+1/z)2^{-r}$
gives $K1\le4$. We write $\delta=c/C$.

## 1. Rewards along the rays

By [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof Section 1]],
$PF=F$, the level masses $B_i=\sum_{D_i}w$ tend to $M$,
and $H\gg1$ on units $3\nmid y$. Leaves have $H=0$.
Thus $KH=H$ and on units $K(Hf)/H$ is the conditional mean
of $f$ at the next site. Write $r=q/H$ there, zero elsewhere.
By (1),
$$
       \int\max_{0\le j\le n}\left|\sum_{i<j}(r(Y_i)-\beta)\right|
                   \,d\nu=o(n).                                 \tag{4}
$$
Indeed the conclusion holds on a fixed finite grid of
fractions of $n$, rounding down, by summing the first
moments at those dates. The increments are bounded by
$2L$, so send the mesh to zero.

The transferred rewards of
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 (1)]] vanish on leaves and are bounded
by five. The almost sure limit there implies (1) by
bounded convergence. For the stated mixture take the fixed
table on classes modulo three with values
$(0,1,1+a)/2$ on $(0,1,2)$. In that result choose binary
length one, odd modulus three and delay $\lceil\sqrt i\rceil$
at large depths. The table gives nothing at a leaf.
Doubling its reward gives the desired $q$ up to $O(1/y)$,
since $K1$ agrees with $(0,1,2)$ up to that error by summing
the gap parities, as in L16023, proof (4). Every ray leaves
each finite set. Hence this error divided by $H$ tends to
zero on rays, and the doubled mean is $(2+a)/3$.

## 2. Terminal rewards at interior levels

For fixed $b>0$ and terminal depth $m$ put
$$
 v_m=\min(Cn,bH),\qquad v_i=\min(Cn,Kv_{i+1})\quad(i<m),
 \qquad V_t(b)=\frac b{1+\delta bt}.
$$
These values depend on $n,m,b$. By
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|L16106, proof (12) and (13)]],
if $m/n\to t>0$ finite, then
$$
 \frac{v_0(1)}M\longrightarrow V_t(b),\qquad
 \sum_{D_i}|w v_i - V_{t-s}(b) F|\longrightarrow0
              \quad\text{if }i/n\to s\in(0,t).                 \tag{5}
$$
Indeed divide by $C$ and use the parameter $b/C$ there.
The interior comparison there covers the high sites
$y\ge2^{i/1000}$. On the rest $v_i\le bH$ by $KH=H$,
and (10) there gives $o(1)$ total $F$. The root limit
also holds with terminal $Cn$, giving $V_t(\infty)=1/(\delta t)$.

We need (5) for the constant terminal rate $b$ at $m=n$.
Set $k=\lfloor\sqrt n\rfloor$, $j=n-k$ and denote this
recursion by $h_i$. We claim
$$
                     \sum_{D_j}|w h_j-bF|=o(1).                \tag{6}
$$
On low sites use $h_j\le bK^k1$. By
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof (7)]],
$P^k w(Y_j)/F(Y_j)\to1$ almost surely. Integrate the bounded
negative part of the ratio minus one and use the total
masses $B_n\to M$ to obtain $\sum_{D_j}|P^k w-F|=o(1)$.
This proves the low-site claim.

For high sites use the trit operator $\mathcal L=\sum_g L_g$
and $R_l=\mathcal L^l1$ of L16106, proof Section 1. Here densities are relative
to ternary Haar probability $m_3$. Put $f_0=b$,
$f_l=\min(Cn,\mathcal L f_{l-1})$. Since $f_l\le bR_l$ and $\mathcal L$
preserves integrals, the integrated difference from $bR_k$
is at most
$$
 \sum_{l=1}^k\int(bR_l-Cn)_+\,dm_3=O_{b,C}(k/n)=o(1)
$$
by the uniform $O(u^{-2})$ tail there. The difference uses
at most $k$ trits, so its reciprocal sum on high sites
is $o(1)$ by (9) there. In the actual recursion on these
sites all descendants through $k$ steps are at least
$2^{j/1000-k}$ since $Uz\le2z$.
Admissibility is exactly the trit test. Each edge weight
differs from $3\cdot2^{-r}$ by the factor $1+1/(3z)$.
Taking the minima preserves a multiplicative comparison,
so $h_j$ differs from $f_k$ by at most
$O(Cn k 2^{k-j/1000})$ pointwise. Now $B_j$ is bounded and
$wR_k$ approximates $F$ on high sites by (10) there.
This proves (6).

At $j$ clipping $bH$ costs at most the error in (6) in
the comparison with $h_j\le Cn$. The maps to earlier
levels contract the sum norm weighted by $w$, since
$P$ sums child masses and taking a minimum is 1-Lipschitz.
Apply (5) with terminal depth $j$. Thus $h_0(1)/M\to V_1(b)$
and, putting $B(s)=V_{1-s}(b)$,
$$
             \sum_{i<n}\sum_{D_i}|w h_i-B(i/n)F|=o(n).          \tag{7}
$$
Indeed the inner errors tend to zero uniformly away from
the two ends by the sequential statement (5) and continuity.
At the ends bound them by $b(B_n+M)$ using $h_i\le bK^{n-i}1$.

## 3. Attainable rate

For $\beta>0$ choose $b=(e^{\delta\beta}-1)/\delta$
and the constant terminal recursion just considered.
Compute the credit by (3). All sums are finite since
$h_i\le Cn$, $g_n=0$ and $K1\le4$. Replacing $h_i$ in
the credit calculation by $B(i/n)H$ changes root credit
by $o(n)$ by (7) and the 1-Lipschitz positive part.

For the replaced charges the credits vanish at leaves.
Divide by $H$ on units to get a recursion taking the
positive part of the charge minus $r$ plus conditional
expected future credit. Backwards induction bounds its
original, undivided root value by
$$
             \int \max_{0\le j\le n}
             \sum_{i<j}\big(B(i/n)-r(Y_i)\big)\,d\nu .
$$
Indeed one can maximize after seeing the future path,
since the maximum with zero is convex. The function $B$
is increasing and has integral
$\ln(1+\delta b)/\delta=\beta$ on $[0,1]$. Its left
sums on every prefix of the grid therefore have average
at most $\beta$. The integral is $o(n)$ by (4). This
proves feasibility with limiting normalized rate
$V_1(b)=(1-e^{-\delta\beta})/\delta$.

Keeping gaps through $10n$ reduces each full rate update
by at most $4Cn\,2^{-10n}$ from dropped children, in
addition to at most four times the largest error at the
next level. Thus the root loss is $O_C(n4^n2^{-10n})$.
With unchanged rewards the credit can only decrease.
In the mixture, truncating the reward too can add at most
$4\cdot2^{-10n}$ per update before propagation, giving
$O(4^n2^{-10n})$ additional root credit. Extension by
zero is feasible since the original reward dominates
the truncated one and omitted subtrees contribute nothing.

## 4. A stopping rule for competitors

Use the auxiliary $v_i$ of Section 2 with terminal depth
$n$ and finite $b>0$. Stop at the first site with
$v_i=Cn$, including equality, or at depth $n$ if earlier
stops were absent. Denote the stopping depth by $\tau$.
The root cannot stop for large $n$ since $v_0(1)\le bM$.
Write
$$
 W_j=\frac1M\sum_{\text{stops before }j}\frac{Cn}{y},
 \qquad S_j=\frac{\nu(\tau\ge j)}M
                            \qquad(0\le j\le n).
$$
Expand $v$ to the stops and the remaining level $j$.
For any $b'>0$ the recursion ending at depth $j$ with
terminal $\min(Cn,b'H)$ is bounded by the same cut cost
through depth $j-1$ plus the remaining terminal reward.
Writing its root value as $v'_0(1)$ gives
$$
 \frac{v_0(1)}M=W_j+\frac1M
              \sum_{y\in D_j,\ \tau\ge j}v_j(y)/y,\qquad
 \frac{v'_0(1)}M\le W_j+b'S_j.                                 \tag{8}
$$
Here the first event means no strictly earlier stop on
the path to $y$. In particular $W_j\le b$.

If $j/n\to s\in(0,1)$, take any limits $w_*,p$ of
$W_j,S_j$ along a common subsequence. By (5) and (8),
$$
 w_*+b'p\ge V_s(b')\quad(b'>0),\qquad
 w_*+B(s)p=V_1(b)=V_s(B(s)).
$$
At this interior equality the slopes must agree. With
$v=V_1(b)$ this yields the unique limits
$$
                S_j\to(1-\delta vs)^2,\qquad
                W_j\to\delta v^2s .                           \tag{9}
$$
The averages converge to the corresponding integrals on
$[0,1]$ by boundedness and convergence along every sequence
of interior fractions.

For any competing pair let $u=h(1)$. On level $i<n$ sum
over sites with no stop **through** $i$. Their total $wh$
is at least $u-MW_{i+1}$ by propagating $Kh\ge h$ and
subtracting at most $Cn/y$ at each stop. Sum the budget
there with weights $w$. The credit at active children
cancels and credits at stopped children are nonnegative.
All these sums are finite by iteration of $Kg\le q+g$
and $q\le LH$. Thus
$$
 \begin{aligned}
 nu-M\sum_{i<n}W_{i+1}
    &\le g(1)+\int\sum_{i<\tau}r(Y_i)\,d\nu\\
    &=o(n)+M\beta\sum_{i<n} S_{i+1}
 \end{aligned}
$$
by (4), since $q$ vanishes at leaves. Divide by $nM$ and
integrate (9). This proves
$$
       U_C\le \beta-\beta\delta v+
              (\beta\delta^2/3+\delta/2)v^2
                          \qquad(0<v<1/\delta).                 \tag{10}
$$
Using just the rate caps and $Kh\ge h$ gives $U_C\le1/\delta$ by (5) with
$b=\infty$. The missing root cap makes no difference for
large $n$ since the capped root value stays bounded.

Send $v$ to zero in (10) if $\beta=0$. For $\beta>0$
and $x=\delta\beta\le3$ use $v=\beta/(1+2x/3)$,
taking a limit at equality. This gives the second upper
bound in (2). When $x>3$ that bound follows from the
stronger $1/x$ bound on $U_C/\beta$. Expanding the two
sides at $x=0$ gives (2).
