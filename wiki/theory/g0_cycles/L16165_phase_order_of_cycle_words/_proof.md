---
name: theory/g0_cycles/L16165_phase_order_of_cycle_words/_proof
desc: |
  Order the dates by the reduced rotation phase. Sum by parts across the
  fibers and charge the remaining variation to shifts between copies.
  Apply logarithm separation to the Euclidean quotient sum.
tags: []
sources: []
created: 2026-12-27T10:45:42Z
updated: 2026-12-27T10:47:11Z
---

# theory/g0_cycles/L16165_phase_order_of_cycle_words/_proof

***

For [[theory/g0_cycles/L16165_phase_order_of_cycle_words/_index|L16165]] we use the
notation and bounds of
[[theory/g0_cycles/L16164_height_and_mechanical_edits/_proof|the proof of L16164]].
In particular (3) bounds $S$ by the product of a mismatch count
and an identifying length, (4) bounds edit costs, and (7) separates
the logarithms. Use the continued fraction convention of §5 there.

Take a primitive positive rational return of reduced denominator $q$,
shortcut length $S$ and odd count $p$, with $D=2^S-3^p>0$.
Write $m=\gcd(S,p)$, $S=ma$, $p=mn$, $s=a/n$,
$\lambda=\lg3$, $\epsilon=a-n\lambda$, $\eta=m\epsilon$,
$\Lambda=\eta\ln2$, $X=p2^S/(3D)$ and
$y=\max(0,\lceil\lg(qX)\rceil)$, with $\lg=\log_2$.
The range of $s j_i-i$ over the lap is $W$, where $j_i$ counts
ones before date $i$. Write $d_r$ for Hamming distance to shift
$r$ and $t$ for the smaller positive representative solving
$nt\equiv\pm1\bmod a$. At $a=2$ the two choices coincide.

## Decomposition and discrepancy

Use $\alpha=n/a=[0;c_1,\ldots,c_l]$. Then $Q_0=1$, $Q_l=a$ and $B=\sum c_i$ is
also the digit sum for $a/n$. Every length $v<a$ can be written greedily in blocks of
lengths $Q_{l-1},\ldots,Q_0$. Just before using $Q_i$ the remainder is below
$Q_{i+1}$, so at most $c_{i+1}$ blocks are used. If the maximum digit is used the next
remainder is below $Q_{i-1}$, whenever that index exists. This is the finite Ostrowski
decomposition, and the same argument works for any starting date. At a multiple of the
base, first take whole blocks of length $a$.

On a $Q_i$ block the phases of the rotation by $\alpha$ are a translate of the $1/Q_i$
grid displaced in one direction by less than $1/Q_{i+1}\le1/Q_i$. This follows by
replacing $\alpha$ by $P_i/Q_i$ at offsets $0,\ldots,Q_i-1$. Consequently the count in
any half-open circular interval of length $z$ differs from $Q_i z$ by at most
two. Enlarge or shrink at one end by $1/Q_i$ and use the exact grid count, truncating
at the empty or full circle. The mechanical letters are visits to $[1-\alpha,1)$ after
a phase translation, giving the reference blocks. For an arbitrary candidate keep the
same partition and read its letters at those phases. For any half-open arc with
endpoints on the grid, a full block of $a$ dates counts its residues exactly. Summing
over the remaining blocks gives discrepancy at most $2B$ in that arc on any interval
of dates.

There is also a letter-by-letter description of the decomposition. Fix any phase of
the mechanical reference. Cut the candidate and reference at the same Ostrowski
boundaries. On a block of size $Q=Q_i$ use its actual incoming reference phase $\phi$
and form the length-$Q$ mechanical block of slope $P_i/Q$ with that same phase. In the
prefix floors for $j=1,\ldots,Q$, the arguments change by $j(\alpha-P_i/Q)$, all of
one sign and of magnitude strictly below $1/Q$ for a nonfinal column. The strict bound
follows from the complete quotient formula when $Q_{i+1}>Q_i$. In the possible case
$Q_{i+1}=Q_i=1$ it follows from $0<\alpha<1$. The final column gives no change. The
rational phases at these $Q$ prefix indices form a grid with spacing $1/Q$. At most
one floor can change, including a possible tie at the end. Taking differences gives at
most one interior adjacent swap or a single terminal letter change. This also works
for the ceiling coding by reversing the endpoint convention.

Thus each mechanical block is a convergent block with at most this boundary or
interior correction. The candidate can have arbitrary further defects. To quantify
them, concatenate the uncorrected convergent blocks on a partition of the lap into
$b_0$ blocks, allowing the greedy procedure separately on chosen arcs. If $E$
individual letters must be edited to give the candidate (unit edit distance), its
distance to the original mechanical reference is at most $E+2b_0$ by concatenating the
edits. Hence the first inequality in (4) still holds with $d=E+2b_0$. For a partition
into two arcs $b_0\le m+2B$ by the greedy bound. This comparison does not assume
a balanced candidate or the same number of ones in an uncorrected block.

## Variation in phase order, including multiple copies

Let $U=\min(d_t,d_{a-t})$ and set $d_a=0$ if $m=1$. We claim
$$
 W\le s\left(\frac{B U}{m}+\frac{m d_a}{8}\right),\qquad
 S\le U\left(y+\left\lceil s\left(\frac{B U}{m}
                                      +\frac{m d_a}{8}\right)\right\rceil\right).
                                                               \tag{5}
$$
For residue $r=ni\bmod a$, let $C_r$ count the ones among its $m$ dates. Either
shift $t,a-t$ bijects one fiber onto an adjacent fiber in phase order. Thus
$\sum_r|C_{r+1}-C_r|\le U$. For a time interval of length $v\le S$ let
$k_r$ count its dates in that fiber. The sums of $k_r-v/a$ on grid intervals are
bounded in magnitude by $2B$. Take partial sums in phase order, whose range is
consequently at most $2B$. By telescoping against $C_r$ after subtracting the midpoint
of the partial sum range,
$$
 \left|\sum_r (k_r-v/a)C_r/m\right|\le B U/m.
$$
In each fiber the actual number of ones in the interval differs from $k_r C_r/m$
by at most $m/4$. Indeed for $k=k_r$ the upper discrepancy is bounded by
$\min(k,C_r)-k C_r/m\le k(m-k)/m$, and interchange zeros and ones for the
other side. Only mixed fibers contribute and each costs at least two transitions under
shift $a$. This proves the bound on the discrepancy from $vp/S$. Multiply by $s$ and
choose a minimum-to-maximum interval for $W$. Equation (3) gives the second claim. The
triangle inequality gives $d_a\le d_t+d_{a-t}$. The term with $d_a$ bounds the
contribution of mixed fibers when the copies differ.

For $m=1$, the shifts $t$ and $a-t$ are negatives modulo $S$,
so $d_t=d_{a-t}=U$. Following the phase order visits each date
once and counts one transition at each end of each run. Thus (5) implies $S\le d_t(y+1+s B d_t)$. It quantifies the
denominator cost even if the word differs substantially from every mechanical word. In
phase order, $d_t/2$ is exactly the number of runs of ones. Under the ceiling condition
$0<S-p\log_2 3<1$ with $q$ bounded by a fixed polynomial in $S$, part (b)
therefore excludes a bounded number of arcs in that order as $S$ grows.

## Growth on principal and intermediate directions

Put $C=4.65=93/20$. By the logarithm bound in L16164, for the irrational $1/\lambda$
its consecutive denominators satisfy $Q_{i+1}\ll Q_i^C$. Indeed
$|Q_i\ln2-P_i\ln3|$ is at most $\ln3/Q_{i+1}$ and bounded below by a constant times
$Q_i^{-C}$ for large $i$ by that bound. Inverting the continued fraction of $\lambda$
just prepends zero. For a principal or intermediate endpoint the denominators agree
with this sequence until the possibly shortened last digit, so the same bound holds.
Each digit $c_{i+1}$ is at most
$$
 \min(K_0 Q_i^{C-1},a/Q_i)
$$
with an absolute $K_0$. Sum up to $Q_i\le a^{1/C}$ using the first term and
above it using the second. Every two indices grow by a factor at least two, so both
geometric sums are $O(a^{1-1/C})$. This proves $B\ll a^{1-1/C}$. In particular
at $m=1$ on the ceiling with $q$ polynomial, (5) gives
$d_t\gg a^{1/(2C)}=a^{10/93}$. Indeed either the linear term with
$y+1=O(\lg a)$ carries half of $S$ or the quadratic term does. This comparison
concerns rotations of one necklace at the indicated shifts.

More generally put $L=d_t+d_{a-t}$ for $m>1$. Then $U\le L/2$ and
$d_a\le L$. Also $m<1/\epsilon\ll a^C$ on the ceiling by the same bound.
Thus (5) gives
$$
 L\gg\min\{\sqrt a,\ m\sqrt{a/B}\}
$$
for polynomial $q$. In fact $S=ma$ and $y=O(\lg a)$, so
$ma\ll L\lg a+BL^2/m+mL^2$. At least one of the three terms
must be of order $ma$ or greater. For
**any** reduced ceiling base one still has $B\ll a^{1-1/(C+1)}$. To see this,
$|\alpha-1/\lambda|<1/a$. For a column with $Q_i$ small compared with $a^{1/(C+1)}$,
the lower bound $|P_i-Q_i/\lambda|\ge cQ_i^{-C}$ from that bound (adjust $c$ for
ratios outside the strip) gives $|P_i-Q_i\alpha|\ge(c/2)Q_i^{-C}$. Use the bound
$1/Q_{i+1}$ and sum as before up to that threshold. Above it sum $a/Q_i$. In
particular $d_t\gg a^{1/(2(C+1))}$ on arbitrary single-copy ceiling directions
at polynomial $q$.

## Finite tests for the exact core

Here $q=1$. The phase column bounds $d_t$ at $m=1$ and **the sum** $L$ otherwise.
Edits and swaps are relative to a mechanical reference. These are necessary lower
bounds for candidate words, independent of any stronger period exclusion. No row
asserts existence or a minimum attainable at clearing one.

| $S$ | $p$ | $m$ | $t$ | $B$ | $y$ | Phase | Edits | Swaps |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1539|971|1|485|19|19|8|33|24|
|13133|8286|1|1054|30|23|18|114|129|
|23673|14936|1|1054|40|27|20|155|194|
|24727|15601|1|1054|41|29|20|158|196|
|74181|46803|3|1054|41|29|116|287|464|
|296724|187212|12|1054|41|29|340|593|1301|
|125743|79335|1|50508|45|33|42|377|669|
|301994|190537|1|125743|47|40|64|592|1248|

The first three use digits $1,12,22$ in place of 23 in the column
$(24727,15601)=23(1054,665)+(485,306)$. Compute $y$ by integer shifts. Use (4) with
$\sqrt{2K}$ rounded up, and (5) with even Hamming distances. At multiples substitute
$2\lfloor L/4\rfloor$ for $U$ and $L$ for $d_a$ to obtain a necessary relaxed
inequality. For the next upper principal columns replace $y$ by
$\lceil\lg(p/\Lambda_-)\rceil$ using the positive rational lower enclosure in §6 of
the proof of L16164.

| $S$ | $p$ | $B$ | Upper bound for $y$ | $d_t$ at least |
|---:|---:|---:|---:|---:|
|17087915|10781274|103|50|324|
|272500658|171928773|110|57|1252|
|630138897|397573379|112|62|1884|
|10439860591|6586818670|128|70|7174|
|217976794617|137528045312|139|78|31456|
|8573543875303|5409303924479|151|87|189272|
