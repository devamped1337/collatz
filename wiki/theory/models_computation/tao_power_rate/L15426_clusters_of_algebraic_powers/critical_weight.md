---
name: theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/critical_weight
desc: |
  At equal contracting weights many independent contacts share
  a short quadratic factor. A differential equation for its
  discriminant bounds the height needed to cover all cuts in
  a sparse window.
tags: []
sources: []
created: 2026-12-26T07:57:13Z
updated: 2026-12-26T07:57:13Z
---

# theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/critical_weight

***

Assume $M=\beta^2$, so $\rho=\theta=1/2$. We prove (5) of the
[main proof](_proof.md), using its Sections 1–3. In particular
$s=dm+r$, $0\le r<m$, $n=Am$, $x=q^d$ and $n\ln s=o(d)$.
Under (1) the polynomial $S$ has at most $e$ terms and
$h(S)\ll d/J+\ln s$. At $v_0$ we have
$|S(x)-y|\asymp|y|\asymp\beta^s$. The goal is an element $z\in K$
with
$$
 h(z)\le C_0s,\qquad |z-\mathcal E|\le\exp(-As\ln\beta/2),
 \qquad (1+e)h(z)\gg_A s .                                    \tag{1}
$$
Only the first constant $C_0$ must be independent of large $A$.
Take $A$ sufficiently large, then all required height ratios
sufficiently small, then $J$ sufficiently large, then $s/(1+w)$
sufficiently large.

## A shared quadratic

Choose a fixed large $D_0$ depending only on the initial data.
Use $A>10D_0$, and put $l=\lfloor n/2-D_0m\rfloor$. The
$n$ contact equations on bidegrees $(l,2)$ have $b_*=3(l+1)$
unknowns and joint height $O(d/J+\ln s)$. For any fixed small
$\epsilon'>0$ there are at least
$$
                         b_*-n-m                               \tag{2}
$$
independent solutions over $K$ of height $\le\epsilon'd$.
Indeed take $f=[K:\mathbb Q]$ and use the integral basis count of
the main proof with $\ln U_0=\epsilon'd/(2f)+O(1)$. There are at most
$(U_0\exp(O(d/J+\ln s)))^{fn}$ outputs. Subtract one element of the
largest fibre from all its elements. By increasing $J$ this gives
at least $U_0^{f(b_*-n-m/2)}$ distinct solutions of the required
height, since $n/m=A$ is fixed. In a subspace of dimension $p$ there
are at most $(2U_0)^{fp}$ such differences by projecting onto $p$
independent coordinates. Since $m$ grows and $\ln U_0\to\infty$,
this proves (2).

All these solutions vanish at $(x,y)$. Otherwise (4) of the main
proof gives
$$
 0\le -dnH/2+ldH+O(s+\epsilon'd+d/J+\ln s),
$$
impossible by the choice of $D_0$. The coefficient on $s$ is
independent of $A$. Take an irreducible factor $P$ of a nonzero
solution vanishing there. Normalize it to have one coefficient one.
It has height at most $\epsilon'd+O(n)$, and by the main proof
it has positive $Y$-degree and contact. It cannot be linear.
In that case $P=(Y-S)K_1(X)+X^n B_1(X)$, with $K_1(0)\ne0$ by
primitivity. Evaluation at $v_0$ gives
$$
 \ln|K_1(x)|\le-dn\ln\beta+O(\epsilon'd+d/J+\ln s).
$$
But the constant term dominates and has log magnitude at least
$-O(\epsilon'd+d/J+\ln s)$ by the product formula.

So $P$ is quadratic. Every solution counted in (2) is divisible
by $P$. Otherwise the resultant in $Y$ is a nonzero polynomial
of degree $O(n)$ and height $O(\epsilon'd+n+\ln s)$ vanishing
at $x$, contradicting Section 1 of the main proof. Here the
determinant has size at most four and $\epsilon'$ is small enough.
Multiples of $P$ in these bidegrees have dimension at most
$l-\deg_X P+1$, since the multiplier depends only on $X$. Therefore
$$
 P=aY^2+bY+c,\qquad
 \deg_X P\le n-2l+m\le C_1m,\qquad h(P)\le\epsilon d,           \tag{3}
$$
where $C_1=2D_0+3$ is independent of $A$, and we can make
$\epsilon$ arbitrarily small by the preceding choices.

At $v_0$, each nonzero coefficient polynomial $P_i$ of $Y^i$
has its first term dominant at $x$. Consequently
$$
 \ln|P_i(x)y^i|=
 (im-\operatorname{ord}_X P_i)d\ln\beta+O(\epsilon d+m+\ln s).
$$
The largest integer $im-\operatorname{ord}_X P_i$ must occur
at least twice since $P(x,y)=0$. Thus $a(0)=0$.
Contact and primitivity then require $b(0)\ne0$. Comparing the
linear and quadratic terms now forces $a=X^m a_0$ with
$a_0(0)\ne0$.

## An approximation and a height lower bound

The second root $y'=-b(x)/a(x)-y$ lies in $K$. Put
$$
 z=q^s(y'-y)=-q^r b(x)/a_0(x)+2\sum_{j<s} b_jq^j .             \tag{4}
$$
Direct evaluation in (3) gives $h(z)\le C_0s$ independently of
$A$, since $C_1mdH\le C_1sH$. By contact,
$$
 \ln|P(x,S(x))|\le-dn\ln\beta+O(\epsilon d+d/J+\ln s)
$$
at $v_0$. Factor the left argument as
$a(x)(S(x)-y)(S(x)-y')$. The first two factors together have log
magnitude at least $-O(\epsilon d+m+\ln s)$ by first-term dominance
and $s=dm+r$. Since $q^s(S(x)-y)$ is the partial sum for
$\mathcal E$ through date $(1+A)s-1$, its geometric tail and
$dn=A(s-r)$ give the approximation in (1).

Define
$$
 R=\frac{b^2-4ac}{a_0^2}=\frac UV,\qquad
 t=\max(\deg U,\deg V)
$$
in lowest terms. Irreducibility over $K(X)$ makes $R$ nonsquare.
Since $R(0)=b(0)^2/a_0(0)^2$ is a nonzero square, $t\ge1$. Also
$R(x)=q^{-2r}z^2$. Normalize $U,V$ together by making one nonzero
coefficient one. Their joint height is $O(\epsilon d+m)$ by taking
the primitive linear factor in $Y$ of $b^2-4ac-Y a_0^2$.
Below use $B=O_A(\epsilon d+d/J+m+\ln s)$ as an upper bound
for small joint heights. Its ratio to $d$ can be made arbitrarily
small. All such bounds use only a fixed number of polynomial
operations and reductions in degrees $O_A(m)$, with the same
factor estimate for reduced pairs and monic factors. Differentiation
costs $O_A(\ln s)$ at infinity.

The height of the rational map gives
$$
 2h(z)+2rH\ge h(R(x))\ge tdH-O(t(B+\ln(t+1))).                \tag{5}
$$
Indeed homogenize $U,V$ to degree $t$. They have no common zero,
including at infinity. The map $(F,G)\mapsto FU+GV$ on pairs
of binary forms of degree $t-1$ is an isomorphism onto forms
of degree $2t-1$ by coprimality and dimensions. Its adjugate
represents its determinant times each pure power of degree $2t-1$.
At $(x,1)$ take the larger of these powers in each absolute value.
The coefficients of the adjugate cost at most $2t-1$ powers of
the coefficient maximum and a factorial at infinity. The multiplier
forms cost a further $(t-1)\max(0,\ell_v(x))$ in local logs, plus
$O(\ln(t+1))$ at infinity. Sum and cancel the determinant by the
product formula to get (5). In particular,
$$
                            h(z)\gg td.                        \tag{6}
$$

## A denominator controlled by contact

Let $w_0=b/a_0$ and
$$
 \mathcal D f=2UV f'-(U'V-UV')f .
$$
Completing the square in $P(X,S)$ and using $a_0(0)\ne0$ gives
$$
 (2X^mS+w_0)^2\equiv R\pmod{X^{n+m}},\qquad
 \mathcal D(2X^mS+w_0)\equiv0\pmod{X^{n+m-1}}.                \tag{7}
$$
For the second congruence differentiate the first and use that
$R$ and $2X^mS+w_0$ are units at zero.

Write $\mathcal D w_0=P_1/Q_1$ in lowest terms with $Q_1$ monic,
$p=\deg Q_1$. This function is nonzero, since otherwise $w_0^2/R$
would be constant, equal to one at zero. There is no pole at zero.
By the derivative formula and (3), both degrees are bounded by
$C_2 m$ with $C_2$ independent of $A$ (one can take $6C_1$).
We show for every monic divisor $D_2$ of $Q_1$ that
$$
            h(D_2)\ll p\left(1+\frac{B+\ln s}{n}\right).       \tag{8}
$$

For $p=0$ this holds immediately. Put $T=-\mathcal D(2X^m S)$,
$k=n+m-1$. By (7), $P_1=Q_1T+X^k E_1$, with $T,E_1$ of small
joint height. In each local algebraic closure take the $p$ roots
$\alpha$ of $Q_1$ with multiplicity, extending the given absolute
value. At $|\alpha|_v<1$ evaluate $P_1(\alpha)=\alpha^k E_1(\alpha)$.
At $|\alpha|_v\ge1$ evaluate $P_1$ directly. The product of all
$P_1(\alpha)$ is a nonzero resultant since $Q_1$ is monic. Write
$L_\pm=\sum_v\sum_\alpha\max(0,\pm\ell_v(\alpha))$.
Summing the local estimates gives
$$
                 0\le-kL_-+(\deg P_1)L_++O(p(B+\ln s)).
$$
We have $L_-=L_+$ by the product formula on $Q_1(0)\ne0$.
Take $A$ large enough that $k-\deg P_1\ge n/2$. Expanding any
monic divisor using its roots bounds its height by $L_++O_K(p)$,
which proves (8).

Write $w_0=W/D_1$ in lowest terms with $D_1$ monic. Take
$D_2=\gcd(D_1,Q_1)$ monic, $D_3=D_1/D_2$ and $p_2=\deg D_2$.
Then
$$
              \deg D_3\le3t,\qquad p\le2p_2+6t .              \tag{9}
$$
Indeed at any pole of $w_0$ of order $l_0$ use
$$
 \mathcal D w_0=UVw_0(2w_0'/w_0-R'/R).
$$
Unless $-2l_0=\operatorname{ord}_\alpha R$, the parenthesis has a
simple pole and at most $\operatorname{ord}_\alpha(UV)$ units of
pole order are lost. In the exceptional case
$2l_0\le\operatorname{ord}_\alpha V$. Sum over the poles. Also
$Q_1$ divides $D_1^2$, proving (9).

We claim $p_2\ll h(z)/d$. For $p_2>0$, (4) gives
$$
 \sum_{|q|_v\le1}\max(0,\ell_v(W(x)/D_2(x)))
       \le h(z)+O(B+m+\ln s).                                 \tag{10}
$$
In fact $W(x)/D_2(x)=w_0(x)D_3(x)$ and $D_3(x)$ costs at most
$B+O(\ln s)$ on these places. The initial sum in (4) costs only
$O(\ln s)$ there, and $q^{-r}$ at most $mH$.

By the product formula on $D_2(x)$ the left side of (10) equals
$$
 \sum_{|q|_v>1}\ell_v(D_2(x))+
 \sum_{|q|_v\le1}\max(\ell_v(W(x)),\ell_v(D_2(x))).
$$
At expanding places the leading term of the monic polynomial dominates
since $h(D_2)\le B$ and $B/d$ is small. The first sum is at least
$p_2dH-O_K(1)$. For $b_0=\deg W$ the second sum is at least
$$
                 -O(b_0 h(D_2)+p_2 h(W)+m\ln s).
$$
Indeed the Sylvester adjugate for $D_2,W$ expresses their nonzero
resultant by a polynomial combination. Its minors use at most
$b_0$ rows of coefficients from $D_2$ and $p_2$ from $W$.
Evaluate that combination at $x$ where $|q|_v\le1$. Elsewhere
bound the resultant directly by the determinant. Summing cancels
the resultant and factorial and evaluation losses cost $O_K(m\ln s)$.
For constant $W$ one can instead sum the logs of $W$ directly.

Now $b_0\ll m\le n$. Using (8)–(10) gives
$$
 p_2 dH\le h(z)+O\big(B+m\ln s+(p_2+t)(B+m+\ln s)\big).
$$
Since $m\ln s=o(d)$, choose $B/d$ small, absorb the $p_2$ cost
and use (6) for $t$. This proves the claim. Hence by (6) and (9)
$$
                           p+t\ll h(z)/d .                     \tag{11}
$$

## A gap forces a square

Multiply the second congruence of (7) by $Q_1$ to obtain
$$
          P_1+Q_1\mathcal D(2X^mS)\equiv0\pmod{X^{n+m-1}} .
$$
Each monomial $X^l$ of $S$ contributes only at exponents in
$[m+l-1,m+l-1+p+2t]$. Take an integer cut between
$m+\lceil n/2\rceil$ and $m+\lfloor3n/4\rfloor$, strictly above
$\deg P_1$ by the initial choice of $A$. If the cut avoids every
such interval, keep only terms of $S$ whose intervals lie below
it, forming $S_0$. All coefficients below the cut vanish by the
congruence. Thus $P_1+Q_1\mathcal D(2X^mS_0)=0$ identically.
In characteristic zero $(2X^mS_0+w_0)^2/R$ would be constant,
equal to one at zero, contrary to nonsquareness.

Every cut is covered. Hence $e(1+p+2t)\gg n$. By (6) and (11)
we obtain $(1+e)h(z)\gg nd\gg_A s$. This completes (1).
