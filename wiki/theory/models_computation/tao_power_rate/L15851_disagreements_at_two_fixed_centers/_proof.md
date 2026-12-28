---
name: theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_proof
desc: |
  Sum over fixed cycles. Match the Gaussian width to a dense
  block for the converse. Translate the short list to nonnegative
  intercepts before using the fair-bit estimate.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_index|the statement]].
L15850 gives the fixed-cycle comparison. The density
partition uses L14130. For short lists we apply L15456
directly. Only the choice of the pair needs L15660.

## Offsets from periodic basins

Put $u=\log_2 S$, $\theta=\log_2 3$. For each fixed cycle
choose one site $y$ on it. The standardized cutoff of
L15850 (3) equals
$$
 \frac{2\gamma^{3/2}}{\theta\sqrt u}(2j-u/\gamma)
 \ \ge\ \frac{2\gamma^{3/2}}{\theta}(2/\alpha-1/\gamma)\sqrt u
 \ \longrightarrow\ +\infty .
$$
Thus only $o(S)$ offsets in that basin have yet to visit
$y$ by date $2j$. For those that have visited, L15850 (1)
and invariance of $f$ give the simultaneous equality of
labels outside another $o(S)$ exceptions. The bound on
$L$ is exactly the range there.

This proves (1) for $V$ and for each fixed finite union
of periodic basins. Each basin and their union $A$ are
invariant. By L14130 their densities are their probabilities
under one law on positive integers. There are at most
countably many cycles, and distinct basins are disjoint.
Approximate $A$ in that law from below by a fixed finite
union, use the bound just proved, and then increase the
union. The upper bound is the count of all offsets in
$A$. This gives (1) with no uniformity in the period
required. The complementary invariant set consists of
the escaping orbits, since infinitely many visits to a
finite set force a repetition.

Apply (1) with $L=1$. For opposite center labels, every
successful offset contributes exactly one to the combined
count. The remaining $o(S)$ offsets in $U$ each contribute
at most two. This proves (2).

## All growing windows

Fix $n$. Put $a_k=|f(3^k n)-f(n)|$ for integers $k\ge0$,
and zero at negative indices. The test
$x\mapsto|f(x)-f(n)|$ is invariant. Apply L15850 (4)
with this test and $b=0$. We may include all visitors
on the left by the preceding cutoff estimate. We may drop
the cutoff on the right by the same Gaussian tail bound.
With $\sigma=\sqrt{u/(4\gamma)}$ we obtain
$$
 D_V(j,n,S)=d_V\sum_{k\in\mathbb Z}
       \frac1{\sigma}\varphi\left(\frac{k-j}{\sigma}\right)a_k
       +o(1),\qquad d_V>0 .                                    \tag{5}
$$
If the right side of (3) holds, the interval
$|k-j|\le M\sigma$ has $o_M(\sigma)$ disagreements for
every fixed $M>0$, since $j/\sigma\to\infty$.
The largest weight is $O(1/\sigma)$. Sending $M$ to
infinity in the remaining Gaussian tails gives vanishing.

Conversely suppose some $\epsilon>0$ and arbitrarily large
$H$ admit $N$ with at least $\epsilon H$ disagreements.
Discard the first $\lfloor\epsilon H/2\rfloor$ indices,
then divide the rest into full consecutive blocks of
length $l=\lfloor H^{1/3}\rfloor$, dropping a last fragment.
At least $\epsilon H/2-l\ge\epsilon H/3$ disagreements
remain for large $H$. One full block has at least
$\epsilon l/3$ disagreements. Round its midpoint down
to an integer $j$, so $j\ge\epsilon H/2$. Take
$S=2^{4\gamma l^2}$, which is at most $2^{\alpha j}$
eventually. Then $\sigma=l$ and each weight on this block
is at least $\varphi(1)/l$. Formula (5) cannot tend to
zero. This proves (3).

For opposite labels the right side of (3) cannot hold
at both $n$ and $3n$. The intervals $1\le k\le H$ at
$3n$ and $2\le k\le H+1$ at $n$ compare the same sequence
of labels to opposite constants.

## A single class for the short lists

Drop $j\le5L+3$, costing $o(H)$ indices. Write $w=j+h$.
Adding $2^t z$ to an integer $x$ preserves the first
$t$ parities and adds $3^{J_t(x)}z$ to its site at $t$,
where $J_t$ counts odd departures. This follows by induction
even on signed integers using the same two branches.
Use $x=s$ and $x=-1$, the latter fixed with odd parity.
The preliminary endpoints in the second line of (4) are
$$
 3^{b+J_{2w}(s)}n+T^{2w}s,\qquad 3^{w+b}n-1 .
$$
If $s$ first reaches one at $t\le L$, then $T^{2w}s$
is one or two and
$$
 J_{2w}(s)-w=J_t(s)-\lfloor t/2\rfloor .
$$
Indeed the $2w-t$ remaining steps start with an odd
departure and alternate. Thus the absolute difference
is at most $L$.

All rows are now among $3^{j+r}n+c$ with
$-2L\le r\le3L$ and $|c|\le2^L$. Use the entire list
of integer pairs in these ranges. With
$V'=3^{j-2L}n-2^L>0$ the rows are
$$
 3^{2L+r}V'+(3^{2L+r}2^L+c).
$$
The intercepts are nonnegative, bounded by
$3^{5L}2^L+2^L$. There are at most $(5L+1)(2^{L+1}+1)$
rows. In L15456 (1) take its size parameter a sufficiently
large absolute multiple of $L+1$ to cover the count,
intercepts, and exponents. The initial width is $5L$.
The limiting mean width is $O(L+1)$, so on fair low
bits the expected number of classes minus one at $B$
is $O((L+1)/\sqrt B)=o(1)$.

Agreement of both endpoints and adjusted counts depends
only on $V'\bmod 2^B$. Indeed adding $2^B$ preserves the
parities and increases each endpoint by three to the power
of its adjusted count. Thus at most $o(2^B)$ residues
fail. For $B\ge3$ the order of three modulo $2^B$ is
$2^{B-2}$ by repeated squaring from $3^2-1=8$.
Odd multiplication and translation preserve multiplicities.
Since $H<2^{B+1}$, each residue occurs at most eight times.
This proves (4).

All original labels in (4) therefore equal $f(3^j n)$
on a good date. It differs from exactly one of two opposite
center labels. Finally L15660 supplies an odd $n$ with
the indicated bounds and labels from the least miss of
one. Choose it once, independently of every range above.
