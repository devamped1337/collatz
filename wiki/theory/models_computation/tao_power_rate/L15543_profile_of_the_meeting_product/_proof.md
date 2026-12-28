---
name: theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_proof
desc: |
  The lower bounds for escapes and fixed cycles exhaust the
  known limiting mass. Average the two new translates over
  shorter periods of the offset to find their linear term.
tags: []
sources: []
created: 2026-12-26T11:32:38Z
updated: 2026-12-26T11:32:38Z
---

# theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_proof

***

For [[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_index|L15543]]
we combine the exact threshold counts with the scalar limit
of the product. We then compute the effect of changing the
list of targets.

## 1. Accounting for all the mass

For $y\in U$, the maximum called $M_n^*(y)$ in
[[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_index|L14168]]
is $e^{L_n(y)}$. The factor called $1/b_E$ there is
$e^{\ell_E}$. On a cycle of odd period $p_C$ and total
shortcut duration $h_C$ the step equations give
$e^{\ell_C}=2^{h_C}/3^{p_C}$. Hence that product limit,
including the target one, gives
$$
 \|\nu_n\|=\sum_{y\in V_{n+1}}(L_{n+1}(y)-L_n(y))
          \longrightarrow\sum_E\ell_E+\sum_C\ell_C .          \tag{4}
$$

Write $a_n(t)$ for the density from escaping components
alone. By [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_index|L15542 (1) and (2)]],
for every fixed $t>0$ we eventually have
$a_n(t)=W_n(t)=e(t)$. In fact all the crossings fit in
the list eventually, and the successive differences after
the period test then consist exactly of the sites added
in the qualifying escaping components. Thus
$$
             \liminf_n\int_0^\infty a_n(t)\,dt
                     \ge\int_0^\infty e(t)\,dt=\sum_E\ell_E
$$
by Fatou's lemma.

For each fixed cycle, all its odd sites eventually fit in
$V_{n+1}$. At each such site $y$, appending one return gives
$L_{n+1}(Sy)\ge L_n(y)+d(y)$. Since $S$ permutes these
sites, the sum of their interval lengths is at least
$\ell_C$. The intervals move to infinity since starting on
the cycle gives $L_n(y)\ge\lfloor n/p_C\rfloor\ell_C$.
These sites are all omitted from $W_n$ for $n+1\ge p_C$.

Apply the lower bounds on any finite set of cycles and let
it increase to all cycles. Together with the escaping part
they exhaust (4). In particular $\int a_n\to\int e$, and
$\min(a_n,e)\to e$ in first norm by dominated convergence.
Subtracting twice its integral from $\int(a_n+e)$ proves
$\|a_n-e\|_1\to0$. The total omitted from $W_n$ has lower
limit at least $\sum_C\ell_C$, so $\int(W_n-a_n)\to0$ as
well. The explicit cycle terms of $J_n$ increase to the
cycle part of $J$, whose integral is
$\sum_{C\ne C_1}\ell_C<\infty$. This proves (2) and both
first norm assertions.

For every bounded interval the contribution from cyclic
components tends to zero. Indeed take finitely many cycles
with sum of costs within $\epsilon$ of $\sum_C\ell_C$.
Their odd sites contribute outside this interval eventually,
leaving upper limiting mass at most $\epsilon$ from the rest
of the cyclic components. Since the whole cyclic contribution
has mass tending to $\sum_C\ell_C$, integration against any
continuous function on $[0,\infty]$ gives (1). The atom at
infinity is essential even for the component of one alone.

## 2. A finite identity and a moment estimate

For $f$ continuously differentiable on $[0,\infty)$ with
$f(0)=0$, put $B_n(f)=\sum_{y\in V_n}f(L_n(y))$. For
$y\in V_n$ and $j\ge1$ write $r_{n,j}(y)=M_n(y)/(y+jQ_n)$.
Because $Q_{n+1}=3Q_n$ and $M_n$ is periodic,
$$
 B_{n+1}(f)-B_n(f)=\int f'(t)\,\nu_n(dt)
       +\sum_{y\in V_n}\sum_{j=1}^2 f(-\ln(1-r_{n,j}(y))).    \tag{5}
$$
Indeed the integral compares the two depths on the same
longer list, and the two translates restore the old depth
on the part outside $V_n$. If $f'$ has a finite limit at
infinity, (1) makes the integral tend to
$$
              \sum_E f(\ell_E)+f'(\infty)\sum_C\ell_C.       \tag{6}
$$
All sums here converge absolutely since $f'$ is bounded.

Write $M=\lim M_n$ for the increasing limit on $\mathbb Z_3$.
For $1<s<2$ put $\rho_s=(3^{s-1}/(2^s-1))^{1/s}$. We show
$$
 \|M-M_k\|_s\ll_s\rho_s^k,\qquad
                \sum_{y\in V_n} M_n(y)^s\ll_s Q_n .           \tag{7}
$$
For a fixed word of $i$ gaps with sum $H$, the slope is
$3^i2^{-H}$. The inverse is integral at only one class
modulo $3^i$, since after clearing denominators its
numerator has coefficient $2^H$ on the target. Admission
of the word therefore has mass at most $3^{-i}$. Removing
the first edge of a maximizing path loses its additive
term propagated through the suffix, namely $3^{i-1}2^{-H}$.
The best shorter path does at least as well as this suffix.
Thus the increase $M_i-M_{i-1}$ is at most a third of the
greatest admissible slope. Bounding its $s$th power by the
sum over all words gives
$$
 \|3(M_i-M_{i-1})\|_s^s
 \le 3^{-i}3^{is}\left(\sum_{g\ge1}2^{-sg}\right)^i
 =\rho_s^{is}.
$$
Strict concavity of $\ln(2^s-1)-(s-1)\ln3$ between its
zeros at one and two gives $\rho_s<1$. Summing the norms
proves the first bound in (7) and boundedness in $L^s$.
The odd representatives below $Q_n$ give each residue
modulo $3^{n+1}$ once. Zeroing the multiples of three
therefore gives
$\sum_{y\in V_n} M_n(y)^s=(Q_n/2)\int M_n^s\,dm$.

## 3. The two new translates

By (4) in the [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|proof of L15542]],
$r_{n,j}(y)\le2^{-n}/(6j)$. For fixed $p>1$ choose
$1<s<2$ with $s\le p$. Then
$$
 \sum_{y\in V_n}\sum_{j\ge1}r_{n,j}(y)^p
 \le Q_n^{-s}\sum_{j\ge1}j^{-s}\sum_{y\in V_n}M_n(y)^s
 \ll_s Q_n^{1-s}.                                             \tag{8}
$$
The same bound holds for the sum of
$-\ln(1-r_{n,j})-r_{n,j}$ since this is $O(r_{n,j}^2)$.
Thus only the linear term needs evaluation at $p=1$ or for
the logarithm.

Set $k=\lfloor n/2\rfloor$. Replacing $M_n$ by $M_k$ in the
sum of $r_{n,j}$ over $j=1,2$ costs at most
$$
        \frac2{Q_n}\sum_{y\in V_n}|M_n(y)-M_k(y)|
          =\int |M_n-M_k|\,dm\ll_s\rho_s^k .
$$
Partition $[0,Q_n)$ into blocks of length $Q_k$. On each
block the sum of the numerator over units is
$(Q_k/2)\int M_k\,dm$. The factor $1/(y+jQ_n)$ varies by
at most $Q_k/Q_n^2$. Replacing it on each block by its
ordinary integral average thus costs $O(Q_k/Q_n)$ overall.
The two translates now give
$$
 \frac12\int M_k\,dm\int_{Q_n}^{3Q_n}\frac{dv}{v}
             = c+O_s(\rho_s^k).
$$

In (5) take $f(t)=(1-e^{-t})^p$ or $f(t)=t$. The derivative
at infinity in (6) is zero for the powers and one for the
linear function. This proves the increment limits in (3).
For $p>1$, (8) is also the error of replacing the finite
sum $Z_n(p)$ by the sum over all $U$. Finally the averages
of the increments give the limits after division by $n$.
