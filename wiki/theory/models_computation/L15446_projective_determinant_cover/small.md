---
name: theory/models_computation/L15446_projective_determinant_cover/small
desc: |
  Covers for small affine and twisted solutions. A direct
  partition of normalized columns gives an explicit bound
  for the full small-parameter union.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15446_projective_determinant_cover/small

***

For [[theory/models_computation/L15446_projective_determinant_cover/_index|parts 2 and 3 of L15446]]
use the [[theory/models_computation/L15446_projective_determinant_cover/_proof|determinant cover]]
for the polynomial counts. A separate elementary partition
gives the explicit bound (2) for the union in part 3.

## 1. Affine solutions

Put $u=\xi/(2n)$. Fix $A\ge1$ and take
$A\le H^*(x)<2A^{1+u}$. Each row is bounded locally by
$$
 2^{s(v)}C_v A^{a_{iv}+s(v)u}.
$$
Use the lower endpoint for nonpositive powers and the
upper endpoint with $a_{iv}\le s(v)$ for positive ones.
For any $n$ columns apply $U_v$ and divide the determinant
estimate by $|\det U_v|_v$. At infinity Hadamard's bound
on rows costs $n^{ns(v)/2}$. At finite places use the
ultrametric inequality, with integrality outside $S$.
The product of the **common local bounds** on the original
determinants is at most
$$
 n^{n/2} 2^n A^{-\xi+nu}
 \frac{\prod_{v\in S} C_v^n}{\prod_{v\in S}|\det U_v|_v}
 \le(2\sqrt n)^n A^{-\xi/2}.
$$
The original determinants belong to $K$ even when the
rows do not. Thus the unweighted test (1) holds with
$\mathcal D=(2\sqrt n)^n$ and the interval costs $(2n)^{O(d)}$
spaces.

Starting at $A_0=1$ and setting $A_{j+1}=2A_j^{1+u}$ gives
$\ln A_j=(\ln2)((1+u)^j-1)/u$. This passes $n^{2n/\xi}$
in $O(n\xi^{-1}\ln\ln(4n))$ steps, by taking
$(1+u)^j>1+\ln n/\ln 2$. For $A\ge n^{2n/\xi}$ use
$[A,A^{1+u})$ instead. The factor $2^n$ disappears, giving
a product at most $n^{-n/2}<1$. No basis exists by the
product formula, so one proper space suffices. Multiplying
$\ln A$ by $1+u$ until the endpoint strictly exceeds $H_*$
costs $O(1+n\xi^{-1}\ln\ln(4H_*))$ more steps. This includes
equality at the affine cutoff and gives the claimed count.

## 2. Twisted heights

Write $B=n^{1/\delta}$ and $a=1+\delta/2$. For a nonzero
$x$ satisfying the inequality at $A\le Q<2A^a$, $A\ge1$,
$$
 H_A(x)\le H_Q(x)(Q/A)^{\sum_v\max_i c_{iv}}
          <2\Delta^{1/n}A^{-\delta/2}.
 \tag{3}
$$
Use $Q^{-\delta}\le A^{-\delta}$ and $Q/A<2A^{\delta/2}$.
In a given interval set
$$
 m_v(x)=\max_i\bigl(|L_i^{(v)}(x)|_v A^{-c_{iv}}\bigr),
 \qquad
 b_{xv}=\ln m_v(x)-s(v)\ln H_A(x).
$$
These weights sum to zero for each column. They vanish
almost everywhere since the row list is finite and the
original weights have finite support.

For each basis $J$ the local weighted log determinant in
(1) is at most
$$
 -\ln|\det U_v|_v+
 s(v)\left(\frac n2\ln n+\sum_{x\in J}\ln H_A(x)\right).
 \tag{4}
$$
Indeed transform the columns by $U_v$, bound each entry
by $m_v(x) A^{c_{iv}}$, and use the zero local sum of
weights. At infinity scale rows and columns in ordinary
modulus before applying Hadamard. At finite places expand
the determinant. Use (3) **before maximizing over bases**
at each place. On a finite full-rank set the strict bound
at infinity persists. The $\Delta$ factors cancel and the
sum is below
$$
 n\ln(2\sqrt n)-(n\delta/2)\ln A .
$$
Hence (1) gives $(2n)^{O(d)}$ spaces in this interval.

For $B\le A\le Q<A^a$ omit the factor two in (3).
The sum is then below $(n/2)(\ln n-\delta\ln A)\le0$,
impossible for a basis by the product formula. One space
therefore suffices even at the endpoint $A=B$.

To cover $[1,B)$ start at one with successive left endpoints
$2A^a$. To cover $[B,C_0)$ start at $B$ with successive left
endpoints $A^a$. The numbers of intervals needed are
$$
 \begin{aligned}
 N_-&=\left\lceil\frac{\ln(1+\ln n/(2\ln2))}{\ln a}\right\rceil,\\
 N_+&=\left\lceil\frac{\ln(\ln C_0/\ln B)}{\ln a}\right\rceil .
 \end{aligned}
$$
The formulas follow by summing the geometric series for
the first sequence of logarithms and using a geometric
progression for the second. All intervals are half open.
In particular $N_+=0$ for $C_0=B$. Since $\ln a\ge\delta/3$,
$\ln B\ge\ln 2$ and $\ln(1/\ln2)<1$,
$$
 N_-\le4n/\delta,\qquad
 N_+\le(4+3\ln\ln(3y))/\delta .
 \tag{5}
$$
For the latter bound use $C_0=y$ if $C_0>B$.
This proves the polynomial estimate in part 3.

## 3. The explicit union bound

The following construction replaces the use of part 1
in the lower intervals. Fix $A\ge1$, and at each infinite
place take the ordinary vector
$$
 z_v(x)=\big(\sigma_v(L_i^{(v)}(x)) A^{-c_{iv}/s(v)}\big)_i ,
$$
where $\sigma_v$ is the embedding. Its sup norm raised to
$s(v)$ is $m_v(x)$. Divide by its first coordinate of
maximal modulus. This coordinate becomes one and the others
belong to the closed unit ball in $\mathbb R$ or $\mathbb C$.

Put $\rho=1/(4\sqrt{n-1})$. Partition that unit ball into
sets of diameter at most $\rho$ using a maximal set of
centers at mutual distances greater than $\rho/2$. Assign
each point to a center within $\rho/2$. Disjoint balls
of radius $\rho/4$ bound the number of centers by
$(1+4/\rho)^{e_v}$. Group points by the pivot coordinate
and by the sets of their other coordinates at every infinite
place. Since $\sum_v e_v=d$ over the infinite places, the
number of classes is at most
$$
 \big(n(17\sqrt{n-1})^{n-1}\big)^d\le(17n)^{nd}.
$$

For $n$ columns within one class, subtract the first normalized
column from the other $n-1$ and expand along the pivot row.
Hadamard gives an ordinary determinant of modulus at most
$$
 (\sqrt{n-1}\rho)^{n-1}=4^{1-n}\le 2^{-n}.
$$
Undo the column normalization and raise to $s(v)$.
The row scalings have product one. At finite places use
the same ultrametric determinant estimate as in (4).
For original columns $x_1,\ldots,x_n$ in this class
satisfying (3), we obtain
$$
 \prod_v|\det(x_1,\ldots,x_n)|_v
 \le\Delta^{-1}2^{-n}\prod_i H_A(x_i)
 < A^{-n\delta/2}\le1 .
$$
Each class spans a proper $K$-space by the product formula.
Zero may be added freely. This proves the interval count.

Thus $N_-(17n)^{nd}+N_+$ spaces suffice for the full union.
Use (5) and
$$
 4n(17n)^{nd}+4\le (90n)^{nd}
$$
since $(90/17)^{nd}\ge5^n\ge4n+4$ for $n\ge2$. This proves
(2) without any external class estimate.
