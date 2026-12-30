# L11447 — Nested component partitions and a triangle bound

Research note U, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This proposed argument depends on the earlier work through T. It includes finite arithmetic checks. The mathematical argument has had neither external review nor proof-assistant verification.

## Result at the cutoff of N §1

Assume a dependence with exactly ten nonzero terms. Write $D$ for the reduced grid denominator, $m=\gcd(D,R)$ and $\ell=D/m$. The counts below are distinct integers passing the specified necessary conditions.

| Branch | T | U | Removed | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 1,237,891 | **1,162,753** | 75,138 | 60,123,528,465,000 |
| Nonzero drift | 383,256 | **364,839** | 18,417 | 3,831,100,416,000 |

The new test requires a single increasing sequence of graphs on the ten rows' residue classes. For example, once two classes have been connected by a path, a later threshold cannot put them in different components. A spanning forest already chosen on those classes can also be extended at later thresholds, which restricts how much new prime-power content the next edges can supply. A separate bound uses the three edge prices of a triangle together.

The two lists can overlap. A surviving integer does not necessarily have any compatible indices, order, drift or binary tape. Ten-row independence, full rank and Collatz remain open in this work.

## 1. Setting and inherited bounds

Use all the hypotheses and the sufficient lower bound on $n$ in N §1. Thus $p>3$ is prime, $R=\operatorname{ord}_p(8/9)>2n$, and the entries use the exponents $\binom{i-k}{2}+C_{i-k}-C_0$ on a common tape with binary increments. On O §1's lifted interval use a fixed ten-term relation with nonzero coefficients in $\mathbb Q(\alpha)$, where $\alpha^\ell=(8/9)^f\omega$ and $\omega$ is primitive of order $m$. The oriented indices start at zero, have gcd one and end strictly below $D/2$.

For $b\mid D$, put $B=D/b$ and $K_b=\mathbb Q(\alpha^b)$. A step is proper if $B>1$. The $j$ vertices are the occupied residues modulo $b$. Vertex $i$ has size $n_i$ and coefficient rank $r_i$ over $K_b$ as in T §1. Put $S=\sum r_i$ and $k_i=n_i-r_i$. A profile $P$ records all $(n_i,r_i)$ as a multiset. The pair of vertices $i,j'$ has order $d_{ij'}=b/\gcd(b,i-j')$, using residue representatives in the difference.

| Argument | Starting modulus | Current product $Z$ | Edge price $t_{ij'}$ |
|---|---|---|---|
| Zero drift, rotation | $D$ | $\varphi(D)/\varphi(B)$ | $\varphi(Bd_{ij'})/\varphi(B)$ |
| Nonzero drift, valuation | Each $\ell/c$ of R §3 | $b$ | $d_{ij'}$ |

Use every applicable $c$. When $9\nmid m$ use $\gcd(\ell,2)$ if $3\nmid m$ and $\gcd(\ell,4)$ otherwise. When $4\nmid m$ or $\ell$ is odd use $\gcd(\ell,3)$. When $m\equiv4\bmod 8$ and $\ell$ is even use $2\gcd(\ell,3)$. Keep R's nonzero rotation test unchanged.

Use the mean nullity lower bound $g$ from T §1. Take the maximum allowance from the individual losses. For losses $0,1,3,4$ the bounds are $1,2/3,1/1584,1/26812359$, respectively. For loss two they are $1/9,1/5,1/4$ at sizes $3,4,\ge5$. At proper steps include $2-\sum k_i$ and include $3/2$ if the minimum loss is zero and the maximum one. At $B=1$ strict width forces ten singletons and $g=1$.

For $j\ge3$ T §1 requires

$$
1\le C\,\mathbb E F(x),\qquad
F(x)=\sum_{i\ne j'}x_i x_{j'}/t_{ij'} . \tag{1}
$$

In rotation $C=S(S-g)/g$, and a probability vector $x$ varies with coordinate means $r_i/S$. In valuation $C=S^2/(2g)$ and $x_i=r_i/S$ is fixed. Both orientations count.

### Using the same rank data

Write $A(P)$ for a certified proper-step ceiling on either the product or an integer score. Pass from $b$ to $b/L$ by taking the lcm $L$ of selected edge orders. This forces every connected component of the selected edges to merge. Since $K_b\subseteq K_{b/L}$, the dimension of the combined coefficient span is at most the sum of the old ranks. Thus if $\Pi$ is the forced partition, the remaining quantity is bounded by $A(P/\Pi)$, where each block adds its sizes and ranks. This uses T §2's monotonicity under additional mergers and rank decreases. For a single subset $J$ use $P/J$ for merging just that subset.

A prime-power string removed in valuation has one factor $p'$ for each increment at the prime $p'$. In rotation its first factor is $p'-1$ if $p'\nmid B$, and otherwise all factors are $p'$. The scores give these factors the nonnegative weights in R's tables, with weight zero at 1. Let $P_{\min}(v)$ be the least product reaching weight $v$ when factors are allowed to repeat arbitrarily. This is the relaxation of R §4.

The certificate uses T's order on 500 profiles, followed by the $B=1$ entry. Each retained entry follows directly from T. For an improved entry the tests below only use already bounded children. The monotonicity inequalities are checked again. In particular no extra rank or condition at an unknown child is assumed.

## 2. Triangle bound for the full quadratic form

Suppose the current quantity exceeds the trial bound $z$. Put

$$
A_2=\max_{|J|=2} A(P/J),\qquad A_3=\max_{|J|=3} A(P/J).
$$

Every triangle has product of its three prices at least $K$, where

$$
K=\begin{cases}
\lfloor z^2/A_3^2\rfloor+1 & \text{product},\\
P_{\min}(2(z+1-A_3)) & \text{score}.
\end{cases}
$$

Indeed, each prime's largest order exponent on a triangle occurs on at least two sides, by adding the three signed differences. Each removed increment therefore occurs at least twice in the prices. The lcm merges all three vertices. This gives the claim by multiplication or addition of weights.

Let $u_0$ be the lower bound for a single price obtained from $A_2$. For the product start at $\lfloor z/A_2\rfloor+1$, and for the score at $P_{\min}(z+1-A_2)$. Strengthen it by the one-box test of §3. We claim that (1) fails if the integer interval

$$
u_0\le u\le U=\left\lfloor C(j-1)/j\right\rfloor
$$

is empty, or if both endpoints satisfy

$$
C(K+u^3)<2uK. \tag{2}
$$

**Proof.** Maximize $F$ over the simplex. Its maximum is at least $1/C$ by (1), so the maximizing support contains a pair. Write $w_{ij'}=1/t_{ij'}$ and $w_{ii}=0$. On the positive support the quantities $\sum_k w_{ik}x_k$ are all equal by varying two coordinates, and the common value is $F$ by taking the weighted sum. Choose a largest weight on this support, say $w_{ab}=1/u$. Then

$$
F\le(1-\sum x_i^2)/u\le(j-1)/(ju).
$$

This places $u$ in the displayed interval. For a third supported vertex $k$ put $v=w_{ak}$ and $w=w_{bk}$. Both are at most $1/u$, and $vw\le u/K$. Expanding $(1/u-v)(1/u-w)\ge0$ gives $v+w\le1/u+u^2/K$. The same upper bound holds for the two endpoints. Summing with weights $x_k$ gives $2F\le1/u+u^2/K$. The right side is convex for $u>0$, so its maximum on the interval is at an endpoint. This contradicts (2). The independent checker tests every integer in the interval.

## 3. When a component partition is possible

Let $G_h$ contain all edges of price at most the positive integer $h$. As $h$ increases its partition into connected components only coarsens. The following tests use the same trial $z$ as §2.

**Subset thresholds.** For $|J|=a\ge2$ put $d=A(P/J)$. Let $q_J$ be the least positive $h$ with $h^a d^2>z^2$ for the product. For a score take $P_{\min}(\lceil2(z+1-d)/a\rceil)$. As in T §4, a clique on $J$ or a cycle with exactly these vertices needs $h\ge q_J$. This follows from the multiplicities $a-1$ for clique increments or 2 for cycle increments.

**Forest capacity.** For a forced partition $\Pi$ put $s=j-|\Pi|$. Its spanning forest needs $s$ edges. The required removal is at least

$$
Y(\Pi)=\lfloor z/A(P/\Pi)\rfloor+1
\quad\text{or}\quad
Y(\Pi)=z+1-A(P/\Pi)
$$

for products or scores respectively. For each prime in the lcm assign its entire increment string to one forest edge achieving its largest exponent. The strings assigned to an edge have product at most its price. The assigned prime supports are disjoint. Let $U_s(h)$ be the maximum removable product or score with $s$ boxes of price at most $h$, allowing either first increment in rotation. This is S §3's calculation over the nine primes through 23. The empty capacity $U_0$ is 1 for products and 0 for scores.

Use the first $h\le80$ with $U_s(h)\ge Y(\Pi)$ as the threshold $H(\Pi)$ for a nontrivial partition. When none exists use at least 81 and the least integer with $h^s\ge Y(\Pi)$, or at least 81 and $P_{\min}(\lceil Y(\Pi)/s\rceil)$ for scores, taking the larger bound. An actual component partition must pass the threshold for **every nonempty subcollection of its nonsingleton blocks**, with all other vertices treated as singletons. Indeed a spanning forest on just those components already forces the corresponding mergers.

**Extending a forest.** Let $a<b'$ be two observed price thresholds at most 80. Suppose the component partitions have ranks $s$ and $r$, respectively, and let the later partition be $\Pi$. Choose a spanning forest of $G_a$. Add $r-s$ further edges of $G_{b'}$ to complete a spanning forest there. This is possible by connecting the existing trees inside each later component. The total removal is bounded above by

$$
U_s(a)U_{r-s}(b')\quad\text{or}\quad U_s(a)+U_{r-s}(b') . \tag{3}
$$

For the second part only the increments beyond the first lcm need to be assigned. At each prime take an added edge attaining the new maximum. The extra increments still have product at most that edge's original price. If a rotation string has already begun, the remaining first increment is the prime itself, one of the permitted choices. Thus (3) is valid even if prime supports overlap across the two stages. Discard a transition if this upper bound is below $Y(\Pi)$. Testing (3) only at adjacent observation times and only through 80 is a relaxation.

## 4. Bounding the mass along one path

At each threshold consider one proposed connected block $J$. All the clique and cycle tests in this paragraph are restricted to subsets of $J$. Let $W=\sum_{i\in J}r_i$, $R_J=\max_{i\in J} r_i$. For $i\in J$ let $\kappa_i$ be the largest size of an allowed clique subset through $i$, using 1 if none is available. Set

$$
L_J(h)=\sum_{i\in J}r_i(1-1/\kappa_i).
$$

For rotation use units of $S$ times expected ordered mass. The contribution of $J$ is at most $L_J(h)$. Indeed normalize $x$ on the block and apply T §5's local clique inequality there. In undoing the normalization one factor of the block mass can be bounded above by one, and the coordinate means give the claim. For valuation use units of unordered rank-pair mass. The bound is $\lfloor W L_J(h)/2\rfloor$, since the normalized rank vector on $J$ has denominator $W$. Also bound it by the sum of $r_i r_k$ over individually permitted unordered pairs inside $J$. Every labelled pair counts, including pairs of equal vertex types.

When no subset of $J$ yet permits a cycle, use T §5's additional forest bound. In rotation this is $W/2$ if $2R_J\le W$ and $2R_J(W-R_J)/W$ otherwise, by the tree bipartition and concavity argument. In valuation it is $R_J(W-R_J)$ by rooting the tree at a largest rank. Take the least applicable bound and sum over blocks, with zero for singletons. Denote the result by $M_\Pi(h)$.

### Which times to observe

Make a sorted list $h_1<\cdots<h_t$ of all nontrivial $H(\Pi)$ and all changes of the individual block mass bounds. Observe the graph at $e_i=h_{i+1}-1$ for $i<t$, and once at the fully included graph for the last interval. The last interval can be treated as extending to infinity. Before $h_1$ no edge can be present, since every pair separately needs its one-box threshold.

On $[h_i,e_i]$ the actual graph might change. Its mass is bounded by that at the right endpoint because edges only enter. The upper bound for that endpoint's partition is constant throughout the interval by construction. Consequently it suffices to choose the partition at the endpoint and charge

$$
M_{\Pi_i}(h_i)\left(1/h_i-1/h_{i+1}\right),\qquad 1/h_{t+1}=0.
$$

This is summation by parts on the integer edge prices. The procedure allows any eligible partition at the last interval, which includes the actual fully connected case.

### Dynamic program

Start with the singleton partition and value zero. At each interval, find the maximum previous value over all refinements of the proposed endpoint partition, including equality. Require the subcollection tests of §3 at the current endpoint and the extension test (3) when both endpoints are finite and at most 80. Add the interval charge. Infeasible states are dropped. Partitions related by permutations of identical vertex types share a state. Every actual labelled sequence maps to an admitted sequence, so this identification cannot discard a possible dependence.

Call the largest final value $I$. In rotation the necessary condition (1) becomes $(S-g)I\ge g$. In valuation it becomes $I\ge g$. A strict failure proves the entry. The forward program uses common denominators and integer arithmetic, while the checker builds refinements by subdividing blocks and evaluates the best suffix in reverse order.

## 5. What changed

The registration of all proper profiles follows T §2. The table gives the largest certified proper entry over all profiles of each length. These maxima are summaries. All child lookups in the calculation use the specific profiles.

| Groups | Zero-drift relative degree | Nonzero-drift valuation modulus |
|---|---:|---:|
| 1 | 1 | 1 |
| 2 | 52 | 44 |
| 3 | 1,496 | 616 |
| 4 | 40,968 | 8,433 |
| 5 | 1,147,104 | 116,640 |
| 6 | 32,118,912 | 1,749,600 |
| 7 | 899,329,536 | 23,124,156 |
| 8 | 25,181,227,008 | 255,019,003 |
| 9 | 506,036,450,304 | 1,984,506,260 |
| 10 | 9,853,247,109,888 | 17,860,556,340 |
| **Start at $B=1$** | **25,301,822,515,200** | **64,515,271,689** |

The checker classifies each of the 50,601 entries. It tests the triangle argument first on improvements. If that does not suffice, it compares the component calculation with and without the two path restrictions, holding the child entries fixed.

| Check used | Rotation | Valuation |
|---|---:|---:|
| Inherited from T | 19,604 | 27,222 |
| Triangle argument | 671 | 128 |
| Component bounds alone sufficient | 387 | 1,576 |
| Nesting needed in this comparison | 348 | 633 |
| Extension bound also needed | 32 | 0 |

Thus 3,775 entries tightened. In 1,013 of those comparisons a separate maximum at each threshold did not suffice. These are counts of certificate entries, not counts of removed denominators. Other proofs of the same entries may exist.

**Two examples.** The rotation test succeeds when $(S-g)I/g<1$. The values below are rounded upward to nine decimal places. The pass and fail decisions use the exact fractions.

| Proper profile and trial bound | Separate maxima | Nested | Nested with extension test |
|---|---:|---:|---:|
| Ten singletons, 9,853,247,109,888 | 1.004742909 | 0.996517801 | 0.996517801 |
| $(1,1),(1,1),(2,1),(3,1),(3,2)$ at 265,200 | 1.028926893 | 1.003395847 | 0.999607968 |

In the second example the nesting test still leaves a value above one. The capacity check on extending a forest is what makes the inequality strict.

## 6. Counts, reproduction and remaining issue

Use T §6's filters with the U product and score entries. In particular retain Q's prime support and exponent boxes, ordinary prime-power exclusion, the N lists for $m$, $\ell\ge26$ in nonzero drift, O's limit on the part of $\ell$ coprime to six, and R's nonzero rotation bound. At a zero-drift start use the unrestricted entry on $\varphi(D)$ and the proper bound after removing any single first increment. For each valuation start use the proper limit if $mc>1$, and otherwise the unrestricted one. Score tests use the same weight rows as R and include the proper bound after one first increment at unrestricted starts. Accept a nonzero-drift denominator once if at least one factorization $D=m\ell$ meets every condition.

The preliminary counts before the integer weights are 1,255,127 and 448,765. The final counts and largest integers in the opening table come from enumeration. The product limits in §5 apply to the relative degree or valuation modulus, not directly to $D$.

Extract the archive and use Python 3.10 or later with assertions enabled. These four commands in order reproduce the log using only the standard library.

    python -B baseS.py
    python -B verifyT.py
    python -B verifyU.py
    python -B auditU.py

The first two retain the earlier window calculation and check T's certificates. The next checks all improved entries against the triangle or path bounds and the inherited entries against T. The last compares the sets from two counting methods and verifies the compact masks against Stage T. The optional command below regenerates the U tables in the forward direction and compares them with the supplied files.

    python -B pathsU.py

The tables zcertU.json and vcertU.json use the same row and profile order as T. The first row is for products and the others correspond to zeroR.json or driftR.json. The masks zeroU.bin and driftU.bin use T's lexicographic order on the exponent boxes with the last prime varying fastest. Examples of lookup and export follow.

    python -B listU.py zero 60123528465000
    python -B listU.py drift 3831100416000
    python -B listU.py zero > zero.txt
    python -B listU.py drift > drift.txt

A lookup reports membership in the arithmetic candidate set. The archive contains no claim that any remaining integer realizes a dependence.

**Remaining issue.** The components must now be nested, but two edges inside a connected component can still be treated inconsistently at different thresholds. The extension test also bounds old and added capacity separately, allowing the same primes to be assigned optimistically in successive intervals. Tracking which prime exponents remain available on a single path would address that gap. The finite replays do not verify the preceding mathematical reductions.
