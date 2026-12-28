---
name: theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/_proof
desc: |
  A rank deficit supplies a small integer relation. Removing
  factors that vanish at the digit base gives two separated
  ends. The Subspace Theorem forces the slope joining them
  to be exact.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/_index|L16122]].
Section 3 uses the number-field Subspace Theorem in dimension
two. Use base-$b$ logarithms. The digit polynomial is
$F(X)=\sum_{i=0}^{M-1}d_i X^i$, so $F(b)=w$.
Keep $b,S,C,\xi$ fixed as in the statement.

## 1. Rank at different widths

For a block of length $L$ starting at $s$, denote the rank
of the matrix with $j$ columns by $a_j$. Transposition gives
$a_j=a_{L+1-j}$. If $j<L$ and $a_j<j$, write column relations
as polynomials with successive coefficients in column order.
At width $j+1$, both these polynomials and their multiples
by $X$ are relations, since the tested rows drop the last or
the first row. Multiplying one of largest degree by $X$ adds
an independent relation. Thus $a_{j+1}\le a_j$, and ranks
cannot increase from the first deficient width onward.

Write $m=\lfloor(L+1)/2\rfloor$ and $R_*=a_m$. For $j\le m$
no decrease is possible up to $m$, since it would give a
subsequent increase at the reflected widths after a deficiency.
If $a_j<j$ in this range the rank stays equal to $a_j$ up
to $m$. Consequently
$$
 a_j=\min(j,L+1-j,R_*).
 \tag{1}
$$
Indeed any full width on the left has $j\le R_*$, and
transposition supplies the right side.

## 2. A relation with nonzero value at the base

Suppose the rank lower bound fails. Pass to a sequence with
$M\to\infty$ and
$$
 a_t\le\min(t,T)-4\epsilon M,\qquad t\le L+1-t
$$
for some fixed $\epsilon>0$, reflecting if necessary. In
particular $L\gg M$. Put $D=\lfloor\min(t,T)-2\epsilon M\rfloor$.
For large $M$ we have $1\le D$, $D+1\le t$, and
$$
 D\le L/2-\epsilon M,\quad D\le T-\epsilon M,\quad
 a_{D+1}\le a_t\le D+1-\epsilon M.
 \tag{2}
$$

At width $D+1$ use a basis of $a_{D+1}$ rows. Dot products
with integer columns having entries from zero through
$N=M^{\lceil3/\epsilon\rceil}$ take at most
$(bMN+1)^{a_{D+1}}$ distinct tuples. For large $M$ this is
smaller than $(N+1)^{D+1}$ by (2). Reverse the difference
between two colliding columns to get coefficients of a
nonzero polynomial $R\in\mathbb Z[X]$ of degree at most $D$,
with coefficient sum in absolute values $\|R\|_1=M^{O(1)}$.
The coefficients of $RF$ vanish at indices
$s+D,\ldots,s+L-1$.

If $R=(X-b)Q$, then $Q$ is integral and
$(b-1)\|Q\|_1\le\|R\|_1$ by the triangle inequality. The
coefficients $u_i$ of $QF$ satisfy $u_{i-1}=b u_i$ at each
index in that interval. They are integers of size at most
$(b-1)\|Q\|_1$. Thus $u_{s+D-1}=b^{L-D}u_{s+L-1}$ forces
all these coefficients to vanish, since $L-D\gg M$.
After removing every such factor we have the same gap and
size bounds, with $R(b)\ne0$.

Evaluate the two ends of $RF$ at $b$. With integers $U,V$,
$$
 R(b)w=b^{s+L}U+V,\qquad
 |V|\le b^{s+D+O(\log M)},\qquad
 1\le |R(b)|\le b^{D+O(\log M)}.
 \tag{3}
$$
The geometric sum over indices below $s+D$ gives the bound
on $V$. These bounds allow either sign of the relation.

## 3. Forcing an exact slope

Set $x=R(b)W$ and $y=b^{s+L}U$. By (3) and $|w-\xi W|\le C$,
$$
 |x|\gg b^M,\qquad |\xi x-y|\le b^{s+D+O(\log M)}.
$$
Since $s+L\le M$, it follows that $y/x\to\xi$ and $y\ne0$
eventually.

Use the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in (1.1) of Evertse and Ferretti]].
Choose a finite normal extension $K$ of $\mathbb Q$ inside
$\mathbb C$ containing $\xi$. Let $\mathcal S$ consist of the
infinite places and those above $S$. Normalize absolute values
by the local degree divided by the global degree, using
$|p|_p=p^{-1}$ before this normalization. Write $H$ for the
product over all places of $N_v=\max(|x|_v,|y|_v)$.
For any fixed $\tau>0$ and two fixed independent $K$-linear
forms at each $v\in\mathcal S$, the nonzero vectors satisfying
$$
 \prod_{v\in\mathcal S}
 \frac{|L_{v,1}(x,y)L_{v,2}(x,y)|_v}{N_v^2}
 \le H^{-2-\tau}
$$
are contained in finitely many lines over $K$.

Use $X,Y$ at the finite places. Their numerator product is at
most $W^{-1}b^{-(s+L)}$, since $R(b),U$ are integers and
all primes of $W$ and $b$ occur in $S$. At each infinite place
choose a representing embedding $\sigma$ and use
$X,\sigma^{-1}(\xi)X-Y$. The extension is normal, the forms
are independent, and the product of the infinite numerators
is $|x|\,|\xi x-y|$ since $x,y$ are rational and $\xi$ real.
The total numerator is therefore at most
$$
 |R(b)| b^{s+D+O(\log M)} b^{-(s+L)}
 \le b^{2D-L+O(\log M)}\le b^{-\epsilon M}.
$$
Outside $\mathcal S$ both coordinates are integral. Hence
$\prod_{v\in\mathcal S}N_v\ge H$. Also $H\le b^{O(M)}$ by (3)
and the height bound on $W$, clearing its denominator if
needed. This gives the required inequality for some fixed
$\tau>0$.

On a subsequence $y/x$ is constant, hence equals $\xi$.
This requires rational $\xi$ and gives
$\xi W/b^{s+L}=U/R(b)$. Thus $T\le D+O(\log M)$, contrary
to (2). The argument excluded every sequence violating the
bound by a fixed fraction of $M$, which proves uniformity.

## 4. Finite recurrences and examples

If $L\gg M$ and $T\ge L/2-o(M)$ then $R_*=L/2+o(M)$.
From (1) the matrix of width $R_*$ has full column rank.
A homogeneous recurrence of order $h<R_*$ would give a
relation by padding its coefficients to this width.
Conversely let $h=L+1-R_*$. The matrix of width $h+1$
has $R_*-1$ rows. Its first $h$ columns have full row
rank, since they are the first $R_*-1$ rows of the transpose
of the width-$R_*$ matrix. Its last column is therefore
a linear combination of those columns, a homogeneous
recurrence of order $h$. An affine recurrence becomes a
homogeneous one of order at most one greater by subtracting
successive equations. Reversing a block reverses both axes
of each matrix. This proves both order assertions in both
directions.

For $w=W=a^n$ with $\gcd(a,b)=1$ and $\xi=1$,
$T=s+L$. For $W=(p/q)^n$ with coprime integers
$q<p\le q^3$ and fixed positive rational $\xi$, we have
$T\ge n\log_b q-O(1)$ since the primes of $q$ cannot cancel
against $p^n$. Also $M=n\log_b(p/q)+O(1)$. Thus
$T\ge M/2-O(1)$ and the height hypothesis holds for an
appropriate fixed $C$.

Finally let $a^n$ have $k$ digits in base $b$, with
$\gcd(a,b)=1$. Set $w=W=b^u a^n$, $u\ge k$, $\xi=1$.
For the full block $T=k$. If $r,t\ge k$ then only the last
$k$ rows and columns can be nonzero. Their square has zeros
before its antidiagonal and the nonzero digit at position
$u$ on that diagonal. Its rank is exactly $k$.
