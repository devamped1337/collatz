---
name: theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words
desc: |
  A relative estimate for each starting class allows a prescribed
  parity word. On an escaping orbit, shifting both the duration
  and the count gives a finite limit at every relative speed.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words

***

This finishes [[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_index|L15433]]
using the numbered estimates of its
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|strict row and suffix argument]].

## 1. A single class at a moving bias

Fix $0<a<1/2$ and $C>0$. For $H$ large set $U=\lceil H^a\rceil$.
For every $B>0$, uniformly for $H/3\le d\le H$,
$|p-1/2|\le C H^{-a}$, odd $Q\le\exp(2U)$, and every class $c$,
$$
 G_d=Q D_d^p(\cdot,\cdot\mid c,Q)-D_d^p,\qquad
                       \|G_d\|\ll_B H^{-B}.
 \tag{18}
$$
To see this take $L=M U$ with a fixed integer $M$ large enough
in terms of $B,a,C$. At durations $L$ through $2L$, (4) gives
the fair comparison to order $O(L^{-B'})$ for $B'>1+B/a$,
since $M$ can ensure $Q\le 2^{\epsilon_{B'} L}$. Its scalar
reweighting costs at most $(1+2CH^{-a})^{2L}=O_{M,C}(1)$.

At positive remaining duration $t$ the recurrence for $G_t$
is $\sum_{j=1}^t A_j(p)G_{t-j}$. The terminal condition is
$Q[z\equiv c\bmod Q]-1$ at duration and count zero, since
the remaining start is exactly the original start. Expand
while $t>2L$. At each total removed length, the norm of the
sum of the operator products is bounded by the unrestricted
strict mass, hence bounded by (7). Stopping in $[L,2L]$
therefore costs $O(L^{1-B'})$. To stop below $L$ the final
block must have length $j>t-L$ from $t>2L$. Use
$\|G_{t-j}\|\ll Q$ by (7), and (5), for total cost
$O(Q e^{-c_0 L})$ summed over $t>2L$. Increase $M$ to
absorb $Q$. This proves (18).

For any binary word of length $m$ with $r$ ones, the map
$x\mapsto T^m x$ from positive starts with that word and
class $c\bmod P$, $P$ odd, is a bijection onto a single
positive class modulo $3^rP$. The word fixes a class
modulo $2^m$ and adding $2^m$ to the start increases the
image by $3^r$. The inverse formula tests integrality in
one class modulo $3^r$. Indeed when reversing an odd step
one must solve $2z=1\bmod3$, and each integral inverse
doubling or odd step stays positive. Equivalently, starting
from one valid word and changing its endpoint by $3^r$
changes each intermediate inverse by an integer, down
to a change of $2^m$ at the start. Thus no small positive
members of the image class are missed. This works also
when $3\mid P$.

Take $m=o(H^a)$ and $P\le\exp(H^a)$. In a strict row of
duration $d\ge H/2$ and count $h=d/2+O(H^{1-a})$,
the extra height tests on an attached initial word are
automatic for large $H$ by (3), since a first failure
there would require $h\ge\alpha(d-m)-O(1)$. The weighted
row at the fair bias with both restrictions, multiplied by
$2^mP$, is therefore exactly
$$
     3^rP D_{d-m}^{1/2}(h-r,z\mid c',3^rP)
 \tag{19}
$$
for the class above. For arbitrary counts (19) is an upper
bound. For units and the stated counts (19) equals the
unrestricted $D_d^{1/2}(h,z)$ times $1+o(1)$ uniformly.
Apply (18) and (8) at $p=(h-r)/(d-m)$ and undo the tilt.
The shortened fair mass is asymptotic to $K_z b_{d-m,1/2}(h-r)$.
The ratio to $K_z b_{d,1/2}(h)$ is $1+o(1)$, since removing
one specified bit at a time costs a factor
$1+O(H^{-a}+m/H)$ at each removal. Here and below bounds
involving $m=o(H^a)$ are uniform under any given such cap.

## 2. Keeping the actual suffix

Let $Y=H^{1-a}$, $X=H^{1-2a}$ and $|j-H/2|\le CY$.
Suppose the unit $y$ has a visitor $v$ with
$\ln(2v)\le C X$ and $t_y(v)\le C Y$. For full or first
visits the total fair weight at $(H,j)$ divided by $y$
is at least $\exp(-C_1 X)$ with $C_1$ depending only on
$C,a$.

Indeed follow $v$ to its first unit, reached by initial
halvings and at most one odd departure. Its size is at most
$2v$. If it is $y$ or nonperiodic use it as $v'$. Otherwise
it is on the cycle of $y$. Continue through the halvings to
an odd site $w$. Use $v'=y$ if $y$ occurs through $w$.
In the remaining case use $v'=2Tw=3w+1$. It is a unit
off the cycle, since the predecessor of $Tw$ on the cycle
is $w$. Thus $v'\le7v$, $t_y(v')\le CY+1$. Prepend strict
arrivals to $v'$ at the remaining duration and count. They
give first visits to $y$, since a prior visit followed by a
nonperiodic $v'$ and a return is impossible. The shortened
ratio is $1/2+O(H^{-a})$, so (8) at that ratio and Stirling
give fair mass at least $\exp(-C_2 X)$. The suffix multiplier
divided by $y$ is at least $D_*/v'$ by (2), proving the bound.

In the cut decomposition denote the **entire** suffix by its
duration $b$, count $k$, and mark $D=z3^k2^{-b}/y$, including
any extra laps. It costs $D/z$ after division by $y$.
Each $z$ has at most $H+1$ choices of laps. A pure cycle
start uses just the empty prefix. With $d=H-b$ and $h=j-k$,
$$
        h-d/2\le CY-(1/\theta-1/2)b
                +\log_2(z/D)/\theta.
 \tag{20}
$$
For $d<H/2$ remove $\ln(z/D)>\epsilon H$ using (11)
and $D\le1$. Indeed either $z>\exp(\epsilon H/2)$ or
$D<\exp(-\epsilon H/2)$. The resulting exponential saving
absorbs $2^mP$ even on restricted rows. Take $\epsilon$
small enough that (20) gives $h-d/2<-c H$ on the rest.
Comparing with $p'=1/2-H^{-a}$ as in Section 7 of the proof
saves $\exp(-c' H^{1-a})$ by (7). This absorbs the class
and word cost since $a<1/2$. Both discards are negligible
relative to the lower bound.

For $d\ge H/2$ the scaled restricted row (19) is bounded
uniformly by (18) at the fair bias. At $p'$ the corresponding
upper bound has the additional factor
$(2p')^r(2(1-p'))^{m-r}=O(1)$. Thus we may first remove
$\ln(z/D)>BX$ by (11) with $B$ large and then remove
$b>B'Y$ by (20) with $B'$ sufficiently large. In the
second removal the fair to tilted log ratio is bounded
above by $4 H^{-a}(h-d/2)+O(X)$. Both costs can be made
$o(\exp(-C_1 X))$ even after the factor $H+1$. This also
holds for the unrestricted rows by setting $m=0,P=1$.

For the remaining suffixes $d=H-O(Y)$, $k\le b=O(Y)$.
The strict target must be a unit since $h>0$. Now (19)
gives a uniform relative error on each remaining term and
proves the first assertion about initial words.

## 3. Both indices shifted along one orbit

Fix an odd $m$ and write $y_i=S^im$, $h_i=H_i(m)$. In
this section $M$ denotes the free duration, $j=M/2+O(\sqrt M)$
the free count, and $P$ an odd modulus. First consider the
full row at duration $M+h_i$, count $j+i$, and target $y_i$
with just one prescribed class modulo $P\le 2^{c M}$. Denote
its size times $P3^j/\binom Mj$ by $V_i$.

Suppose the orbit escapes. For all $z$ in its component
let $D_\infty(z)$ be the limit of the product in Section 1
along the infinite orbit. It lies in $[D_*,1]$ by (2).
Let $\mathcal H$ be the sites in that component satisfying
$2^{t/16}T^tz\ge z$ for every $t\ge0$. Then
$$
 V_i \longrightarrow
  \frac{m}{D_\infty(m)}
  \sum_{z\in\mathcal H}\frac{D_\infty(z)K_z}{z}
          \qquad(i,M\to\infty).
 \tag{21}
$$
This sum is positive. The orbit contains a unit, and its
tilted value from there attains a global minimum, giving a
unit in $\mathcal H$. Every fixed finite part of $\mathcal H$
is contained in $L_{y_i}$ eventually, so (11) proves
summability.

For $z\in L_{y_i}$ use the suffix data to $y_i$ from the proof.
Write $d=M+h_i-a_z$, $h=j+i-k_z$, and
$F_i=y_i2^{h_i}/3^i$. Its contribution is
$$
 F_i\frac{D_z}{z}
          \frac{P D_d^{1/2}(h,z\mid c',P)}{b_{M,1/2}(j)} .
 \tag{22}
$$
Here $F_i\to m/D_\infty(m)$. For $z>2^{\delta M}$, (11)
and (7) give total $O_m(P\sqrt M\,2^{-\eta\delta M/2})$.
For $z\le2^{\delta M}$ at a contributing term,
$$
 d-\theta h=M-\theta j+\log_2(F_i D_z/z)\ge\gamma M/2
$$
if $\delta$ is sufficiently small. Thus the ratio in (22)
is uniformly bounded by (4) and (8) for small enough $c>0$,
with no upper restriction on $d/M$. At each fixed $z$ the
cut membership eventually agrees with membership in
$\mathcal H$. For a visitor to the ray this follows by
extending through every fixed date, and other starts never
contribute. At a retained fixed cut the two differences
$d-M,h-j$ become constant since the orbits have joined.
Thus the ratio tends to $K_z$ by (4), (8), and the central
binomial estimate. Also $D_z\to D_\infty(z)$. Truncate
using (11) and choose $c<\eta\delta/2$ to prove (21).

Now suppose the orbit is eventually periodic. Write $P_0,Q_0$
for the shortcut period and its odd count and
$\beta=(P_0/Q_0)\ln2-\ln3>0$. Then
$h_i\ln2-i\ln3=\beta i+O_m(1)$. For $i=o(M)$ we have
$V_i\ll_m \exp(\beta i)$, with the constant also allowed to
depend on the central window. Indeed in the fair row at an
ultimate target the class mass multiplied by $P$ is
$O_m(M^{-1/2})$. For strict durations at least $M/2$ use
(4) and (8) and sum (11) and the lap factors. For shorter
durations remove $\ln(z/D)>\epsilon M$ as in Section 2
with $c$ small enough to absorb $P$. On the rest (20)
with $j+i-(M+h_i)/2=o(M)$ in place of $CY$ gives a count
deficit at least a fixed multiple of $M$. To absorb $P$,
use (4) directly whenever
the count is possible. Then the duration is at least twice
that deficit, so the modulus is allowed after decreasing
$c$. The unrestricted fair weight there is smaller than
every inverse power by the convolution in Section 4 of
the proof. The sum of suffix weights is bounded because
the cycle is fixed. This proves the upper bound.

Here is a lower bound using only central counts. The sets
counted at a fixed modulus and class increase with $i$ by
appending the actual orbit. Fix a large even integer $A$.
Let $k$ be the greatest multiple of $A$ at most
$\min(i,M/(2A))$. Split the first $k$ odd returns of $m$
into blocks of $A$. For each block use its actual shortcut
duration plus $A^2$ and count $A+A^2/2$. The total over
these specifications is $(h_k+Ak,k+Ak/2)$. Every duration
lies between $A^2$ and $A^2+O_m(A)$ since the gaps are
bounded. Thus at any unit target the strict fair mass
from unit starts is at least $c_m/A$ by (4), (8), and (9)
for all sufficiently large $A$. Use these rows backwards
from $y_k$, which is a unit for $k>0$. The intermediate
targets are free to vary. Prepend a strict row at duration
$M-Ak\ge M/2$ and count $j-Ak/2$ from the specified class.
Its fair mass times $P$ is $\gg M^{-1/2}$ by (4) and (8)
for sufficiently small $c$. The fixed split of the durations
makes all concatenations distinct. Hence
$$
 V_i\ge V_k\gg_m
       \exp(\beta k)(c_m/A)^{k/A}.
$$
Choosing $A$ large proves $\ln V_i\gg_m\min(i,M)$.
If $i=o(M)$, first let $i,M$ grow and then increase $A$,
giving $\ln V_i/i\to\beta$. A single sufficiently small
$c$ works for all these estimates since the large modulus
is used only in durations bounded below by a fixed positive
multiple of $M$.

Finally an arbitrary prescribed initial word **before**
these shifted rows changes the class modulus to $3^r P$
by Section 1, and the normalization by the same factor
$3^r$. Its duration can be arbitrary subject only to the
bound on the number $r$ of ones imposed by this modulus.
This proves the last clause of L15433.
