# L11447 · Compatible merges and an odd-prime bound

**Stages AE–AG · 30 December 2026.** Research supplement to the [pinned cutoff-two problem](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md).

| Stage | Change | Removed | Zero-drift denominators left |
|---|---|---:|---:|
| AD | Starting list | — | 824,133 |
| AE | Keep the first two edges consistent with the later merges | 3,469 | 820,664 |
| AF | Require reciprocal tree weight at least $6/19$ in the odd-prime test | 13,791 | 806,873 |
| AG | Allocate distinct tree slots to two groups | 17,708 | **789,165** |

The three tests remove **34,968 distinct denominators**, 4.24% of the starting list. The largest survivor is still 22,223,199,398,400. Nonzero drift remains unchanged at 44,535 with maximum 20,756,736,000. The two lists may overlap. A survivor passes necessary tests and need not support any actual configuration. This is conditional progress on the ten-term dependence problem. The argument has no Lean certification or external review and leaves Collatz unresolved.

**Correction during development.** A preliminary AG run compared the required split fraction with half the available weight. The valid upper bound is twice that weight. This arithmetic mistake affected both preliminary implementations. The earlier figure of 128,028 exclusions is withdrawn. The values above use a fresh run from the AF mask and a separate exact verifier that skips the aggregate shortcut entirely. Section 5 includes a case that the incorrect comparison rejects.

## 1. Common setting

Use N through AD at N's large cutoff for a dependence with exactly ten nonzero terms on the common binary-increment tape. Work in zero drift. The oriented grid has $0=a_0<\cdots<a_9<D/2$ and gcd one. For each prime $q\mid D$ write $b=D/q$, $\zeta=\alpha^b$, $K=\mathbb Q(\zeta)$ with $\alpha$ a primitive $D$th root. Use the fixed nonzero lifted coefficients $c_i\in\mathbb Q(\alpha)$.

As in AD, keep the possibility of coincident indices modulo $b$ for odd $q$ if the AA upper table for a single merged pair admits the initial word. Width forbids this possibility at $q=2$. All new tests below concern ten distinct residues modulo $b$.

An edge $ij$ has order $d=b/\gcd(b,a_i-a_j)$ and price $t(d)=\varphi(qd)/\varphi(q)$. Process edges by increasing price and then order, accepting each which joins two different components. Break remaining ties arbitrarily. Write $w_1\ge\ldots\ge w_9$ for the reciprocals of the nine accepted prices and $S=\sum w_j$. At any reciprocal threshold the accepted edges at or above it have the same components as all edges at or above it.

For a subset $U$ of $n$ vertices define $S_U$ by applying the same rule to the induced complete graph. Write $r_U(\tau)$ for the rank over $K$ of the list $(c_i\alpha^{a_i\tau})_{i\in U}$. The rotation estimate from AB gives
$$
 S_U\ \ge\ n\,\mathbb E_{\tau\bmod b}[1/r_U(\tau)]-1. \tag{1}
$$
Use AB's diagonal balancing with weights $1/n$ on $U$ and zero elsewhere. Keep the pointwise lower bound $1/r_U(\tau)$ on the trace of the squared trace-one operator before averaging. The diagonal contributes $1/n$. Integrating the component bound for the ordered off-diagonal terms on $U$ gives at most $S_U/n$. This proves (1). Separate subsets can use separate balancing.

## 2. AE fixes the first two edges and tests all subsequent component sizes

Use AD's two initial orders $a,c$ in the prescribed sorting order. Branch on whether the two edges meet or are disjoint. Retain that choice for **every** later edge. It must pass the corresponding table at $\operatorname{lcm}(a,c)$. For each possible later order, use the single-edge, pair and triple tests in AD with this choice fixed. Distinct edges may have equal orders.

Through a given price threshold let $H$ be the lcm of all eligible later orders. If the tree contains $r\ge3$ accepted edges through that threshold, the following requirements hold for its first $r$ edges.

| Retained forest | Number of edges | Multiple of every retained order |
|---|---:|---|
| All | $r$ | $L=\operatorname{lcm}(H,a,c)$ |
| Omit the second | $r-1$ | $\operatorname{lcm}(H,a)$ |
| Omit the first | $r-1$ | $\operatorname{lcm}(H,c)$ |
| Omit both | $r-2$ | $H$ |

For any row with edge count $k$ and multiple $M$, all vertices in a component agree modulo $b/M$. Thus some full-rank profile of $10-k$ components must admit AA's suffix $W_M$ by inheritance, which allows further mergers and rank loss. Every component has size at most $M$ by distinctness modulo $b$. At $k=9$ require $M=b$ by gcd one. At equal multiples a check at the larger edge count implies the weaker requirement by splitting components. The forward code uses the weaker capacity bound $(10-k)M\ge10$. The replay checks individual sizes.

Record events when $H$ grows. At each event bound the number of accepted edges by these four tests. A fixed history of binary component merges must also admit its **particular sorted component sizes** at $W_L$ at each rank. Use the first event admitting the rank and those sizes, raised to at least the previous price. These prices are lower bounds because the actual history passes all requirements at its true thresholds. Processing equal prices one at a time is harmless, as the last event at that price includes all eligible orders through it.

Retain only histories with the designated first two edges meeting or disjoint. Up to renaming leaves there are 1,385 meeting and 6,551 disjoint histories. For each history use the endpoint tests of AB and the joint weights of AD. For a merge of groups of sizes $s,t$ at reciprocal bound $w$, add $w(1/s-1/(s+t))$ to each fee on the first side and its counterpart on the second. For the resulting fee vector $z$ require
$$
 \min_{\beta_i\ge0,\ \sum_i\beta_i=1}\sum_i(\beta_i^2+z_i\beta_i)\ \ge\ 1/8 .
$$
AD §1 proves the minimization formula. Passing with a partial score can justify early retention since further fees are nonnegative. Rejection must cover every branch. The lcm still collects potentially incompatible later orders, so passing remains only a necessary test.

## 3. AF gives a stronger bound at every odd prime

Use the distinct-residue case for an odd prime $q$. Put $r(\tau)=r_{\{0,\ldots,9\}}(\tau)$. On times $\tau+bk$, the lifted relation of N and R supplies kernel vectors with entries
$$
 u_i(k)\,\zeta^{a_i k},\qquad u_i(k)\in\mathbb Q_{>0}.
$$
Here the positive rationals are powers of $8/9$ and the interval includes a complete block of $q$ consecutive values of $k$. The time matrix has these vectors as columns in the kernel of the $K$-linear map with columns $c_i\alpha^{a_i\tau}$. At least two rates $a_i\bmod q$ occur by gcd one. Rows of distinct rates are independent, giving $r(\tau)\le8$.

**At least three rates.** Choose three rows with distinct rates and three consecutive times. Expand the determinant in powers of $\zeta$, reducing exponents modulo $q$. Oppositely signed terms correspond to permutations differing by a transposition. Their exponent difference is a nonzero rate difference times $\pm1$ or $\pm2$, nonzero modulo the odd prime. The rational coefficients after collecting powers therefore include strictly positive and strictly negative entries. The only rational relation on $1,\zeta,\ldots,\zeta^{q-1}$ is a multiple of the all-ones relation. The determinant is nonzero. Thus $r(\tau)\le7$ everywhere and $S\ge3/7$ by (1).

**Exactly two rates.** Let $A,B$ be the fixed groups. A residue is split when both groups of coefficient columns are separately dependent over $K$. Write $\rho$ for the fraction of split residues. At a residue with $r(\tau)=8$ the time matrix has rank exactly two. One row from each group forms a basis. Every further row of the first group is proportional to the basis row of that group. Otherwise after removing the common phase a fixed complex linear combination of two positive real sequences would be a nonzero constant times a positive sequence rotating through all $q$ directions. Two fixed rays generate a cone contained in a closed half-plane through the origin. No regular $q$-gon with $q\ge3$ fits in such a half-plane. The other group obeys the same restriction. The two independent basis rows now imply that the column span contains a nonzero vector on each group separately. Both groups are dependent as claimed.

At nonsplit residues $r(\tau)\le7$. Therefore
$$
 S\ge(1-\rho)\frac37+\rho\frac14.
$$
For $\rho>0$ both group sizes $m,n$ are at least two. Apply (1) separately to the groups. On split residues each group loses at least one dimension. Thus $S_A\ge\rho/(m-1)$ and $S_B\ge\rho/(n-1)$. Their two internal trees form a forest whose weight is at most $S$ by comparing edge counts above each threshold. Since $(m-1)+(n-1)=8$,
$$
 S\ge S_A+S_B\ge \rho\left(\frac1{m-1}+\frac1{n-1}\right)\ge\rho/2 .
$$
This last bound holds trivially for $\rho=0$. The larger of the two lower bounds is minimized at their intersection $\rho=12/19$. This proves the necessary condition
$$
 \boxed{S\ge6/19}.
$$
It also holds with three or more rates. In particular the cheapest accepted price is at most 28. AF tests this condition at odd primes using AD's order search on the AE survivors. Coarser reciprocal upper bounds are safe since rejection requires failure even with those bounds.

## 4. AG allocates separate slots to the two groups

For the two-rate case at a nonsplit residue, at least one of the groups is independent as a list of coefficient columns. Say it is $A$. There is a $K$-linear functional on the ambient field selecting a chosen column of $A$ and killing the rest of $A$. Apply it to the lifted relation on the progression and divide by the phase of $B$. This expresses a vector
$$
 (u_i(k)\,\zeta^{e k})_k,\quad e\not\equiv0\pmod q ,
$$
as a $K$-linear combination of the rational amplitude rows of $B$. Its coordinates span at least $q-1$ rational dimensions, since each is a nonzero rational multiple of a power of a primitive $q$th root and the progression covers all powers. A combination of $s$ rational rows has coordinates in the rational span of its $s$ coefficients. Taking a rational row basis therefore gives amplitude row rank at least $q-1$. This rank is unchanged on extending scalars to $K$ and restoring the common phase of $B$ on each time column. The kernel dimension is at least $q-1$, giving $r(\tau)\le11-q$.

Use the following conservative upper bound $R$ at nonsplit times, together with $r(\tau)\le8$ at split times. For $q=3$ take $R=7$ by §3. For $q=5$ take $R=6$. For $q\ge7$ take $R=4$. If there can be no nonsplit times, the bound is vacuous and $\rho=1$.

Write $U_{10}=S$, $U_9=S-w_1$, $U_8=S-w_1-w_2$. For nine vertices delete one endpoint of the first edge. For eight, when the first two edges are disjoint delete one endpoint of each. If they meet, delete the two outer endpoints. At every threshold the rank of the retained graph drops by at least one for each of those edges present. In the disjoint case the component of each deleted endpoint still contains its partner, and in the meeting case the shared vertex remains. Thus the restricted tree sums are bounded above by the stated $U_n$ after integration, even when additional edges connect the components.

By (1) these upper bounds must satisfy
$$
 U_n\ge n\left(\frac{1-\rho}{R}+\frac{\rho}{8}\right)-1,\qquad n=8,9,10.
$$
Define the required fraction
$$
 D_R=\max\left(0,\ \max_{n=8,9,10}\frac{n/R-1-U_n}{n/R-n/8}\right).
$$
If $D_7=0$, the three-or-more-rate case is still possible under these bounds, so retain the price list. If $D_7>0$, that case is impossible by §3 and (1). The remaining case has two groups and $\rho\ge D_R>0$.

The two internal trees together have eight edges. In decreasing order their weights are bounded slot by slot by $w_1,\ldots,w_8$. Indeed above every threshold their union is a forest in the threshold graph and cannot have more edges than its forest rank. Put $P=\sum_{j=1}^8 w_j$. If the smaller group has $k+1$ vertices, it uses $k$ slots with $1\le k\le4$. Choose their index set $I$, and write $A_I=\sum_{j\in I}w_j$. Section 3 implies the necessary test
$$
 D_R\le \min\{1,\ k A_I,\ (8-k)(P-A_I)\}\quad\text{for at least one }I .
$$
In particular $P\ge D_R(1/k+1/(8-k))\ge D_R/2$, giving $D_R\le 2P$. The exact verifier tests the subsets directly. The full allocation condition is coordinatewise monotone in the reciprocal upper bounds, since increasing any individual slot weakens the demand and increases one of the assigned sums. This justifies early rejection using the current price for every unfilled slot, subject to AD's final prime-power constraint.

## 5. Worked cases

* **AE.** For $D=2,575,880,582,275$ at $q=5$, the first orders 13 and 19 must meet in the surviving preliminary branch. The unrestricted history bound is about 0.12503124. With the shape tests 355 of 1,385 histories pass the preliminary inequalities and the largest minimum among them is about 0.12470232, below $1/8$.
* **AF.** For $D=438,515,548,471$ at $q=7$, the remaining reciprocal upper sum is $102459593/325506480\approx0.31476975$, below $6/19$.
* **AG.** For $D=558,938,592,597$ at $q=3$, the price bounds are $(6,16,18,22,272,294,294,506,4624)$. The demand is $56509273/82914678\approx0.681535$. The total bound $2P\approx0.685264$ allows it. The best possible allocation supplies only $2251/3366\approx0.668746$. No partition works.
* **AG positive control.** At the old maximum $D=22,223,199,398,400$, $q=3$, the vector $(18,20,20,24,24,24,32,64,294)$ gives demand $13793/25200$ and pool $943/2880$. Positions 1, 2, 3 and 7 can go to a five-vertex group and the remaining four positions to the other. This passes the allocation test and disproves the earlier shortcut that required demand at most $P/2$.

## 6. Checks and reproduction

The forward programs use AD's upward rounding for reciprocal bounds and checked integer arithmetic. In AG the split demand is rounded up in the same units as the available integer capacities, exactly implementing comparison with those capacities. Early success means only that a case is retained by the relaxation. Later stages can use a coarser order search than AE because they start from the previous mask and apply additional necessary conditions.

| First rejecting prime | AE | AF | AG |
|---|---:|---:|---:|
| 2 | 3,236 | 0 | 0 |
| 3 | 219 | 12,979 | 6,372 |
| 5 | 14 | 724 | 5,145 |
| 7 | 0 | 84 | 6,080 |
| 11 | 0 | 2 | 77 |
| 13 | 0 | 2 | 19 |
| 17 | 0 | 0 | 7 |
| 19 | 0 | 0 | 6 |
| 23 | 0 | 0 | 2 |

The first failure depends on prime order. The replay establishes rejection at the reported prime. The Python replay checked all AE and AF exclusions with exact arithmetic using the AA upper table. AG's separate C# replay uses a common denominator $\varphi(D)/(q-1)$, divisible by every possible price $t(d)$ since $qd\mid D$. It builds divisors independently, uses exact integer comparisons, and checks all 17,708 exclusions. An additional Python sample covers 75 cases across all eight rejecting odd primes and 1,215 preliminary price lists. All checks reuse the earlier mathematical reductions and AA data.

The ZIP contains the AD archive contents with its main note under prior, plus these three stages. The earlier C–M integration package is separate. From the extraction directory use Python 3.10 or later with assertions enabled. For the mask changes, examples and direct lookup run

    python -B replayAG.py
    python -B listAG.py zero 558938592597
    python -B listAG.py zero 22223199398400
    python -B listAG.py drift 20756736000

For each rejection replay, use a working copy and PowerShell 7.5 or later with Python on PATH. The commands below regenerate the margin CSVs for AE and AF and the binary representation of the AA table required by the AG verifier.

    python -B checkAE.py
    python -B checkAF.py
    python -B prepAB.py
    pwsh -NoProfile -File exactAG.ps1
    python -B sampleAG.py

An optional exhaustive Python version of the AG replay is available as checkAG.py. The reported full AG verification used ExactAG.cs. For forward regeneration in a separate copy, run the following in order. These overwrite the three masks and removal CSVs.

    pwsh -NoProfile -File runAE.ps1
    pwsh -NoProfile -File runAF.ps1
    pwsh -NoProfile -File runAG.ps1

**Open step.** The allocation bound permits a choice of slots which may conflict with the actual phase classes of the endpoints in the history. Coupling those two choices could strengthen the next test. The odd-prime argument uses at least three directions in its cone step and does not extend as written to $q=2$.
