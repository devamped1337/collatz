---
name: theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_proof
desc: |
  Cut at a tilted maximum. A long remaining path forces
  a biased parity prefix at the cut. In the reverse
  direction prepend balanced arrivals to a path avoiding
  one. Uniform first visits give the square-root tests.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_proof

***

For [[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_index|L15859]] we use
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
for tilted records, [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
to prescribe the count before an exceptional path,
and the first-visit estimates cited in Section 4.
Only the prescribed-class lower bound uses
[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]].

## 1. Tilted records

Write $x_i=T^i x$, $D_i=i-\theta J_i(x)$, and
$D'_i=D_i-si$. By the shortcut formula
$$
      2^{D_i}x_i=x+\tfrac13\sum_{\substack{l<i\\x_l\ {\rm odd}}}
                                                       2^{D_l}. \tag{5}
$$
For $r\le H$ with $D'_r=\max_{0\le i\le r} D'_i$, the
inverse word from $x_r$ has height $D_r-D_{r-i}\ge si$
at each inverse date $i$. For fixed $r$, $j=J_r$, and
$x_r$, the count of such paths satisfies
$$
  \#\text{paths}\le
  2^{D_r-j\log(2p)-(r-j)\log(2(1-p))+o(H)}
               \qquad (1/2\le p\le P).                         \tag{6}
$$
Indeed [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, proof (3) and (7)]]
bounds the sum of $(3p)^j(1-p)^{r-j}$ under this
height restriction. Its uniform $o(r)$ can be replaced
by $o(H)$ since bounded $r$ contribute bounded costs.

Every strict arrival in (4) gives such a record at $H$.
Apply (5) from each earlier site to get
$2^{D_H-D_i}y\ge x_i>2^{s(H-i)}y$. Thus (6) with
$p=j/H$ gives log count at most $H f(p)+o(H)$.
Under the rational Subspace Theorem hypothesis use
L14505 (2) at exponent $s$ with gap bound $H$.
Its frequency range contains the prescribed compact
set because $P<u$ and $p<p_*$ with fixed slack.
The lower estimate loses $\log M=o(H)$ bits and
applies uniformly to every allowed class and target.
This proves the prescribed-class assertion.

## 2. From logarithmic time to exponential decay

Assume $\tau(x)\le C\log(2x)$ for all $x$ with $C\ge2$.
By inclusion it suffices to prove (1) for
$0<\delta<1/4$. Set $L=\log X$, $t=\min(H,\tau(x))$.
A start counted in (1) has
$$
                    J_t-t/2\ge\delta H-1
$$
because the remaining steps alternate. Fix
$0<s<\min(\gamma,1/(2C))$ and choose $P$ as in (3)
with $P<1/2+\delta/2$. Take any maximum date $r$ of
$D'_i$ through $t$. Fix $t,r,j=J_r$ at polynomial cost.

Since $D_i\le D_r$ for $i\le r$, (5) gives
$x_r\le2^{L-D_r}+H/3$. Moreover the departure sites
before $r$ are distinct. Multiplying the step ratios gives
$$
 D_r+\log x_r=\log x+
 \sum_{\substack{i<r\\x_i\ {\rm odd}}}\log(1+1/(3x_i))
                       \le L+O(\log(H+1)).
$$
Thus there are at most $2^{L-D_r+O(\log(H+1))}$ choices
of $x_r$ even when $D_r>L$.

If $t-r\le\delta H/2$, then $j-r/2\ge\delta H/2$ for
large $H$, hence $r\ge\delta H$ and $j/r\ge1/2+\delta/2$.
In (6) take $p=P$. The affine function
$v\log(2P)+(1-v)\log(2(1-P))$ increases in $v$, and
at $v=P$ it equals $1-h(P)>0$. Thus the saving beyond
$D_r$ in the exponent is at least $r(1-h(P))$ before
the error. Summing over the sites proves (1) in this case.

If $t-r>\delta H/2$, the assumed bound at $x_r$ yields
$x_r\ge2^{(t-r)/C-1}$. Its upper bound now forces
$L-D_r\ge(t-r)/C-O(1)$. Take
$l=\lfloor(t-r)/(2C)\rfloor$. Since $D'_{r+l}\le D'_r$,
at least $ul$ of the first $l$ departures from $x_r$
are odd, with $u=(1-s)/\theta>1/2$.
The departure parities are in bijection with residues
modulo $2^l$. Indeed the two lifts of a given $i$-bit
residue, taken $2^i$ apart, differ after $i$ steps
by $3^{J_i}$ and thus have opposite next parities. In each period there are at most
$2^{l h(u)}$ allowed sites by the binomial bound.
Cover the range up to $2^{L-D_r}+H/3$ by whole periods,
including the last partial one. Its upper endpoint
exceeds $2^l$ for large $H$, so there are
$O(2^{L-D_r-l(1-h(u))})$ possible sites. Use (6) at
$p=1/2$ on each. The saving $l(1-h(u))$ is again
linear in $H$. Summing over the polynomially many
data proves (1), with bounded $H$ covered by a constant.

Finally $k_H\ge(1/2+1/40)H$ for all sufficiently large
$H$. Thus (1) implies exponential decay of $U_H$.

## 3. Prepending balanced arrivals

If the logarithmic bound fails, there are arbitrarily
large durations $H$ and starts $z$ with $\log(2z)=o(H)$
and $\tau(z)>H$. Indeed choose durations below the first
visit with unbounded ratio to $\log(2z)$. We may take
$3\nmid z$. Remove the initial halvings and then one
odd step if necessary, decreasing the duration by
$O(\log(2z))$ and increasing the log size by at most
one. The odd step produces a site prime to three.

Every odd departure through this duration has multiplier
at most $5/3$. Hence $1\le T^i z\le z(10/3)^{J_i(z)}2^{-i}$
and
$$
   2J_i(z)-i\ge\left(\frac{2}{\log(10/3)}-1\right)i-o(H)
                           \qquad(0\le i\le H).
$$
The coefficient exceeds $1/7$ since $(10/3)^4<2^7$.
Set $e=2k_H-H=H/10+O(1)$. The excess changes by one
at each step. It reaches $e$ at a first date $h$ with
$e\le h\le 7H/10$ for large $H$. The remaining length
$r=H-h$ is even by parity.

By [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]] at count
$r/2$ and duration $r$ there are
$\gg 2^{\gamma r}/\sqrt H$ distinct starts arriving
at $z$ with these data. Every one satisfies
$$
       x\le 2^{\gamma r}z,\qquad T^H x=T^h z,\qquad
       J_H(x)=r/2+J_h(z)=k_H
$$
by (5) and the choice of $h$. Round $2^{\gamma r}z$
up to a power of two $X$. We have
$$
  3H/10\le r\le9H/10+O(1),\qquad 1/5<\gamma<2/9,
$$
the latter by $3^5<2^8$ and $3^9>2^{14}$. Together
with $\log z=o(H)$ these strict margins put $X$ in
$\mathcal X_H$ for large $H$. Thus
$$
                   U_H\gg 1/(z\sqrt H)=2^{-o(H)},
$$
ruling out exponential decay.

If a fixed start never visits one, take a fixed such
$z$ prime to three. The construction works for **every**
large $H$, giving the claimed positive lower limit for
$\sqrt H\,U_H$. If an orbit is unbounded, take $z$ on
that orbit. No orbit through $z$ can repeat a site,
since a repetition implies eventual periodicity. This
gives the analogous lower limit for $\sqrt H\,V_H$.

## 4. Upper bounds at the square-root scale

Suppose all positive orbits are bounded. For first
visitors to the singleton $y$ at time $t$ with count
$j$ write $F_y(t,j)$ for their sum of $1/x$. Use
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2), singleton clause]]
with zero shift, valid under this boundedness assumption.
For $b=\log y+t-\theta j$ tending to infinity, uniformly,
$$
 \sqrt{b/\gamma}\,F_y(t,j)
 =2\gamma\ln(2)\,\mu_y\,\phi\left(
          \frac{2(\gamma t-b)}{\theta\sqrt{b/\gamma}}\right)+o(1),
$$
where $\mu_y\le1$ is the density of visitors to $y$
and $\phi$ is the standard normal density.

At $t=H$, $j=k_H$ we have $b\gg H$ and
$\gamma H-b=\theta(k_H-H/2)-\log y$. To exclude
a cancellation in this last difference for a moving
$y$, first restrict to $\log y\le\theta H/40$. The
argument of $\phi$ then tends uniformly to infinity.
For larger $y$ we use $\mu_y\to0$ as $y\to\infty$.
Indeed the singleton $y$ has a least visitor $x_y$
and, by boundedness, $x_y\to\infty$. To bound this mass use the minimum
clause of [[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (3)]].
Every minimum along a first visit is itself a visitor,
hence at least $x_y$. Apply the tail there with $C=1$,
$d=1/2$ to the singleton. This proves
$\sup_y F_y(H,k_H)=o(H^{-1/2})$.
A count through $X$ divided by $X$ is bounded by
the corresponding reciprocal sum. Every path counted
by $V_H$ gives a first visit, proving its upper bound.

Suppose now every positive start reaches one. At
$y\ge3$ every visit is a first visit since a return
would give an extra cycle. For $y=1,2$ cut at the
first visit to one, at some $t\le H+1$ with
$$
 j=J_t=k_H-\lceil(H-t)/2\rceil,\qquad
 b_t=t-\theta j=\gamma t-\theta(k_H-H/2)+O(1).
$$
This includes $t=H+1$, since the departure from two
is even. By [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof (1)]]
we have $x\le2^{b_t}\le Cx$ for an absolute $C$.
The starts with $b_t\le H/40$ number at most $2^{H/40}$
altogether. For the rest $b_t\asymp H$, and
$\gamma t-b_t=\theta(k_H-H/2)+O(1)\gg H$.
The singleton estimate now gives $F_1(t,j)=o(H^{-1/2})$
uniformly. At a fixed date the count is at most
$2^{b_t}F_1(t,j)$. The sum of $2^{b_t}$ over possible
dates with $b_t\le\log X+\log C$ is $O(X)$ by the
displayed linear expression in $t$ and a geometric sum.
Since $X\ge2^{H/20}$ this proves the remaining upper
bound in (2).
