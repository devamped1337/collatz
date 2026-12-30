# L11447 · Joint row weights and the remaining edge prices

**Stages AC and AD · 30 December 2026.** Supplement to the [ten-row cutoff-two problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). The argument is conditional on stages N through AB at N's large cutoff, including the common tape, lift and AA upper tables. The earlier notes and AC pilot are under prior in the cumulative archive.

## Result

| Test | Entering zero-drift list | Removed | Remaining | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| AC · optimize ten row weights for each history | 860,050 | 1,983 | 858,067 | 22,223,199,398,400 |
| AD · extend the price search through all divisors as needed | 858,067 | 33,934 | **824,133** | 22,223,199,398,400 |

Together these tests remove **35,917 distinct denominators**, or 4.18% of the AB zero-drift list. AC includes the twelve pilot exclusions. The nonzero-drift mask is unchanged at 44,535 entries with maximum 20,756,736,000. The branches can overlap. A surviving integer need not support any actual tape or dependence.

| First failing prime $q$ | AC | AD |
|---|---:|---:|
| 2 | 1,857 | 31,451 |
| 3 | 118 | 2,298 |
| 5 | 8 | 163 |
| 7 | 0 | 21 |
| 11 | 0 | 1 |
| 13, 17, 19, 23 | 0 | 0 |

These counts use increasing prime order and stop at the first failure per denominator. The separate replay checks the reported rejecting prime. The two programs share the earlier tables and mathematical assumptions. No Lean verification or external review is claimed. Ten-row independence and Collatz remain open in this work.

## 1. Input and the test at a fixed merge history

Retain AB §§1–3 in zero drift. For $q$ prime dividing $D$, take $b=D/q$. If residues of two indices coincide modulo $b$, AA's upper table with a single pair must admit the starting word. Keep this possibility for odd $q$ whenever that table permits it. The strict width $0=a_0<\cdots<a_9<D/2$ rules it out at $q=2$. In the remaining case all ten residues are distinct. An edge $ij$ has order $d=b/\gcd(b,a_i-a_j)>1$ dividing $b$ and price $t(d)=\varphi(qd)/\varphi(q)$.

Apply Kruskal's algorithm on the ten vertices in increasing order of price and then order $d$. Break remaining ties arbitrarily. At each reciprocal price threshold $h$ the accepted edges with $1/t\ge h$ give the same connected components as all edges at that threshold. For the component size $m_i(h)$ of each leaf $i$ define
$$
 C_i=\int_0^1(1-1/m_i(h))\,dh .
$$
By AB, the ten columns have rank at most eight at each rotation. Balancing their embedded lines for any prescribed probability vector $\beta$ and bounding the average squared inner products gives the necessary inequality
$$
 \frac18\le\sum_i(\beta_i^2+C_i\beta_i)\quad\text{for every probability vector }\beta.
$$
The point of AC is that the minimizing weights can depend on the whole merge history.

Let $p_1,\ldots,p_9$ be lower bounds on the nine accepted prices in order. Set $w_j=1/p_j$. Keeping a fixed history and increasing the reciprocal prices to these upper bounds can only increase each $C_i$ because the set of edges retained at every threshold grows. Call the new vector $z$. It can be computed by starting at zero and, at merge $j$ of two components of sizes $a,b'$, adding
$$
 w_j\left(\frac1a-\frac1{a+b'}\right)
$$
to each leaf on the first side, with $a,b'$ interchanged for the second side. This follows by adding the change in $1-1/m_i$ at that merge across the threshold interval of length $w_j$. The sum of all entries increases by $w_j$.

For any $z$ write $M(z)=\min_\beta\sum_i(\beta_i^2+z_i\beta_i)$ on the simplex. Its minimizer has $\beta_i=\max(0,(\lambda-z_i)/2)$ with $\lambda$ chosen for unit sum. Indeed the derivatives equal $\lambda$ on positive coordinates and are at least $\lambda$ on zero coordinates. Expanding around this vector proves minimality. Remove a largest fee while it exceeds the current candidate $\lambda=(2+\sum_{i\in I}z_i)/|I|$. Removing a violation lowers that candidate, so removed entries remain inactive. With $n=|I|$ at termination,
$$
 M(z)=\frac{(2+\sum_{i\in I}z_i)^2-n\sum_{i\in I}z_i^2}{4n}.
$$

For a fixed initial pair of edge orders, rejection requires **every** allowed history to fail. We enlarge that set to all unordered binary component merges with ordered creation times. Each unmerged singleton is interchangeable with any other. Every larger component has a distinct creation step and remains distinguishable. At a state with $k$ components and $s$ singleton leaves, there is one type of singleton pair if $s\ge2$, $k-s$ choices of mixed pair if $s>0$, and $\binom{k-s}2$ pairs of larger components. Their next states have $k-1$ components and respectively $s-2,s-1,s$ singletons. This gives 7,936 histories from $(10,10)$ with terminal value one for $k=1$. All histories can be tested using the same price bounds. Incompatible histories can allow extra survivors.

## 2. How AC obtains prices

Use AB §4 unchanged. The equal-weight test and the test after deleting one endpoint require $\sum_j w_j\ge1/4$ and $\sum_{j\ge2}w_j\ge1/8$. Thus $p_1\le36$ and $p_2\le64$ for actual prices. Use AB's two-endpoint optimization as well. In terms of $S=\sum_j w_j$, $x=w_1$, $H=\min(2,\max(0,5x-S))$, it requires
$$
 S+(H^2-2H(5x-S))/16\ge1/4 .
$$
For fixed first price this left side increases with $S$.

Try all ordered first pairs in the prescribed sorting order, including equal orders on different edges. An order $d$ must pass the AA single-pair table after passing to modulus $b/d$. Two accepted edges must pass a triple-of-vertices or two-pair table at their lcm. Each later accepted edge must pass both further pair checks, and the three edges together must pass a compatible three-edge forest table. The compatible nontrivial component sizes are $(2,2,2)$, $(3,2)$ or $(4)$ according as zero, one or at least two pairs of edges intersect. Individual later edges may choose different feasible assignments. This is a relaxation.

At each price threshold, form $L$ as the lcm of the initial pair and all eligible later orders through that price. If $r$ edges have been accepted, all their component vertices coincide within each component modulo $b/L$. A full-rank upper profile with $10-r$ components must therefore admit the AA suffix at $L$ by inheritance, allowing extra coincidences and rank losses. At rank nine require $L=b$ by gcd one. Hence the earliest threshold admitting each successive rank is a lower price bound. Ranks may share a threshold. Also $p_9\ge\max_{\ell^a\parallel b} t(\ell^a)$ over prime powers because the actual tree orders have lcm $b$.

AC takes the same shortcut as AB. Scan through price 96 and give unfilled positions the lower bound 97, applying the extra last-position bound. The new test is the minimum over weights for each history in §1. The fast partial-sum bound of the AC pilot is also available for verification. Its derivation by summation by parts is in the pilot note.

## 3. How AD replaces the 97 bound

The first two orders have already been covered. For each fixed pair, if further information can still affect the result, enumerate the remaining divisors $d\mid b$ with $t(d)>96$. For $\ell^j$ exactly dividing $d$ with $j>0$, the price contribution is $\ell^j$ if $\ell=q$ and $(\ell-1)\ell^{j-1}$ otherwise. Multiply these factors and sort by price and order. This covers every possible later edge. Apply the very same single, pair and three-edge checks. AD computes a new bound at each successive attainable rank. If the eligible list is exhausted without reaching rank nine, that pair cannot describe a tree.

After a third eligible edge has allowed rank at least three, another order already dividing the accumulated $L$ cannot change the suffix or unlock another rank at the same $L$. Such orders can be skipped. The first eligible later edge must still be considered even if its order divides the initial lcm. Every real tree supplies the necessary eligible orders, and their prefix lcm divides the one used in the search. Larger lcms may give extra mergers. The AA inheritance convention is what makes this enlargement safe.

For early rejection the current price is a lower bound on every unfilled slot. Apply the extra last-price bound and §2 before continuing. For early retention a partial history can use zero contributions from future merges. Further contributions are nonnegative, so its optimized value cannot go down. Retaining a pair this way is conservative and does not exhibit an actual configuration.

## 4. Two cases showing where the gains come from

**A history matters.** For $D=3,389,068,367,685$ and $q=3$, the sole price vector left by the exact AB tests is
$$
 (16,22,24,30,36,54,97,97,2058).
$$
The optimized endpoint expression is 0.25011393442, above its threshold $1/4$. The pilot's partial-sum upper bound for the minimum is 0.12500042108, just above $1/8$. The maximum of the true history minima for this price vector is
$$
 \frac{130188726685045571}{1041533710199136000}\approx0.12499713203<1/8 .
$$
So every history fails, although the partial-sum shortcut alone cannot resolve it.

**Later prices matter.** Take $D=118,799,958,277=7\cdot11^4\cdot13^2\cdot19^3$ at $q=7$. There is one price list passing the exact preliminary tests in each version.

| Stage | Lower prices | Maximum of $M(z)$ over histories |
|---|---|---:|
| AC | 10, 12, 18, 97, 97, 97, 97, 97, 13310 | 0.128290621 |
| AD | 10, 12, 18, 110, 156, 342, 1210, 6498, 13310 | 0.124967668 |

The AD endpoint expression is still above $1/4$ at 0.25472042118. The later prices and the joint weights together exclude this case. The decimals are for orientation. The accompanying example uses fractions throughout the decisions.

## 5. Evidence and checks

The checked C# searches use AB's upward rounding for the endpoint sums, with the first reciprocal exact. For each joint fee increment they round **up** to a multiple of $10^{-8}$. Increasing any fee cannot lower the minimum because the weights are nonnegative. Rounding can leave extra survivors. No floating-point comparisons decide a rejection.

For AC the Python checker reconstructed every reported rejection with exact integer and rational arithmetic. It found 2,136 initial pairs passing the exact preliminary tests, with 420 distinct price lists. It tested all 7,936 histories for each distinct list, **3,333,120 evaluations**, and compared against the pilot bound. The closest rejection was $D=11,897,573,466,240$ at $q=2$, with gap about $9.51\times10^{-8}$ below $1/8$.

For AD the checker generated divisors by combining the allowed prime-power choices. It applied the preliminary inequalities exactly, then the pilot's partial-sum bound and, when needed, the full history calculation.

| Reason sufficient in the exact replay | AC | AD |
|---|---:|---:|
| No price vector passed preliminary tests | 0 | 32,323 |
| Partial-sum bound excluded every remaining vector | 1,931 | 1,533 |
| At least one vector needed the full history test | 52 | 78 |

The AC margin file gives the exact maximum across reconstructed vectors and histories. The AD margin file gives a sufficient upper bound, using the explicit maximum for vectors needing the history test. Empty bounds indicate that the preliminary tests left no vector. The stage number in each removal CSV indicates whether the forward search reached a full history test for any pair at the rejecting prime. Each checker verifies that the masks are nested, the changed indices encode the reported denominators, and all changes are accounted for.

Two fresh forward runs also reproduced both binary masks and the ordered CSV rows. This checks numerical reproducibility using the same inputs. The mathematical arguments and prior reductions still require review.

## 6. Reproduction

The ZIP combines the AB archive and AC pilot with these two stages. Earlier main notes have moved under prior. The separate C–M integration package is outside this archive. Use the extracted directory as the working directory and Python 3.10 or later with assertions enabled. The following commands check the supplied masks and logs, run the worked examples and look up a denominator.

    python -B replayAD.py
    python -B exampleAD.py
    python -B listAD.py zero 118799958277
    python -B listAD.py zero 22223199398400
    python -B listAD.py drift 20756736000

For a complete exact replay of the reported exclusions, run these commands in a working copy. They rewrite the two margins CSVs.

    python -B checkAC.py
    python -B checkAD.py

With PowerShell 7 and Python on PATH, the next command separately regenerates the forward results in temporary directories and compares both masks and the removal rows with the supplied versions.

    python -B replayAD.py regen

To export the current zero-drift list use the following command.

    python -B listAD.py zero > zero.txt

**Remaining gap.** The lcm at a threshold can include mutually incompatible orders. The history test also permits merges whose sizes fit the generic profile test but conflict with the first two edges. A next test can retain the adjacent or disjoint choice for the first pair and use the actual component-size profile of each history when assigning its price bounds. This may sharpen the screen even for denominators whose cheap edges already suffice to pass the present relaxation.
