---
name: theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/endpoint
desc: |
  A zero for triples can become four on six local paths at
  the full ratio 27/8. For actual shifts with fixed order the
  median determines which sign can occur, imposing an order
  on all triples with equal word sums.
tags: []
sources: []
created: 2026-12-26T08:05:36Z
updated: 2026-12-26T08:09:37Z
---

# theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/endpoint

***

This note explains the choice of two terms at the endpoint in
[L15439](_index.md). Use $p,c,W,P,Y,A,f,w,U,V$ and equations
(1)–(8) of the [[theory/g0_cycles/L15438_odd_cycle_visits_above_three/records|record construction]].
All logarithms are binary. To test forward propagation at
$R=27/8$, use the same three-term record except that now
$D'=2p-c+2PW$. A date is forced if $w_i>D'$.

## Why the three-term argument stops at the endpoint

The local three-term recurrence permits a zero to become nonzero
at a forced date at exactly $R=27/8$. For example start six
separate odd paths at
$$
 \begin{aligned}
 &1099571170043,\quad1099630715975,\quad2198666039403,\\
 &2198904176905,\quad2198785104763,\quad2199380529771.
 \end{aligned}
$$
The next five odd returns keep all six paths in
$[2^{40},(27/8)2^{40}]$. Multiply each site by one plus the bit
in the corresponding column below. Taking the sum of the first
three minus that of the last three gives $U$.

| Date | First bits | Last bits | $f$ | $U$ |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 110 | 000 | 1 | 0 |
| 1 | 110 | 100 | 2 | 1 |
| 2 | 100 | 000 | 1 | 1 |
| 3 | 111 | 001 | 2 | 2 |
| 4 | 110 | 000 | 1 | 2 |
| 5 | 111 | 111 | 2 | 4 |

The first five $f$ give (3). This finite example tests only
the local recurrence and the band. It does not use the large
prime parameters or require shifts of a single path.

## Arbitrarily large local examples

The same obstruction persists as the band goes to infinity.
Let $X$ be large, $W=(\log X)^{-2}$, $\epsilon=W/8$ and
$w_0=2PW-4\epsilon$. As $X$ grows the phases from this start give
the displayed $f$ and force the last date since
$3p-2c>2p-c$. Prescribe independent phase offsets
$$
 v=\left(5\epsilon,6\epsilon,\epsilon,\ 3\epsilon,2\epsilon,
 \log(2^{5\epsilon}+2^{6\epsilon}+2^\epsilon
                 -2^{3\epsilon}-2^{2\epsilon})\right).
$$
The last is $7\epsilon+O(\epsilon^2)$. The two triples have the
same sum of $2^{v_j}$. For each column $j$ of the bit table let
$A_{i,j}$ be one plus the bit. Prescribe positive odd gaps
$$
 e_{i,j}=f_i+\log A_{i+1,j}-\log A_{i,j}
 \quad (0\le i<5)
$$
and require $Y_{0,j}=A_{0,j}y_{0,j}=X2^{1-4\epsilon+v_j}+O(1)$.

These conditions put all six rows in $[X,(27/8)X]$. Indeed
(3) puts $Y_{i,j}$ within $O(1)$ of the same target multiplied
by $2^{\phi_i}$ where
$$
 (\phi_i)_{i=0}^5=(0,p,p-c,2p-c,2p-2c,3p-2c).
$$
Divide by $A_{i,j}$. At date zero the two columns with
$A_{0,j}=2$ have offsets above $4\epsilon$. At date three
the two with $A_{3,j}=1$ have offsets below $4\epsilon$.
This leaves margins $\gg X\epsilon$ at these endpoints.
All other comparisons have a margin proportional to $X$.

For one path the specified gaps through date five cut out
one odd starting class modulo $2^{1+\sum_i e_{i,j}}$.
In fact prescribing the first gap $e$ determines an odd
class modulo $2^{e+1}$ and on it the successor advances
by six. This parameterizes the odd classes modulo any power
of two once each as the progression index varies modulo half
that power. Induction proves the assertion. As
$\sum_{i<5} f_i=7$ and $A_{5,j}=2$, the step for $Y_{0,j}$
is $512$ in every column. Start at the nearest permissible
point to each target. This gives bounded $U_0$ since the
targets have equal sums. Recurrence (3) gives
$$
                       128(U_5-4)=243U_0 .
$$
Each $Y_{5,j}$ is twice odd. Thus $4\mid U_5$ and $512\mid U_0$.
Changing one initial normalized value by a bounded multiple of
$512$ gives $U_0=0$ with the same gaps and band margins. This
produces the exact displayed sequence of differences. It uses
six independent paths.

## Order at forced dates

There is still an order constraint. Use the three-term record
with $R=27/8$, $i_0=\lfloor L/4\rfloor$. Suppose the ordering
of shifts by $Y_{i,h}$ is the same at every date used. For two
equal sums of three recorded words, if the first median shift
is larger, $U_i\ge0$ at all forced dates from $i_0$ through
$2L/3$. A smaller median gives $U_i\le0$. Equal medians give
$U_i=0$ there.

Indeed positive $U$ cannot become negative without passing
through zero since $3U+V\ge0$ for any positive integral $U$.
At a departure from a zero toward a positive value, write the
dates relative to that zero. We must have $V_0=2$,
$U_1=1$, $f_0=1$, $f_1=2$. Date one cannot be forced since then $4\mid U_1$.
Thus $w_1=w_0+p\le D'$ and, as in the first return argument,
$w_0\le p-c+2PW$, $w_2<c$, and $0\le U_2\le1$.
Restart at any intervening zero. If date three is forced,
$4\mid U_3$ and $0\le U_3\le3$ give zero.

The remaining case requires $w_0\le2PW$. Then the $f$ are
$1,2,1,2,1,2$, with date five forced. Without an intervening
zero, $U_2=1$, $1\le U_3\le3$, $U_4\le3$, and
$0\le U_5\le6$. A positive $U_5$ must be four and
requires $U_4\ge2$. This rules out $U_3=1$. If $U_3=2$,
then $U_4=2$ and $V_3=2$. If $U_3=3$, then $V_2=3$.
All three first-side bits equal one at date two and remain
one at date three since $f_2=1$. Hence $V_3\ge0$ and
$4U_4=9+V_3$ gives $V_3=3$.

In particular $V_0=2$ and $V_3\ge2$. At least two first-side
values $Y_{0,h}$ are at least $2M$. At least two second-side
values $Y_{3,h}$ have multiplier one, hence are at most
$(27/8)M$. For both, $16Y_{3,h}>27Y_{0,h}$ by three positive
corrections. These two $Y_{0,h}$ are therefore strictly below
$2M$. A positive arrival at a forced date requires the larger
first median. Exchange the sides for a negative arrival.

For a whole integer cycle at this width take
$L=\lfloor K^{0.97}\rfloor$. We have $u=K$ and $M>K^{3.9794}$
by the [two-word proof](_proof.md),
so $L/M=o(K^{-3})$. By (2) this $L$ grows at least as a
fixed positive power of $M$, so the recording window and
discrepancy estimates still apply. Separation (8) and
$Y_{i,h}/(M2^{1+w_i-2PW})=x_h+O(L/M)$ give the fixed order.
Set $J_h$ equal to the sum of $Y_{i,h}$ over the forced dates
from $i_0$ through $2L/3$. Within each class of equal three-word
sums, different multisets give strictly ordered sums of $J_h$
in the order of their medians. Equality would force every
forced-date difference to vanish by the sign constraint. The
power-sum argument would then yield (7) with right side
$O(L/M)$, impossible at a remaining root by (8).

This does not bound the number of different medians in one
class or show three-term injectivity at the endpoint. Neither
the width bounds nor the denominator bound exclude cycles of
unrestricted spread, and they do not address escape.
