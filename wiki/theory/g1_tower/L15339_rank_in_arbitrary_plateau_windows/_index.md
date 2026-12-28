---
name: theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows
desc: |
  The cumulative powers on a fixed-depth plateau have
  almost full Hankel rank on a square set by the entry height.
  A determinant test then forces failures of local linear
  approximation at many depths of the doubling schedule.
tags: []
sources: []
id: L15339
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Set
  alpha=log_2 3, L=alpha d and a=floor L-2, d>=4 integral.
  Let X_0 follow N parity blocks 1^d 0^(a-d+b_i) with arbitrary
  bits b_i at fixed d. Put H=log_2(X_0+2), B_i=sum_(j<i)b_j,
  U_i=2^B_i and n=floor(H/L). If N>=2n-1, for each fixed
  c>1/sqrt(8 alpha) the matrix (U_(i+j))_(0<=i,j<n) has rank
  at least n-1-ceil(c n/sqrt d) eventually as d,n both tend
  to infinity. On the same first 2n-1 blocks, the powers
  2^(t_j-j) at successive odd shortcut dates t_j have rank
  (1-o(1))H/alpha in the most nearly square shapes.
  The finite test below allows arbitrary windows.
  If one fixed positive integer follows M=2^(d-6) such blocks
  at each successive depth d>=6, there is an absolute c_0>0
  such that for every sufficiently large integer Q at least
  c_0 Q^(20/111) (log Q)^(91/111) depths in [Q,2Q] fail one
  or both tests below. Infinitely often at least
  c_0 sqrt(Q log Q/(1+log* Q)) depths fail. Here log* counts
  binary log iterations until <=2. The proof includes the
  bound |d alpha-h| >> d^(-91/20) for integral d>=1 and h.
  The tests bound
  the range of permutation sums of B over leading squares
  and over one square per later center, with no common slope.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T02:28:05Z
updated: 2026-12-26T05:02:01Z
---

# theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|_proof]]: Weighted complementary minors bound a shortest relation.
The head identity forces high rank. A first discrepancy gives
a common center of nonsingular determinants, yielding a local
test and a bound on runs of passing depths.

[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/evidence/_index|evidence/]]: Exact checks of finite power rectangles, complementary
minors, the determinant alternative and numerical margins.

***

**Every sufficiently high plateau forces large rank on a
square of cumulative powers, even with freely chosen bits.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. All logs
are binary. Put
$$
 \alpha=\log 3,\qquad L=\alpha d,\quad a=\lfloor L\rfloor-2,
 \quad A=2^a,\quad D=3^d,\quad C=D-2^d,\quad g=D/A.
$$
Take any integer $d\ge4$. Consider a positive integer $X_0$
whose shortcut parity word starts with $N$ consecutive blocks
$$
 1^d0^{a-d+b_i},\qquad b_i\in\{0,1\},\qquad 0\le i<N.
$$
Write $X_i$ for the successive heads through the terminal
value $X_N$, $H_i=\log(X_i+2)$ and $H=H_0$. Put
$B_i=\sum_{j<i}b_j$, $U_i=2^{B_i}$. Use rational rank,
equivalently real rank. Each window can start afresh at its
own head.

For a start $s$ let $\Delta(s,k)$ be the range, maximum minus
minimum, of the numbers
$$
 \sum_{i=0}^{k-1} B_{s+i+\pi(i)}
$$
over all permutations of $0,\ldots,k-1$. One always has
$\Delta(s,k)\le\lfloor k^2/4\rfloor$. A range of at most $w$
for $B_{s+i}-\rho i$ on $0\le i\le2k-2$ implies
$\Delta(s,k)\le kw$ for any chosen slope $\rho$.

### Arbitrary windows

For $1\le m<h=N-m$ set
$$
 R_m=\frac{\Delta(0,m)+(m/2)\log(h+1)}{h+1-m}.
$$
Then $(U_{j+i})_{0\le j<h,\,0\le i\le m}$ has full column
rank if
$$
 \begin{aligned}
 ah+B_h&\ge H+m\log(g+2)+R_m,\\
 H_N&\ge Lm+m\log 3+R_m+\log(4/3).
 \end{aligned}
$$
The last entry of this matrix is $U_{N-1}$. The parity of
$X_N$ is unrestricted.

In particular set $n=\lfloor H/L\rfloor\ge1$. Given at least
$2n-1$ blocks, the leading square $(U_{i+j})_{0\le i,j<n}$
has rank at least $n-u$ where
$$
 u=1+\left\lceil\frac{7n}{L}
   +\sqrt{\frac{\Delta(0,n)+(n/2)\log(2n)}{2L}}\right\rceil.
$$
For every fixed $c>1/\sqrt{8\alpha}$ one may take
$u=1+\lceil cn/\sqrt d\rceil$ eventually as $d,n$ both tend
to infinity, at arbitrary relative rates.

### Every odd departure

The same blocks also give the whole list of powers on the
odd returns in [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_index|L15345]]. Write $t_j$ for the shortcut
time of odd departure $j$, starting at zero, and put
$G_j=2^{t_j-j}$. Use any $2n-1$ blocks. Let $r$ be the
rank of the $n$ by $n$ square on $U$, and $r'$ the rank
of the matrix of successive column differences of the
$n$ by $n$ square on $R_i=2^{(a-d)i}U_i$. Then for
**every** $h,k\ge1$ with $h+k=d(2n-1)+1$,
$$
 \operatorname{rank}(G_{i+j})_{0\le i<h,\,0\le j<k}
        =\min(h,k,r+(d-1)r'),\qquad r-1\le r'\le r.
$$
At $n=\lfloor H/L\rfloor$ this gives rank at least
$dn-du-d+1$ in the most nearly square shapes, hence
$(1-o(1))H/\alpha$ as $d,n$ both tend to infinity.
No record hypothesis or final odd site is required.

There is an exact comparison for the scaled sites as well.
Write $S$ for first odd return and put
$$
 Z_j=2^{t_j-j}S^jX_0,\qquad Y_i^*=R_i(X_i+1).
$$
Include $j=d(2n-1)$ in $Z$ by continuing to the next odd
site if necessary. Let $r''$ be the rank of the $n$ by $n$
square on $Y^*$. Then $r'\le r''\le r'+1$ and for
$h+k=d(2n-1)+2$,
$$
 \operatorname{rank}(Z_{i+j})_{0\le i<h,\,0\le j<k}
       =\min(h,k,r+(d-2)r'+r'').
$$
In particular the largest rank stays the same or gains
exactly one on passing from the powers to the sites.
For $n=\lfloor H/L\rfloor$ the central lower bound for
the sites improves to $dn-du-d+2$. This conclusion concerns
the guaranteed bound regardless of the actual rank of $G$.

### Successive depths

Suppose a **fixed** positive start follows $M=2^{d-6}$ such
blocks at each successive depth $d=6,7,\ldots$. Reset the
notation at each depth. Put
$$
 k_0=\lfloor 3M/(5d)\rfloor,\qquad k_1=\lceil80M/d\rceil,
 \qquad K=\lceil90M/d\rceil,\qquad
 w_d=\tfrac12(\alpha-1)d+\tfrac14\log d.
$$
Use only depths large enough that $k_0\ge1$ and $2K+1\le M$.
Call a depth good if both tests hold.

1. At the entry, $\Delta(0,k)\le k w_d$ for every
   $k_0\le k\le K$.
2. At every integer center $K<c\le M-K$ there is some
   $k_1\le k\le K$ with $\Delta(c-k,k)\le kd$.

Let $F(Q)$ count the depths in $[Q,2Q]$ failing at least
one test. Write $\log^*Q$ for the number of binary logarithms
needed to reach a value at most two. For integer $Q$,
$$
 \begin{aligned}
 F(Q)&\gg Q^{20/111}(\log Q)^{91/111}
                &&\text{for all sufficiently large }Q,\\
 F(Q)&\gg\sqrt{Q\log Q/(1+\log^*Q)}
                &&\text{for infinitely many }Q.
 \end{aligned}
$$
The implied constants are absolute. The starting threshold
can depend on the seed. The first estimate uses the elementary
bound $|\alpha d-h|\gg d^{-91/20}$ for all integers $d\ge1,h$,
proved in Section 8. The second only needs irrationality.

## What it says

A short recurrence for the powers would give a relation on
the integer heads. The first inequality forces it to vanish
and the second would force a root that shortens the recurrence.
This works without a balance condition.

There is also a way to test the required rank from above. The
proof gives a finite alternative for the determinants of the
heads multiplied by the powers. In the second test one may
choose the radius and the approximating slope separately at
each center. For the conclusion on infinitely many depths the
fractional parts of $d\log 3$ matter even though the bit
averages can change freely between depths.

## What it does not give

This leaves open the unrestricted doubling schedule and the
general question of escape. Large rank does not bound the
last successive minimum of a lattice of relations. The stronger
count holds along a subsequence of scales.

## What was on file and what is new

[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507]] gives the head identity and a conditional
lattice test. [[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_proof|The complementary minors in L14368]]
control a different list on ordinary orbits, with local
regularity in the nearly square conclusion. Here a shared
power of two and a bound on permutation sums give a rank
estimate for every bit word. The entry scale uses the actual
head at the chosen start.

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487]] uses spread and rational approximation.
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513]] gives a local slope test on short factors.
[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]] treats partial coverage under its slope
hypothesis and [[theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_index|L14347]] controls pieces of equal
weight. [[theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_proof|The first discrepancy calculation in L14094]]
connects a recurrence to another nonsingular square. Here it
gives many nonsingular orders with one center. Combining
the two bounds with the changes of depth forces many failures
of the stated local tests.

The rotation argument adapts the integral in [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]],
which gives an explicit one-sided estimate. Here the arithmetic
input is two-sided, with an unspecified absolute constant.
The lemma `lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`
gives the stronger exponent $4.12$ with additional inputs.
It transfers to the reciprocal slope since $h,d$ are
comparable near $\alpha$. The new claim concerns the
required failures on the doubling schedule.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research pages, library and pending changes were searched for
plateaus, rank, Hankel determinants, shifts, successive minima,
local slopes and the doubling schedule. The comparison concerns
this corpus. There is no claim of outside priority.

## Standing

Recorded at tier 0. Working notes on arbitrary bits and a
separate review supplied the starting recurrence argument
and the growth-root method. Independent Astra readers proposed
the permutation estimate, the finite square bound and the
common-center argument. Other Astra readers checked those
steps separately from the writers and the card's author.
The author rederived the inequalities and added the argument
with the rotation of $d\log 3$. Further Astra readers supplied
the two-sided estimate, improvements to both counts and the
exact formula on expanding to individual odd departures. The
author recomputed the arithmetic and the block contraction.
The finite computations check instances and constants. No independent verification record is filed.

**Dependency roles.** The proof includes the linear algebra,
divisibility and depth argument. The cited pages locate related
methods and results.

## How to verify

In the [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|proof]] check the last shift of the shortest
relation, the direction of the common divisor in the volume
bound and the first discrepancy after removing any initial
power of the variable. For the count, check both ends of the
interval of allowed growth at the chosen depths. The
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/evidence/_index|exact checks]]
test small words, including singular leading squares.

## Roadmap

A contradiction would follow from forcing the stated local
bounds often enough on a single integer orbit. A different
possibility is to rule out the forced nonsingular squares
directly, even when the permutation sums have large spread.
