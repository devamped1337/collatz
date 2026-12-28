---
name: theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_proof
desc: |
  Pair words using a kernel built from unequal probabilities of
  letter changes. Bound the entropy of the resulting signed
  differences and certify the numerical rates.
tags: []
sources: []
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_proof

***

We prove [L15650](_index.md) directly using positive
semidefinite kernels and entropy. All logarithms are
base two unless marked otherwise. Write $H$ for entropy and $H_2$
for binary entropy. An integer alphabet $I$ records the
integer $i-j$ for letters $i,j$, including zero for equality.

## 1. Unequal probabilities of letter changes

Let $q=|I|$. Choose a positive row-stochastic $q\times q$
matrix $P$, a row-stochastic matrix $R'$ of the same size
and a symmetric zero-diagonal cost
matrix $C$ of negative type. The last condition means
$v^T C v\le0$ whenever the real vector $v$ has sum zero.
Put $r_z$ equal to the probability vector in row $z$ of $R'$.
Define
$$
 \begin{split}
 B&=PP^T,\\
 A_i(z)&=2(Cr_z)_i-r_z^TCr_z,\qquad
 A_i=\sum_z P_{iz}A_i(z),\\
 J_d&=\max_{i-j=d}B_{ij}\,2^{(A_i+A_j)/2-C_{ij}},
 \qquad d\in I-I,\\
 D_q&=\log_2 q-\min_i H(P_i),\qquad
 E_q=\log_2 q+\log_2\sum_{d\in I-I}J_d .
 \end{split}                                                    \tag{A}
$$
The letters need not form a group and the kernel need not be
radial. In particular the cost $C_{ij}$ may depend on both
letters even when their difference is fixed.

For block length $b$, starting from a word $x$, give a center
word $z$ probability $\prod_k P_{x_k z_k}$. Retain only
centers with each transition count $i\to j$ within a constant
of $n_i(x)P_{ij}$, where $n_i(x)$ is the number of occurrences
of $i$. Use one nearest integer composition in each row,
rounding the entries down and allocating the remaining units.
Normalize the retained measure to a probability $p_x(z)$.
All its nonzero entries are at most
$2^{-\sum_i n_i(x)H(P_i)+O(\log(b+1))}$ and at most
$(b+1)^{O(1)}\prod_k P_{x_kz_k}$. Indeed on each row they
are uniform on the chosen type. Its multinomial size has log
$n_i(x)H(P_i)+O(\log(b+1))$ by factorial estimates, also
for bounded or zero row counts. The constants may depend on
$P$ and $q$.

Use the positive semidefinite kernel
$$
          W(x,y)=q^b\sum_z p_x(z)p_y(z).
$$
It dominates the all-ones matrix in positive semidefinite
order by subtracting the uniform center vector in each row.
Its entries are nonnegative, its diagonal is at most
$2^{bD_q+O(\log(b+1))}$ and
$$
 W(x,y)\le q^b(b+1)^{O(1)}\prod_k B_{x_ky_k}.                \tag{B}
$$
For each fixed center letter $z$ the matrix with entries
$$
      \frac{A_i(z)+A_j(z)}2-C_{ij}
         =-(e_i-r_z)^TC(e_j-r_z)
$$
is a Gram matrix. Sum over coordinates, conjugate by the
corresponding center probabilities and sum over center words.
On a retained center the sum of $A_{x_k}(z_k)$ differs from
$\sum_k A_{x_k}$ by $O(1)$. The rounded counts fix this sum
for each word $x$. Denote the sum on a retained center
by $\widetilde A(x)$.
The exact positive semidefinite matrix is
$$
 W(x,y)\left(\frac{\widetilde A(x)+\widetilde A(y)}2
                       -\sum_k C_{x_ky_k}\right).
                                                                    \tag{C}
$$
In the nonnegative code sum the pointwise $O(1)$ error in each
$\widetilde A$ then costs at most a constant times the total mass.

## 2. A kernel on the ternary block

For $q=3$ label the letters by the group $\mathbb Z/q$ to
construct a distance kernel on words of length $n$. Continue
to record differences of the original integers. Choose
$0<x<2/3$ and set
$$
 D_3=H_2(x)+x,\quad
 \ell_3=(\sqrt{2(1-x)}-\sqrt x)^2/3,\quad
 E_3=\theta(1+\ell_3).
$$
Here $i$ denotes Hamming distance.

On $(\mathbb Z/q)^n$ let $P_j(i)$ be the sum of
the characters supported on exactly $j$ coordinates evaluated
at the word difference, divided by $\sqrt{V_j}$ where
$V_j=\binom nj(q-1)^j$. These are real distance kernels since
the nontrivial one-coordinate character sum is $q-1$ at
equality and $-1$ otherwise. They are positive semidefinite,
orthonormal for the row mean inner product, and
$P_j(0)=\sqrt{V_j}$. Pointwise multiplication by
$B=(q-1)n-qi$ gives
$$
 B P_j=c_{j-1}P_{j-1}+(q-2)jP_j+c_jP_{j+1},
 \qquad c_j=\sqrt{(j+1)(q-1)(n-j)}.
$$
Indeed $B$ is the unnormalized support-one character sum.
Multiplying by such a character can add a coordinate, keep the
support with a different value, or cancel a coordinate.
The counts from each support-$j$ character are respectively
$(n-j)(q-1),(q-2)j,j$. Normalization gives the displayed formula
with absent neighbors dropped.

Set $a=\lfloor nx\rfloor$, $h=\lfloor\sqrt n\rfloor$.
For large $n$ define $P=\sum_{j=a-h}^a b_jP_j$, with
$b_j$ proportional to $\sin(\pi(j-a+h+1)/(h+2))$ and
$\sum b_j^2=1$. All coefficients are positive on their
support. Put
$$
 T=(q-2)(a-h)+2\sqrt{(a-h)(q-1)(n-a)}
                          \cos(\pi/(h+2)).
$$
On this support the coefficient of $P_j$ in $BP$ is at least
$Tb_j$ by the sine addition formula, taking the two adjacent
outside values zero. Other coefficients are nonnegative.
Thus $P$ and $(B-T)P$ are positive semidefinite. Entrywise
products preserve this by tensoring Gram vectors. Use $W=P^2$,
$L=((q-1)n-T)/q$. The row mean of $W$ equals one by
orthonormality and $W(0)\le\sum_{j\le a}V_j$ by Cauchy–Schwarz.
This last sum is at most $2^{nD_3+o(n)}$ by the
binomial theorem applied with probabilities $x,1-x$
and $x<2/3$. The matrix $W$ dominates the all-ones
matrix since it is positive semidefinite and its constant
eigenvector has eigenvalue $q^n$. Also $(L-i)W$ is positive
semidefinite and $L=n\ell_3+o(n)$. Finally $W(i)\le q^n/V_i$
since $V_i$ entries in a row share this nonnegative value.
At distance $i$ the number of possible signed records is
at most $\binom ni6^i=V_i3^i$.

## 3. The mixed bound

Take $t\to\infty$, block lengths $b_q=u_q t+o(t)$ and
$N=2^{R t+o(t)}$ words. Use Section 2 with $x=x_3$ for $q=3$
and (A) for $q=8,30$. Write
$D=\sum u_qD_q$ and $E=\sum u_qE_q$. The ternary row
in this notation has $D_3=H_2(x_3)+x_3$,
$E_3=\theta(1+\ell_3)$.
Each kernel dominates the all-ones matrix in positive
semidefinite order, hence their tensor product does also.
It follows that the total weight on code pairs is at least
$N^2$. For $D<R$ the diagonal costs an exponentially
small fraction. Let $Z$ denote the remaining total weight
and sample a distinct ordered pair $(X,Y)$ proportionally
to its weight $W_{\rm tot}$. Tensoring (C) with the other
positive semidefinite kernels gives for $q=8,30$
$$
 \mathbb E\sum_k\left(C_{X_kY_k}
                    -\tfrac12(A_{X_k}+A_{Y_k})\right)\le O(1).
$$
Indeed the diagonal removal costs an exponentially small
fraction even after multiplication by $O(t)$. Similarly the
expected ternary Hamming distance $i_3$ is at most
$b_3\ell_3+o(t)$.

Let $\mu$ be the maximum multiplicity of a nonblank
signed record. Use the entropy identity
$$
 \log_2 Z=H(X,Y)+\mathbb E\log_2 W_{\rm tot}(X,Y).
$$
Bound $H(X,Y)$ by $\log_2\mu$ plus the record entropy.
Split that entropy by blocks and bound it by the sum of
the separate block entropies. In the ternary block first
record the distance $i_3$ with $O(\log t)$ bits. Its shell
has at most $V_{i_3}3^{i_3}$ records while the radial weight
is at most $3^{b_3}/V_{i_3}$. This accounts for at most
$b_3 E_3+o(t)$ after adding its expected log weight.
In each other block split again by coordinates. By (B)
the combined entropy and expected log weight cost at most
$$
 b_q\log_2 q+O(\log(t+1))
       +\sum_k\big(H(X_k-Y_k)+\mathbb E\log_2 B_{X_kY_k}\big).
$$
By (A) and the mean cost inequality the sum is bounded by
$$
 O(1)+\sum_k\big(H(X_k-Y_k)+\mathbb E\log_2 J_{X_k-Y_k}\big)
   \le O(1)+b_q\log_2\sum_d J_d .
$$
The last inequality is the entropy bound from comparison to
the probability proportional to $J_d$. Thus
$2\log_2 N\le Et+\log_2\mu+o(t)$, as required.

As $R>0$, the conclusion is
$$
  \liminf\log_N\mu\ \ge\ 2-E/R \qquad (D<R).
$$
The entropy inequalities used here follow by expanding
conditional entropy and applying $\ln u\le u-1$ to compare
with a product distribution or a prescribed distribution.
The factorial estimate in Section 1 follows by bounding
$\sum_{k\le n}\ln k$ by the integral of $\ln x$ up to
$O(\ln(n+1))$.

## 4. Numerical witnesses

For each $q=8,30$ use the scalar letters of the statement.
Let $m_d$ count ordered pairs of letters of difference $d$.
For each $i$ put $w_{ij}=m_{i-j}^2$ off the diagonal,
$w_{ii}=0$, $s_i=\sum_j w_{ij}$. Set
$$
 P_{ij}=p_i w_{ij}/s_i\quad(i\ne j),\qquad P_{ii}=1-p_i.
$$
With input parameter $x_q$ from the next table, choose $p_i$
on the increasing branch so that
$$
 H_2(p_i)+p_i H(w_i/s_i)
         \simeq H_2(x_q)+x_q\log_2(q-1).
$$
The program uses rational trials and verifies the actual row
entropies against this target. Use the transpose of $P$ with
each row renormalized as $R'$ to within the rounding in the
checker. Take $C_{ii}=0$ and off-diagonal costs
$$
 C_{ij}\simeq1.3+\gamma_q\log_2(q/m_{i-j}),\qquad
            \gamma_8=.40,\quad\gamma_{30}=.55 .
$$
The checker takes rational values just below these numbers,
on a $10^{-7}$ grid. The negative type condition is verified
exactly on these costs by positive leading minors of
$(C_{iq}+C_{qj}-C_{ij})_{i,j<q}$, where the index $q$ means
the last letter. This is the matrix of the negative form
on the basis $e_i-e_q$.

Use $R=2\theta/\beta$ and the three frequencies $u_q$
of the statement. Each row below uses the indicated $\beta$
at the right endpoint. As $\beta$ decreases with the cap
fixed, $R$ increases while $D,E$ are fixed and positive.
Indeed $D_q\ge0$ by the entropy bound, and $A_i\ge0$
by the diagonal of the Gram matrix in Section 1. Also
$B_{ii}\ge 1/q$, so $J_0\ge1/q$ and $E_q>0$ for
$q=8,30$. The ternary rates are positive directly.
The bound in the last column therefore holds throughout
the row's interval. Each row also gives $R-D>.0000055$.

| Cap | Upper $\beta$ | $x_3$ | $x_8$ | $x_{30}$ | $2-E/R>$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8.16 | 4.2 | .19936 | .03065 | .02090 | .669039 |
| 8.16 | 4.8 | .09824 | .05433 | .03959 | .396647 |
| 8.16 | 5 | .08160 | .06543 | .04883 | .304166 |
| 8.16 | 5.05 | .07822 | .06839 | .05133 | .280929 |
| 8.16 | 5.08 | .07632 | .07020 | .05286 | .266965 |
| 8.16 | 5.10 | .07510 | .07142 | .05390 | .257639 |
| 8.16 | 5.11 | .07451 | .07203 | .05442 | .252983 |
| 8.16 | 5.12 | .07392 | .07265 | .05495 | .248307 |
| 8.08 | 5.14 | .08328 | .06406 | .04768 | .253277 |
| 8.08 | 5.15 | .08262 | .06459 | .04812 | .248666 |
| 8.08 | $98/19$ | .08211 | .06501 | .04847 | .245027 |

The [program](evidence/_index.md) uses integer counts on a
$10^{-12}$ grid for $P,R'$. It rounds the normalized transpose
down and places the remainder on the diagonal. It verifies
the costs and negative type before using (A). All logarithms
are enclosed by extracting a power of two, reducing to
$1\le y\le2$ and using
$$
 \frac12\ln y=\sum_{k=1,3,\ldots,47} z^k/k+\rho,\qquad
 0\le\rho\le\frac{z^{49}}{49(1-z^2)},\qquad z=(y-1)/(y+1).
$$
The square root in $\ell_3$ is rounded down to $10^{-13}$.
To bound $2^u$ from above, first extract the integer part of
$u$, bound $\ln2$ by $.693147180560$ from above and expand
the exponential of the residual argument through degree 15.
Each term is rounded up. The omitted tail for an argument in
$[0,1]$ is below $2/16!<10^{-12}$. These directed bounds
prove all the comparisons in the table.
