---
name: theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/arithmetic
desc: |
  Bound the occupation of low heights by parity coding.
  Use two integrals of opposite signs to control rational
  approximations to the binary logarithm of three.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/arithmetic

***

The [energy proof](_proof.md) uses two estimates, one for
occupation of small sites and one for rotation by $\log_2 3$.
Here all sites are distinct even across different segments.

## Occupation of small sites

Let $a=H_2(\log_3 2)<19/20$ for binary entropy $H_2$. Indeed
$3^{6309}<2^{10000}$, and entropy is decreasing from $1/2$ to one.
The inequality $H_2(6309/10000)<19/20$ is an integer comparison.
For $k\ge1$ the parities of the first $k$ departures determine the
initial input modulo $2^k$. At the first differing binary digit,
the earlier parity bits agree and the iterated affine slope has odd
numerator, so that parity changes. In particular the starts in
$[1,2^k]$ have different length-$k$ words.

A path with $j$ odd steps from such a start has $k$th image less than
$2\cdot3^j$. The homogeneous part is at most $3^j$. Each odd step adds
$1/2$ multiplied by later slopes, giving total additive term at most
$\sum_{l<j}(3/2)^l/2=(3/2)^j-1$. Thus if $j\le(k-2)\log_3 2$ the
image is at most $2^{k-1}$. The other words number $O(2^{ak})$,
since at $p=\log_3 2$ each carries probability
$p^j(1-p)^{k-j}\gg2^{-ak}$ in a unit mass distribution.

For $N$ sites in at most $N^\sigma$ globally disjoint segments the
final $k$ dates of each may be lost. Other $k$th images are at
different dates with different values. Thus $A_k=\#\{x_i\le2^k\}$
satisfies $A_k\le A_{k-1}+kN^\sigma+O(2^{ak})$, whence
$A_k\ll2^{ak}+(k+1)^2N^\sigma$.

## A finite measure of irrationality

Write $D_m=\operatorname{lcm}(1,\ldots,m)$, $D_0=1$, and
$\psi(m)=\ln D_m$. In
$$
 F(m)=\ln(m!)-\ln(\lfloor m/2\rfloor!)
             -\ln(\lfloor m/3\rfloor!)
             -\ln(\lfloor m/5\rfloor!)
             +\ln(\lfloor m/30\rfloor!)
$$
the coefficient of $\ln p$ contributed by prime power $p^r$ is
$b(\lfloor m/p^r\rfloor)$ where
$b(j)=j-\lfloor j/2\rfloor-\lfloor j/3\rfloor-
\lfloor j/5\rfloor+\lfloor j/30\rfloor$. It is periodic with
period 30, nonnegative and one on the first five positive indices.
It follows that $\psi(m)\le F(m)+\psi(\lfloor m/6\rfloor)$.
The integral comparison for $\sum\ln l$ gives
$F(m)=cm+O(\ln(m+1))$ with
$c=(\ln2)/2+(\ln3)/3+(\ln5)/5-(\ln30)/30$.
Iteration gives $\psi(m)\le(6/5)cm+O(\ln^2(m+1))$.
As $2^{30}3^{20}5^{12}<30^2\cdot70000^5$, this implies
$D_{10n}\le70000^n$ for sufficiently large $n$.

Use $f(x)=(x-2)^6(x-3)^7(4-x)^4/x^7$. For odd positive $n$ let
$I_n,J_n$ be the integrals of $f(x)^n/x$ from 2 to 3 and from
3 to 4, respectively. They have opposite strict signs, $I_n<0<J_n$.
The log derivative of $|f|$ is
$6/(x-2)+7/(x-3)+4/(x-4)-7/x$, strictly decreasing on each open
interval since $7/x^2<7/(x-3)^2$. Its two zeros lie in the brackets
$[2.365,2.366]$ and $[3.670,3.671]$. Upper bounding each numerator
factor separately at a bracket endpoint and the denominator below
gives $\max |f|<1/560000$. Reversing these estimates on the first
bracket gives $|f|>1/600000$ throughout that bracket. Thus
$$
 |I_n|\ge600000^{-n}/4000,\qquad
 \max(|I_n|,|J_n|)\le560000^{-n}.
$$

Let $A_n$ be the constant Laurent coefficient of $f^n$.
Each numerator term contributing to the coefficient of $x^{-j}$
chooses $7n-j$ nonconstant linear factors. Relative to its constant
term, divisible by $2^{14n}3^{7n}$, it loses at most two factors of
two and one of three per choice. Hence that Laurent coefficient is
divisible by $12^j$, clearing denominators from evaluation at 2,3,4.
All nonzero exponents have magnitude at most $10n$, so integration
leaves
$$
 I_n=A_n\ln(3/2)+u_n/D_{10n},\qquad
 J_n=A_n\ln(4/3)+v_n/D_{10n}
$$
for integers $u_n,v_n$. Taking absolute coefficients of the linear
factors and evaluating at two gives
$|A_n|\le(4^6 5^7 6^4/2^7)^n=3240000000^n$.

For integers $p,q$, $q>0$, it suffices to treat
$3/2\le p/q\le5/3$ by $2^3<3^2$, $3^3<2^5$.
Set $a=2q-p$, $b=p-q$, both at least $q/3$, with $a+b=q$.
Take the first odd $n\ge\log_8(2q)$ large enough for the denominator
bound. Then $n=\log_8 q+O(1)$ and
$$
 a I_n-b J_n=A_n(q\ln3-p\ln2)+(a u_n-b v_n)/D_{10n}.
$$
Its absolute value lies between $q\,600000^{-n}/12000$ and
$q\,560000^{-n}\le1/(2D_{10n})$. If the rational numerator is
nonzero this forces $|A_n(q\ln3-p\ln2)|\ge1/(2D_{10n})$.
Otherwise apply the lower bound to this term. In either case
$A_n\ne0$. The exact inequalities
$3240000000\cdot70000<8^{16}$ and
$3240000000\cdot600000<8^{17}$ prove
$|q\log_2 3-p|\gg q^{-16}$.
