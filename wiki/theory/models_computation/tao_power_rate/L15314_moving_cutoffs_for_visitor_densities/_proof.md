---
name: theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities/_proof
desc: |
  Bound capped sums by integrating the full threshold count.
  Transfer the caps on two intervals to a common ternary law.
  The parent identity gives the derivative of the profile.
  Integrate the caps once more for powers on both sides of one.
tags: []
sources: []
created: 2026-12-25T22:01:03Z
updated: 2026-12-25T22:01:03Z
---

# theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities/_index|notation of L15314]].
We first use L13778 and L14411 to bound the contribution of a
cap. L14315 gives its limit at a fixed multiple of $1/X$.
The moment and tail estimates use L14028 on the same ternary
probability space.

## 1. Summation through a height

Write $m_r(u)=\min(u,r)$, $k_r(u)=(u-r)_+$, and
$C_X(r)=-F_X(m_r)$ for $r\ge0$. Then
$$
 F_X(k_r)=F_X(u)+C_X(r).
$$
The densities of all components sum to one by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
since each is the mass of an invariant set under a single
probability. Each component has positive density by the
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof|visit decomposition in L14411]].
At a nonperiodic site the visitor sets of the
parents partition the visitors apart from the site itself.
The linear difference is zero. At a periodic site the parent
on the cycle cancels its full component density. The remaining
linear difference is minus the visitor density at the outside
parent, taken as zero if absent. For each cycle these outside
visitor sets are disjoint and cover the component except for
the finite cycle itself, by first entry. Thus
$$
                         F_X(u)\longrightarrow\delta-1.           \tag{5}
$$

With parent densities $a,b$ padded by zero, the contribution
to $C_X(r)$ off cycles is
$$
 g_r(a,b)=m_r(a)+m_r(b)-m_r(a+b).
$$
It lies in $[0,r]$. If $a\ge b$ it equals $r,b,a+b-r,0$ on
the successive intervals cut by $b,a,a+b$. On cycles the
contribution is the cap of the outside density. In particular
$C_X(r)$ increases weakly in $X$ at fixed $r$, and is at most
$Xr$. Monotonicity in $r$ need not hold for a local term.

For $0<r\le1$ integrate the signed count in
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411 (1)]]
from $r$ to one. At level $t$ each local term has absolute
value at most one, since a marked parent implies a marked
site. The support has size at most $2/t$. This gives absolute
integrability over sites and levels before the interchange.
Integrating each indicator gives $k_r$ at the corresponding
mass, so
$$
 \lim_{X\to\infty}F_X(k_r)=\sum_{E\in\mathcal E}k_r(d_E).
$$
This also holds trivially for $r>1$. By (5),
$$
 \lim_{X\to\infty}C_X(r)=1-\sum_{E\in\mathcal E}m_r(d_E)
 \quad(r>0),\qquad
 0\le C_X(r)\le\min(1,Xr)\quad(r\ge0).                            \tag{6}
$$
At $r=0$ the cap vanishes identically.

## 2. The two boundary intervals

Each $x$ contributes positively at itself if $x\le X$ and
negatively at $Tx$ if $Tx\le X$ in $F_X(m_r)$. Therefore
$$
 C_X(r)=
 \sum_{\substack{X<x\le2X\\x\ {\rm even}}}m_r(\lambda_x)
 -\sum_{\substack{(2X-1)/3<x\le X\\x\ {\rm odd}}}m_r(\lambda_x).
                                                                  \tag{7}
$$

We detail the transfer of a bounded test. In a fixed proportional
subinterval of $(Y,2Y]$, choose $x$ uniformly among sites of
either prescribed parity. Then $x\lambda_x$ converges in law
to $W$. Indeed, by (12) to (15) in the
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|proof of L14315]],
take $J=\lfloor\epsilon\log_2 Y\rfloor$ with $\epsilon>0$
sufficiently small. There is a nonnegative function $G_J$
of the first $129J+1$ trits and some $\zeta>0$ such that
$$
 \begin{aligned}
 |x\lambda_x-G_J(x)|&\ll G_J(x)/J+Y^{-\zeta},\\
 |W(v)-G_J(v)|&\ll G_J(v)/J+Y^{-\zeta}.
 \end{aligned}
$$
The exceptions have size $O(Y^{1-\zeta})$ in the octave and
Haar probability $O(Y^{-\zeta})$, respectively. Restricting
to the chosen sites still leaves a vanishing exceptional
fraction. Since $3^{129J+1}=o(Y)$ and two is invertible
modulo that power of three, counting each residue gives
total variation error $O(3^{129J+1}/Y)$ from uniform trits.
The second comparison gives $G_J(v)\to W(v)$ in probability
by absorption of the term $O(G_J(v)/J)$ and finiteness of $W$.
Thus $G_J(x)$ is tight, and the first comparison gives the
asserted convergence.

Use $Y=X$ and $Y=X/2$ in (7). For fixed $s\ge0$,
$$
 X m_{s/X}(\lambda_x)=\min(s,x\lambda_x/(x/X)).
$$
Partition each rescaled interval and freeze $x/X$ on each
piece. For $u\ge2/3$ the functions $\min(s,w/u)$ are
Lipschitz in $u$ with constant at most $3s/2$, uniformly
in $w\ge0$. The one possible endpoint adjustment at $2X/3$
costs at most $s/X$. On each piece the test is bounded and
continuous in $w$, and the number of sites divided by $X$
tends to half the piece length. Letting the mesh tend to
zero gives
$$
                      C_X(s/X)\longrightarrow H(s).              \tag{8}
$$
The convergence is uniform on compact $s$ intervals by the
common Lipschitz bound in $s$ from (7), using $O(X)$ terms.
This step uses no convergence of unbounded first moments on
the integer intervals.

## 3. The profile and the uniform limit

By (14), (16), and the identification of $W$ in the proof of
L14315, $\mathbb E W=1/c$ and $W=A+B$ almost surely. Thus
$H(0)=0$ and, by integrability,
$$
 H(\infty)=\frac{\ln 2-\ln(3/2)}{2c}=1.
$$
For fixed $s>0$, the equality $W=su$ has measure zero under
Haar probability times Lebesgue measure in $u$, since it fixes
at most one $u$ per ternary argument. The cap is 1-Lipschitz
in $s$, so differentiation under the integral gives the first
formula in (2). Write $m(s)=\mathbb E\min(s,W)$. Substitution
gives
$$
 2H(s)=\left(\int_s^{2s}-\int_{2s/3}^s\right)m(t)\,\frac{dt}t .
$$
Since $m$ is continuous, $sH'(s)=(m(2s)+m(2s/3))/2-m(s)$.
Multiplication by two preserves Haar probability, and on
the class $v\equiv2\bmod3$ the argument $(2v-1)/3$ is
conditionally Haar. Thus $sH'(s)=\mathbb E g_s(A,B)$.
The piecewise formula in Section 1 makes $g_s(a,b)/s$
nonincreasing in $s>0$. This proves concavity.

The parent variables in
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
are $cA,cB$. Their joint lower bound gives
$\Pr(A>s,B>s)\gg s^{-\chi}$ at large $s$. On this event
$g_s(A,B)=s$, so $H'(s)>0$ for every $s>0$. Integration
over $[s,2s]$ gives $1-H(s)\gg s^{1-\chi}$.
By [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_proof|Section 5 of its proof]],
$R$ is bounded below almost everywhere on the units by a
positive constant. It vanishes off the units by the first
trit in $R_n$. Hence $m(s)=2s/3$ for all sufficiently
small $s$, giving $H(s)=2s/9$ there.

To prove (3), write
$$
 g_s(A,B)=(W-s)_+-(A-s)_+-(B-s)_+.
$$
For fixed finite $A,B$ integrate against $s^{q-1}ds$, using
$\int_0^w s^{q-1}(w-s)\,ds=w^{q+1}/(q(q+1))$. Take expectation
of the grouped difference by nonnegativity. This gives (3)
since $H$ is continuously differentiable away from zero and
linear near zero. At $q=1$ the expectation reduces to
$\mathbb E[AB]=3C/(8c^2)$ after division by two.
L14028 gives $\mathbb E[AB(1+W)^\xi]<\infty$ for some
$\xi>0$. For $q=1+\xi$ and $A\ge B$ the numerator inside
(3) is at most $(2+\xi)B W^{1+\xi}\le2(2+\xi)ABW^\xi$.
Exchange $A,B$ in the other case. The finite moment of
order $1+\xi$ implies $s^{1+\xi}(1-H(s))\to0$ by bounding
it by the tail of that moment.

Now let $r\to0$ as $X\to\infty$. For bounded $Xr$, (8)
applies. If $Xr\to\infty$, fix $s>0$ and put
$Y=\lfloor s/r\rfloor$. Eventually $Y\le X$, $Y\to\infty$,
and $Yr\to s$. Hence
$$
                  C_Y(r)\le C_X(r)\le1,\qquad C_Y(r)\to H(s).
$$
Send $s\to\infty$. By subsequences these regimes give
$C_X(r)=H(Xr)+o(1)$ for every $r\to0$. Also
$\sum_E k_r(d_E)\to\delta$ by summability. This proves
(1) for these thresholds.

For any fixed $\epsilon>0$ the convergence in (6) is uniform
on $[\epsilon,1]$ by monotonicity in $X$ and continuity
of the limit there, since the series is uniformly dominated
by $\sum_E d_E$. Indeed the open sets where the error is
below a prescribed tolerance increase to cover the interval.
On $r\ge\epsilon$ we have $H(Xr)\to1$ uniformly, and for
$r\ge1$ both positive-part terms in (1) vanish. This gives
(1) uniformly over all thresholds.

## 4. Powers

If $\Re p>0$, integration on the two sides of $r=u$ gives
$$
 u^p=p u-p(p-1)\int_0^1 r^{p-2}m_r(u)\,dr,\qquad 0\le u\le1.
$$
The integral converges even at $p=1$ because $m_r(u)\le r$.
Take $p=1+z/\ln X$ and substitute $r=X^{-a}$ to get
$$
 F_X(u^p)=p F_X(u)+p z\int_0^\infty e^{-za}C_X(X^{-a})\,da .
$$
For fixed $a>0$ other than one the cap sum tends to
$\mathbf1_{\{a<1\}}$. On $|z|\le M$, take $\ln X>M+1$.
By (6) the integrand is bounded in absolute value by
$e^M$ on $[0,1]$ and $e^{M+1-a}$ on $[1,\infty)$.
Dominated convergence, taking the supremum of the error
over this disk inside the integral, gives the limit
$$
                  \delta-1+z\int_0^1 e^{-za}\,da=\delta-e^{-z}.
$$
The finite sums are entire in $z$ under the zero convention.
Local uniform convergence gives convergence of every fixed
derivative by the Cauchy integral formula.
