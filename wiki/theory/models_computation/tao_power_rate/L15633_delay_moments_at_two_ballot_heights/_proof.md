---
name: theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/_proof
desc: |
  Cut first visits at the first tilted minimum.
  Compare the two resulting kernel ratios.
  At the peak, a squared estimate on the signed
  terms absorbs an error linear in the delay.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/_proof

***

For [[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/_index|L15633]]
we use the tilted minimum law of L13778, the product bound
of L13863, and the exact ballot rows of L15631 and L15632.
All logarithms are binary except $\ln$. Put
$\theta=\log 3$, $\gamma=1-\theta/2$, $c=\theta/(2\gamma)$,
and $g=\gamma\ln 2$. We use $m=1,2$ for the two moment
orders and $t=n^2$, with $h=2n$ for $m=1$ and $h=n$ for
$m=2$. Take $n$ even in the first case.

## 1. Cutting a first visit

Use the heads $\mathcal H$, masses $\pi(z)$, and rows
$F_{j,k}(z)$ in
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_index|L15631 for the first tilted minimum]].
Let $\tau_1$ be first visit to one, $V$ its basin, and
$\rho$ the density of $V$. For $z\in\mathcal H\cap V$ set
$$
     r_z=\tau_1(z),\qquad d_z=-D_{r_z}(z),\qquad
     l_z=d_z+M_{r_z}(z).
$$
Then $|d_z|\le r_z$ and $0\le l_z\le r_z$.
Since one is a head, the first head is visited by
date $\tau_1(x)$ for every visitor. On the suffix the
excess is $-d_z$ and the required inequality is
$M_{r_z}(z)\le h-d_z$. Conversely every such split
gives a first visit since no earlier head was visited.
Thus the ratio of the statement is
$$
    R_m(n)=\frac1{gP_t(h)}
       \sum_{z\in\mathcal H\cap V}[l_z\le h]\,
                       F_{h-d_z,t-r_z}(z),                    \tag{1}
$$
with rows zero at negative indices. In particular
$R_m(n)\to\rho$ by
[[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_index|L15632 with constant test one]].
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
$\rho=\sum_{z\in\mathcal H\cap V}\pi(z)$.
The product in
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863 is bounded away from zero]],
so
$$
                  d_z=-r_z/c+O(1+\log z).                     \tag{2}
$$

In the notation of
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof|L15631, Sections 2 and 5]],
write $C_z=C_z(J)$ for a sufficiently large fixed $J$.
We may increase $J$ for any fixed power estimate.
For $A\ge0$, $J\ge A+5$,
$$
 |F_{j,k}(z)-gP_k(j)\pi(z)|
          \ll_A C_z(1+k)^{-3/2}(1+j/\sqrt{1+k})^{-A}
                   \qquad(j,k\ge0).                          \tag{3}
$$
Both $\sum_z(1+\log z)^B C_z$ for every $B\ge0$ and
$\sum_{3\nmid z} C_z^2/\pi(z)$ are finite, by (2)
of that proof and the lower bound $\pi(z)\gg1/z$ on
unit heads, meaning heads prime to three. The law
$\pi$ has a power tail by Section 1 there.

Discard $\log z>\sqrt n$ from (1) at cost smaller than
every inverse power, by (3), these tails, and
$P_t(h)\asymp n^{-2}$. On the remaining range
$r_z>t/2$ implies $h-d_z\gg t$ for large $n$ by (2).
Thus its row contribution is also smaller than every
inverse power by (3) and the Gaussian bound, using
$t-r_z\le t$. We still count its mass $\pi(z)$ when
computing the deficit. For $3\mid z$ only even
predecessors are possible on every step, so
$F_{j,k}(z)=2^{-k}[j=k]/z$. The contribution at
$r_z\le t/2$ is exponentially small by the finite
sum of $1/z$ over heads. Below we take unit heads with
$\log z\le\sqrt n$, $r_z\le t/2$ unless specified.

## 2. The decreasing side

For $m=1$ use (3) to replace each retained row in (1)
by its main term. The total error after normalization
is $O(1/n)$. Write $\phi$ for the standard normal
density, $f(v)=v\phi(v)$. On the compatible lattice,
L15631 (8) in the proof gives
$$
        P_k(j)=4k^{-1} f(j/\sqrt k)
                 +4k^{-3/2} f'(j/\sqrt k)+O(k^{-2}).           \tag{4}
$$
Here $j=h-d_z$ and $k=t-r_z$ have the same parity.
For $l_z\le h$ replace $j$ by $h+r_z/c$ in the first
term at cost $O((1+\log z)n^{-3})$ by (2) and bounded
derivative. Replacing $k$ by $t$ then costs at most
$$
      O\big(r_z n^{-4}\exp(-b(r_z/n)^2)\big)=O(n^{-3})
$$
for some absolute $b>0$, by differentiating the smooth
term in $k$. Summing with weights $\pi(z)$, restoring
the omitted ranges in the smooth expression by the
Gaussian and head tails, and dividing by $P_t(h)$ gives
$$
 R_1(n)=\sum_{z\in\mathcal H\cap V}\pi(z)[l_z\le2n]\,
             \Psi(r_z/n)+O(1/n),\qquad
 \Psi(v)=\left(1+\frac v{2c}\right)
             e^{-2v/c-v^2/(2c^2)} .                           \tag{5}
$$
The function decreases strictly from one to zero with
negative derivative at zero. Hence
$1-\Psi(v)\asymp\min(1,v)$ for $v\ge0$. If $l_z>2n$
then $r_z>2n$. This gives both bounds for $m=1$.

## 3. The peak

Take $m=2$, $j=n-d_z$, $k=n^2-r_z$ and $l_z\le n$.
For retained heads a sharper form of (3) holds,
$$
 \frac{|F_{j,k}(z)-gP_k(j)\pi(z)|}{gP_t(n)}
           \ll C_z\left(n^{-2}+n^{-1}\min(1,r_z/n)\right).
                                                                    \tag{6}
$$
For $r_z\ge n/2$ use (3). Otherwise $j\ge n/2$ and
$|j-\sqrt k|\ll1+r_z$. In the convolution (5) of
L15631 subtract its normalization (4) times $P_k(j)$.
For a source $E_{d,\ell,i}$ there with $i\le n/10$,
the terms are retained since $\ell\le i$. By (4) here,
$$
   |P_{k-1-i}(j+1-d)-P_k(j)|\ll n^{-4}(1+i)^2(1+r_z).
$$
Indeed $f'(1)=0$, so on this bounded normalized range
a height shift of $O(1+i)$ costs
$O(n^{-4}(1+i)(1+r_z+i))$ in the first term.
The date derivative is $O(n^{-4})$ and the second
term costs $O(n^{-4}(1+i))$. At $i>n/10$, including
any omitted $\ell>j$, the bound one is
$O(n^{-4}(1+i)^4)$. Sum and normalize to obtain (6).
Writing $W_2(n)=\sum_{z\in\mathcal H\cap V}
\pi(z)\min(1,(r_z/n)^2)$, Cauchy–Schwarz bounds the
total error in (6) by
$$
        O(n^{-2})+O(n^{-1}\sqrt{W_2(n)})
               \le\epsilon W_2(n)+O_\epsilon(n^{-2})          \tag{7}
$$
for each $\epsilon>0$.

For the main term set $a=j/\sqrt k$ and $G(a)=f(a)/f(1)$.
Since $|f'(a)|\ll\min(1,|a-1|)$ on $a\ge0$, (4) gives
$$
   \frac{P_k(j)}{P_t(n)}
     =\frac{n^2}{k}G(a)
           +O\big(n^{-1}\min(1,|a-1|)+n^{-2}\big).            \tag{8}
$$
For each fixed large $C$, on $r_z\le Cn$ we have
$a-1=r_z/(cn)+O_C((1+\log z)/n)$ by (2).
Since $1-G(a)\asymp\min(1,|a-1|^2)$, its value here
lies between positive multiples of $\min(1,(r_z/n)^2)$
up to additive $O_C((1+\log z)^2/n^2)$. For the lower
bound use $(x+y)^2\ge x^2/2-y^2$ on the bounded range.
The errors $O(r_z/n^2)$ from $n^2/k$ and $O(|a-1|/n)$
are bounded by an arbitrarily small multiple of
$(r_z/n)^2$ plus $O_{\epsilon,C}((1+\log z)^2/n^2)$.
Thus the same comparison holds for one minus (8).
For $r_z>Cn$ choose $C$ large. Then (2) and
$\log z\le\sqrt n$ make (8) less than $1/2$.
If $l_z>n$ the row vanishes and $r_z>n$.
The omitted range $r_z>t/2$ also contributes its full
mass up to negligible error. Sum against $\pi(z)$,
using its log moments and (7) with $\epsilon$ sufficiently
small. This proves the two bounds for $m=2$.

## 4. The two coefficients

If the moment of order $m$ is infinite, monotone
convergence gives $n^mW_m(n)\to+\infty$ and the lower
estimate proves divergence of the scaled deficit.
For a finite moment we identify its limit. Use the
signed head measures $E_{d,\ell,i}$ in L15631 and put
$$
 \begin{aligned}
 B_z&=\tfrac12\sum_{d,\ell,i}(1-d)E_{d,\ell,i}(z),\\
 L_z&=\tfrac12\sum_{d,\ell,i}
        ((1-d)^2+2(1-d)-1-i)E_{d,\ell,i}(z).
 \end{aligned}
$$
For the respective finite moments the limits are
$$
 \begin{aligned}
 \lim n(\rho-R_1(n))
      &=\tfrac32\sum_z\big(B_z/g-\pi(z)d_z\big),\\
 \lim n^2(\rho-R_2(n))
      &=\sum_z\left(\pi(z)(d_z^2-2d_z-r_z)
                           +(L_z-2d_z B_z)/g\right),
 \end{aligned}                                                \tag{9}
$$
summing over unit heads in $V$ and using even $n$ in
the first line.

For $t>0$, $P_t(h)>0$, and $\epsilon=\pm1$, the
binomial differences give exactly
$$
  \frac{P_{t-1}(h+\epsilon)}{P_t(h)}-1
           =\epsilon\frac{t+1-(h+1)^2}{t(h+1)}.
$$
At $t=n^2+O(1)$ the leading correction at $h=2n+b$
is $-3\epsilon/(2n)$ with error $O_b(n^{-2})$. At
$h=n+b$ it is $-2\epsilon(b+1)/n^2$ with error
$O_b(n^{-3})$. On decreasing the date by one and
changing $b$ to $b+\epsilon$, the coefficient
$u-b^2-2b$ with $u=n^2-t$ changes by
$-2\epsilon(b+1)$. Multiplying along a fixed path
of compatible shifts, using reciprocals for reversed
steps, proves
$$
 \begin{aligned}
 P_{n^2-u}(2n+v)/P_{n^2}(2n)
    &=1-3v/(2n)+O_{u,v}(n^{-2}),\\
 P_{n^2-u}(n+v)/P_{n^2}(n)
    &=1+(u-v^2-2v)/n^2+O_{u,v}(n^{-3}).
 \end{aligned}                                               \tag{10}
$$

In (1) the base shifts are $(r_z,-d_z)$. Each signed
source adds $(1+i,1-d)$ to these shifts. Subtract the
base kernel using the normalization in L15631. The
linear coefficient in the deficit changes by $3(1-d)/2$.
At the peak the change in $v^2+2v-u$ is
$(1-d)^2+2(1-d)-1-i-2d_z(1-d)$. This gives (9).
For fixed $z$, passage through the source sum is justified
by L15631 (6) in the first case and the bounds proving
(6) here in the second. They dominate after scaling by
a fixed polynomial in $i$, also for omitted indices
$\ell>h-d_z$ since eventually these require $i\gg n$.

For summation over heads, the scaled error from the
source is bounded by $O(C_z)$ in the first case by
(3) and $O(C_z(1+r_z))$ in the second by (6).
The latter is summable by Section 1 and the finite
second moment. The scaled main deficit is bounded
in absolute value by $O(\pi(z)(1+r_z)^m)$ on retained
heads. For $r_z<n/2$ this follows from (4), (8),
$|d_z|\le r_z$, and $f'(1)=0$ in the second case.
For $r_z\ge n/2$ use the bounded kernel ratio, including
omitted terms. The omitted mass on $r_z>t/2$ times
$n^m$ tends to zero by the moment assumption. The other
tails are negligible by Section 1. Dominated convergence
proves (9).

## 5. Consequences for visitors

The quantity $n^m W_m(n)$ increases to the corresponding
moment. Thus a lower bound $R_m(n)\ge\rho-O(n^{-m})$
on any unbounded subsequence of admissible $n$ is
equivalent to its finiteness. In that case
$r_z^m/z\to0$ on unit heads in $V$ since $\pi(z)\gg1/z$.

More generally, if $R_m(n)\ge\rho-Cn^{-\alpha}$ for
some $C$ and all admissible $n$, with
$0<\alpha\le m$, then $W_m(n)\ll n^{-\alpha}$.
For a unit head with large $r_z$ take an admissible $n$
comparable to $r_z$ and no larger. This gives
$r_z\ll z^{1/\alpha}$. From any visitor $x$ strip initial
halvings and take one odd step unless one has already
been reached. The resulting site is prime to three
and at most $2x$. Its tilted minimum is a unit head
$z\le2x$, reached in $O(1+\log x)$ further steps.
Thus $\tau_1(x)\ll x^{1/\alpha}$ on $V$, and a finite
moment gives $\tau_1(x)=o(x^{1/m})$ there, treating
bounded $z$ separately. Conversely if $\tau_1(x)\ll x^B$
on $V$ for some $B\ge1$, split $W_m(n)$ at
$z=n^{1/(2B)}$. The small heads contribute $O(n^{-m/2})$
and the rest give a power saving by the head tail.
The two bounds thus yield a positive power rate.
