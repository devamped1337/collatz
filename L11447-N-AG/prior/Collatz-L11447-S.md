# L11447 — Forests, cycles and simultaneous mergers on ten rows

Research note S, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This proposed argument uses the earlier reductions through R. There are exact arithmetic checks and two finite counts. The mathematical argument has had neither external review nor proof-assistant verification.

## Result

Assume an exact ten-term dependence under the hypotheses and large cutoff of N §1. Let $D$ be its grid denominator, $m=\gcd(D,R)$ and $\ell=D/m$. These are separate counts of distinct denominators passing the specified necessary conditions.

| Branch | R | S | Removed by S | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 1,510,438 | **1,342,654** | 167,784 | 139,209,950,880,000 |
| Nonzero drift | 634,945 | **426,267** | 208,678 | 9,988,780,032,000 |

In particular, at nonzero drift the number of prime factors of $\ell$ greater than three, **counted with multiplicity**, is at most ten. Nine suffice if $m>1$ or $\gcd(\ell,6)>1$. See §6.

The new restriction uses the fact that the pairs come from a single set of residue classes. For example, if three successive pairs form a triangle, a prime power in their least common multiple must occur on at least two of the sides. Even when there is no cycle, a forest with several edges has a limited capacity to remove prime powers. Each prime can contribute its largest exponent to the least common multiple only once.

These are still relaxations. A surviving denominator need not have any ten indices realizing the requirements. The branches may overlap and their counts should not be summed. Ten-row independence, full rank and Collatz remain open here.

## 1. Setup and inputs

Use the cutoff and notation of N §1 and the interval of O §1. The original prime $p>3$ has $R=\operatorname{ord}_p(8/9)>2n$. The common binary tape gives exponents $\binom{i-k}{2}+C_{i-k}-C_0$ in the cutoff-two matrix. The ten indices after the lift run from $a_0=0$ to $a_9=A<D/2$ and have gcd one. Over the rationals the multiplier satisfies $\alpha^\ell=(8/9)^f\omega$ with $\omega$ primitive of order $m$ and $\gcd(f,\ell)=1$.

At $b\mid D$ write $B=D/b$ and $K=\mathbb Q(\alpha^b)$. A step is proper if $B>1$. The $j$ vertices are the occupied residues $u$ of the indices modulo $b$. Their group sizes are $n_u$. The lifted coefficients in each group span a space of dimension $r_u$ over $K$. Put $k_u=n_u-r_u$ and $S=\sum r_u$. A single group implies $b=1$. For a pair put

$$
d_{uv}=b/\gcd(b,u-v).
$$

It is the least divisor $d$ of $b$ such that reducing modulo $b/d$ merges that pair. Reduction never separates a previous group. We strengthen two of R's arguments.

| Argument | Starting modulus | Current product $Z$ | Edge price $t_{uv}$ |
|---|---|---|---|
| Zero drift, rotation | $D$ | $\varphi(D)/\varphi(B)$ | $\varphi(Bd_{uv})/\varphi(B)$ |
| Nonzero drift, valuation | Each $\ell/c$ of R §3 | $b$ | $d_{uv}$ |

For clarity, R uses all applicable choices of $c$ below.

* If $9\nmid m$, take $\gcd(\ell,2)$ when $3\nmid m$ and $\gcd(\ell,4)$ otherwise.
* If $4\nmid m$ or $\ell$ is odd, take $\gcd(\ell,3)$.
* If $m\equiv4\bmod8$ and $\ell$ is even, take $2\gcd(\ell,3)$.

The valuation class assertion of R §3 holds on every divisor of each such starting modulus. We keep R's nonzero rotation test unchanged.

### Rank and mass

Use $g$ from R §1, a lower bound on the mean nullity over progressions modulo $b$. Explicitly take the maximum of the applicable entries. A group of loss $0,1,3,4$ gives respectively $1,2/3,1/1584,1/26812359$. Loss two gives $1/9,1/5,1/4$ at sizes $3,4,\ge5$. At proper steps also use $2-\sum k_u$ and, when the minimum loss is zero and maximum loss one, $3/2$.

The form of R §2 needed here retains the distribution of the projection diagonals. For $j\ge3$, writing $x$ for a probability vector on the vertices, we have

$$
\frac{1}{C}\ \le\ \mathbb E\sum_{u\ne v}\frac{x_u x_v}{t_{uv}}. \tag{S1}
$$

In the valuation case $x_u=r_u/S$ is deterministic and $C=S^2/(2g)$. This is the value-class collision inequality of R. In rotation $C=S(S-g)/g$ and the distribution can be chosen with **mean $r_u/S$ in each coordinate**. To see the latter, use the balanced projections from N §3 and R §2. Their diagonal entries $l_{ui}$ sum over $i$ to $r_u$, while $\sum_u l_{ui}$ tends to $S/Z$ at each of the $Z$ embeddings. Normalize each column by its own sum and take a convergent subsequence, possible in a finite product of compact simplices. Use the uniform distribution on the limiting columns. Their coordinate means are $r_u/S$. The projection trace upper bound before taking a maximum is $S^2$ times the expectation in (S1). The Gram lower bound is $Sg/(S-g)$. This proves (S1) with the asserted means. The same distribution works at all price thresholds.

## 2. A smaller base case in zero drift

With two groups retain 44 for valuation. For zero drift we can replace 80 by **52**. Here $Z=[\mathbb Q(\alpha):K]$. Suppose $Z\ge53$. The cases with a loss at most two already have $Z\le36$ by N. For the rest, O §§1–4 leave sizes $4+6$ or $5+5$. If the smaller coefficient dimension is one, the short-interval lemma of O gives the required bounds on 45 or 41 consecutive times because $Z>44$. O's contradiction applies.

The only other case is $5+5$ with both coefficient dimensions two. Every 27 consecutive times have at most four active times, by O §2 since $2\cdot26<Z$. On the periodic return delete those times. The fraction deleted from each row's mass is bounded by

$$
4\Big/\left(1+2\sum_{a=1}^{13}0.9428^a\right)<0.215
$$

by O §3. On the retained times the five rows in a group have rank at most three, so the ten pairs need a mean of at least $1/6$ in the squared harmonic test. Indeed the necessary sum is $5(5-3)/(2\cdot3)=5/3$. Write $H_0$ for O's full harmonic bound. The applicable upper cost is

$$
\min\left(1,\left(\frac{H_0(x)+0.215}{0.785}\right)^2\right).
$$

All unit rotations are available in zero drift. With O's 50,000 cells and integer rounding, baseS.py checks 794 reduced orders with $\varphi(N)<60\cdot2^{\omega(N)}$, where $\omega(N)$ counts distinct prime divisors. The largest primitive mean rounded upwards is $0.163200336$ at order 120. For all other orders the two-sided integral is below $0.142222292$, and the ordinary discrepancy adds at most $1/60$ as in P §7. Both bounds are below $1/6$. The sieve ends at 9,240 since six primes already give $\varphi(N)/2^{\omega(N)}\ge60$ and with at most five, $N/\varphi(N)\le2310/480$. This proves the smaller base case using only the ordinary orbit.

## 3. What one price threshold can contain

Fix an integer threshold $h\ge1$ and take the graph $G_h$ of edges with price at most $h$. Its rank $s$ means the number of edges in a spanning forest, equivalently $j$ minus the number of connected components including isolated vertices. This is a graph rank, separate from the coefficient dimensions. Let $k$ be the maximum clique size.

For an edge set let $L$ be the lcm of its orders $d_{uv}$. Replacing $b$ by $b/L$ merges every connected component. In particular a spanning forest of $G_h$ already gives all the merges needed to leave at most $j-s$ groups. It can also force further merges.

A prime $p$ with exponent $a$ in $L$ contributes a string of $a$ increments. For valuation they are all $p$. For rotation they are also all $p$ if $p\mid B$. Otherwise the first is $p-1$ and the rest are $p$. The product of increments is the removed factor $Z(b)/Z(b/L)$. In the weighted calculation use the sum of their nonnegative weights instead, with weight zero at 1. A first increment such as 12 for the prime 13 is a single factor. It is never refactored.

### A forest uses disjoint sets of primes after assignment

For each prime of the lcm of the chosen forest, assign its whole string to one forest edge attaining the maximum exponent. That edge contains every increment in the string. Hence the product assigned to it is at most its price, which is at most $h$. No prime is assigned twice. Empty assignments are allowed. Shared factors in the original prices do not invalidate this upper bound.

Let $U_s(h)$ be the maximum product, or maximum sum of weights, of such assignments to $s$ boxes, using the nine primes from P. Permit either first-increment choice in rotation, independently at each prime, and ignore the actual exponent ceilings. These relaxations only raise the maximum. For $h\le80$ the verifier computes the maximum as follows. For each support subset enumerate the possible single-box strings and keep the best product or score at that price threshold. Partition a subset of the nine primes across at most $s$ boxes, using disjoint supports. The generator adds one box at a time. The verifier starts with the largest available prime, either skipping it or fixing its whole box and recursing on the rest. Both optimize over all support subsets.

For example, in valuation at $h=13$, two boxes could each individually attain 13. Together they can remove at most $13\cdot12=156$, since each uses disjoint primes after assignment. The value 156 is attained in this relaxation by 13 and $2^2\cdot3$.

### Cycles and cliques

On a cycle of length $a$, for any prime of its lcm the maximum exponent occurs at least twice. If only one edge attained it, the sum of the other differences around the cycle would have higher valuation than that edge difference, which is impossible. On an $a$-clique the maximum occurs at least $a-1$ times by the partition argument of R §4. In both cases at least $a-1$ mergers occur. Multiplying prices on all edges of the cycle or clique therefore bounds the removed product by $h^{a/2}$. Summing edge weights gives the analogous bound $a/2$ times the largest score available on a single edge. These statements apply to the incremental factors, including the possible first factor one.

The cycle condition matters even in a graph with no triangles. Below the first permissible cycle threshold of any length the entire graph is a forest.

## 4. Mass supported by a graph

Order the coefficient dimensions as $r_1\ge\cdots\ge r_j$ and truncate sums at $j$. Write $M(h)=\mathbb E\sum_{uv\in G_h,\ u\ne v}x_u x_v$, counting both orientations. The clique bound of R gives $M(h)\le1-1/k$. We use the following improvements with the same graph.

**Rotation.** The nonisolated vertices form a set $I$ of at most $2s$ vertices. Apply the clique inequality after normalizing the mass on $I$, treating a zero sum separately. Since $0\le x(I)\le1$,

$$
M(h)\le(1-1/k)\mathbb E[x(I)^2]
\le(1-1/k)\sum_{i\le2s}r_i/S.
$$

**Valuation.** The weights are fixed. Complete each component to a clique. Identify one vertex of each component with a common vertex of greatest weight, deleting the old representative in each other component. The new center has at least the old representative's weight, and the remaining vertices of distinct components are disjoint. Thus no edge contribution decreases or gets counted twice. The resulting union has $s+1$ vertices. Completing it to a clique and taking the largest weights gives

$$
M(h)\le\frac{(\sum_{i\le s+1}r_i)^2-\sum_{i\le s+1}r_i^2}{S^2}.
$$

If the graph is a forest, root each tree and orient edges away from its root, choosing the greatest-weight vertex as root in its own component. There are $s$ distinct child vertices and none is that greatest vertex. Bounding every parent by $r_1$ gives the additional bound

$$
M(h)\le \frac{2r_1\sum_{i=2}^{s+1}r_i}{S^2}.
$$

Take the minimum of the applicable valuation bounds. All bounds used here are nondecreasing in the allowed graph rank and clique number. Also $k\le s+1$.

## 5. Finite certificates

For each of the two product problems and each of R's weight vectors let $A_i$ be a nondecreasing proper-step bound for at most $i$ groups. Begin at 1 for the product and 0 for the score. For two groups use §2, converting a product ceiling to a score ceiling with R's single-edge calculation. At a trial step with $j\ge3$ suppose the quantity exceeds the proposed integer $z$. Any strict merger lands at a proper step.

For every $a=2,\ldots,j$ let $q_a$ be the following threshold.

* For products, take the least positive integer $h$ with $h^a A_{j-a+1}^2>z^2$.
* For scores, take $P(\lceil2(z+1-A_{j-a+1})/a\rceil)$, where $P(v)$ is the least product of factors reaching weight $v$, allowing arbitrary repetition as in R §4.

By §3 an $a$-clique needs $h\ge q_a$. An $a$-cycle also needs $h\ge q_a$ when $a\ge3$. Thus $h<\min_{a\ge3}q_a$ guarantees a forest.

For each $s=1,\ldots,j-1$ a forest of size $s$ must remove at least

$$
Y_s=\lfloor z/A_{j-s}\rfloor+1\quad\text{in product},\qquad
Y_s=z+1-A_{j-s}\quad\text{in score}.
$$

Find the first $h\le80$ with $U_s(h)\ge Y_s$. If none exists use the larger of 81 and the least integer $h$ with $h^s\ge Y_s$ for products, or the larger of 81 and $P(\lceil Y_s/s\rceil)$ for scores. This last relaxation follows by considering the $s$ separate prices. A graph of rank $s$ contains forests of every smaller size. Therefore take prefix maxima of the resulting rank thresholds.

At a given $h$ take the largest rank and clique size still permitted by these tests, imposing $k\le s+1$. Use §4 to get an upper bound $U(h)$ on $M(h)$. With thresholds $h_1<\cdots<h_t$ where the bounds can change, and $1/h_{t+1}=0$, the necessary condition (S1) gives

$$
1\le C\sum_{i=1}^t U(h_i)\left(\frac1{h_i}-\frac1{h_{i+1}}\right).
$$

This is summation by parts on reciprocal edge prices. It uses one graph filtration on the same vertices. Before the first threshold the mass is zero. The verifier requires the right side to be strictly below one for every allowed size and rank pattern, giving the contradiction. For the unrestricted starting bound use only the density part of $g$ and test all group counts. The last entry of each certificate row is that unrestricted bound. The other ten entries are $A_1,\dots,A_{10}$.

| Groups | Zero-drift rotation product | Nonzero-drift valuation product |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 52 | 44 |
| 3 | 2,080 | 748 |
| 4 | 61,880 | 11,968 |
| 5 | 1,856,400 | 201,894 |
| 6 | 59,404,800 | 3,255,296 |
| 7 | 1,900,953,600 | 44,618,574 |
| 8 | 57,028,608,000 | 508,378,859 |
| 9 | 1,140,572,160,000 | 4,921,612,766 |
| 10 | 22,811,443,200,000 | 45,689,419,776 |
| **Unrestricted start** | **65,012,613,120,000** | **147,648,382,980** |

These numbers bound $\varphi(D)/\varphi(B)$ or $b$, respectively. They are not direct bounds on $D$. The opening table obtains the maxima for $D$ by the additional enumeration.

## 6. Counting and a useful special case

Start with exactly the Q and R filters as stated in R §5. Substitute the certified product bounds and score bounds from §5 above for zero rotation and nonzero valuation. Keep the same 41 and 58 weight vectors, in the same order. Keep the original nonzero rotation bound. For zero drift compare $\varphi(D)$ with the unrestricted starting bound and also divide it by the least first factor $p-1$ over $p\mid D$ to test the proper ten-group bound. For valuation compare each $\ell/c$ to the appropriate bound according to $mc>1$ or $mc=1$. For scores at unrestricted starts also subtract the least available first weight and require the proper ten-group bound. As in R, accept a nonzero-drift $D$ if any admissible $m$ passes every test. The degrees alone with the other preliminary filters leave 1,436,799 and 522,760, respectively, before the S weight tables.

For valuation, assigning one to primes at least five and zero to two and three gives the certificate

    0  2  3  4  5  6  7  8  9  9  11

The starting divisors $c$ have no primes above three. A proper start is available when $m>1$ or $\ell$ is divisible by two or three. This gives nine in those cases. Otherwise $m=1$ and $\gcd(\ell,6)=1$. Every available first prime then costs one unit. Deleting any one first increment leaves at most nine, proving the claimed bound of ten in general.

## 7. Reproduction and candidate access

Extract the ZIP into a directory and use Python 3.10 or later with assertions enabled. The scripts use only the standard library. Run these three commands to reproduce the packaged log.

    python -B baseS.py
    python -B verifyS.py
    python -B auditS.py

The first checks the new 27-time window. The second checks all 101 certificate rows, including the two product rows. It independently enumerates single-box choices from orders below 500, sufficient because $d/\varphi(d)$ is at most the product of $p/(p-1)$ over the nine primes. It also checks that none of the final proper or starting limits used for counting exceeds the corresponding R limit. The optional command below regenerates the certificates with a different recurrence and compares them with the supplied tables.

    python -B graphS.py

The main count splits the primes after seven and decomposes $D$ by possible $m$. The audit splits after five and generates candidates forward from $\ell$ and $m$. It compares exact membership sets and checks the stored binary masks. The certificates are zcertS.json and vcertS.json, with the respective product row first. Earlier arithmetic helpers and weight lists are included.

To check a single positive denominator or export one branch as one integer per line, use the following examples.

    python -B listS.py zero 139209950880000
    python -B listS.py drift 9988780032000
    python -B listS.py zero > zero.txt
    python -B listS.py drift > drift.txt

The two binary masks use one bit per exponent tuple in lexicographic order, with the exponent of 23 varying fastest and low bit first within each byte. The stream follows that order. A positive result means only that the integer passed the filters. Each list omits the underlying choices of indices and tape, and the drift list also omits the choice of $m$.

**Remaining gap.** The tests impose necessary conditions on one common graph at each threshold. They still maximize the possible mass separately at different thresholds and allow new rank patterns after a merger. A stronger test would keep the actual nested components and the coefficient dimension losses that have already occurred. The arithmetic replays do not certify the earlier mathematical reductions or supply that stronger compatibility argument.
