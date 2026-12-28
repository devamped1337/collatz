---
name: theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/_proof
desc: |
  Extract the exponents divisible by eight. An element of
  order seven modulo eight gives equality in the order bound.
  Use this to classify finite root sets and then follow the
  powers of t+1 under iteration.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/_proof

***

We prove [L16140](_index.md) directly over $k=\mathbb F_2$
and its algebraic closure. Use $R,D,G$ as on the card. All
coefficient extractions below are linear over the current
coefficient field.

## 1. Local orders

Let $C$ send $t^{8i}$ to $t^i$ for every integer $i$ and
annihilate the other monomials. On applying $C$ to
$G(t)t^{9s}$, the only term retained, if any, has
$d\equiv s\pmod8$. Consequently
$$
 U_D F=C\big(G(t)F(t^9)\big),\qquad
 U_D\big(A(t^8)F\big)=A(t^9)U_D F .                         \tag{1}
$$
The second identity uses $C(B(t^8)H)=B(t)C(H)$. Multiplying
the argument of $U_D$ by $t^{-h}$ and its value by $t^h$
replaces $D$ by $D+h$, by the same monomial formula.

For $b\ne0$ in $\bar k$ there is exactly one eighth root
$\gamma$, since the eighth power is an iterate of Frobenius.
Each Laurent polynomial has a unique expression
$$
 H=\sum_{j=0}^7(t-\gamma)^j H_j(t^8).
$$
Indeed $1,t,\ldots,t^7$ form a basis over the Laurent
polynomials in $t^8$ and this change of basis is triangular
with diagonal one. Since $t^8-b=(t-\gamma)^8$,
$$
 \operatorname{ord}_\gamma H
    =\min_{0\le j\le7}\big(j+8\operatorname{ord}_b H_j\big),
 \qquad CH=\sum_{j=0}^7\gamma^j H_j(t).
$$
Finite orders in the first minimum have distinct residues.
In the second formula the constant term of $(t-\gamma)^j$
is $\gamma^j$ and is the only power retained.

Thus $\operatorname{ord}_b CH\ge
\lfloor\operatorname{ord}_\gamma H/8\rfloor$ for nonzero $H$.
If $\operatorname{ord}_\gamma H=8q+7$, the term $j=7$ in
$CH$ has order $q$ and all others have larger order. This
gives equality.

Now $\operatorname{ord}_\gamma F(t^9)=
\operatorname{ord}_{\gamma^9} F$ since the derivative of
$t^9$ at $\gamma$ is $\gamma^8\ne0$. Let
$e=\operatorname{ord}_{\gamma^9}Q$ and write
$e+m_b=8q+r$, $0\le r<8$. All $F\in(Q)$ give order at least
$q$ after (1). Taking
$$
                 F(t)=Q(t)(t-\gamma^9)^{7-r}
$$
makes $G(t)F(t^9)$ have order exactly $8q+7$.
This proves the minimum formula in (a).

For the bound on $m_b$ write $t=\gamma(1+v)$ and reduce
modulo $v^8$. Since $(1+v)^8=1$ there,
$$
 G(\gamma(1+v))=\sum_{d\in D}\gamma^{-d}(1+v)^{j_d}
                         \pmod{v^8},\qquad j_d=(-d)\bmod8.
$$
The powers $(1+v)^j$, $0\le j<8$, are a basis and the
$j_d$ are distinct. The displayed residue cannot vanish.
It has order seven precisely when it is a nonzero multiple
of $v^7=\sum_{j=0}^7(1+v)^j$, by the geometric sum identity
in characteristic two. This is exactly the eight-digit
condition in (a).

## 2. Ideals and finite quotients

The Laurent ring is the localization of the polynomial
ring obtained by inverting $t$. Its nonzero ideals have the
indicated normalized generators by polynomial division.
Stability over $k$ is equivalent to stability after scalar
extension. The forward direction follows by linearity on
multiples of $Q$ by Laurent monomials. Conversely divisibility
by the normalized $Q$ descends by polynomial division after
clearing powers of $t$.

For each nonzero $b$ write $e_b=\operatorname{ord}_b Q$.
Over $\bar k$ membership in $(Q)$ amounts to the required
orders at its roots $Z$. By (a), stability is equivalent to
$$
          e_{\phi(b)}\ge8e_b-m_b\ge8e_b-7
               \qquad (b\in Z),                               \tag{2}
$$
where the first inequality is the condition. In particular
$\phi(Z)\subseteq Z$. Any $e_b>1$ would increase strictly
at every step, impossible in the finite set $Z$. Now
$e_b=1$ forces $m_b=7$ by (2). Conversely these conditions
imply (2), proving the Laurent classification.

Suppose $\max D\le7$. If $s\ge0$ matches $d$, then
$s-d$ is a multiple of eight greater than $-8$. Thus
$(9s-d)/8=s+(s-d)/8\ge s$, with equality exactly for
$s=d$. This proves stability of every $(t^c)$ in $k[t]$.
If $(t^cQ)$ is stable there, multiply any Laurent multiple
of $Q$ by $t^{8h}$ for $h$ large enough to put it in
$(t^cQ)$ over $k[t]$. By (1) its image before multiplication
belongs to the Laurent ideal $(Q)$. Conversely, Laurent
stability of $(Q)$ and polynomial stability of $(t^c)$ put
each image of $(t^cQ)$ in their intersection in $k[t]$.
This equals $(t^cQ)$ since $Q(0)=1$.

Modulo $t^c$ a monomial either dies, increases its exponent
strictly, or stays at a fixed digit. After $c$ steps only
fixed digits can remain. Each is itself an input, so the
image is exactly the stated span. With all eight residues
present, evaluation at one is unchanged on every monomial.
Thus the action modulo $t+1$ is the identity. The Chinese
remainder map for $t^c$ and $t+1$ intertwines the actions
because its components are the two quotient maps.

## 3. Series and the last nonzero coefficient

At $t=1$ equation (1) extends to formal series in $u=t+1$.
Substitution by $t^9$ sends $u$ to $u+u^8+u^9$. It is a
continuous automorphism preserving every $I_a$, since
successive coefficients of the inverse substitution are
determined by the linear term one. Multiplication by $G$
maps $I_a$ onto $I_{a+m}$. The extraction acts by
$$
 C\left(\sum_{j=0}^7 u^j H_j(u^8)\right)=\sum_{j=0}^7 H_j(u).
$$
This agrees with Section 1 at $\gamma=1$, by expanding its
Laurent coefficients at one. It sends $I_d$ into
$I_{\lfloor d/8\rfloor}$, continuously. For any series $H$
in the latter ideal, $u^7 H(u^8)$ belongs to $I_d$ and
maps to $H$. This proves the asserted image equality.
Polynomials are dense, giving uniqueness of the extension.

Let $h(a)=\lfloor(a+m)/8\rfloor$. Iterating gives
$U_D^n(I_a)=I_{h^n(a)}$. The largest integer $a\ge0$
with $h^n(a)=0$ starts at $A_0=0$ and satisfies
$A_{n+1}=8A_n+7-m$. Hence $A_n=(7-m)(8^n-1)/7$.

Let $\epsilon$ take the constant coefficient in $u$.
Then $a_j=\epsilon(U_D^n u^j)$ vanishes above $A_n$.
Since $U_D^n(I_{A_n})$ contains one while $U_D^n(I_{A_n+1})$
has zero constant coefficient, $a_{A_n}=1$. Each $U_D^nt^s$
is zero or a Laurent monomial, so its constant term at one
is $\chi_n(s)$. Expand $t^s=(1+u)^s$ to get
$$
              \chi_n(s)=\sum_{j=0}^{A_n}a_j\binom{s}{j}
                          \pmod2 .
$$
At $s=0,1,\ldots$ the binomial matrix is lower triangular
with diagonal one. Thus the coefficients are unique and
their first nonzero index is the least surviving $s$.
The formula also defines the continuous extension to the
two-adic integers. Indeed each binomial coefficient modulo
two depends only on $s$ modulo $2^l$ when $2^l>j$, by
$(1+u)^{2^l}=1+u^{2^l}$.

## 4. Integer starts

For $D=\{-2,-1\}$ one has $G=t^2+t$ and $m=1$. Neither
digit is nonnegative, so Section 2 gives nilpotence on
every finite stable ideal quotient. In the coordinate
$M=s+2$ a surviving step is exactly
$$
 M'=M+\lfloor M/8\rfloor,\qquad M\bmod8\in\{0,1\}.
$$
This proves the formula for the lower index. The minimum
exists at every finite length by Section 3. The sets of
surviving $s$ decrease with $n$. Their minima tend to
infinity exactly when their intersection is empty, since a
bounded nondecreasing sequence of integers is eventually
constant.

In that case each monomial eventually dies, hence so does
every polynomial. Given a stable subspace of finite
codimension, take polynomial representatives of a finite
basis of the quotient. A common power kills all of them.
In the other direction, if some monomial survives forever,
let $\ell$ be the linear functional taking value one on
every such monomial and zero on all other monomials. A
single step gives $\ell U=\ell$, since indefinite survival
requires surviving the first step and then all later steps.
Its kernel is a stable hyperplane, with identity action on
the quotient. It cannot be an ideal by the nilpotence just
proved.

Finally at a block boundary let $M=(x+7)/2$. A block must
start and end at odd sites to allow the next block.
Evaluating the three shortcuts gives
$$
\begin{array}{c|c|c|c}
 \text{block}&x\bmod16&T^3 x&M\bmod8\\ \hline
 101&9 &(9x+7)/8&0\\
 110&11&(9x+5)/8&1
\end{array}
$$
Indeed the first three parities force $x\equiv1,3\bmod8$
respectively, and oddness of the endpoint selects the
indicated lift. In either row the next $M$ is $M'$ above.
An infinite follower with $M\ge2$ must start at $M\ge8$,
so $x=2M-7$ is positive throughout. Conversely a positive
infinite word in the two blocks gives such a follower.
This proves (d).
