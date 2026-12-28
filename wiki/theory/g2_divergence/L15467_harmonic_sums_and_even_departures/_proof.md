---
name: theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_proof
desc: |
  The prefix minimizing a tilted count controls all its suffixes.
  An entropy tail and a summable estimate on the other starts
  compare both harmonic sums to the worst single trajectory.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_proof

***

## A finite estimate

Write $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
Among the first $n$ inputs let $J_n$ count odd ones, $E_n=n-J_n$
and $D_n=2J_n-n$. We keep every departure including repeats.
The affine multiplier after $j$ steps is $3^{J_j}2^{-j}$.
The first $j$ parity bits are constant on each class modulo
$2^j$, and lifting a start by $2^j$ adds $3^{J_j}$ at time
$j$. Thus induction gives every length-$j$ parity word once
in each complete period.

Use $G_n,B_n$ from the statement, the total and largest
endpoint sums of $e^{zD_n(x)}/x$ on $1\le x\le2^n$. Fix
$0\le c<1/2$, $\beta=1-2c$, $z>0$ and $K\ge c/\ln2$.
Write $Q_G,Q_B$ for the maxima of the two sums times
$e^{-\beta zn}$ over $0\le n\le N$. The normalized weight
before division by $x$ is
$$
 R_n(x)=\exp(2z(cn-E_n(x))).
$$
Put $M(K)=\max_{0\le n\le N,x\ge1}(cn-E_n(x)-K\ln x)$.
The term $(0,1)$ gives zero and $x>2^n$ gives at most zero,
so we may impose $x\le2^n$. Let $h(p)=-p\ln p-(1-p)\ln(1-p)$
with $0\ln0=0$, and $H_2=h/\ln2$. Assume
$$
 2Kz<1-H_2(r),\qquad
 r=\min\left(1-c,\frac{\ln2+2z(1-c)}{\ln3+2z}\right).
 \tag{1}
$$
Then $1/(2z)>K$ and a largest single term gives
$$
                  2z M(1/(2z))\le\ln Q_B\le\ln Q_G.
$$

We first show $e^{-\beta z}\cosh z<1$. This holds directly
at $c=0$. Otherwise set $u=\tfrac12\ln((1-c)/c)>0$.
Since $1/2<r\le1-c$,
$$
 \beta u-\ln\cosh u=\ln2-h(c)>2cz.
$$
For $z\le u$ use concavity of $\beta z-\ln\cosh z$ and
its value zero at zero. For $z>u$ use the increase of
$z-\ln\cosh z$.

Choose $1/2<\rho'<\rho<r$ with $1-H_2(\rho')>2Kz$. Put
$$
 b=\max(0,\rho\ln3-\ln2),\qquad a=2z(1-c-\rho)-b>0.
$$
Split $[1,2^n)$ into $I_j=[2^j,2^{j+1})$ for $0\le j<n$.
The point $2^n$ costs at most one. On $I_j$, the starts
with $J_j(x)>\rho'j$ number at most $2^{jH_2(\rho')}$ by
the parity period and the fair binomial tail. Indeed each
such word has probability at least $2^{-jH_2(\rho')}$ at
bias $\rho'$. Since $R_n(x)\le e^{2zM(K)}x^{2Kz}$, their
contribution is at most
$$
  2^{2Kz}e^{2zM(K)}\,2^{-j(1-H_2(\rho')-2Kz)}.
 \tag{2}
$$

For a remaining start with $j\ge1$ choose $t$ minimizing
$J_i(x)-\rho i$ over $0\le i\le j$. Comparing with $j$
and with each $t-i$ gives
$$
 t\ge(1-\rho'/\rho)j,\qquad
 J_t(x)-J_{t-i}(x)\le\rho i\quad(0\le i\le t).
$$
Set $k=J_t(x)$, $w=3^k2^{-t}$, $y=T^tx$. Then
$$
 w\le e^{bt},\qquad y=wx+U,\qquad
 0\le U\le t e^{bt}/3,\qquad y\le 3\cdot2^j w.
$$
In fact $U$ is one third the sum of suffix multipliers
beginning at odd inputs. At length $i$ each multiplier
is bounded by $e^{bi}$. Also $U\le(3/2)^k-1\le3^k$ by
moving the odd inputs to the end, and $t\le j$.

At fixed $j,t,k,y$ the possible starts lie in an interval
of length $t e^{bt}/(3w)$. Using $1/x\le3w/y$ gives
$$
 \sum_x R_t(x)/x\ll (t+1)e^{-at}/y.
 \tag{3}
$$
Multiply by $R_{n-t}(y)$. Summing $R_{n-t}(y)/y$ through
$2^{n-t}$ costs at most $Q_G$. Above it, each dyadic
interval consists of complete periods and costs at most
$(e^{-\beta z}\cosh z)^{n-t}\le1$. There are $O(1+j)$
intervals through $3\cdot 2^j w$ as $w\le(3/2)^t$.
Even extending the last interval to its full length and
summing over $t,k$, (3) costs at most
$$
 C(1+j)^4 e^{-a(1-\rho'/\rho)j}(Q_G+1).
$$
Choose a fixed $j_0$ so the coefficients of $Q_G$ for
$j\ge j_0$ sum to less than $1/2$. Use the bound
$e^{2zM(K)}x^{2Kz}$ directly on the first $j_0$ intervals.
Sum (2), take the maximum over $n\le N$ and absorb $Q_G/2$.
Since $M(K)\ge0$, this proves
$$
 \ln Q_G\le2z M(K)+O_{c,K,z}(1).
$$

## The uniform even proportion

Call $c$ admissible when $E_n(x)\ge cn-K\ln(2x)$ for
some $K$ and all $n,x$. Then $K\ge c/\ln2$ by taking
$x=2^n-1$, whose first $n$ inputs are odd since an odd
step multiplies $x+1$ by $3/2$. Now $M(K)\le K\ln2$.
For $c<1/2$, (1) holds at all sufficiently small positive
$z$ since $r$ stays bounded above $1/2$. Thus admissibility
bounds both normalized sums. Conversely if $Q_B$ stays
bounded in $N$ at any $z>0$, bound the individual terms
on $x\le2^n$, then increase the coefficient of $\ln(2x)$
to cover $x>2^n$. This proves admissibility.

The supremum $c_*$ is nonnegative and at most $1/2$ by
the cycle through one. At $c=1/2$, the total normalized
sum is unbounded at every $z>0$ since $G_n\ge(\cosh z)^n$
by the parity period and $1/x\ge 2^{-n}$. We make no
endpoint criterion for $B$ at this value.

At $z=0$ the two upper exponential rates vanish since
$1\le B_n(0)\le G_n(0)\le1+n\ln2$. For every admissible
$c<1/2$ the upper rate for $G$ at small $z>0$ is at most
$(1-2c)z$. Let $c$ increase to $c_*$, using $c=0$ if
$c_*=0$. Conversely failure at every $c>c_*$ gives a
sequence $n\to\infty$ and $\ln(2x)=o(n)$ with
$D_n(x)/n\to1-2c_*$. Indeed take $c\downarrow c_*$
with $K\to\infty$ in the failed bounds. For the opposite
inequality along that sequence use every admissible
$c<c_*$ or $D_n\le n$ at $c_*=0$. These individual terms
give the rate lower bound $(1-2c_*)z$ even for $B$.
This proves both right derivatives.

If $m$ is the least positive integer never visiting one,
all its sites are at least $m$. As
$$
 m\le T^n m\le m 2^{-n}(3+1/m)^{J_n(m)},
$$
its term proves the claimed estimate for every $2^n\ge m$.
It covers eventual entry into another cycle as well as escape.

The [cover argument](covers.md) proves the quantitative
bounds on separated dates and the loss below $zn$.
