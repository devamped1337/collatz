---
name: theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/_proof
desc: |
  Prefixes and integer tails parametrize shifts. Backward
  divisibility bounds the tail lengths and the grids of the
  step functions. Enumerating zero runs gives the polynomial.
  Two short tail counts give the four-thirds correction.
tags: []
sources: []
created: 2026-12-26T08:02:58Z
updated: 2026-12-26T09:14:18Z
---

# theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/_index|L15428]].

## Prefix and integer tail

Write $I=[-1/2,1/2)$, $r_i=A^i u_i$, $X_i=\lambda^i q-u_i$.
Reduction gives $r_{i+1}\equiv D r_i\pmod{A^i}$, so
$c_i=(r_{i+1}-D r_i)/A^i$ is integral. Also
$$
                 c_i=D X_i-A X_{i+1}.
$$
Once $D^i q$ is integral and $|\lambda^i q|<1/2$, we have $X_i=0$
thereafter. Telescoping from $X_0=q$ proves the finite expansion.

At $A=4,D=3$, the displacement $q-3^{-i}r_i$ is divisible by
$4^i$ in the rationals of odd denominator. While two starts have
the same parity their difference is multiplied by $1/2$ or $3/2$
according to that parity. Thus they agree for $2i$ steps and the
new difference is $3^J(q-3^{-i}r_i)/4^i$ with $J$ odd departures.
At $J=i$ this is $X_i$. For uniform input modulo $4^i$, translation
by a fixed odd-denominator rational permutes the classes. Each word
of $2i$ parities occurs once, since for a given parity the shortcut
maps its input classes bijectively onto the next classes modulo half
the modulus. Hence $J$ has mean $i$.

Return to general $A,D$. Allow a digit $c$ at $u\in I$ if
$L_c(u)=(Du+c)/A\in I$. The half-open choice gives exactly $A$
integers $c$, including zero. Any legal prefix of length $B$ from
zero and any integer $W$ give
$$
                 q=\frac1D\sum_{i<B}c_i\beta^i+\beta^B W .     \tag{1}
$$
Here $D^B q$ is integral. The successive states $u_j$ obtained
by $L_c$ have $A^j u_j$ integral. For $j\le B$,
$\lambda^j q-u_j$ belongs to $\mathbb Z[1/D]$ by splitting the sum
at $j$. Thus $A^j u_j$ represents $D^j q$ modulo $A^j$. At $B$
the difference is exactly $W$. Conversely if $D^Bq$ is integral
then $X_B=W$ is integral, and telescoping recovers (1). This is
a bijection.

For fixed $u=u_B$ the remaining states $v_i=u_{B+i}$ are obtained
by centering $\lambda^i(W+u)$ modulo one into $I$. For arbitrary
$u\in I$ define $f_r(u)$ to count the integers $W$ producing
exactly $r$ nonzero digits $A v_{i+1}-D v_i$ by that same rule.
The integer states $x_i=\lambda^i(W+u)-v_i$ are eventually zero.
In particular $f_0=1$, since a zero word gives $W=0$, which
works for every $u$.

## Finiteness, size and cut points

For an effective enumeration generate integer tails backwards from
$x=0$, omitting trailing zeros. A predecessor is $(Ax+c)/D$
when integral, with $|c|\le(A+D)/2<A$. The first reversed digit
must be nonzero for a nonempty tail. Once $x$ is nonzero, no
predecessor can vanish. A run of $j$ reversed zeros requires
$D^j\mid x$ by coprimality. Thus at each step there are finitely
many possible zero runs before the next mark, including a final
run before the word starts in forward order.

More precisely after $l$ reversed steps the state has size at most
$C_0\beta^l$ with $C_0=(A+D)/(2(A-D))+1$, by the geometric sum.
If the length so far is $l$, appending one reversed mark and then
any number of zeros costs at most
$1+\log_D C_0+(l+1)\log_D\beta$ further steps. Thus the length of
an $r$-mark tail is at most $h_r$, where
$$
 h_0=0,\qquad
 h_{r+1}=\left\lceil(\log_D A)(h_r+1)+\log_D C_0\right\rceil .
$$
In particular $h_r=O((\log_D A)^r)$, since $\log_D A>1$.
One can use integer comparisons of powers to compute the ceilings.

For each word intersect the conditions
$L_{c_{j-1}}\cdots L_{c_0}(u)\in I$ for all its prefixes.
Once it ends the states simply contract. Conversely a word that
passes has exactly the specified centered states, since at every
step the computed state plus its integer part is $\lambda^i(W+u)$.
The integer $W$ is the final reversed state and its digits at fixed
$u$ are unique. The affine state after $j$ steps is
$(D^j u+b_j)/A^j$ with $b_j$ integral. The endpoints thus lie in
$(2D^j)^{-1}\mathbb Z$. This proves $f_r$ is an effective finite
step function with cut points on the grid
$G_{h_r}=(2D^{h_r})^{-1}\mathbb Z$.

We also need a better count than the enumeration length gives.
By [[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_index|L15427]] at $\beta=A/D$ with $M=A>\beta$
choose the small fixed tolerance $\epsilon/2$ for its whole-line
cover. After a bounded number of consecutive zero digits a state
has magnitude below $\epsilon/2$. So $W+u$ has only $O(1+r)$
marks for the contracting orbit at zero targets. For fixed $u$
these points are one-separated. The cover gives
$$
                   \sup_{u\in I}\sum_{j\le r}f_j(u)
                         \le \exp(O(1+r)).                     \tag{2}
$$

## A polynomial with a starting bound

On step functions define
$$
 P_0 f(u)=f(\lambda u),\qquad
 P_1 f(u)=\sum_{c\ne0,\ L_c(u)\in I}f(L_c(u)),\qquad
 R(z)f=\sum_{j\ge0}z^j P_0^j f .
$$
If the cut points of $f$ lie on $G_h$, then $P_1 f$ has cut points
on $G_{h+1}$ by taking preimages, including those of the endpoints
of $I$. Likewise $P_0^j f$ uses $G_{h+j}$. For
$J(h)=1+\lfloor h\log_\beta D\rfloor$, and $j\ge J(h)$,
$\lambda^j I$ lies strictly between the grid neighbors of zero.
Consequently $P_0^j f$ has stabilized as a function, with the value
at zero and its two sides allowed to differ. Thus $(1-z)R(z)f$
is a polynomial of degree at most $J(h)$ and its coefficients use
$G_{h+J(h)}$.

Enumerating runs of zeros before, between and after the prefix marks
gives the formal identity
$$
 \sum_{B\ge0}N(B,K)z^B
    =\sum_{r=0}^K \left[R(z)(zP_1R(z))^{K-r}f_r\right]\!(0).
$$
For each term the denominator divides $(1-z)^{K-r+1}$. To bound
the numerator degree with that denominator, start with grid index
$h=h_r$. Each application of $R(z)$ increases the index and the
degree bound by $J(h)$, and each $zP_1$ increases both by one.
In particular the pair of operations updates the index to at most
$(\log_\beta A)h+2$. Since $\log_\beta A>1$, after the last $R(z)$
the degree is
$$
 O\big((1+h_r)(\log_\beta A)^{K-r}\big)
      =O\big(\max(\log_D A,\log_\beta A)^K\big).
$$
All constants here follow from geometric sums. Beyond this degree
every coefficient is a polynomial in $B$ by expanding the denominator.
For $r=0$ the contribution is exactly $(A-1)^K\binom BK$, since
$f_0=1$ and every marked position has $A-1$ choices. For $r\ge1$
the eventual degree is at most $K-r$. This proves the effective
polynomial assertion, including $K=0$.

## Varying the budget

There are $(A-1)^j\binom Bj$ prefixes with $j$ marks. At $j=K-r$
use (2) for the rest, with either exact or cumulative budget $r$.
For $1\le K=o(B)$ divide by the term $r=0$ and use
$$
 \binom B{K-r}/\binom BK\le (K/(B-K))^r .
$$
The terms $r\ge1$ sum to $O(K/B)$ by a geometric series.
For general $K$ use (2) and
$\sum_{j\le K}\binom Bj\le(eB/K)^K$ when $K\le B$ (evaluate
$(1+x)^B$ at $x=K/B$), and $2^B$ otherwise. These give the
claimed logarithmic upper bounds. When $B\ge2K$ use the $K$-mark
prefixes and $\binom BK\ge(B/K)^K$ for both lower bounds. For
$B<2K$ every positive integer up to $\beta^K/4$ has no marks at
or after $K$, since its contracted value then lies strictly inside
$I$. This gives the missing exponential lower bound.

## The first correction at four thirds

All digits have magnitude at most three. If an integer $W$ has
one mark at $i$, then $W=c_i4^i/3^{i+1}$ forces $i=0,c_i=\pm3$.
The two legal intervals give
$$
 f_1=\mathbf1_{[-1/2,-1/3)\,\cup\,[1/3,1/2)} .
$$
With two marks $i<j$ we need
$3^{j+1}\mid 3^{j-i}c_i+4^{j-i}c_j$.
Thus $c_j=\pm3$, then $j=i+1$ by reduction modulo nine, and
$3^{i+1}\mid c_i\pm4$. This forces $i=0$. For $c_1=3$ the state
$v_1=(3u+c_0)/4$ must be in $[-1/2,-1/3)$, so among $c_0=-1,2$
only $-1$ works. For $c_1=-3$, the state lies in $[1/3,1/2)$,
so among $c_0=1,-2$ only $1$ works. Hence
$$
 f_2=\mathbf1_{[-1/3,-1/9)\,\cup\,[1/9,1/3)} .
$$
In particular $f_1(0)=f_2(0)=0$. With one prefix mark the only
way to end in the support of $f_1$ is to use digit $-2$ in one
of the last two positions. This proves both exact small counts.

Choose a fixed large $H$ so that $H$ final zeros put $u_B$ inside
$(-1/9,1/9)$. With a uniformly chosen prefix of $K-2$ marks the
chance of any mark in the final $H$ positions is $O(K/B)$, since
positions form a uniform subset. Thus the two-mark tail contributes
$O((K/B)^3)$ to the ratio by the preceding binomial bound. The same
bound for all tails of at least three marks follows from (2).
Terms requiring more than $K$ marks are omitted.

For a uniform prefix of $K-1$ marks, at each marked position the
three legal nonzero digits are equiprobable given earlier choices.
Indeed the number of continuations is independent of the state.
Two or more marks among the last $H$ positions have probability
$O((K/B)^2)$ by counting pairs. With none of the last three positions
marked, $|u_B|\le(3/4)^3/2<1/3$. With just one mark among the final
$H$, lying in the final three, the state immediately before it is
arbitrarily close to zero for large fixed $H$. The three possible
magnitudes just after the mark are close to $1/4,1/4,1/2$, including
one choice of magnitude-two digit even at zero. One following zero
takes the last magnitude close to $3/8$, two take it close to $9/32$.
These strict separations from $1/3$ hold for one fixed $H$.
Thus only a magnitude-two digit in either of the final two positions
contributes, apart from the probability of multiple marks there or
elsewhere among the last $H$. The mean of $f_1(u_B)$ is therefore
$2(K-1)/(3B)+O((K/B)^2)$. Multiplication by
$$
 \frac{3^{K-1}\binom B{K-1}}{3^K\binom BK}
             =\frac K{3(B-K+1)}
$$
proves the expansion.
