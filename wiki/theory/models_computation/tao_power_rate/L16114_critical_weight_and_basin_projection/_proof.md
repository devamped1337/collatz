---
name: theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_proof
desc: |
  Delete the cycles meeting an initial interval and bound
  the remaining powers. Deleting only the trivial cycle
  gives a geometric bound for the projection error.
  Distinct odd sites and the gaps between even steps
  control the endpoint of polynomial uniqueness.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_index|L16114]]
directly on the weighted sequence space of the statement.
A bounded operator on this space has norm
$\sup_n\|B e_n\|/n^a$, by the triangle inequality and the
density of finite sequences.

## 1. Transport along a path

Write $x_j=T^j n$, $O_t=t-E_t(n)$, and put
$$
 \Pi_t(n)=\prod_{0\le j<t,\ x_j\ {\rm odd}}(1+1/(3x_j)).
$$
By multiplying consecutive ratios and using $u=3^{-a}$,
$$
 x_t=n\,3^{O_t}2^{-t}\Pi_t(n),\qquad
 M^t e_n=u^{O_t}e_{x_t},\qquad
 \|M^t e_n\|/n^a=r^t\Pi_t(n)^a .                                \tag{2}
$$
In particular $M$ is bounded. For $t\ge1$ with the first
$t$ sites distinct,
$$
 \ln\Pi_t(n)\le\frac13\sum_{i=1}^t\frac1{2i-1}
             \le\frac13+\frac16\ln(2t) .                         \tag{3}
$$
The sum is largest if the odd sites used are the smallest
possible ones, and the integral of $1/(2x-1)$ bounds the
terms after the first. A positive orbit either eventually
repeats or has distinct sites, in which case it tends to
infinity because every bounded set of sites is finite.

On a cycle $1<2^\ell/3^k=\Pi_\ell\le(4/3)^k$.
Here $k>0$ since even steps alone strictly decrease.
Thus $1/2\le k/\ell<h$. Equality at $1/2$ requires every
odd site to be one, giving precisely $\{1,2\}$.

## 2. The essential disk

Truncating $M$ to the first $N$ input coordinates leaves
a remainder of norm at most $r(1+1/(3N))^a$ by (2).
The quotient norm modulo compact operators is therefore
at most $r$.

For $R e_n=e_{2n}$ one has $MR=I$ and $\|R\|=1/r$.
The kernel of $M$ contains the independent vectors
$$
 e_{2m}-u^{-1}e_{(2m-1)/3},\qquad m\ge2,\quad m\equiv2\pmod3.
$$
For $|\lambda|<r$, the map $(I-\lambda R)^{-1}$ exists
by a geometric series and injects this kernel into the
$\lambda$-eigenspace, since $M(I-\lambda R)=M-\lambda I$.
An inverse modulo compact operators would give
$B(M-\lambda I)=I+K$ for compact $K$. Its restriction
to the eigenspace would make the identity compact there,
impossible in infinite dimension. Thus the quotient
spectrum contains the open disk. It is closed and
contained in the closed disk by the norm bound and
the geometric series in the quotient. This also proves
the matching lower bound on the essential norm.

## 3. Isolating the exterior spectrum

Fix $N\ge1$ and let $F$ be the union of all cycles meeting
$\{1,\ldots,N\}$. It is finite since the cycles are
disjoint. Split off those coordinates first. The matrix is
$$
 M=\begin{pmatrix}D&J\\0&B\end{pmatrix},
$$
where $D$ is the direct sum of the weighted shifts on
these cycles, and $B$ kills a path upon entry into $F$.
Set $r_N=r(1+1/(3N))^a$. Then
$$
 \|B^t\|\le (4/3)^{aN} r_N^t .                                   \tag{4}
$$
Indeed, on any surviving path, sites at most $N$ can
occur at most $N$ times altogether. Repeating such a
site would put it in $F$. Each of these visits contributes
at most $4/3$ to the correction in (2), and at every
other site the bound is $1+1/(3N)$.

Choose $N$ so that $r_N<|\lambda|$ for a given point
outside the disk. By (4), $U=(\lambda I-B)^{-1}$ exists
by summing the powers, locally uniformly. For $\lambda$
also off the spectrum of $D$ the full inverse is
$$
 (\lambda I-M)^{-1}
  =\begin{pmatrix}V&VJU\\0&U\end{pmatrix},\qquad
 V=(\lambda I-D)^{-1}.
$$
On each cycle a coordinate vector and its first $\ell-1$
images form a basis, and the $\ell$-th power is $u^k I$.
Thus the characteristic polynomial there is $X^\ell-u^k$
with distinct roots. Each of its roots is an eigenvalue
of $M$ on that cycle. All cycles contributing $\lambda$
must be in $F$ since $B$ has no such eigenvalue.
These eigenvalues are isolated outside the disk. For
every positive integer $j$ the kernel of $(M-\lambda I)^j$
lies in the finite block since its lower component is
annihilated by $(B-\lambda I)^j$. Hence the eigenvalues
are semisimple with the stated multiplicities. Equivalently,
the inverse has a simple pole there with residue of the
same rank as the residue of $V$, by the displayed block
formula. The slope
bounds in §1 now give all of (a).

## 4. Projection and exact root rate

Let $Q$ be the coordinate projection deleting sites $1,2$,
and $B_0$ the restriction of $QM$ to the remaining
coordinates. Then $QM^t=B_0^t Q$. Every odd site during
a path before first entry into $\{1,2\}$ is at least three,
so $\|B_0\|\le r(10/9)^a=(5/9)^a$.

The operator $A=M^2/u$ fixes $e_1,e_2$. Define $E e_n$
as the eventual value of $A^t e_n$ if the path enters
$\{1,2\}$, and zero otherwise. The entry, if from outside,
is at two because one has only the preimage two. If the
entry time is odd, the next step is even. Consequently
up to the first even time $2t$ at or after entry, starting
outside, all odd departures were at least three. Formula
(2) gives
$$
 \|E e_n\|/n^a\le u^{-t}(5/9)^{2at}=(25/27)^{at}\le1 .
$$
For the two initial cycle sites the ratio is one. This
defines a projection of norm one, with $EA=AE=E$ and
the asserted support on coordinate vectors. Since $I-E$
kills the two cycle coordinates,
$$
 Q(A^t-E)=u^{-t} B_0^{2t}Q,\qquad
 A^t-E=(I-E)Q A^t .
$$
Thus
$$
 u^{-t}\|B_0^{2t}\|\le\|A^t-E\|\le 2u^{-t}\|B_0^{2t}\|
                       \le2(25/27)^{at}.                         \tag{5}
$$

Let $s$ be the supremum of $r$ and the radii $u^{k/\ell}$
of all other cycles. For any threshold above $r$, (4)
allows only finitely many cycles above that threshold.
Hence the supremum is attained, including the possibility
$s=r$. On cyclic eigenvectors the norm of $B_0^j$ is
at least each of the corresponding radii to the power
$j$. The path from $3\cdot2^j$ also gives the lower
bound $r^j$. For $\rho>s$ choose $N$ with $r_N<\rho$.
Until a path enters $F$ of §3 its column satisfies (4),
including the step into $F$ since only departures count.
Afterwards a surviving path lies in one of finitely
many cycles other than $\{1,2\}$. Its remaining norm
ratio for $i$ steps is at most $C_N s^i$ by removing
full turns. The column bound gives
$\|B_0^j\|\le C'_N\rho^j$ including paths with no
entry. Therefore $\|B_0^j\|^{1/j}\to s$. Apply (5) to
obtain the rate $s^2/u$ in (b).

## 5. Local series

On an escaping path, (2) and (3) give norm convergence
locally uniformly for $|\lambda|>r$. On a path reaching
a cycle at step $p$ with entry point $x$, remove the
finite prefix. Its remaining series near infinity is
$$
 \frac{u^{O_p}\lambda^{-p-1}}{1-u^k/\lambda^\ell}
 \sum_{i=0}^{\ell-1}\lambda^{-i} M^i e_x .
$$
The sum cannot vanish for nonzero $\lambda$ because its
coordinates are distinct. All the indicated poles are
simple and have modulus greater than $r$. This proves (c).

## 6. Components and uniform growth

Iteration of (1) gives
$$
 f(n)=u^{O_t-t/2} f(x_t).                                       \tag{6}
$$
On a cycle the multiplier for one turn equals one exactly
when $\ell=2k$, hence only on $\{1,2\}$. One value on
that cycle determines its basin and every other cyclic
basin carries only zero. Taking $f(1)=1$ gives
$f_+(n)=u^{O_t-t/2}$ at first hit of one. All odd sites
before this hit are at least three. Since $x_t=1$,
(2) yields
$$
 0<f_+(n)/n^a=u^{-t/2}r^t\Pi_t(n)^a
     \le (5\sqrt3/9)^{at}\le1 .
$$
Extend by zero off this basin.

In an escaping component, fix $x$ and meet the path
of $y$ at $T^j y=T^t x$. Any later meeting differs
by adding the same number of steps to both times,
since neither orbit repeats. The difference of the
two even counts is unchanged. Equation (6) gives
$f(y)=f(x)u^{H(y)}$, independently of the meeting.
Conversely this prescription satisfies (1) by choosing
a meeting with $j\ge1$ and comparing $y$ and $Ty$.
This proves the product assertion. A nonzero choice
on this component is $O(y^b)$ precisely when
$$
 \sup_{y\in G}(-H(y)-\beta\log_3 y)<\infty,\qquad \beta=b/a,
$$
by taking logarithms. For a global polynomial bound the
weighted suprema, including the chosen scalar on each
component, must be uniformly bounded across components.

Suppose $|f(y)|\le C y^b$ on this component. Combining
(6) with (2) gives
$$
 |f(n)|\le C n^b \Pi_t(n)^b
 u^{(1/2-\beta c_0)t+(\beta-1)E_t(n)} .                          \tag{7}
$$
For $1\le\beta<1/(2c_0)$ the right side tends to zero
by (3). For $\beta>1/(2c_0)$ a nonzero $f(n)$ requires
$$
 (\beta-1)(E_t(n)-ct)\ln(1/u)
      \le b\ln\Pi_t(n)+O_n(1).
$$
This and (3) give exactly (e), including the consequence
under a lower limit bound.

## 7. Endpoint

A run of $j$ odd sites starting at time $t$ implies
$2^j\mid x_t+1$ because the shifted site multiplies by
$3/2$ at each odd step. At either parity
$x_t+1\le (3/2)^t(n+1)$. Thus $j\le t+\log_2(n+1)$.
There are infinitely many even steps. The date of the
first is at most $\log_2(n+1)$, and after an even step
at $t$ the next is at most $2(t+1)+\log_2(n+1)$.
Iteration bounds the date of the $i$-th even step by
$C_n2^i$, whence $E_t(n)\ge\log_2 t-O_n(1)$ for $t\ge1$.

For $\beta=1/(2c_0)$, (3) and (7) now bound $|f(n)|$
by a constant depending on $n,u,C$ times
$$
 t^{\,b/6-(\beta-1)\ln(1/u)/\ln2}.
$$
The exponent is negative since
$(\beta-1)/\beta=2h-1>1/5>h/6$, using $2^5>3^3$
and $h<1$. Thus the escaping components also vanish
at the endpoint. Together with the bound on $f_+$ this
finishes (d).
