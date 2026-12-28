---
name: theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_proof
desc: |
  Apply Ford's count with the upper divisor endpoint at
  the square root of the original height. Enlarge the
  intervals only in upper bounds when removing pairs with
  a large common divisor.
tags: []
sources: []
created: 2026-12-26T12:08:24Z
updated: 2026-12-26T12:08:24Z
---

# theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_proof

***

We prove [[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_index|L15562]]
from the [[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|length criterion]]
and the divisor estimates specified on the card.

## 1. Divisor intervals

Write $H(x,y,z)$ for the number of positive integers up to $x$
with a divisor in $(y,z]$. Count an integer once regardless of
the number of such divisors. For any fixed $c>1$, $z=cy$, and
$x^{1/5}\le y\le\sqrt x$ we have, for large $x$,
$$
 H(x,y,z)-H(x-U,y,z)\asymp_c \frac{U}{R(x)}
 \qquad\left(\frac{x}{(\ln z)^{10}}\le U\le x\right).             \tag{3}
$$
Indeed $1/(c-1)\le y\le x/c$ eventually. In
[[../library/ford_2008_distribution_integers_divisor_given_interval/corollary_2|Ford's Corollary 2]]
the quantity $\min(y,x/y)+3=y+3$ gives $R(y+3)\asymp R(x)$.
Thus $H(x,y,z)\asymp_c x/R(x)$. Apply
[[../library/ford_2008_distribution_integers_divisor_given_interval/theorem_2|Ford's Theorem 2]]
to multiply this order by $U/x$, since $y$ is sufficiently
large, $y\le\sqrt x$, and $z\ge y+1$.

## 2. Necessity

For $M_B(n)\le C\sqrt n$, take a minimizing word. By necessity
in L15561 at multiplier one and $N=\sqrt n$, all sufficiently
large such $n$ have a divisor comparable with $\sqrt n$.
The constants can be fixed in terms of $B,C$, since otherwise
a sequence of exceptions with comparability factors tending
to infinity would contradict L15561.

Taking the smaller of this divisor and its complement, for
$X/2<n\le X$ we get a divisor in
$(\eta\sqrt X,\sqrt X]$ for a fixed $0<\eta<1$.
Use (3) with $x=X$, $y=\eta\sqrt X$, $c=1/\eta$, and $U=Z$.
Indeed $X/(\ln\sqrt X)^{10}=2^{10}X/(\ln X)^{10}$.
This proves (1). For the natural density conclusion sum (1)
over dyadic intervals with upper endpoints from $X$ down to
$\sqrt X$, where $R$ remains comparable with $R(X)$. The
remaining $O(\sqrt X)$ integers do not affect the limit.

If arbitrarily small fixed positive thresholds worked at
arbitrarily large lengths, some sequence would have both
$d_B=o(\sqrt n)$ and $\ln b=o(\sqrt n)$. This contradicts
$\ln b\gg_B n/(1+d_B)$ in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].

## 3. A lower count after removing large common divisors

Put $A=\ell(2\ell+4)$, the two-slot size of L15561. Set
$$
           x=X/A,\quad U=Z/A,\quad y=\sqrt x,\quad z=\sqrt X.
$$
Now $c=z/y=\sqrt A>1$ is fixed. The ratio $U/x=Z/X$
satisfies the lower threshold of (3) exactly at the shortest
allowed length of interval. Hence $\gg_A U/R(x)$ distinct
integers $m\in(x-U,x]$ have a factorization
$$
                           m=uv,\qquad y<u\le z.                  \tag{4}
$$
Both factors are comparable with $\sqrt m$ with constants
depending only on $A$, since $m>x/2$.

Discard any $m$ for which some pair in (4) has a common divisor
$d>D$, with a constant $D$ to be chosen. Then $m/d^2$ lies in
$((x-U)/d^2,x/d^2]$ and has a divisor in $(y/d,z/d]$. For
$d\le x^{1/4}$ put
$$
        x'=x/d^2,\qquad y'=y/d=\sqrt{x'},\qquad z'=z/d.
$$
We still have $z'/y'=\sqrt A$ and $x'\ge\sqrt x$, so
$R(x')\asymp R(x)$. Since $z'\ge X^{1/4}$,
$$
 \frac{x'}{(\ln z')^{10}}\le
        x'\frac{4^{10}}{(\ln X)^{10}}
                    \le 2^{10} U/d^2 .
$$
Thus (3) applies at the new scale if we enlarge the interval
to length $\min(x',2^{10}U/d^2)$ with the same upper endpoint.
This suffices for the upper bound on discarded integers.
For each such $d$ the number removed is $O_A(U/(d^2 R(x)))$.
For $d>x^{1/4}$ count all multiples of $d^2$ up to $x$.
The total cost of these two ranges is
$$
  O_A\left(\frac{U}{D R(x)}\right)+
  O\left(\sum_{d>x^{1/4}}\frac{x}{d^2}\right)
     = O_A\left(\frac{U}{D R(x)}\right)+o\left(\frac{U}{R(x)}\right),
$$
since $x^{3/4}=o(U/R(x))$ uniformly. Fix $D$ large enough
in terms of $A$ to retain $\gg_A U/R(x)$ integers.

For each retained $m$ take a pair in (4) and put $e=\gcd(u,v)$.
The two numbers $eu,ev$ divide $m$, have least common multiple
$m$, and are comparable with $\sqrt m$ since $e\le D$.
The two-slot construction of L15561 at $N=\sqrt m$ gives a
primitive word of length $Am$ with both costs $O_B(\sqrt{Am})$.
The constants are uniform since $A,D$ and the comparability
bounds depend only on $B$. The lengths $Am$ are distinct and
lie in $(X-Z,X]$. Taking $C_B$ sufficiently large and using
$U/R(x)\asymp_B Z/R(X)$ proves the lower bound.

## 4. Squarefree quotients

For (2) keep $x,U,y,z$ from Section 3. We have
$U\ge x/\ln y$ and $z\le x$ eventually. Since
$z-y=(\sqrt A-1)y$, the ratio of this difference to
$y^{1/5}\ln y$ tends to infinity. The first range of
[[../library/ford_2008_distribution_integers_divisor_given_interval/theorem_3|Ford's Theorem 3]]
therefore gives $\gg_A (U/x)H(x,y,z)\gg_A U/R(x)$ squarefree
$m$ with (4). Here $e=1$ automatically. The same construction
applies without the discard step.
