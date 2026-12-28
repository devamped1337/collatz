---
name: theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_proof
desc: |
  Lift one block at a time while the remaining parities control
  every translate of the test interval. Count the low odd totals
  at each image and force a short prefix for the central slices.
tags: []
sources: []
created: 2026-12-26T09:56:16Z
updated: 2026-12-26T09:56:16Z
---

# theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_proof

***

For [[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_index|L15505]]
we first count the typical words using the joint digit estimate of L13756.
The [bound for atypical words](atypical.md) uses the rational Subspace
Theorem. The two estimates and L15025 give the sharp range. The
[endpoint calculation](windows.md) uses L15075 under the signed
history hypothesis for the leading coefficients.

## Words and intervals

Use binary logs and write $\theta=\log 3$, $b=\theta-1$,
$A_L=(4/3)^L$. For $x=x_0+3^K u$, $0\le u<2^L$, write $J_i$
for the number of odd departures up to but excluding time $i$.
Here $x_0\ge1$ and $K\ge0$ are integers with $K=o(L)$. All estimates
are uniform under any fixed sublinear upper bound on $K$.

For a word $B$ of length $d$ with $j$ ones at positions
$0\le i_1<\cdots<i_j<d$, set
$$
   P_B=\sum_{a=1}^j2^{i_a}3^{j-a},\qquad U_B=2^{-d}P_B.
$$
Iterating $T(2s)=s$, $T(2s+1)=3s+2$ gives
$T^d x=2^{-d}3^j x+U_B$ on this word and
$U_{BC}=3^{J(C)}2^{-|C|}U_B+U_C$, where $J(C)$ counts the ones
of $C$. Each word specifies one residue modulo $2^d$. Indeed
adding $2^d$ preserves the word and changes the next site by
the odd number $3^j$, giving the induction step. The residue
is $-3^{-j}P_B\bmod 2^d$, so $P_B$ determines $B$ at fixed
length and count. All $L$ free parities are therefore independent
fair bits for uniform $u$. A prescribed continuation of length
$m$ is equivalent to $T^Lx\equiv a\bmod 2^m$ for one $a$.

Fix $k=J_L$, put $Q=3^{k+K}$, $A=3^k2^{-L}x_0$, and write $U$
for the full offset. The endpoint $Y=T^Lx$ is the unique integer
in $[A+U,A+U+Q)$ congruent to $A+U$ modulo $Q$. The congruence
uses dyadic rationals, with two invertible modulo $Q$. Since
$i_j\le L-k+j-1$,
$$
        0\le U\le(3/2)^k-1,\qquad U/Q\le 2^{-k}.               \tag{1}
$$
Testing $Y=a+2^m z$ therefore amounts to testing
$z\equiv V=2^{-m}(A+U-a)\bmod Q$. For a sufficient test require
$a+2^m z$ in $[A+2^{-k}Q,A+Q)$, and for a necessary one use
$[A,A+(1+2^{-k})Q)$. These choices give intervals $I$ for $z$,
independent of the word at fixed $k$, of length
$\Lambda=(1\pm2^{-k})Q2^{-m}$. Let $h_M(v)$ count integers in $I$
congruent to $v\bmod M$. For the inner interval $h_Q(V)$ is at
most the indicator of success. For the outer interval it is
at least the indicator, even when it counts several integers.

## The typical contribution

Fix $0<\alpha<\theta/2$. Choose $0<\lambda<1$ and
$0<\delta<.04$ such that
$$
 \theta(1/2-\delta)\lambda>\alpha,\qquad
 c_0=1-\theta(1/2+\delta)>0.
$$
Split the first $\lfloor\lambda L\rfloor$ dates into a fixed
number $s$ of consecutive blocks $A_1,\ldots,A_s$ of nearly
equal lengths and call the remaining block $S$. Take $s$ large
enough that $4\theta\max_i|A_i|<c_0|S|$ for large $L$.
Typical means that the fraction of ones in each block, including
$S$, differs from $1/2$ by at most $\delta$. The probability of
the complement is exponentially small by the binomial tail.

Let $\mathcal C$ fix typical counts $k_1,\ldots,k_s,k_S$.
We prove, uniformly for $m\le\alpha L$, both intervals and
every $P>0$,
$$
 \mathbb E[{\bf1}_{\mathcal C}h_Q(V)]
 =\frac{\Lambda}{Q}\big(\Pr(\mathcal C)+O_P(L^{-P})\big).       \tag{2}
$$
In particular, for any union $\mathcal T$ of typical count lists,
$$
  2^m\Pr(\mathcal T,\ Y\equiv a\bmod 2^m)
                  =\Pr(\mathcal T)+O_P(L^{-P}).                \tag{3}
$$
Indeed $k\ge(1/2-\delta)L$, and increasing the power in (2)
pays for the polynomial number of lists.

### The lift for a block

Take $r=\lfloor\sqrt L\rfloor$, $K_1=K$ and $K_i=r$ for $i>1$.
In block $A_i$ retain count $k_i$, giving each word its original
mass $2^{-|A_i|}$. In its offset modulo $3^{k_i+K_i}$ keep
the low $r$ trits and resample the remaining trits uniformly.
The sum of absolute changes of masses is $O_P(L^{-P})$ for
every $P$, with the total mass preserved.

To see this read the word backwards as positive gaps $g_j$ to
the successive ones. With $t_j=\sum_{l=1}^j g_l$ this gives
$$
        U_{A_i}=\sum_{j=1}^{k_i}3^{j-1}2^{-t_j}.
$$
Use independent gaps of law $\Pr(g_j=d)=2^{-d}$ for $d\ge1$.
Multiply their joint law by
$\mathbf1_{t_{k_i}\le |A_i|}2^{t_{k_i}-|A_i|}$, which restores
the unused zeros. This weight is at most one and is a function
of the total. Thus it commutes with the uniform lift in
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]],
which keeps the total.

Here is the extension of its excess range that we need. The
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|proof of L13756, Step 1]]
bounds the conditional digit information at digit $h$ from
$h-d$ gaps by a quantity $F_h^{(d)}\le2$, nonincreasing in $h$
at fixed $d$, with
$$
 F_{12v}^{(d)}\ll\frac{\log(2v)}v F_v^{(d)}
                   \qquad(v\ge\max(1,d)).
$$
At $k_i<h\le k_i+K_i$ take $d=h-k_i$. For any fixed number $l$
of iterations, $\lfloor h/12^l\rfloor>d$ for large $L$, because
$k_i$ is comparable to $L$ and $K_i=o(L)$. Iterating from this
integer and using monotonicity gives
$O_l((\log L/L)^l)$ for each extra digit. For $h\le k_i$ the
bound from that proof is $O_B(h^{-B})$ for every $B$. The sum
over $h>r$ controls relative entropy, so taking $l,B$ large
and applying Pinsker's inequality gives the claimed error.

### Paying for the lift

Write $F_i=A_{i+1}\cdots A_s S$, $M_i=3^{k_i+J(F_i)+K_i}$,
and $M_{s+1}=3^{r+k_S}$. Then $M_1=Q$ and
$M_{i+1}=3^{r+J(F_i)}$ divides $M_i$. Uniformly in the translate
$v$, the independent remaining bits with their original fair
masses satisfy
$$
 \mathbb E_{F_i}\left[{\bf1}_{\mathcal C(F_i)}
         h_{M_i}(v+2^{-m}U_{F_i})\right]
                 \ll L^2\Lambda/M_i.                            \tag{4}
$$
Here $\mathcal C(F_i)$ imposes the listed counts on these blocks.

Split $F_i=BC$ at a date in $S$ maximizing
$t-\theta J_t(S)$ on $0\le t\le |S|$, measuring $t$ from
the start of $S$. The maximum is at least $c_0|S|$. Every suffix
of $B$ in $S$ has nonnegative length minus $\theta$ times its
count. Any earlier suffix contains that maximizing segment,
some complete blocks with positive difference, and at most
one partial block costing at most $\theta\max_j|A_j|$.
Thus the same sign holds for every suffix. For
$d=|B|$, $j=J(B)$,
$$
 P_B\le L2^d,\qquad d-\theta j\ge c_0|S|,\qquad
 Q_B=3^{K_i+k_i+j}\le 2^d .
$$
The first inequality uses the suffix after each one in the
numerator. The second uses only complete earlier blocks. The
third follows by the choice of $s$ and $K_i=o(L)$.

Fix the splitting date and the word $C$, so $j$ is fixed.
In $M_i=3^{J(C)}Q_B$ the coefficient of $P_B$ is
$3^{J(C)}2^{-m-d-|C|}$. As $P_B$ runs over all residues modulo
$Q_B$ the argument of $h_{M_i}$ runs once over a coset modulo
$3^{J(C)}$. The sum of $h_{M_i}$ over the coset is at most
$1+\Lambda/3^{J(C)}\ll\Lambda/3^{J(C)}$ since
$\Lambda/3^{J(C)}\gg 2^{\theta\sum_{l=1}^s k_l-m}$ grows
exponentially. Each numerator residue occurs at most
$1+L2^d/Q_B$ times by injectivity. Multiplying by the fair
weight $2^{-d}$ gives $O(L\Lambda/M_i)$. Sum the weights of
$C$ and allow at most $L+1$ splitting dates to obtain (4).

### Iteration

Before lifting $A_i$ the remaining function is
$$
 \frac{M_i}{Q}
 h_{M_i}\left(v+3^{J(F_i)}2^{-m-|F_i|}U_{A_i}
                        +2^{-m}U_{F_i}\right).
$$
Initially $v=2^{-m}(A-a)$. The earlier low trits enter only
through the translate. By (4), replacing the block law costs
at most
$$
 (M_i/Q)\,O_P(L^{-P-2})\,O(L^2\Lambda/M_i)
                         =O_P(L^{-P}\Lambda/Q).
$$
This uses the remaining words before taking an absolute bound
on the lift error. Charging the error alone would lose the
factor $2^{-m}$.

At fixed low trits the lifted term is uniform in a coset
modulo $M_{i+1}$, since the remaining power of two is a unit.
Averaging $h_{M_i}$ there gives $(M_{i+1}/M_i)h_{M_{i+1}}$
by counting each integer of $I$ once. This gives the function
for the next step. Finally
$\Lambda/M_{s+1}\gg2^{\theta(\sum_l k_l+K-r)-m}$ grows
exponentially. Use $h_{M_{s+1}}=\Lambda/M_{s+1}+O(1)$.
The masses multiply to $\Pr(\mathcal C)$, proving (2).

## The high and low counts

Use (3) with a fixed $b<\alpha<\theta/2$. By the
[atypical estimate](atypical.md), for $m\le bL$ the words
outside this typical event with $J_L\ge .41L$ contribute at
most $2^{L-m-cL}$ starts per residue for some $c>0$.
Consequently, for $k\ge .41L$,
$$
 2^m\Pr(J_L=k,\ Y\equiv a\bmod 2^m)
            =2^{-L}\binom Lk+O_P(L^{-P})                         \tag{5}
$$
through $m\le bL$. This is an additive estimate on the displayed
scale.

For later use fix $C>0$. Uniformly for $m\ge bL-C\log L$, the
number in one residue with $J_L\ge .41L$ is
$$
                 2^{L-m}+O_{P,C}(A_LL^{-P}).                    \tag{6}
$$
Indeed through $m\le bL+\sqrt L$ use (3) on all typical words,
increasing $P$ to pay for $2^{L-m}/A_L\le L^C$. For the atypical
upper bound truncate a longer word to $\lfloor bL\rfloor$.
Above $bL+\sqrt L$, truncate to $\lfloor bL+\sqrt L\rfloor$.
Both the resulting upper bound and $2^{L-m}$ are then
negligible at the required scale.

At each fixed $k$, (1) puts all $Y$ in a translated interval of
length at most $2\cdot3^{k+K}$. By
[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
the binary log of the full multiplicity at any such $Y$, when
nonzero, is at most
$$
      \min\{(1-b)L,\ b(L-k)\}+o(L).
$$
Indeed $H_2(t)-\theta t$ has maximum $1-b$ at $1/4$ and
tangent $b(1-t)$ at $1/3$, and L15025 uses that tangent above
$1/3$. A multiple of three admits only the all-even inverse word.
There are at most $1+2\cdot3^{k+K}2^{-m}$ possible images in
one residue. Multiplying these bounds and summing gives the
following two upper bounds on log counts, with an $o(L)$ error.
$$
 \begin{array}{c|c}
 k<.41L & \max\{(1-b)L,\ (b+.41)L-m\}\\
 .36L<k<.412L & \max\{.64bL,\ (b+.412)L-m\}
 \end{array}                                                    \tag{7}
$$
Since $.412<1-b$, the first line is below $L-m$ by a fixed
multiple of $L$ for $m\le\beta L$, $\beta<b$. The second line
is below $\log A_L$ by a fixed multiple of $L$ whenever
$m\ge bL-C\log L$. These estimates use no upper bound on
the starting values.

Equation (5) now holds for all $k$ when $m\le\beta L$,
since the fair binomial lower tail below $.41L$ is exponentially
small. Sum over $k$ with a larger power to get relative
accuracy for every continuation. For a slice of at least
inverse polynomial probability divide (5) by its binomial mass,
again increasing the power.

## Logarithmic counts

At $m\le bL$, (5) summed over high counts and (7) give
$2^{L-m+o(L)}$ as an upper bound. Equation (3) gives the lower
bound without a count restriction. If $k=L/2+o(L)$, force
$r=|2k-L|$ initial letters, all ones when $2k>L$ and all zeros
otherwise. This fixes exactly one residue $u_0\bmod 2^r$.
For $u=u_0+2^r v$ the site at date $r$ is
$$
 T^r(x_0+3^K u_0)+3^{K+J_r}v,\qquad 0\le v<2^{L-r},
$$
taking $0\le u_0<2^r$. The new exponent is $o(L-r)$ and
the required remaining count is exactly $(L-r)/2$. Apply
(3) to this progression, since $m\le\alpha(L-r)$ eventually.
The central binomial mass is of order $L^{-1/2}$ and the
atypical probability exponentially small. This supplies
$\gg2^{L-r-m}/\sqrt L$ starts, enough for the same log count.

Above $bL$, truncate at $\lfloor bL\rfloor$ for the upper
bound. For $k$ nearest $L/4$, distribute $\binom Lk$ starts
over at most $1+2\cdot3^{k+K}$ images. One image gives at
least $2^{(1-b)L-o(L)}$ starts for its continuation at
every length. Thus the largest log count is
$L-\min(m,bL)+o(L)$ uniformly even for unbounded $m$.

## Positive excess without signed histories

Take $x_0=1$, $K=0$, $d=\lceil\sqrt L\log L\rceil$, and
$Y_0=3^{\lfloor L/4-2d\rfloor}$. For $|k-L/4|\le d$ restrict to
$$
     1\le x\le M_k=\left\lfloor(1-1/L)2^L Y_0/3^k\right\rfloor.
$$
These bounds lie inside the sample and force $Y\le Y_0$ by
(1), since $(3/2)^k=o(Y_0/L)$ uniformly there.

Apply [[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504 (1)]]
with all $L$ positions free at bias $k/L$, disjoint consecutive
pairs starting from the first position, and the sole count
condition $J_L=k$. The bias lies in $[1/5,4/5]$ for large
$L$, and every three adjacent positions contain a pair start.
Take zero continuation length there and
$I=[0,M_k/2^L)$ for the normalized index. Its length
$2^{-o(L)}$ exceeds the required $2^{-cL}$ for the fixed
$c>0$ supplied by that estimate. Sum over pair profiles.
The count event has probability $\gg L^{-1/2}$ at this bias
and is uniform on its words after conditioning. Thus it gives
$$
 (1+o(1))\frac{M_k}{2^L}\binom Lk
                =(1+o(1))Y_0\,3^{-k}\binom Lk
$$
starts. The floor has exponentially small relative cost.

The numbers $3^{-k}\binom Lk/A_L$ are binomial probabilities
at bias $1/4$. The indicated window has mass $1-o(1)$, and
the starts for its counts are disjoint. Since $k>0$, the images
are prime to three. Among at most $2Y_0/3$ such sites, one
receives at least $(3/2-o(1))A_L$ starts. Its continuation
also receives the disjoint high-count contribution (6).
In particular at $m=bL+O(1)$ the maximum exceeds the fair
count by at least $(3/2-o(1))A_L$. This proves the failure
of uniform relative accuracy at the endpoint.
