---
name: theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_proof
desc: |
  The integer period and its odd count are coprime in
  the required range. Apply the rank construction with
  a new phase cutoff, then compare the two word bounds
  starting at the end of the finite exclusion.
tags: []
sources: []
created: 2026-12-26T09:46:43Z
updated: 2026-12-26T09:46:43Z
---

# theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_proof

***

We prove [L15504](_index.md) using the [logarithm estimate](height.md)
and the [word estimate](code.md). Write $\log=\log_2$ and
$\theta=\log3$. Suppose a nontrivial positive integer cycle
of the shortcut map has least period $A$ and $K$ odd sites
with minimum $m$, maximum $X$, and $X\le3.14491m$. There
is an odd site since even steps decrease. A single odd site
would give $(2^A-3)m=1$, forcing the trivial cycle.

## Period and minimum

By [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
the range $2\le K\le2^{2^{24}}$ has $X>3.83525m$. Thus
$B=\log K>2^{24}$. In cyclic order from $x_0=m$, write
$$
 2^{e_i}x_{i+1}=3x_i+1,\qquad E_i=\sum_{0\le j<i}e_j,\qquad E_K=A.
$$
Multiplying the ratios gives
$$
 0<\Delta=A-K\theta=\sum_{i=0}^{K-1}\log(1+1/(3x_i))
                         <\frac K{3m\ln2}.
$$
The shortcut word is primitive. A repeated block acts by
the same affine function at each repetition, with positive
slope different from one. Any periodic point of this function
is fixed, contrary to least period. We have $2^A>3^K$ and
the reduced denominator is one. Since $X\le16m$ and
$X<9m+2$, [[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
therefore gives $\gcd(A,K)=s_1=1$.

The $K$ distinct odd sites lie below $6m$. Apply
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496(a)]]
at $6m$ to obtain $K\le10(6m)^{19/20}$ and hence
$$
             \Delta<2\cdot10^{20/19}K^{-1/19}/\ln2<10^{-10}.
$$
Also $\Delta\ln2>2^{-512}K^{-4.12}$ by (1), so
$3m<2^{512}K^{5.12}$. Take $t=\lceil\log_3(6X+1)\rceil$.
Since $6X+1<8(3m)$, we get
$$
                \theta t<5.12B+517,\qquad t<4B<K .               \tag{3}
$$

## Rank words

Use the [[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_proof|rank construction and three-term uniqueness argument of L15485]]
at reduced period $K$. For integer rank $j$ take the unique
$0\le i<K$ with $j\equiv iA\bmod K$ and put
$$
 H_j=2^{1+E_i-(iA-j)/K},\qquad Y_j=H_j x_i .
$$
Both double under $j\mapsto j+K$. We have
$Y_{j+A}=3Y_j+H_j$ and
$|\log(Y_j/(2m))-j/K|\le\Delta$, since the error is the
sum of the first $i$ corrections minus $i\Delta/K$. Use
$$
 \begin{gathered}
 I=-\lceil2^{-22}K\rceil,\quad L=\lfloor2^{-23}K\rfloor,\quad
 D_j=2^{\lfloor(j-I)/K\rfloor},\quad w_j=\{(j-I)/K\},\\
 p=A/K-1,\qquad r=1-p,\qquad c=2p-1,\qquad
 v=0.65302,\qquad d=v-p .
 \end{gathered}
$$
For each integer offset $0\le a\le L$,
$$
       w_j-10^{-6}<\log\left(\frac{Y_{j+a}}{2mD_j}\right)<w_j .
$$
Indeed the displacement from $w_j$ is $(I+a)/K$ up to
$\Delta$. Since $2^{1-10^{-6}}/3.14491>1/2$, the power
$H_{j+a}/D_j$ is strictly between $1/2$ and four, hence
one or two. At $j=I$ it is one. At inactive phases
$w_j\ge v$ it is two since $2^{1+v-10^{-6}}>3.14491$.

We check the uniqueness step for these constants. The
phase advances by $p$ modulo one under $j\mapsto j+A$,
and $D_{j+A}/D_j=2^{f_j}$ with $f_j=1$ below $r$ and
two otherwise. We have $0<p-(\theta-1)<10^{-10}$,
$0<d<c-2^{-23}$, and $c+d<r$. Consequently the three
groups in L15485 still exhaust the possibilities. Each
begins after an inactive phase and includes the next
inactive phase as its final step.

| First phase | Active phases | Exponents |
| --- | --- | --- |
| $w\in[c+d,r)$ | $w$ | $1,2$ |
| $r+w$, $d\le w<c$ | $r+w,w$ | $2,1,2$ |
| $r+w$, $0\le w<d$ | $r+w,w,p+w,c+w$ | $2,1,2,1,2$ |

Indeed an inactive phase advances into $[c+d,p)$, and
adding $p$ modulo one gives the table.

Suppose two different triples of offsets give equal sums
of $Y_{j+a}/D_j$ at some rank. Subtract multiplicities
and divide by their common divisor to obtain integers $b_a$
of sum zero and positive mass at most three, some odd.
Write
$$
 U_j=\sum_a b_aY_{j+a}/D_j,\qquad V_j=\sum_a b_aH_{j+a}/D_j.
$$
They are integers of period $K$ and
$2^{f_j}U_{j+A}=3U_j+V_j$, with $|V_j|\le3$ and $V_j=0$
on inactive phases. Starting a group with $U=0$ gives
the successive tests, with $V_0,V_1,\ldots$ now numbered
within the group,
$$
 8\mid V_0,\qquad 32\mid3V_0+4V_1,\qquad
 256\mid27V_0+36V_1+24V_2+32V_3 .
$$
The first two force all active terms zero in their groups.
In the last, reduction modulo four gives $V_0=0$, then
modulo eight gives $V_1$ even. The remaining magnitude is
at most $72+72+96=240$, so the sum vanishes. All three
tests give $U=0$ at the next start. An initial zero within
a group works too by padding its preceding steps with zeros.
Since $\gcd(A,K)=1$, every group starts at zero.

Thus $V_j$ is even on phases $[0,c)$, precisely the second
positions in the last two rows. Let $a_*$ be the last offset
with $b_{a_*}$ odd. For consecutive ordinary ranks $I\le j<I+cK$
we have $D_j=1$. If $H_{j+a}=1$ for all $a<a_*$, evenness
gives $H_{j+a_*}\equiv1\bmod2$ because $\sum b_a=0$.
It too equals one. Starting from the ones at ranks $I$
through $I+L$, induction gives ones through every integer
rank below $I+cK+a_*$. Since $L<(c-d)K$, we get $V_j=0$
whenever $0\le w_j<d$, by periodicity. This kills $V_1$
in the last group and $3V_2+4V_3=0$ forces both terms zero.
All $V_j,U_j$ therefore vanish.

Summing $2^{-j/K}D_jU_j$ over $0\le j<K$ now gives
$$
                 0=\left(\sum_{j=0}^{K-1}2^{-j/K}Y_j\right)
                               \sum_a b_a2^{a/K},
$$
since $2^{-j/K}Y_j$ is periodic. The first factor is positive
and the second cannot vanish by Eisenstein at two for
$z^K-2$, as $L<K$. This proves uniqueness even with repetitions.

## Comparing the sizes

Choose a starting rank minimizing the number $N$ of active
steps among $t$ successive steps. Averaging over all ranks
gives $N\le(v+1/K)t<vt+1$ by (3). For each offset record
$H_{j+a}/D_j-1$ at the active steps. The other bits are one.
The recurrence for $Y$ shows that a sum of three words gives
the sum of the three terminal normalized sites modulo $3^t$.
The initial contribution has a factor $3^t$, and powers of two
are invertible. Since the final sum is positive and at most
$6X<3^t$, it is determined exactly. The offsets are therefore
determined as a multiset. In particular the words are distinct.

Mark consecutive pairs starting at phases in $[0,d)$ if both
positions are in the window. Their second phases lie in $[p,v)$,
so they are disjoint. They cannot be $10$, since at the first
position $f_j=1$ and the corresponding odd gap is
$$
        e_i=f_j+\log(H_{j+A+a}/D_{j+A})-\log(H_{j+a}/D_j)\ge1
$$
for $iA\equiv j+a\bmod K$. Let $P$ be the pair count,
$n=N-2P$, and $b=\log(L+1)$. The count $N-P$ equals
the number of phases in $[d,v)$ plus at most one unpaired
final position. This interval has length $p$. Translating
it to $[1-p,1)$ and telescoping the wraps gives
$$
                pt-1<N-P<pt+2 .
$$
In particular
$$
 \begin{aligned}
 B-23&<b\le N<vt+1,\qquad t>(B-24)/v>25\,000\,000,\\
 b&>\theta t/5.12-124,\qquad n>(2p-v)t-3>10^7,\\
 P&<(v-p)t+2<0.131664n<0.14n .
 \end{aligned}
$$
The lower bound for $b$ uses $23+517/5.12<124$. The pair
ratio bound holds at $25\,000\,000$ and the upper estimate
decreases with $t$. Since
$$
 0.416n+0.96P<0.416(pt+2)+0.544((v-p)t+2)<0.29t+2
$$
and $\theta/5.12>0.30$, we get
$0.416n+0.96P+10\log(n+1)<b\le n+2P<2n$.
Indeed $0.01t>126+10\log(t+1)$ from that same cutoff.

The [word estimate](code.md) now applies. For $j=2,3$
the coefficients in (2) have $b_j>a_j$ and
$b_j-a_j+2|2a_j-b_j|<5$. Thus
$$
 \begin{aligned}
 a_j n+b_jP
 &=(b_j-a_j)N+(2a_j-b_j)(N-P)\\
 &\le[a_j(2p-v)+b_j(v-p)]t+5 .
 \end{aligned}
$$
The [interval checks](evidence/_index.md) give
$$
          j\theta/5.12-a_j(2p-v)-b_j(v-p)>
          \begin{cases}
            0.000055 &j=2,\\
            0.000025 &j=3.
          \end{cases}
$$
For the first alternative we have
$0.000055t>2\cdot124+5+935+4\log(t+1)$.
For the second,
$0.000025t>3\cdot124+5+28+6\log(t+1)$.
Both hold at $25\,000\,000$ and the left sides grow faster
thereafter. Both alternatives contradict the lower bound
for $b$. This proves the spread assertion.
