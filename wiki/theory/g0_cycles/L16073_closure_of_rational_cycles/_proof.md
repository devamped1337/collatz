---
name: theory/g0_cycles/L16073_closure_of_rational_cycles/_proof
desc: |
  Build the end of the word backwards from the target. Short
  pairs adjust the intercept without changing the slope and
  a unique longest odd run forces least period.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16073_closure_of_rational_cycles/_proof

***

We prove [L16073](_index.md) by composing the two branches
in the order of the departure parities. All arguments below
are elementary.

## 1. Words and periodic points

For a bit word $w$ of length $N$ and weight $K$ write
$A_w(t)=\lambda_w t+c_w$, with $\lambda_w=3^K/2^N$.
For concatenation $ab$ we have $A_{ab}=A_b\circ A_a$.
In particular $2^N c_w$ is an integer.

Two points of $\mathbb Z_2$ have the same first $n$
departure bits exactly when they agree modulo $2^n$.
Indeed, after one common bit the difference is multiplied
by an odd number and divided by two. Induction proves the
assertion in both directions. Thus all $2^n$ words occur.
For $N,K>0$ the point
$$
 x_w=\frac{2^N c_w}{2^N-3^K}
$$
has denominator prime to six. It satisfies
$3^K x_w+2^N c_w\equiv0\bmod 2^N$, the same congruence as
every point realizing $w$. Since $3^K$ is odd, $x_w$ realizes
$w$ and returns after $N$ steps. A shorter least period would
divide $N$ and make $w$ a proper power.

At an odd $u$, $T(u)+1=3(u+1)/2$. Thus $v_2(u+1)$ counts
the ones from that site up to the first zero, possibly
infinitely many. Inequality (1) of the card can be checked
at the start of each finite run, since the real coordinate
increases during ones and the remaining run length decreases.

## 2. Three parts of the word

**The final $3$-adic condition.** Make a suffix $s$ by
undoing $m$ blocks of the form $10^{g-1}$ from right to
left. For the current unit $v$, choose $2\le g\le5$ with
$2^g v\equiv1\bmod3$ and $2^g v\not\equiv1\bmod9$.
Initially take any unit lift of the required residue.
Parity fixes two candidate exponents differing by two.
Their values differ by a factor of four, so they cannot
both give one modulo nine. Replace $v$ by $(2^g v-1)/3$,
again a unit. As the forward block maps $y$ to
$(3y+1)/2^g$, it gains one power of three in precision.
Thus $A_s$ sends all of $\mathbb Z_3$ to the prescribed
class modulo $3^m$. Undoing each block on the reals from
$y\ge1$ gives intermediate doublings and then
$(2^g y-1)/3\ge y$. In particular $y_1=A_s^{-1}(r)\ge r$,
and all sites on this real segment are at least $r$.

**The real endpoint.** From $z_0=y_1$ make $j$ reverse
steps, each undoing one of two blocks, by the rule
$$
 z_{i+1}=
 \begin{cases}
 (8z_i-5)/9 & z_i\ge(9X+5)/8 \quad(110),\\
 (4z_i-1)/3 & z_i<(9X+5)/8 \quad(10).
 \end{cases}
$$
Call the word in forward order $U_j$. Both rules preserve
$z\ge X$, and the intermediate forward odd steps increase
the real value. Hence the whole segment from $z_j$ to $y_1$
stays above or at $X$. The first rule decreases $z$ by
at least $5/9$, while the second gives a value less than
$(3X+1)/2$. Thus $z_j<3X+1$ eventually, and every $z_j$
is at most $H=\max(y_1,3X+1)$.

We have $\lambda_{U_j}\to0$. Indeed each forward block has
the form $y\mapsto \lambda y+c$ with $c/\lambda\ge1/3$.
At block entries $y\le H$, its output is at least
$\lambda y(1+1/(3H))$. Multiplication gives
$y_1\ge \lambda_{U_j}X(1+1/(3H))^j$.

**The intercept modulo $M$.** Let $W$ consist of $M-1$
pairs, each $10$ or $01$. Its slope is fixed. The two
pair maps have slope $3/4$ and intercepts $1/4,1/2$.
Changing any one pair from the former to the latter adds
$4^{-1}(3/4)^i$ to $c_W$ if $i$ pairs follow. Each such
increment generates the additive group modulo $M$. Starting
with all pairs $10$, allow the changes one at a time.
At each step the attainable set is united with its translate
by a generator, so it grows by at least one until full.
This supplies every residue with one length and weight.
For $M=1$ the empty word suffices.

## 3. The joining word

Let $p$ be the first $n$ parities of $u$. We use
$$
 w=p\,(110)^a\,1^b0\,1^h0^l\,W\,U_j\,s,\qquad
 0\le h<J,\quad 1\le l\le L .
$$
Choose $b>\max(n+2,J,4)$ arbitrarily large. The run of
$b$ ones is isolated by zeros for $a\ge1$. A run in $p$
may extend by at most two ones into the first $110$.
All runs in $W$ have length at most two and the last can
extend by at most two into $U_j$. Both $U_j$ for $j\ge1$
and $s$ end in zero. Hence the cyclic word has precisely
one longest run, which gives least period by Section 1.

Reading from $r$ reaches $r_n\ge X$ after $p$. Each $110$
maps $y$ to $(9y+5)/8>y$ and never dips below its input.
Choose $a\ge1$ large enough that from the entrance to
$1^b$ through the end of $W$ every real value exceeds
$\max(3X+1,2^b)$, uniformly in $h,l,W$. This is possible
since the entrance tends to infinity and there are only
finitely many continuations to this point, each with
positive slopes. Write $y_0$ for the value at the end of $W$.

In the $E_X$ case the prefix ends in zero if nonempty, so
its odd runs are unchanged. The climbing blocks have runs
of length two, allowed at $X\ge3$. From the start of the
longest run to the end of $W$ the bound $2^b$ covers every
run, including one across the join to $U_j$. Inside $U_j$
and $s$ at most two ones remain at any position.

## 4. Closing and choosing the classes

For all large $j$, uniformly over the finitely many
$h,l,W$, we have $y_0>z_j$ and
$$
 \lambda_w<1,\qquad
 0<x_w-r=\frac{A_w(r)-r}{1-\lambda_w}
         =\frac{\lambda_s\lambda_{U_j}(y_0-z_j)}
                {1-\lambda_w}<\epsilon .
$$
Indeed $\lambda_{U_j}\to0$ and the other slopes and $y_0$
are bounded independently of $j$. We can also make the
difference smaller than $\lfloor r\rfloor+1-r$, ensuring
nonintegrality. Fix such a $j$. Choose $h$ to give the
weight class modulo $J$, then $l$ for the length class
modulo $L$. In $c_w$ the coefficient of $c_W$ is
$\lambda_s\lambda_{U_j}$, a unit modulo $M$, with every
other contribution fixed. Choose $W$ for the required
intercept.

The real path from $r$ over $U_j s$ dominates the one
from $z_j$, since $y_0>z_j$. The real path from $x_w$
in turn dominates the one from $r$ on every prefix of
$w$. This proves the floor and, where required, (1)
throughout the cycle. The prefix gives the congruence
at two. The starting point of the suffix is $3$-integral
since $x_w$ is and the branches preserve that property.
The suffix gives the congruence at three. This proves (a).

## 5. The closure

Both $D_X$ and $E_X$ are closed. At every fixed time
the branches depend on finitely many initial bits and
the real value is continuous there. Failure of (1) is
witnessed by some finite $t$ with $2^t\mid u_i+1$ in
$\mathbb Z_2$ and $r_i+1<2^t$. A positive cycle must have
an odd step, so its denominator is prime to three by
Section 1. After an odd step the value is a unit modulo
three and both branches preserve this property. This
proves one inclusion.

For the other, fix any target in the displayed product.
In the $E_X$ case there are infinitely many zero bits,
since an infinite tail of ones would violate (1).
Thus (a) applies to arbitrarily long prefixes in both
cases. It remains to realize the desired residues
$a_p\bmod p^{t_p}$ with $t_p\ge1$ at $p\in F$ while
retaining divisibility by $d$.

Choose positive $\nu,\kappa$ with
$2^\nu\equiv3^\kappa\equiv1\bmod d$ by finiteness of
the group of units, using $\nu=\kappa=1$ when $d=1$.
Set
$$
 e_p=v_p(2^\nu-3^\kappa),\qquad
 M=\prod_{p\in F}p^{t_p+e_p}.
$$
Choose $L,J$ with $2^L\equiv3^J\equiv1\bmod M$.
Take $a$ satisfying all the desired local residues and
use (a) with the classes of $\nu,\kappa$ and
$c_*=(1-3^\kappa/2^\nu)a\bmod M$. Then
$v_p(2^N-3^K)=e_p\ge v_p(d)$ and
$$
 (1-3^K/2^N)(x_w-a)=c_w-(1-3^K/2^N)a
                   \equiv0\pmod {p^{t_p+e_p}}.
$$
Consequently $v_p(x_w-a)\ge t_p$ for every $p\in F$.
This also gives the required integrality. All precisions
can increase together, proving (b).
