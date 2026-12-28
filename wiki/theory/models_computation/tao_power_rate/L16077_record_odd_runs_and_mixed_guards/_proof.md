---
name: theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_proof
desc: |
  Descend to the first integral inverse value from a
  formal odd run. A record height prevents every further
  inverse from reaching a smaller start. Transfer the
  bound using the slope and a ternary congruence.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_proof

***

For [[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_index|L16077]]
assume (1) until the finite calculation at the end.
Use $O$, $E$, and $V$ as on the card.

## 1. The first integral value

In the coordinate $x+1$, $O$ multiplies by $3/2$.
Hence $b$ starts with exactly $e$ odd steps and
$$
                  H=T^e(b)=(b+1)(3/2)^e-1\ge b .
$$
At a nonnegative integer $y$, the legal inverse steps
give exactly the nonnegative integer preimages. In
particular $V$ requires $y\equiv2\bmod3$ and then
gives a positive odd integer.

If $t\le e$, every endpoint obtained from $O^t(b)$
by legal inverse steps is an integer whose orbit goes
through $O^t(b)$ and then reaches $H$. By (1) that
endpoint is at least $b$.

For $t>e$, the reduced denominator of $O^t(b)$ is
$2^{t-e}$. A legal inverse on a dyadic rational gives
another dyadic rational, since only a factor of three
could enter the denominator and the guard forbids it.
Each step reduces a positive denominator exponent by
one. For $E$ this follows by doubling. For $V$ with
exponent $d>1$, subtracting one after doubling leaves
the numerator odd over $2^{d-1}$, and division by
three keeps it odd. At $d=1$ the result is integral.

After any $i\le t-e$ available inverse steps the value
is at least
$$
                 V^i(O^t(b))=(b+1)(3/2)^{t-i}-1\ge H .
$$
Indeed both letters are increasing and $E(y)\ge V(y)$
for $y\ge0$. This proves the bound by induction. If the
word ends here the desired inequality follows. Otherwise
after $t-e$ steps there is an integer at least $H$.
Every further inverse endpoint is a nonnegative integer
whose orbit attains at least $H$, so (1) again gives
$F(b)\ge b$.

## 2. The slope and the actual meeting

In the coordinate $z=x+1$, the maps $O,E,V$ act by
$3z/2,2z-1,2z/3$. Thus $F(x)+1=\delta(x+1)-D$ with
$\delta>0$ and $D\ge0$. Since $F(b)\ge b$,
$$
                  (\delta-1)(b+1)\ge D .
$$
It follows that $\delta\ge1$, with $D=0$ if $\delta=1$.

Take a meeting as on the card. The first $t$ steps
from $n$ are odd, so the meeting point differs from
$O^t(b)$ by $(3/2)^t(n-b)$, divisible by $3^{t+R}$
in the rationals integral at three. Reverse the path
from $m$ using the indicated inverse letters. Parallel
evaluation from $O^t(b)$ keeps the difference divisible
by $3^{t+R-j}$ after $j$ letters of type $V$, since
the two possible multipliers of the difference are
$2$ and $2/3$. The actual inverse values are integers.
Consequently all the parallel values are integral at
three, even if $j$ reaches $t+R$. Now
$$
                 m=F(n)=F(b)+\delta(n-b)\ge n .
$$

For a finite catalogue increase $J$ to dominate every
forward length and $R$ to dominate every incoming odd
count. The Chinese remainder theorem gives arbitrarily
large $n$ at these increased precisions. For each
applicable certificate the literal forward word must
consist of odd steps, and the proved bound applies at
that word's own length.

The guard is substantive. At $b=30$, (1) fails since
$15$ reaches $80$. The formal word $O$ followed by
$EEVEVVVVVEVV$ visits
$$
 91/2,91,182,121,242,161,107,71,47,31,62,41,27
$$
starting just after $O$. Its slope is $2048/2187<1$.
At $n=30+3^7=2217$ the same word gives $m=2075$.
The incoming odd count is eight. This also illustrates
why a ternary condition of divisibility by three alone
does not determine legality of descent at a formal point.

## 3. Testing the height condition

The full
[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence/_index|integer calculation]]
starts with a running maximum of $-1$ for the empty
set. For each $b=0,\ldots,19999$ it computes $T^e(b)$
by iterating while odd and compares with the maximum.
To extend the maximum, iterate from $b$, including the
start, until the first subsequent site at most $b$.
At equality the subsequent orbit repeats. At a smaller
site the remaining heights were already included in
the running maximum. This proves the induction, including
the cycles at zero and one. Failure to reach such a site
within the program's bound aborts the calculation.
Every trace closes or enters the earlier set within
$1000$ steps. The strict comparisons succeed exactly at
$0,1,3,7,15,255$.
