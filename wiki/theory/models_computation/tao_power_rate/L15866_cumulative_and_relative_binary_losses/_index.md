---
name: theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses
desc: |
  Relate cumulative binary losses at a common phase
  to the count at one level. Its relative deficit
  has a limit even for a vanishing binomial tail.
  The value of the limit remains open.
tags: []
sources: []
id: L15866
statement: |
  Use the positive shortcut T and notation of L15865.
  Put A_n=sum_(0<=r<=n) a_r, eta=79/98 and
  S_n(s)=gamma n-sum_(0<=i<n) L_i(s), 0<=s<1.
  Uniformly in n,s, A_n-O(1)<=U_n(s)<=2A_n+O(1) and
  U_n(s)=A_n/ln 2+O(q+A_n/q) for every continued-fraction
  denominator q of theta. The error can be taken
  O((1+A_n)^eta), and O(sqrt(1+A_n)) along an unbounded
  subsequence of dates. Uniformly in s, S_n(s) equals
  Theta/ln 2+K-g(s)+o(1) for finite Theta and
  A_n/ln 2+O((1+A_n)^eta) for infinite Theta.
  An upper-bounded subsequence of S_n at any choice of
  phases forces finite Theta and no escape. We have
  S_n(s)>=c kappa n-O(1) uniformly. For any fixed A>0
  and -A sqrt n<=u=v-gamma n<=A sqrt(n ln n), put
  m=floor(sqrt n/(1+max(u,0)/sqrt n)),
  H(r)=exp(-2((u+gamma r)^2-u^2)/(theta^2 n)).
  Uniformly on this window and in s, F_n(v)/G_n(v)
  differs by O_A((1+A_m)^eta) from each of
  sum_(r>=0) H(r)a_r/ln 3 and
  sum_(r>=1) H(r)(gamma-L_(r-1)(s))/theta.
  The first sum is comparable to A_m with constants
  depending only on A. Uniformly on this window,
  F_n(v)/(1-B_n(v)) tends to kappa and D_n(v)/(1-B_n(v))
  tends to 1-kappa. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14700, L15865]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_proof|_proof]]: Bound cumulative counts by rotating in both
directions from a one-sided inequality. Repeat
with the reciprocal rotation for a weighted count
at one level and compare the two meshes.

[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence/_index|evidence/]]: Compare binary sums and their shifts at the
minimum one. Check the ternary kernel and its
reciprocal rotation at rational phases.

***

**At one binary level the accumulated crossings take a limiting
fraction of the fair binomial tail. This holds even as the tail
itself tends to zero.**

## Statement

Use the positive shortcut $T$ and the notation of
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|L15865]].
The height $Z_n(x)=2^n3^{-J_n(x)}T^nx$ uses the number $J_n$
of odd departures before date $n$. At level $v$ with $Y=2^v$,
$$
 \begin{aligned}
 B_n(v)&=\Pr(n-\theta X_n\le v),\qquad X_n\sim{\rm Bin}(n,1/2),\\
 F_n(v)&=Y^{-1}\#\{x:Z_n(x)\le Y\}-B_n(v),\\
 D_n(v)&=Y^{-1}\#\{x:x\le Y<Z_n(x)\}.
 \end{aligned}
$$
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, $c=\gamma\ln2$,
and $\kappa$ for the limiting count of completed heights through
$Y$ divided by $Y$. Put
$$
 a_r=\sum_z\beta(z)d_r(z),\qquad A_n=\sum_{r=0}^n a_r\uparrow\Theta,
 \qquad S_n(s)=\gamma n-\sum_{0\le i<n}L_i(s).
$$
Here $\beta$ is the limiting entrance measure in L15865 (3)
and $d_r(z)=z/Z_r(z)$. At $0\le s<1$, $L_i(s)$ sums reciprocal
boundaries crossed at date $i$ and $U_n(s)$ sums the normalized
counts $C_n(k+s)$ after or at the minimum over integers $k\ge0$.

**Cumulative loss.** Uniformly in $n,s$ and for every
continued-fraction denominator $q$ of $\theta$,
$$
 \begin{aligned}
 A_n-O(1)&\le U_n(s)\le2A_n+O(1),\\
 U_n(s)&=A_n/\ln2+O(q+A_n/q).
 \end{aligned}                                                    \tag{1}
$$
The error in the second estimate can be taken to be
$O((1+A_n)^\eta)$ for $\eta=79/98$, and $O(\sqrt{1+A_n})$
along an unbounded subsequence of dates. For $K,g$ from
L15865 (1)–(2), uniformly in $s$,
$$
 S_n(s)=
 \begin{cases}
 \Theta/\ln2+K-g(s)+o(1),&\Theta<\infty,\\
 A_n/\ln2+O((1+A_n)^\eta),&\Theta=\infty .
 \end{cases}                                                      \tag{2}
$$
We have $S_n(s)\ge c\kappa n-O(1)$ at every phase and date.

**Comparison with a shorter record.** Fix $A>0$. For
$-A\sqrt n\le u=v-\gamma n\le A\sqrt{n\ln n}$ put
$$
 \begin{aligned}
 w&=\frac{\sqrt n}{1+u_+/\sqrt n},\qquad m=\lfloor w\rfloor,\\
 H(r)&=\exp\!\left(-\frac{2((u+\gamma r)^2-u^2)}{\theta^2 n}\right),\\
 G_n(v)&=\sqrt{\frac{2}{\pi n}}\exp\!\left(-\frac{2u^2}{\theta^2n}\right).
 \end{aligned}
$$
Uniformly in this window and in the common phase $s$,
$$
 \begin{aligned}
 \frac{F_n(v)}{G_n(v)}
 &=\frac1{\ln3}\sum_{r\ge0}H(r)a_r+O_A((1+A_m)^\eta)\\
 &=\frac1\theta\sum_{r\ge1}H(r)(\gamma-L_{r-1}(s))
                      +O_A((1+A_m)^\eta).
 \end{aligned}                                                    \tag{3}
$$
The first sum is comparable to $A_m$ with constants depending
only on $A$. In the same window, uniformly,
$$
 \frac{F_n(v)}{1-B_n(v)}=\kappa+o_A(1),\qquad
 \frac{D_n(v)}{1-B_n(v)}=1-\kappa+o_A(1).                        \tag{4}
$$

## What it says

An upper bound for $S_n(s)$ on any unbounded sequence of
dates and any choice of one phase per record forces finite
$\Theta$ and excludes escape. At a single level, the lower
bound $D_n(v)\ge(1-o(1))(1-B_n(v))$ along one such sequence
in the stated window also excludes escape by (4). Near the
center, (3) compares one level at date $n$ to a weighted
record on a scale of $\sqrt n$ dates.

## What it does not give

Neither lower bound on crossings is established here. Equation
(4) alone does not give an additive error at the scale of one
atom or decide finiteness of $\Theta$. The phase in the second
sum of (3) must stay fixed across its terms.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|L15865]] separates the count
at the minimum and gives a profile for finite $\Theta$.
Here the error for the cumulative loss depends on the mass
$A_n$ even if it grows slowly. The relative comparison also
applies to vanishing tails.

**The search behind "new".** On 2026-12-27 the ledger,
research and library indexes, and related claims were searched
for tilted minima, completed heights, binary thresholds, and
binomial atoms. The comparison is local to the corpus. No
external priority search was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes. A second reader (GPT-6), independent of the writer and
card author, checked the source argument, including both
rotation directions and the strict tail. The card author
(GPT-6) derived the cumulative and single-level comparisons
from the stated inputs. No verification record is filed.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|L15865]] supplies the definitions,
the cumulative identity, the entrance estimates, the escape
criterion, and the expansion in §9 of its proof.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] (a) controls the next
denominator for $\theta$ and its reciprocal. Its literature
and finite inputs enter through that bound alone. These
results are used as stated.

## How to verify

In the [proof](_proof.md) check the opposite signs of the two
rotation estimates and the mesh for the strict binomial tail.
The [[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence/_index|finite check]]
compares the geometric kernels at exact ties, reconstructs
the cumulative count, and checks the rotation identity.

## Roadmap

A matching lower estimate for cumulative crossings or the
single-level relative lower bound in the window remains open.
