# L11447 · Testing several row weights together

**AC pilot, 30 December 2026.** Conditional on the hypotheses and reductions of [Stage AB](Collatz-L11447-AB.md) for the [ten-row cutoff-two problem](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). The AB note and the inputs for this replay are included. No Lean certification or independent review is claimed.

## Finding

At the prime step $q=2$, **12 of the 1,000 largest even zero-drift denominators left in AB** fail the new test. The sample ranges from 13,499,323,110,000 to 22,223,199,398,400. The sample was chosen for size. Its rejection rate should not be extrapolated. The largest tested denominator survives the fast test.

Every one of the 12 passed the exact AB test for one pair of initial orders. A second implementation reconstructed the admissible price lists for these 12 and checked all 7,936 ranked binary merge histories per list. All 95,232 checks gave a strict exclusion. The list of 12 is in pilotAC.csv. The exact maximum for each appears in treesAC.log.

This gives an upper bound of 860,038 on the remaining zero-drift count, conditional on AB. The supplied zeroAB.bin is unchanged. No other prime steps or nonzero-drift candidates were screened in this pilot. It does not settle ten-row independence or Collatz.

## What the repository review contributed

[MonotoneSumComparison.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/JointDickman/Amplification/MonotoneSumComparison.lean) proves a useful comparison by summation by parts. A bound on every partial sum persists after applying decreasing nonnegative weights. With equal totals one can reverse the comparison for increasing weights. This is exactly the last comparison in the fast test below.

[MatchingEntropy/Simplex.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/Combinatorics/MatchingEntropy/Simplex.lean) handles convexity and compactness of probability weights. [Moments.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/New/Spanning/Unfolding/Moments.lean#L544) estimates a squared operator norm with additional hypotheses that the Collatz argument does not establish. The calculation here uses AB's rotation inequality and elementary finite optimization. It does not assume a result about Langlands, BSD or the Riemann hypothesis.

## Fixed history

By AB §§2–3, for each hypothetical configuration and every probability vector $\beta$ on ten leaves,
$$
 \frac18\le \sum_i \beta_i^2+\sum_i C_i\beta_i,
 \qquad C_i=\int_0^1 (1-1/m_i(h))\,dh .
$$
Here $m_i(h)$ is the size of the component of $i$ at reciprocal price threshold $h$. Kruskal's nine accepted edges generate the same components. Ties may be resolved arbitrarily, retaining AB's order convention. Let $p_j$ be the lower bound from AB §4 on price $j$. Set $w_j=1/p_j$ and $w_{10}=0$. Use the same history with those enlarged weights. This can only enlarge every $C_i$, since all edges present before are still present at each threshold. Below, $C$ denotes the enlarged vector.

At the $k$th merge let $m_{ik}$ denote the size after the merge. Then
$$
 C_i=\sum_{k=1}^9(w_k-w_{k+1})(1-1/m_{ik}),\qquad \sum_i C_i=\sum_j w_j .
$$
Equivalently, joining components of sizes $a,b$ increases the accumulated fee of each leaf on the first side by $w_k(1/a-1/(a+b))$, and likewise on the other side. This follows by telescoping the first formula. The second implementation uses this update.

For any fee vector $z$, the minimum of $\sum_i(\beta_i^2+z_i\beta_i)$ on the probability simplex is attained at $\beta_i=\max(0,(\lambda-z_i)/2)$, choosing $\lambda$ for sum one. On the positive set $I$ of size $n$ the minimum is
$$
 M(z)=\frac{(2+\sum_{i\in I}z_i)^2-n\sum_{i\in I}z_i^2}{4n}.
$$
Indeed the derivative equals $\lambda$ on $I$ and is at least $\lambda$ elsewhere. Expanding the difference from this value leaves a nonnegative linear term and a sum of squares. The fast code removes the largest fee until the remaining weights are nonnegative.

## Fast test across all histories

Sort $C$ in decreasing order. To lower-bound the sum of the largest $2r$ fees, mark the leaves touched by the first $r$ edges and pad arbitrarily to $2r$ distinct leaves, for $1\le r\le5$. Through step $r$, all nonzero contributions lie on marked leaves. Their sum at step $k\le r$ is $k$. At step $r$ the marked leaves occupy $r$ components, as each of the first $r$ merges reduces their component count by one. At later steps they occupy at most $r$ components.

For $k>r$ minimize $\sum_j a_j(1-1/s_j)$ over partitions of ten leaves into $10-k$ components with sizes $s_j\ge1$, containing $0\le a_j\le s_j$ marks, $\sum a_j=2r$, at most $r$ of the $a_j$ positive. The finite recursion cost in pilotAC.py chooses the size and number of marks of the next component and decreases the remaining totals. It works in units of $1/2520$ so all divisions are exact. Write $L_{rk}$ for the resulting minimum, with $L_{rk}=k$ for $k\le r$. Consequently
$$
 \sum_{i\le2r}C_i\ \ge\ B_{2r}=\sum_{k=1}^{9}(w_k-w_{k+1})L_{rk}.
$$
There is equality at $r=5$. Add $B_0=0$. The partial sums of sorted $C$ are concave, so they dominate the least concave majorant of these six points. The code merges adjacent segments whenever their slopes increase. Replacing such a corner by its chord stays below every concave majorant by concavity. The resulting nonincreasing unit slopes form $z$, with the same total as $C$ and no larger partial sums.

The minimizer for $z$ has nondecreasing weights $\beta_i$. Summation by parts gives
$$
 \sum_i(C_i-z_i)\beta_i=
 \sum_{j=1}^9(\beta_j-\beta_{j+1})\sum_{i\le j}(C_i-z_i)\le0.
$$
Thus $M(C)\le M(z)$. When $M(z)<1/8$ the configuration is impossible for any merge history. Apply this to every initial pair left by the exact AB tests.

## Direct check and replay

The direct check reconstructs the price bounds from AA and AB for each of the twelve exclusions using prime powers and the numeric profile indices. It tries each unordered pair of current components at every step. Unmerged singletons are interchangeable, and each larger component has a distinct creation step. This enumerates the 7,936 histories up to leaf permutations. Every tested price list gave nonnegative minimizing weights on all ten leaves. The check uses exact integers and rational comparisons and does not invoke the partial-sum bound.

For example, $D=15616675630080$ leaves orders 19 and 23 and price bounds $(18,22,24,32,32,42,97,97,2058)$. The fast bound is about 0.12499999047. The largest direct minimum is $27773971574536309/222193858175815680$, about 0.12499882671. Both are strictly below $1/8$.

From the extracted directory with Python 3.10 or later, assertions enabled, run

    python -B pilotAC.py
    python -B treesAC.py

The first command regenerates pilotAC.csv in place, using the supplied AB mask. The second checks the twelve rows against the shared AA data. The files pilotAC.log and treesAC.log contain expected output. For a full scan the fast test can be applied first, reserving the history enumeration for cases close to the threshold.
