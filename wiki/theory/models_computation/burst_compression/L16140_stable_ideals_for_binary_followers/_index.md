---
name: theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers
desc: |
  The binary 9/8 operator acts nilpotently on every finite
  polynomial quotient by a stable ideal. For general digit
  sets a local order formula classifies the stable ideals.
  The two ends of the binomial expansion of finite survival
  give the least surviving start and an explicit upper index.
  Escape of the lower index remains open.
tags: []
sources: []
id: L16140
statement: |
  Let D be a nonempty set of integers distinct modulo 8.
  On Laurent polynomials over F_2 let U_D send t^s to
  t^((9s-d)/8) if s=d mod 8 for d in D, and to zero otherwise,
  extended linearly. Put G=sum_(d in D) t^(-d). An ideal I is
  stable if U_D(I) is contained in I.
  (a) Extend scalars linearly to the algebraic closure. For
  b=gamma^8 nonzero put phi(b)=gamma^9 and m_b=ord_gamma G.
  On any nonzero Laurent ideal (Q) over that field the minimum
  order at b of U_D F over F in (Q) is
  floor((ord_(phi(b)) Q+m_b)/8). Always m_b<=7, with equality
  iff D has eight digits and all gamma^d for d in D agree.
  (b) Nonzero stable Laurent ideals over F_2 have exactly the
  polynomial generators Q with Q(0)=1, squarefree and with
  root set Z satisfying phi(Z) contained in Z and m_b=7 on Z,
  up to Laurent units. If max D<=7, the nonzero stable ideals
  in F_2[t] are exactly (t^c Q) for these Q and integers c>=0.
  On F_2[t]/(t^c), c>=1, the image after n>=c steps is the
  fixed span of t^d for d in D with 0<=d<c. For eight digits
  the quotient by (t+1) carries the identity, and the quotient
  by (t^c(t+1)) is the equivariant product of the two.
  (c) Let u=t+1 and m=m_1. On F_2 power series in u the
  continuous extension maps the ideal of order >=a onto
  the ideal of order >=floor((a+m)/8) for each integer a>=0.
  For n>=0 let chi_n(s) indicate survival of t^s under n
  steps for s>=0. In its unique finite expansion in binom(s,j)
  modulo two the largest occupied index is (7-m)(8^n-1)/7.
  (d) For D={-2,-1}, U=U_D is nilpotent on every finite
  quotient by a stable polynomial ideal. The least occupied
  index in (c) is E(n)-2, where E(n) is the least integer
  M>=2 reading only 0,1 modulo 8 in the first n departures
  under M -> M+floor(M/8). This index tends to infinity iff
  U is nilpotent on the quotient by every stable subspace
  of finite codimension in F_2[t], iff no positive integer
  has an infinite shortcut parity word in blocks 110,101.
  If such a start exists, a stable hyperplane which is
  not an ideal gives the identity on the quotient.
  [map: 9/8 followers and shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/_proof|_proof]]: Extract the exponents divisible by eight. An element of
order seven modulo eight gives equality in the order bound.
Use this to classify finite root sets and then follow the
powers of t+1 under iteration.

[[theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence/_index|evidence/]]: Polynomial division tests stable ideals and orders at roots
of orders one and three. Direct digit iteration and a binary
subset transform check the two ends of the expansion.

***

**For the binary digit test at $9/8$, every finite quotient
by a stable ideal gives a nilpotent operator. Allowing all
stable subspaces of finite codimension gives a test equivalent
to the open two-block exclusion.**

## Statement

Write $k=\mathbb F_2$ and $R=k[t,t^{-1}]$. Let $D$ be a
nonempty set of integers whose residues modulo eight are
distinct. Set $G=\sum_{d\in D}t^{-d}$ and define the linear
operator $U_D$ on $R$ by
$$
 U_D(t^s)=
 \begin{cases}
 t^{(9s-d)/8},&s\equiv d\pmod8,\quad d\in D,\\
 0,&\text{otherwise}.
 \end{cases}
$$
A subspace or ideal is stable if $U_D$ maps it into itself.
Use $\operatorname{ord}_b$ for the order of a zero at $b$,
with order zero for a nonvanishing function and infinity for
the zero polynomial.

**(a) Local orders.** Extend $U_D$ linearly over the algebraic
closure $\bar k$. For $0\ne b=\gamma^8$ in $\bar k$ put
$\phi(b)=\gamma^9$ and $m_b=\operatorname{ord}_\gamma G$.
For any nonzero ideal $(Q)$ of $\bar k[t,t^{-1}]$,
$$
 \min_{F\in(Q)}\operatorname{ord}_b(U_D F)
 =\left\lfloor\frac{\operatorname{ord}_{\phi(b)}Q+m_b}{8}
   \right\rfloor .
$$
One has $m_b\le7$, with equality exactly when $|D|=8$
and the values $\gamma^d$ for $d\in D$ are all equal.

**(b) Stable ideals.** Normalize a nonzero Laurent ideal over
$k$ by choosing its polynomial generator $Q$ with $Q(0)=1$.
It is stable exactly when $Q$ is squarefree and its roots $Z$
in $\bar k$ satisfy $\phi(Z)\subseteq Z$ and $m_b=7$ throughout
$Z$. In particular $Q=1$ is the only choice for $|D|<8$.

If $\max D\le7$, the operator preserves $k[t]$. Its nonzero
stable polynomial ideals are precisely $(t^cQ)$ with $c\ge0$
integral and $Q$ as above. On $k[t]/(t^c)$ for $c\ge1$, the
image of $U_D^n$ for every $n\ge c$ is
$$
 \operatorname{span}_k\{t^d:d\in D,\ 0\le d<c\},
$$
and $U_D$ fixes this space pointwise. When $|D|=8$ it acts
as the identity on $k[t]/(t+1)$, and the quotient by
$(t^c(t+1))$ is the product of these two quotients with
their induced actions.

**(c) Binomial expansion.** Write $u=t+1$ and $m=m_1$.
There is a unique continuous extension to the formal power
series ring in $u$, with the topology of agreement through
arbitrarily high degree. Write $I_a$ for its ideal of series
of order at least $a$. Then
$$
 U_D(I_a)=I_{\lfloor(a+m)/8\rfloor}\qquad(a\ge0).
$$
For integers $n,s\ge0$ let $\chi_n(s)$ be one if $U_D^nt^s$
is nonzero and zero otherwise. It has a unique finite
expansion $\sum_{j\ge0}a_j\binom{s}{j}$ modulo two, with
largest nonzero index
$$
 A_n=(7-m)(8^n-1)/7.
$$

**(d) The binary test.** Put $U=U_{\{-2,-1\}}$. For every
$n\ge0$ write $E(n)$ for the least integer $M\ge2$ with only
residues $0,1$ modulo eight at dates $0,\ldots,n-1$ under
$M\mapsto M+\lfloor M/8\rfloor$. The least nonzero index
in (c) is $E(n)-2$ and the greatest is $6(8^n-1)/7$.

Every finite quotient of $k[t]$ by a stable ideal carries a
nilpotent action of $U$. The following statements are equivalent.

1. $E(n)-2$ tends to infinity.
2. $U$ acts nilpotently on the quotient by every stable
   subspace of finite codimension in $k[t]$.
3. No positive integer has an infinite parity word made of
   blocks $110,101$ for the shortcut map $T$, which halves
   even integers and sends odd $x$ to $(3x+1)/2$. Record
   parity before each step, with one for odd.

If the third statement fails, a stable hyperplane that is
not an ideal gives the identity action on its quotient.

## What it says

For $D=\{-2,-1\}$ the only nonzero stable polynomial ideals
are the powers of $(t)$, including the whole ring. The
monomials strictly increase in degree at each surviving step.
For $D=\{6,7\}$ the ideal list is the same, but $t^6$ and
$t^7$ persist modulo $t^c$ for $c\ge8$. For
$D=\{-2,-1,0,1,2,3,4,5\}$ the fixed span modulo $t^c$ has
dimension six for $c\ge6$, and evaluation at one gives a
further dimension modulo $t^c(t+1)$.

## What it does not give

The upper index in (c) gives no growth estimate for the
lower index. Nilpotence on each of the finite ideal quotients
allows the exponent to depend on the quotient. General
eight-digit sets can have stable factors besides $t+1$.

## What was on file and what is new

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
uses the integer coordinate $M=(x+7)/2$ for the two blocks.
L11315 concerns the rational span of sections of a series
formed from one infinite path. L289 computes binomial
coefficients for the ordinary Collatz map on the two-adics.
Here the coefficients are in characteristic two and record
survival over all starting exponents. The local order formula
classifies the stable ideals of the operator itself and gives
the upper index for each finite test.

## Standing

Proved at tier 0. A working argument and a separate reader's
report supplied the digit operator and the order and support
claims. The GPT-6 card author read both texts, independently
derived the results below, and used a single multiple of $Q$
for equality in (a). The source reader's model and independence
from the source author are unspecified. The source reading
does not verify this card.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** None. The proof derives the integer
change of variable directly. The other claims give context.

## How to verify

In the [proof](_proof.md) check the order $8q+7$ in Section 1,
the use of a finite root set in Section 2, and the two ends
of the expansion in Sections 3 and 4. The
[[theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence/_index|finite checks]]
compare the ideal list with polynomial division and compute
the coefficients directly from digit tests.

## Roadmap

The remaining integer exclusion is
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]].
It requires the lower index to escape.
