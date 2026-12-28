---
name: theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_proof
desc: |
  A positive discounted mass decreases in total. Delaying
  one such sequence by i terms costs at most twice i times
  its initial mass. This controls all row delays together.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_proof

[[theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_index|..]]

***

For [[theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_index|L16213]]
write $A=A_1$, $H=H_1$, and $e=e_1$ in the
[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_proof|entrance calculation]].
We first show that replacing the signed differences by this
positive input costs an absolutely summable error on increments.

## The dates of the sources

Recall $p_i(x)=[Sx\le3^i]\beta_i(x)$ for $i\ge1$ and put
$\sigma_i=Ap_i$. Write $U_m=\sum_{i=0}^m\beta_i$.
The periodic recursion gives
$$
 A\beta_0=\beta_0+\beta_1,\qquad
 A\beta_i=\beta_{i+1}+\sigma_i\quad(i\ge1).
$$
Indeed, the first equality uses $R_1(1)=1$. At $y>3^i$ all
parents exceed $3^{i-1}$ and at $y\le3^i$ all incoming terms
belong to $\sigma_i$. Thus
$$
 AU_m-U_{m+1}=\sum_{1\le i\le m}\sigma_i,\qquad
 q_1=Aw-w=\sum_{i\ge1}\sigma_i .
$$
The second series is absolutely summable, with
$\sum_i i\|\sigma_i\|_1<\infty$ by L16212. Since $U_m=w$
through $3^m$ and $U_m=u_m$ above it, iteration gives
$$
 Q_m=C_m+\sum_{1\le i<m}\ \sum_{0\le j<m-i}
                   \langle1,A^j\sigma_i\rangle,\qquad
 C_m=\sum_{y\le3^m,\ y\ {\rm odd}}(w(y)-1/y).
$$

Each centered row difference $\Delta_i$ on successive odd
sites has period $3^i$, mean zero, and partial sums bounded
by $3^i\eta_i$, where $\eta_i$ is its mean absolute value.
By partial summation, the tail of $\beta_i$ above $3^m$ is
$O(3^{i-m}\eta_i)$ when $i\le m$, and its entire sum in
increasing order is $O(\eta_i)$. Thus $C_m$ differs from a
constant by $O_B((1+m)^{-B})$ for every $B>0$. In particular
its successive differences are absolutely summable.

## Two changes with summable cost

For any finite positive mass $h$, the sequence
$\langle1,A^j h\rangle$ decreases weakly because $0<b<1$.
Comparing it to its shift by $i$ places, with initial zeros,
costs at most $2i\|h\|_1$ in summed absolute difference. This
follows by telescoping from date $i$ onward and bounding the
first $i$ places directly. Splitting into positive and negative
parts gives the same bound for a signed $h$. The differences
of $Q_m-C_m$ use this shift with $h=\sigma_i$ for each $i$.
They therefore equal $\langle1,A^m q_1\rangle$ up to an
absolutely summable error.

For an odd $x$ and the first label date $\tau$ in odd steps,
$$
 \delta_x-H\delta_x=(I-A)\sum_{j<\tau} A^j\delta_x .
$$
The sum has norm at most $16\log_2 x$. The signed input
$q_1+(I-A)Fw$ has a finite logarithmic moment by L16212
and $Sx\le2x$. Its image under $H$ is $e$. Integrating this
identity gives $q_1-e=(I-A)h$ for some $h\in\ell^1$.
Again by monotonicity on the two signs the sum in $m$ of
$|\langle1,A^m(I-A)h\rangle|$ is at most $\|h\|_1$.
This proves the claimed increment formula.

## Escape and the slope

By bounded convergence $a_m$ decreases to $\sum_z D(z)e(z)$.
Apply L16212 with payoff $D$ to identify this as $\kappa d(D)$,
since $B(x)D(\Lambda(x))=D(x)$.

A cyclic lap has positive loss, so $D=0$ on all eventually
periodic starts. Escaping paths have distinct odd sites, all
above $2^{32}$ by the descent check in the paper's
`conditional_product_bound` in
`paper/parts/p04_backward_tree/conditional_starts.tex`.
The same lemma gives $\sum 1/(3u)\le0.165$ on these paths.
Using $\ln(1+1/(3u))\le1/(3u)$ gives the lower bound. The
upper bound follows from $D\le1$. If there is an escaping
component it has positive density by L14133 and positive
$\varpi$-mass by L14130. At any head in that component
$D(z)\le b(z)<1$. As $e\le\kappa\varpi$ the upper bound
is strict. The increment limit also gives the slope by averaging.

## The two costs at finite time

For a head $z$, sum the surviving mass of one unit at dates
$0,\ldots,m-1$. Until entry on a cycle all departures are
distinct and greater than one, so the mass is between $27/40$
and one by the product lemma. This gives a contribution
comparable to $\min(m,t(z))$.

On a cycle write $K_C=k_C r_C$. For a whole lap
$0<K_C<\ln(40/27)$, using the product lemma unless the cycle
is one, when $K_C=\ln(4/3)$. A partial lap costs at most
$K_C$ in logarithmic loss. At $l$ steps from entry, complete
laps account for $\lfloor l/k_C\rfloor K_C$, so the mass
is comparable to $\exp(-l r_C)$ with absolute constants,
including the initial loss. Summing until date $m-1$ gives
a contribution comparable to
$\min((m-t(z))_+,1/r_C)$, since $0<r_C<1$.
Adding the first contribution permits replacement of
$(m-t(z))_+$ by $m$ at a cost of at most a factor two.

By L16212 and L14130 the initial mass at $z\in\mathcal H$
is comparable to $1/z$, and the total on a component to
$\rho_C$. There is no mass at the other sites. Sum and use
$Q_m=\sum_{j<m}a_j+O(1)$ to obtain the uniform comparison.

## The bounded case

A bounded subsequence from above implies summability of the
nonnegative $a_j$, hence convergence of $Q_m$ by the increment
formula. Otherwise $Q_m$ tends to positive infinity. The escape
criterion, monotone convergence, and the uniform comparison
reduce finiteness to no escape and convergence of both series
with $m$ removed. For the least odd site $h_C$ on the cycle,
$$
            r_C\le1/(3h_C),\qquad \rho_C\gg1/h_C .
$$
The second follows from L14133 since the least element of
the component is at most $h_C$. Thus the second series is
finite exactly for finitely many cycles.

Finally the first series implies $t(z)=o(z)$ on the heads.
An odd unit reaches its head within $16\log_2 x$ steps at
a site at most $x$. A multiple of three takes one odd step
to a unit of size at most $2x$. In converting an odd path
of $j$ steps to shortcut time, the duration is at most
$\log_2 x+j\log_2 3+\log_2(40/27)$ up to cycle entry,
by multiplying the steps and bounding the final site below
by one. Initial halvings cost at most $\log_2 x$.
This proves the final assertion.
