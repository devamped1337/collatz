---
name: theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/_proof
desc: |
  Bound the number of early minima, count fits within each run,
  then sum the positive increments over the few changes.
tags: []
sources: []
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/_index|the statement]].

The minimum exists since $2^{t/16}T^t x_j\ge2^{t/16}$.
Put $M=B-\lceil B^{3/4}\rceil$, positive for large $H$.

## Removing early dates

Discard $j<B^2$, costing $o(H/\sqrt B)$ positions.
For $t\le B$ we have $T^t x_j\ge2^{-B}3^j n$, above any
fixed finite target for large $H$. For the minimum, iterating
the two branches gives
$$
 0\le T^t x_j-2^{-t}3^{J_t(x_j)}x_j\le(3/2)^t
$$
by the error recursion $E'\le(3E+1)/2$, starting at zero.
Thus uniformly on the remaining positions and $0\le t\le B$,
$$
 \log_2(2^{t/16}T^t x_j)
 =\log_2 x_j-(15/16)t+\theta J_t(x_j)+o(1).
$$
Choose $1/2<\lambda<15/(16\theta)$. If the minimum occurs
at $t<M$, comparison to date $B$ forces
$J_B(x_j)-J_t(x_j)\ge\lambda(B-t)$ for large $H$.

Under uniform residues modulo $2^B$ the departure parities
are independent fair bits. Indeed, adding $2^t$ fixes the
first $t$ and flips the next by changing the site by
$3^{J_t}$. Induction gives every word once. For any
$\eta>0$ the probability of the above excess is at most
$$
 \left(e^{-\lambda\eta}\frac{1+e^\eta}{2}\right)^{B-t}
$$
by the exponential moment. For small fixed positive $\eta$
the base is less than one by its derivative at zero.

Since $3$ has order $2^{B-2}$ modulo $2^B$ for $B\ge3$
by successive squaring, an odd multiplier yields distinct
residues in each period. Each residue occurs at most eight
times on $I$ since $H<2^{B+1}$. Thus the fraction of indices
satisfying any parity test is at most eight times its uniform
residue probability. Summing over $t<M$ excludes only
$O(H\exp(-c_0 B^{3/4}))=o(H/\sqrt B)$ more positions for
some $c_0>0$.

## Counting fits

Partition the original interval, before deletions, into
the runs of L15661 at $M$. All retained members of each
run have the same record. Their paths agree at all dates
from $M$ onward, with equal adjusted counts. The earliest
minimum is in this common suffix, or in the visit case
the suffix determines the first hit or a common miss.
Therefore the number of changes is at most the number of
run boundaries plus twice the number of deleted positions.
L15661 (2) gives the claimed bound.

Put $K=1+\lfloor2W/c\rfloor$. In a run of length $l$
at most $K$ retained positions can fit within $W$, since
the first and last fits differ in target value by at most
$2W$. Multiplying the number of runs by $K$ and adding the
deletions proves (2) uniformly since $K\ge1$.

The number outside the band is at least
$$
                 \sum_{\rm runs}(l-K)_+-o(H/\sqrt B).
$$
The sum counts starting positions of windows of $K+1$
consecutive terms contained in one run. For $W=cx\sqrt B$,
apply L15661 (1) with shifts $0,\ldots,K$ and constants
zero. At most $K$ positions are lost at the right endpoint
of $I$. As $K/\sqrt B\to2x$, division by $H$ gives (1).

For the constraint of constancy on individual runs alone,
one can attain the count $\min(l,K)$ on every run with
$w_j=cj$. Assign the midpoint of the first and last target
values of the first $\min(l,K)$ positions of that run.
This permits separate assignments to distinct runs having
the same record, so it does not give an extremizing
function of the record.

## Positive jumps

In (3) all records are finite. Since $k_H\ge H$, the sum
of the positive increments is at least $H-k_1\ge H/2$
once $H\ge2k_1$. The number $N$ of such increments is
$O(H/\sqrt B)$ by the change bound and the finite table
for $C_n$. By Hölder their $p$th powers sum to at least
$(H/2)^p/N^{p-1}$, proving (3). At every unchanged record
the unadjusted count $k_j-j$ decreases by exactly one.
