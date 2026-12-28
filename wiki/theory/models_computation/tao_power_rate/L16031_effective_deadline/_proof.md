---
name: theory/models_computation/tao_power_rate/L16031_effective_deadline/_proof
desc: |
  Apply the record bound with one fewer bit at each shell.
  Below the height for the stronger prefix count use the
  single-block saving, paying only the difference of powers.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16031_effective_deadline/_proof

***

For [[theory/models_computation/tao_power_rate/L16031_effective_deadline/_index|L16031]]
we use the transfer in
[[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof|L16028, proof Sections 1 and 2]]
and the two prefix counts in
[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_index|L16030]].
Write $a=1/r$, $\theta=\log_2 3$, $p=(1-a)/\theta$, and
$d=1-H_2(p)$. Throughout $2^{-24}\le a\le1/16$ and
$1/2<p<1$. We may assume $X\ge m$, since otherwise the
condition at date zero makes the count zero.

## 1. The two tests

We spell out the form of the transfer used here. Suppose
that on any interval of $2^h$ integers, for every integer
$h\ge h_0\ge1$, at most $2^{(1-b)h}$ starts have
$J_i\ge pi$ under $T_1$ for every $i\le\lfloor L'h\rfloor$.
Here $J_i$ counts odd departures before date $i$, $0<b<1$,
and $1\le L'\le r$. At $u\ge\max(4r^2,2^{h_0+1})$ and
$N\ge r\log(X/m)+L'\log u$, L16028 (6a) and (7) give
$$
             E\le2^{216}\frac{2^{1+2b}}{1-2^{-b}}X u^{-b}.      \tag{3}
$$

Indeed at the first maximum time $\tau$ of
$(1-a)i-\theta J_i$ through date $N$ for $T_q$, the site
$y=T_q^\tau x$ has $|y|\ge m$. All remaining prefixes there
pass the test under $T_q$ by maximality. L16028 (2) and
$u\ge4r^2$ give $\tau\le r\log(X/|y|)+1$. On the shell
$Q2^h\le |y|<Q2^{h+1}$ we have $h-1\ge h_0$ and
$$
 \tau+L'(h-1)\le r\log(X/|y|)+L'\log(|y|/Q)
                   \le r\log(X/m)+L'\log u .
$$
The shell progressions of step $q$ split in two, each half
giving a test on $2^{h-1}$ consecutive integers for $T_1$.
In fact for $y=y_0+qv$, choose $c$ with
$q c\equiv y_0\bmod 2^{\lfloor L'(h-1)\rfloor}$, possible
since $q$ is odd. Then $y$ and $q(c+v)$ have the same tested
parities and $T_q(qz)=qT_1(z)$. This explains the extra
$2^b$ on the right of L16028 (7). The number of progressions
decreases by the same factor $\gcd(Q,3^{J_\tau})$ that
multiplies the cell bound there. Thus (3) uses its uniform
$C_5\le2^{216}$ even when $3\mid q$.

For $b=d$ take $L'=1$ and $h_0=1$. The first $h$ letters
run once over all parity words, and the count with at least
$ph$ ones is at most $2^{hH_2(p)}$. Indeed sum the weights
$(p/(1-p))^{J_h-ph}$ over all words, using $p>1/2$.
For $b=g$ take $L'=L$ and $h_0=H$. Use L16030 (a) or
(b) at precisely this $r$. In the two extra rows of (a)
decreasing $g$ only increases the allowed prefix count.
In (b), $\lceil3Y\rceil$ is the first integer in the
permitted range.

## 2. Constants

For the finitely many pairs the [program](evidence/main.py)
checks by outward rounding that
$$
       0.047<d<g<0.058,\qquad
       \frac{2^{1+2d}}{1-2^{-d}}<128,\qquad
       \frac{2^{1+2g}}{1-2^{-g}}<64 .
$$
If $u\ge1$, the deadline (1) suffices for both tests whenever
their height conditions hold. The alternative $N\ge r\log(X/Q)$
implies (1) in this case because $L\le r$.
Thus (3) yields $E\le2^{223}Xu^{-d}$ for $u\ge4r^2$.
For $u<4r^2$, including $u<1$, use $E\le2X$ and
$2(4r^2)^d<2^{223}$ without any restriction on the deadline.

Since $2^{H+1}>4r^2$, the stronger test gives
$E\le2^{222}Xu^{-g}$ for $u\ge2^{H+1}$. Below this range,
$$
                 u^{-d}=u^{-g}u^{g-d}
                      \le u^{-g}2^{(H+1)(g-d)} .
$$
This gives all three bounds in (2). The program also checks
the ceilings of $223+(H+1)(g-d)$ in (a) and $g-d<1/125$
in (b).
