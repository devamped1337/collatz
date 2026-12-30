# L11447 — Carrying coefficient ranks through successive mergers

Research note T, 29 December 2026. Supplement to [the cutoff-two problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This is a proposed argument conditional on the earlier reductions through S. It has arithmetic replays and a separate certificate checker. The mathematical proof has had neither outside review nor proof-assistant verification.

## Result

At the large cutoff of N §1, suppose a dependence has exactly ten nonzero terms. Write $D$ for the grid denominator, $m=\gcd(D,R)$ and $\ell=D/m$. The following are separate counts of distinct positive integers passing the filters.

| Branch | Stage S | Stage T | Removed | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 1,342,654 | **1,237,891** | 104,763 | 78,305,597,370,000 |
| Nonzero drift | 426,267 | **383,256** | 43,011 | 4,732,535,808,000 |

Stage S used one bound for each number of groups. Here a bound depends on the sizes of those groups and the dimensions of their coefficient spans. For example, in a proper zero-drift step with six singletons and two pairs, the certified ceiling on the relative degree is 22,619,520,000 when both pairs have dimension at most two. It drops to 11,038,809,600 when both have dimension one. A triple and seven singletons instead give a ceiling of 36,191,232,000 even if the triple has dimension one. Each example has eight groups.

The masks in the archive encode every remaining integer. They do not supply a realizing grid or tape. The two branches may overlap. Ten-row independence, full rank and Collatz are still open here.

## 1. Inputs and notation

Use N §1 in full, including its cutoff on $n$, with $p>3$ prime and $R=\operatorname{ord}_p(8/9)>2n$. The matrix uses the common binary tape and exponents $\binom{i-k}{2}+C_{i-k}-C_0$. Use O §1's lifted interval and a fixed relation over $F=\mathbb Q(\alpha)$ with all ten coefficients $c_i$ nonzero. The oriented grid has $0=a_0<\ldots<a_9=A<D/2$ and gcd one. We have $\alpha^\ell=(8/9)^f\omega$ for $\omega$ primitive of order $m$. In zero drift $\ell=1$ and $\alpha$ is primitive of order $D$.

For $b\mid D$ write $B=D/b$ and $K_b=\mathbb Q(\alpha^b)$. The step is proper when $B>1$. The $j$ vertices are the occupied residue classes of the indices modulo $b$. In group $u$ put

$$
n_u=\#\{i:a_i\equiv u\bmod b\},\quad
r_u=\dim_{K_b}\operatorname{span}_{K_b}\{c_i:a_i\equiv u\bmod b\},
\qquad k_u=n_u-r_u.
$$

Write $S=\sum r_u$ and $d_{uv}=b/\gcd(b,u-v)$. We use the two arguments of S §1.

| Argument | Initial $b$ | Current product $Z$ | Price $t_{uv}$ |
|---|---|---|---|
| Rotation in zero drift | $D$ | $\varphi(D)/\varphi(B)$ | $\varphi(Bd_{uv})/\varphi(B)$ |
| Valuation in nonzero drift | Each $\ell/c$ from R §3 | $b$ | $d_{uv}$ |

For the latter apply every available line. When $9\nmid m$, take $c=\gcd(\ell,2)$ if $3\nmid m$ and $c=\gcd(\ell,4)$ otherwise. If $4\nmid m$ or $\ell$ is odd also take $c=\gcd(\ell,3)$. For $m\equiv4\bmod8$ with $\ell$ even take $c=2\gcd(\ell,3)$. The valuation hypothesis holds on all divisors of these starts by R §3. The earlier nonzero rotation filter is unchanged.

Use the lower bound $g$ on mean progression nullity from R §§1–2. Losses $0,1,3,4$ supply $1,2/3,1/1584,1/26812359$ respectively, and loss two supplies $1/9,1/5,1/4$ at sizes $3,4,\ge5$. Take the maximum of available bounds. At proper steps also include $2-\sum k_u$ and, if the minimum loss is zero and the maximum one, $3/2$.

For $j\ge3$ the necessary inequality of S §1 is

$$
1\le C\,\mathbb E\sum_{u\ne v}\frac{x_ux_v}{t_{uv}}. \tag{1}
$$

In rotation, $C=S(S-g)/g$ and there is a distribution of probability vectors with $\mathbb E x_u=r_u/S$. In valuation, $C=S^2/(2g)$ and $x_u=r_u/S$ is fixed. The sum counts both orientations. The distribution in the first argument is the same across all edge thresholds.

## 2. The information that survives a merger

Suppose $L\mid b$ and pass to $b'=b/L$. Then $K_b\subseteq K_{b'}$ since $\alpha^b=(\alpha^{b'})^L$. Every original linear relation among coefficients inside a group persists. In particular if the new group $V$ is a union of old groups, their old bases still span its coefficients over the new field, so

$$
n'_V=\sum_{u\subseteq V}n_u,\qquad
r'_V\le\sum_{u\subseteq V}r_u,\qquad
k'_V\ge\sum_{u\subseteq V}k_u. \tag{2}
$$

This concerns the same fixed coefficients on the lifted interval. No change of the relation between successive steps is allowed.

Record a profile $P$ as a sorted multiset of pairs $(n_u,r_u)$. For a proper step its certificate entry $A(P)$ is an upper bound for the product or score. We impose two monotonicity requirements. Decreasing any rank by one while keeping it positive cannot increase the entry. Combining two pairs by adding both coordinates cannot increase the entry either. These requirements are conservative choices of bounds, enforced by the checker. They allow a child profile with additional coincidences or extra rank loss to be covered by the entry for the mandatory mergers alone.

For any partition $\Pi$ of the vertices let $P/\Pi$ consist of the sums of the pairs over each block, sorted. For a single subset $J$ write $P/J$ for merging exactly $J$ and keeping all other vertices separate. By (2), when the modulus forces at least the merges in $\Pi$, the remaining quantity at that proper step is at most $A(P/\Pi)$. This retains the identity of the blocks whose ranks have been added.

There are 500 profiles. Sort them first by group count, then by rank sum, then lexicographically. Every required smaller profile precedes the current one. For a fixed proper profile one tests the inequality for its exact ranks and also checks monotonicity against the preceding entries. This supplies the induction even when the tabulated pair ranks are merely upper limits. The all-singleton profile dominates every proper profile, since arbitrary sizes can be formed by additions and ranks subsequently reduced. At $B=1$ the strict width makes the all-singleton profile the only possibility. Its separate bound uses $g=1$.

## 3. Two groups

One group forces $b=1$ by the gcd condition. Its entry is one for products and zero for scores. With two groups the difference of the two residues is a unit modulo $b$, so $d_{12}=b$. Both arguments give the useful bound

$$
Z\le\left\lfloor r_1 r_2/g\right\rfloor. \tag{3}
$$

For valuation this is the collision estimate of R §2 with one pair. In rotation use the two-group diagonal balancing of N §3 with weights $1/r_1,1/r_2$. At each time the nullity is the dimension of intersection of the two modulated spaces. The trace of the product of their projections is at least that dimension. Balancing and averaging bound the trace from above by $r_1r_2/Z$ in the limit, since the phase ratios are distinct. This uses the dimension of the intersection even when it exceeds one.

Intersect (3) with the two-group results of O and S. In zero drift keep 52, and use 44 when $r_1r_2=1$ or 40 when the smaller rank is one and the product exceeds one. In valuation use 44 for product one and 40 otherwise. To see the last refinements, if a loss is at most two the old bound is already at most 36. Otherwise O's arguments need a 45-time window for rank product one and a 41-time window for higher products. In zero drift with smaller rank one, $Z>44$ or $Z>40$ respectively supplies the window by O §2. In valuation the full degree $b$ supplies the same windows via the periodic residue count. The zero-drift case with both ranks two uses S's 27-time test. For scores convert the resulting integer ceiling using the minimum product function in §4. Monotonicity can raise an entry above the bound for the exact ranks.

## 4. Thresholds with named components

At price $h$ let $G_h$ have precisely the edges with $t_{uv}\le h$. At a trial bound $z$ suppose the current product or score exceeds $z$. The following tests constrain this graph.

For each vertex subset $J$ of size $a\ge2$ set $d=A(P/J)$. Define $q_J$ for products to be the least positive integer $h$ with $h^a d^2>z^2$. For scores set

$$
q_J=P_{\min}\!\left(\left\lceil 2(z+1-d)/a\right\rceil\right),
$$

where $P_{\min}(v)$ is the least product reaching weight $v$ with unlimited repetition of the factors allowed in R §4, and weight zero on 1. In both cases a clique on $J$, or a cycle using exactly $J$ when $a\ge3$, requires $h\ge q_J$. Indeed the lcm of the edge orders forces all of $J$ to merge. Each prime-power increment in that lcm occurs on at least $a-1$ clique edges or two cycle edges. Use the product or weight argument of S §3 with the specific child $P/J$. Thus $G_h$ is a forest below the least cycle threshold. For a pair this also gives a necessary test on that individual edge.

For a candidate partition $\Pi$ into connected components with $s=j-|\Pi|\ge1$, a spanning forest has $s$ edges. Its lcm must remove at least

$$
Y=\lfloor z/A(P/\Pi)\rfloor+1\quad\text{in product},\qquad
Y=z+1-A(P/\Pi)\quad\text{in score}.
$$

Use the capacity $U_s(h)$ of S §3. Assign each prime's entire string of increments to a forest edge attaining its largest exponent. Assigned prime sets are disjoint. Each box has product at most $h$. The increments for prime $p$ are all $p$, except that in zero drift the first may instead be $p-1$. This latter number receives its own weight without further factorization. Maximizing the product or score over all such assignments gives $U_s(h)$. A necessary condition is $U_s(h)\ge Y$.

Test all thresholds up to 80. If none suffices, use at least 81 and also require $h^s\ge Y$ for product or $h\ge P_{\min}(\lceil Y/s\rceil)$ for score. In addition apply the same forest test to each nonsingleton block $J$ separately with $s=|J|-1$ and child $P/J$. A partition can enter the mass calculation only after all these tests allow it. This permits extra mergers in the actual reduction because the child bounds are monotone.

## 5. Bounding mass at each threshold

For each vertex $i$, let $\kappa_i(h)$ be the largest size of a subset $J$ containing $i$ with $q_J\le h$, using one if none exists. The following local clique inequality keeps the constraints for different vertices separate.

$$
\sum_{ij\in G_h,\ i\ne j} x_i x_j
\le\sum_i x_i(1-1/\kappa_i(h)). \tag{4}
$$

To prove it, maximize the left side minus the right side over probability vectors. For nonadjacent occupied vertices, transferring mass between them with their total fixed gives an affine objective. Move to an endpoint without decreasing it. Repeat until the support is a clique of size $a$. Then each occupied $\kappa_i$ is at least $a$ and the left side is $1-\sum x_i^2\le1-1/a$. This proves (4).

Let $W_J=\sum_{i\in J}r_i$ and $R_J=\max_{i\in J}r_i$. For each permissible partition sum the following bounds over nonsingleton blocks and take the maximum over partitions. Use zero for the empty graph.

**Rotation.** Work in units of $S$ times expected ordered mass. By (4) the local upper bound is $\sum_i r_i(1-1/\kappa_i)$. A connected block $J$ contributes at most $W_J$, since the square of its probability mass is at most its mass. If the graph must be a forest, the following stronger bound holds.

$$
\begin{cases}
W_J/2 & 2R_J\le W_J,\\
2R_J(W_J-R_J)/W_J & 2R_J> W_J .
\end{cases}
$$

Take the bipartition of the tree and let $X,Y$ be the two side masses. Its ordered contribution is at most $2XY\le 2XY/(X+Y)$, with zero when the denominator vanishes. The latter function is concave, for example by writing it as $(X+Y)/2-(X-Y)^2/(2(X+Y))$. Jensen's inequality and the coordinate means bound the scaled expectation by $2a(W_J-a)/W_J$ for the rank sum $a$ of the side containing a largest rank. Since $a\ge R_J$, maximizing this expression gives the displayed bound.

**Valuation.** Work with the integer sum of $r_i r_j$ on unordered edges. Formula (4) bounds this by $\lfloor S\sum_i r_i(1-1/\kappa_i)/2\rfloor$. Another upper bound is the sum on all individually permitted pairs. This last sum counts every labelled pair even if several pairs share the same profile types. A block contributes at most $\sum_{i<j\in J}r_i r_j$, or $R_J(W_J-R_J)$ for a forest by rooting each tree at its largest rank.

In each argument take the minimum of the local and component bounds and any additional pair bound just given. Call the result $M(h)$. For the distinct thresholds $h_i$ at which these bounds may change, form

$$
I=\sum_i M(h_i)(1/h_i-1/h_{i+1}),\qquad 1/h_{\rm last+1}=0.
$$

This sums the reciprocal prices by parts. Equation (1) requires $(S-g)I\ge g$ in the rotation units and $I\ge g$ in the valuation units. The certificate checks strict failure of the appropriate inequality, proving the proposed upper bound by contradiction. Component and local bounds are still allowed to take separate maxima as $h$ varies.

## 6. Numerical certificates and count

The largest entries at each group count are shown below. These maxima summarize the calculation. The induction uses the individual child entries.

| Groups at a proper step | Zero-drift relative degree | Valuation modulus |
|---|---:|---:|
| 1 | 1 | 1 |
| 2 | 52 | 44 |
| 3 | 1,496 | 621 |
| 4 | 41,888 | 8,664 |
| 5 | 1,256,640 | 125,307 |
| 6 | 40,212,480 | 1,797,120 |
| 7 | 1,206,374,400 | 24,842,410 |
| 8 | 36,191,232,000 | 273,968,332 |
| 9 | 651,442,176,000 | 2,221,972,700 |
| 10 | 12,818,934,374,400 | 20,922,285,462 |
| **Start with $B=1$** | **37,132,204,032,000** | **71,103,126,400** |

Use S §6's counting rules with these new product and score bounds. In particular use the Q exponent boxes and ordinary prime-power exclusion, the N lists of $m$ and lower bound $\ell\ge26$, O's bound on the part coprime to six and R's nonzero rotation bound. At the zero-drift start test $\varphi(D)$ and also the proper limit after removing any one first increment. At the valuation starts test each $\ell/c$ with the proper limit if $mc>1$, otherwise the separate starting limit. Apply the same integer weight lists as S, including the proper score limit after deleting one first increment at unrestricted starts. A nonzero-drift denominator is counted once if at least one permitted $m$ passes all its tests.

The preliminary counts before the integer weights are 1,310,594 and 460,754. The final counts are 1,237,891 and 383,256. The starting product bounds are on $\varphi(D)$ or a valuation modulus. The maxima in the opening table are on $D$ itself after enumeration.

## 7. Replay and access to the lists

Extract the ZIP and run Python 3.10 or later with assertions enabled. No third-party packages are required. These commands in order reproduce the packaged log.

    python -B baseS.py
    python -B verifyT.py
    python -B auditT.py

The two certificates are zcertT.json and vcertT.json. Each starts with the product row, then one row per weight vector in zeroR.json or driftR.json. A row contains the 500 entries in the order of §2 and the final entry for $B=1$. The optional command below recomputes the tables and compares them to the supplied files.

    python -B statesT.py

The generator uses addition of one vertex at a time for partitions, and bins of disjoint prime supports for the forest test. The checker enumerates profiles recursively, constructs blocks by multiplicity, checks the number of labelled coarsenings against the Bell numbers and enumerates individual labelled pairs. It independently computes capacities by choosing the box of the largest unused prime. It checks 21,042 rotation entries and 29,559 valuation entries, with exact arithmetic. The numerical tests verify the finite inequalities assuming the proposed mathematical reductions.

The two counting implementations compare exact sets. One splits the primes after seven and tests decompositions of $D$. The other splits after five and generates $D=m\ell$ from admissible choices in nonzero drift. The audit checks both binary masks against the counted sets and verifies inclusion in the Stage S masks. These are examples of lookup and export.

    python -B listT.py zero 78305597370000
    python -B listT.py drift 4732535808000
    python -B listT.py zero > zero.txt
    python -B listT.py drift > drift.txt

The binary format is unchanged from S. One bit indicates survival for each exponent tuple from the Q boxes, in lexicographic order with 23 varying fastest and the low bit first within a byte. A lookup outside the boxes returns excluded. If using the older listS.py included for the audit, it reads the previous masks.

**Remaining issue.** Rank losses now persist under every mandatory merger, but the method still permits the maximizing component partition to change independently at successive price thresholds. A single real grid would supply a nested sequence of connected components and one compatible set of pair orders throughout. The filters do not establish the existence of those data.
