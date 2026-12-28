---
name: theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_proof
desc: |
  Bound cumulative counts by rotating in both
  directions from a one-sided inequality. Repeat
  with the reciprocal rotation for a weighted count
  at one level and compare the two meshes.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_index|L15866]]
and the entrance measures of
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_proof|the proof of L15865]], §§5–6.

## 1. The phase sum and its rotation

For a measure with a count index set
$$
 \begin{aligned}
 K_r(z,s)&=z\sum_{k\in\mathbb Z}2^{-k-s}[Z_r(z)\le2^{k+s}]
          =d_r(z)2^{1-\{s-\log_2 Z_r(z)\}},\\
 \langle\nu,K_r\rangle(s)&=\sum_{j,z}\nu_j(z)K_r(z,s+j\theta).
 \end{aligned}
$$
At a fixed phase $0\le K_{r+1}\le K_r$ by the indicator
formula. The multiplier of $d_r$ lies in $[1,2]$, equals
two at a tie, integrates to $1/\ln2$, and has bounded
variation on the circle. By L15865 (12) of the proof,
$$
                U_n=\sum_{t=0}^n\langle\beta_t,K_{n-t}\rangle .
                                                                    \tag{5}
$$
For the bounds by $d_r$ and $2d_r$, for the integral, and
for the variation bound, we can now sum over the count
index. Replacing $\bar\beta_t=\sum_j\beta_{t,j}$ by $\beta$
in those bounds costs $O(1)$ in total by L15865 (10) of
the proof and $d_r\le1$. Thus we have the first line of (1),
$\int_0^1 U_n=A_n/\ln2+O(1)$, and
$\operatorname{Var}(U_n)\ll 1+A_n$.

Write $Sf(s)=f(s+\theta)$. From the defining recurrence
for $M_{t+1,j}$, the pairing with $\beta_{t+1}-M_{t+1}$
equals $(I+S)/2$ applied to the pairing with $\beta_t$
at the same age. Subtracting (5) yields
$$
 \begin{aligned}
 \tfrac12(S-I)U_n={}&
 \langle\beta_{n+1},K_0\rangle-\langle\beta_0,K_n\rangle\\
 &+\sum_{t=1}^n\langle\beta_t,K_{n-t+1}-K_{n-t}\rangle
       -\sum_{t=0}^n\langle M_{t+1},K_{n-t}\rangle .
 \end{aligned}                                                    \tag{6}
$$
The boundary terms are bounded by the uniform mass bound
on $\beta_t$. The middle sum is nonpositive by monotonicity.
The last sum is bounded absolutely by summability of the
signed differences in L15865 (10) of the proof. Consequently
$U_n(s+\theta)\le U_n(s)+O(1)$.

## 2. Averaging in the two directions

For an irrational rotation $\alpha$ and a convergent $p/q$,
each of the sets $s\pm j\alpha$, $0\le j<q$, is a translated
uniform mesh moved by at most $1/q$ per point modulo one,
since $|\alpha-p/q|\le q^{-2}$. Its frequency in every
interval differs from the length by $O(1/q)$ with either
endpoint convention. Thus each average of a periodic
function $f$ of bounded variation differs from its integral
by $O(\operatorname{Var}(f)/q)$. For instance decompose into
two monotone functions on $[0,1)$ and integrate their
interval indicators over the values between their extrema.

If $f(s+\alpha)\le f(s)+C$, then $f(s)$ lies below the
backward average plus $Cq$ and above the forward average
minus $Cq$. Reversing the inequality reverses the roles of
these two averages. The first direction applied to (6)
gives the second line of (1).

For $\alpha=\theta$ or $\alpha=\delta=1/\theta$, successive
convergent denominators satisfy $q'\ll q^{79/19}$. Indeed
$|q\alpha-p|<1/q'$ by the continued fraction formula. Apply
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] (a) to $p\ln2-q\ln3$
for $\theta$ and to $q\ln2-p\ln3$ for $\delta$, where
$p\asymp q$ for large $q$. Thus, for $X\ge1$, choosing
the first denominator $q\ge X^{19/98}$ gives
$q+X/q\ll X^{79/98}$. Use $X=1+A_n$. If $A_n$ is unbounded,
take $n$ first reaching $q^2$ for successive denominators of
$\theta$. The overshoot is at most $a_0$, so (1) gives the
square-root estimate along these dates. Bounded $A_n$ gives
it at every date by taking $q=1$.

## 3. The constant term

By L15865 (2),
$S_n(s)=U_n(s)+K-g(s)+o(1)$ uniformly in $s$. This gives
the infinite case of (2), since $g$ is bounded. The first
line of (1) and $a_r\ge c\kappa$ give the uniform lower
bound and the upper-bounded subsequence test.

For finite $\Theta$, (3) of L15865 forces $\kappa=0$
and hence no integer escapes. Thus $d_r(z)\to0$ for every
fixed $z$. Indeed an orbit that does not tend to infinity
repeats some positive integer and becomes periodic. Its
cycle contains an odd departure, multiplying $d_r$ by
$3y/(3y+1)<1$ on every visit to that odd site $y$.

For fixed age $r$ let $t=n-r\to\infty$. In (5) replace
$\beta_{t,j}(z)$ by $b_t(j)\beta(z)$ at cost $o(1)$ by
L15865 (11) of the proof. For each $z$ the binomial rotation
average tends uniformly to the integral as in §3 there.
Domination by $2\beta(z)$ gives limit $a_r/\ln2$ uniformly
in phase. The ages $r>R$ cost at most
$$
 2\sum_{r>R}a_r+
 2\sum_{t<n-R}\sum_z d_{n-t}(z)|\bar\beta_t(z)-\beta(z)|.
$$
The second sum tends to zero by dominated convergence on
$t,z$, since the absolute differences are summable and
the discount tends to zero for each fixed $t,z$. Now let
$R\to\infty$ to get $U_n(s)=\Theta/\ln2+o(1)$ uniformly.
This proves the finite case.

## 4. A weighted sum at one level

Fix the window of (3). By §9 of the proof of L15865,
$H(r)\ll_A\exp(-c_1r/w)$ for some $c_1>0$, with a positive
lower bound on $[0,w]$, and
$\sum H(r)a_r\asymp_A A_m$. Moreover
$$
 \sum_{r\ge0}|H(r)-H(r+1)|(1+A_r)^\eta\ll_A(1+A_m)^\eta .       \tag{7}
$$
Indeed $H$ is unimodal with maximum at
$\max(0,-u/\gamma)=O_A(w)$ and bounded total variation.
Beyond this maximum the variation on each block of length
$m+1$ is bounded by its first value, which decays exponentially
in the block index. Since $a_r$ decreases weakly,
$A_r\le(1+r/(m+1))A_m$. Summing over blocks proves (7).

With $u,n$ fixed define on the circle
$$
 \begin{aligned}
 \psi(x)&=\tfrac32\,3^{-\{x\}},\\
 g_r(z,\xi)&=d_r(z)\psi(\xi-\log_3 T^rz),\\
 J(\xi)&=\sum_{r\ge0,z}H(r)\beta(z)g_r(z,\xi).
 \end{aligned}
$$
At $\xi=(v-n)/\theta$ equation (15) in the proof of L15865
gives
$$
 F_n(v)/G_n(v)=R(\xi)+J(\xi)+O_A(n^{-1/3}A_m)+o_A(1).
$$
Here $R$ is bounded and $A_m\ll\sqrt n$, so all terms other
than $J$ are $O_A((1+A_m)^{1/3})$. The integral of $J$ is
$\sum H(r)a_r/\ln3$, and its variation is $O_A(A_m)$
by the corresponding bounds on $\psi$.

At fixed $z$, a geometric series gives
$$
 g_r(z,\xi)=z\sum_{k\in\mathbb Z}3^{-k-\xi-r\delta}
                    [Z_r(z)\le3^{k+\xi+r\delta}] .
$$
Indeed $\log_3 Z_r(z)=r\delta-J_r(z)+\log_3 T^rz$, and
the first accepted term is included even at equality.
Thus $g_{r+1}(z,\xi)\le g_r(z,\xi+\delta)$ since the height
increases weakly. Multiplying by $H(r)\beta(z)$, summing,
and shifting the index gives $J(\xi+\delta)\ge J(\xi)-O_A(1)$.
The change of weights costs at most $3/2$ times the mass of
$\beta$ times $H(0)+\sum_r|H(r+1)-H(r)|$. Apply §2 in the
reversed direction with $X=1+A_m$. This proves the first
line of (3).

For the second line, (1) and L15865 (2) give
$A_r=(\ln2) S_r(s)+O((1+A_r)^\eta)$ uniformly, including
$r=0$. Sum by parts to obtain
$$
 \begin{aligned}
 \sum_{r\ge0}H(r)a_r
 &=\sum_{r\ge0}(H(r)-H(r+1))A_r\\
 &=(\ln2)\sum_{r\ge1}H(r)(\gamma-L_{r-1}(s))
      +O_A((1+A_m)^\eta).
 \end{aligned}
$$
We used (7), $S_0=0$, and $S_r=O(1+r)$, so the boundary
at infinity vanishes. Division by $\ln3$ gives the stated
factor $1/\theta$.

## 5. The strict tail

The tail $1-B_n(v)$ sums the binomial weights for
$j<(n-v)/\theta$. At $r=(n-\theta j-v)/\gamma>0$ the
displacement is $j-n/2=-(u+\gamma r)/\theta$. Stirling
gives $b_n(j)=(1+o_A(1))G_n(v)H(r)$ uniformly within a
sufficiently large fixed multiple of $\sqrt{n\ln n}$ of
$n/2$. The omitted binomial and Gaussian tails are
$o(G_n(v))$ on choosing this multiple
large in terms of $A$, since $1/G_n$ is at most polynomial
on this window.

The positive $r$ form a mesh of step $\theta/\gamma$ after
extending the Gaussian tail. Its first point belongs to
$(0,\theta/\gamma]$, including the upper endpoint at a
tie. Bounded variation of $H$ gives an error $O_A(1)$ in
replacing the sum by the integral divided by the step.
The same holds for the nonnegative integer mesh. As
$\sum H(r)\asymp_A w\to\infty$, it follows that
$$
 1-B_n(v)=(1+o_A(1))\frac{\gamma}{\theta}G_n(v)
                              \sum_{r\ge0}H(r).
$$
Since $a_r\to c\kappa$, the ratio of $\sum H(r)a_r$ to
$\sum H(r)$ tends uniformly to $c\kappa$ by first removing
finitely many ages. Also $(1+A_m)^\eta\ll_A w^\eta=o_A(w)$.
Divide (3) by the normalized tail and use
$c\theta/(\gamma\ln3)=1$. The rounding term
$2^{-v}\{2^v\}$ in L15865 (2) is exponentially small against
this polynomial scale. This gives both limits in (4).
