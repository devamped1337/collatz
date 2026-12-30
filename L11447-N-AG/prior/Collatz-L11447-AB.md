# L11447 · A weighted forest test for ten rows

Research note AB · 30 December 2026 · [Cutoff-two problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md)

## Result under the hypotheses of N through AA

| Branch | Distinct $D$ in AA | Removed | Remaining | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 913,595 | 53,545 | **860,050** | 22,223,199,398,400 |
| Nonzero drift | 44,535 | 0 | **44,535** | 20,756,736,000 |

We test only the zero-drift list. Its old maximum 24,198,594,900,480 fails. A survivor is an integer passing necessary conditions. The two lists can overlap. This is conditional progress on the ten-term dependence problem at N's large cutoff. The argument has no Lean verification or external review. Ten-row independence and the Collatz conjecture remain open here.

The key change is to let the **row weights vary** in the rotation inequality, then constrain the nine edges of a single spanning tree. An unusually cheap edge can make the equal-weight test pass almost on its own. Giving its endpoints less weight forces the rest of the tree to contribute. Section 5 gives a numerical example.

## 1. Rank at a prime step

Assume the original prime $p>3$, $R=\operatorname{ord}_p(8/9)>2n$, common binary-increment tape, cutoff and lifted interval of N §1 and O §1. Use R §1 in zero drift. The ten nonzero lifted coefficients $c_i$ belong to $F=\mathbb Q(\alpha)$ for a primitive $D$th root $\alpha$. The oriented indices satisfy $0=a_0<\cdots<a_9<D/2$ and have gcd one.

For each prime $q\mid D$ set $b=D/q$, $K=\mathbb Q(\alpha^b)$ and $Z=[F:K]=\varphi(D)/\varphi(q)$. Here $q$ denotes the prime step. When two indices agree modulo $b$, the upper profile with one pair of size and rank two and eight singletons must accept the initial word by AA §1. We keep this alternative whenever available for odd $q$. For $q=2$ the strict width forbids a coincidence. Below, the ten residues are distinct.

For every $\tau\bmod b$, the list of $c_i\alpha^{a_i\tau}$ has rank at most eight over $K$. Indeed, take two times in the lifted interval in this residue separated by $b$. Their kernel vectors from R §1 have no zero entries. The ratios of corresponding entries are positive rational factors times $(\alpha^b)^{a_i}$. At least two phases differ since $a_0=0$ and the indices have gcd one. Thus the two kernel vectors are independent. The embedding columns indexed by the rows $i$ have the same rank over $\mathbb C$ by separability, using all $Z$ embeddings of $F$ fixing $K$.

For an edge $ij$ write
$$
 d_{ij}=b/\gcd(b,a_i-a_j),\quad
 t(d)=\varphi(qd)/\varphi(q),\quad w_{ij}=1/t(d_{ij}).
$$
Every order $d_{ij}$ exceeds one and divides $b$.

## 2. A rotation inequality with arbitrary weights

For **every** probability vector $\beta$ on the rows, there is a random probability vector $X$ with mean $\beta$ satisfying
$$
 \frac18\le\sum_i\beta_i^2+
 \mathbb E\sum_{i\ne j}w_{ij}X_iX_j. \tag{1}
$$
The law can depend on the weights. All edge sums in (1) count both orientations.

Here are details for lines, so the required balancing step can be checked directly. For embeddings $\sigma_k$ put $v_{ik}=\sigma_k(c_i)$, all nonzero. Minimize
$$
 \sum_i\beta_i\log\left(\sum_k |v_{ik}|^2 e^{s_k}\right)
 -\frac1Z\sum_k s_k
$$
on $\sum_k s_k=0$. The objective is continuous and bounded below by $\max_k s_k$ plus a constant on this hyperplane. It therefore attains a minimum. The gradient sums to zero, so the constraint multiplier vanishes. For $u_i$ the unit normalization of $(e^{s_k/2}v_{ik})_k$ and $\lambda_{ik}=|u_{ik}|^2$, this yields $\sum_i\beta_i\lambda_{ik}=1/Z$ for each $k$. Zero weights are allowed.

Modulate $u_{ik}$ by $\sigma_k(\alpha)^{a_i\tau}$ and form the orthogonal projection $P_i(\tau)$ onto the resulting unit vector. The common diagonal scaling and column normalizations preserve the rank bound. Thus $A=\sum_i\beta_iP_i(\tau)$ is positive semidefinite of trace one and rank at most eight, giving $\operatorname{tr}(A^2)\ge1/8$ by Cauchy–Schwarz.

Expand the trace and average over $\tau$. For $i\ne j$, the squared inner product has cross terms indexed by $k,l$. Their phase ratio is a $b$th root of unity. Its average vanishes unless $\sigma_k,\sigma_l$ agree on $\alpha^{a_i-a_j}$. These fibres have size $Z/t(d_{ij})$ since
$$
 K(\alpha^{a_i-a_j})=\mathbb Q(\alpha^{b/d_{ij}}).
$$
Cauchy–Schwarz within each fibre bounds the averaged squared inner product by $(Z/t(d_{ij}))\sum_k\lambda_{ik}\lambda_{jk}$. Take a uniform random $k$ and set $X_i=Z\beta_i\lambda_{ik}$. Balancing makes $X$ a probability vector with the required means. The diagonal terms are $\sum_i\beta_i^2$, proving (1).

## 3. Three tests on one spanning tree

Order all edges by increasing price $t$, then by increasing order $d$, breaking remaining ties arbitrarily. Apply Kruskal's algorithm, skipping edges that create cycles. Denote the nine accepted prices by $t_1,\ldots,t_9$ and put $S=\sum_j1/t_j$, $x=1/t_1$. Let $e$ be the first accepted edge.

At threshold $h\in(0,1]$ keep edges with $w_{ij}\ge h$. For a component of size $m$ and total simplex mass $z$, the ordered edge mass is at most $z^2(1-1/m)\le z(1-1/m)$. Apply this to (1) and integrate over $h$. Write $C_i$ for the integral of $1-1/m_i(h)$ for the component containing $i$. Then
$$
 \frac18\le\sum_i\beta_i^2+\sum_i\beta_i C_i,\qquad
 \sum_i C_i=S.
$$
The sum identity holds because at each threshold ten minus the component count equals the number of accepted edges at that threshold.

* Uniform weights give $S\ge1/4$.
* Delete one endpoint of $e$ and use weight $1/9$ on each remaining vertex. Apply the same argument on the induced graph. Its forest rank drops by at least one whenever $e$ is present, since its component still contains the other endpoint. Above $x$ the graph has no edges. Consequently $S-x\ge1/8$.

In particular $t_1\le36$ and $t_2\le64$. To improve on these tests, use weights $1/10-4a$ on the endpoints of $e$ and $1/10+a$ elsewhere, with $0\le a\le1/40$. The sum of the two endpoint integrals is at least $x$. Substitution gives
$$
 \tfrac18\le \tfrac1{10}+40a^2+(\tfrac1{10}+a)S-5ax.
$$
Minimize in $a$ by taking $80a=H=\min(2,\max(0,5x-S))$. This proves the additional necessary test
$$
 \boxed{S+\frac{H^2-2H(5x-S)}{16}\ge\frac14.} \tag{2}
$$
For fixed $x$, the minimized expression is increasing in $S$ since every choice of $a$ has positive slope. Thus an upper bound for $S$ suffices to reject a choice.

## 4. Bounding all nine prices without guessing all nine edges

Use AA's zero-drift rotation table. At a modulus $b/L$, a prime $p'$ with exponent $a$ in $b/L$ has code $2a$ if $p'\mid qL$, and $2a-1$ otherwise for $a>0$, with zero for $a=0$. This is precisely the suffix $W_L$ of AA §1.

**Inheritance.** If a forest of $r$ accepted edges has all orders dividing $L\mid b$, every component lies in one residue modulo $b/L$. Start with one class per component, including isolated vertices, assigning each rank equal to size. Its upper table must accept $W_L$. Further mergers and rank losses are covered by the replacement rule of Y and AA. This applies even if $L$ includes extra prime factors. Each component has size at most $L$ by distinctness modulo $b$.

**Two initial edges.** Generate all orders $d>1$ dividing $b$ with price at most 96. Keep only those passing the single-pair profile at $W_d$. Try all nondecreasing pairs of these options subject to §3, allowing repeated orders because the edges may be different. The first two edges either meet or are disjoint. Require the corresponding triple of vertices or two pairs to be admitted at the lcm of the two orders. Test $S\le1/t_1+8/t_2$ against §3.

**Later edges.** Any subsequent accepted edge forms a forest together with the first two. Require the two extra pairwise lcm tests and the three-edge lcm test. There are three possible nontrivial component patterns.

| Number of intersecting pairs among the three edges | Sizes |
|---:|---|
| 0 | 2, 2, 2 |
| 1 | 3, 2 |
| 2 or 3 | 4 |

Retain an option if some consistent choice of intersection flags passes these tests. The choices can differ for different later edges, which only enlarges the candidate set.

**Price thresholds.** For fixed first two options, scan the later options in order. At each price threshold take $L$ to be the lcm of the initial two orders and *all* retained later orders through the threshold. If $r$ edges of the actual tree have appeared, their orders divide $L$. Hence at least one full-rank profile with $10-r$ components of sizes at most $L$ must accept $W_L$. This also holds for every smaller prefix of the actual tree. For $r=9$ require $L=b$, since otherwise all ten indices would be congruent modulo $b/L>1$, contradicting gcd one.

For each $r=3,\ldots,9$, record the earliest price at which the tests allow the prefix to reach $r$. Multiple ranks may become possible at the same price. Recording a price early is safe because we need lower bounds on the actual prices. If no price through 96 is available for that rank, use 97. The cutoff introduces no assumption on the true later orders. The last price also satisfies
$$
 t_9\ge \max_{p'^a\parallel b} t(p'^a)
$$
because the lcm of the tree orders is $b$, and price is monotone under divisibility. Add the reciprocal upper bounds and apply §3. If every pair fails at any one required prime step, exclude $D$.

The search rounds each reciprocal **up** to a multiple of $1/(10^6t_1)$, so $x$ remains exact. It uses checked integer arithmetic. Early acceptance can use a partial sum that already passes all tests. Early rejection can give every unfilled slot the current price, respecting the extra last-price bound. Neither shortcut removes a feasible configuration.

## 5. A denominator where the weights matter

Take $D=265617827255=5\cdot11^4\cdot19^3\cdot23^2$ and $q=5$. The only individually admissible orders through price 96 are $11,19,23$ at prices $10,18,22$. The initial coincidence alternative and repeated initial orders fail the table checks. The three remaining pairs give the following bounds.

| First orders | Lower prices for the nine slots | Upper $S$ | Left side of (2) at upper $S$ |
|---|---|---:|---:|
| 11, 19 | 10, 18, 22, five copies of 97, 13310 | 0.252632 | 0.248807 |
| 11, 23 | 10, 22, six copies of 97, 13310 | 0.207385 | 0.202034 |
| 19, 23 | 18, 22, six copies of 97, 13310 | 0.162941 | 0.162117 |

The displayed decimals are rounded for reading. For the first pair the exact upper sum is $1467743/5809815$. Both uniform tests pass at that bound. Substituting $x=1/10$ into (2) rules it out. The other two sums already fall below $1/4$. This example isolates the gain from changing weights at this particular prime step.

## 6. Reproduction and scope

The first failing prime in increasing order was 2 for 48,954 denominators, 3 for 4,392 and 5 for 199. Later prime steps produced no further removals. This attribution depends on test order.

The ZIP contains the AA archive contents, moving its main note into the prior directory, and the AB sources, masks, exclusion list and logs. The earlier C–M package is separate. From the extracted directory, using Python 3.10 or later with assertions enabled, run

    python -B exampleAB.py
    python -B checkAB.py
    python -B listAB.py zero 265617827255
    python -B listAB.py zero 22223199398400
    python -B listAB.py drift 20756736000

The Python checker compares the masks, decodes every changed bit, verifies its $D$ and reported prime, and checks the exclusion with exact common denominators. It constructs the order list independently using $d/\varphi(d)\le\prod_{p'\le23}p'/(p'-1)$ over primes and $\varphi(d)\le t(d)$. It generates partitions by size, evaluates the endpoint weights directly, and reads the same AA upper table. It checks the rejection at the reported prime, without certifying the first-failure order or the diagnostic step number. The step numbers 1, 2 and 3 mark failure to reach the pair, weighted pair or subsequent prefix stages, respectively.

For forward regeneration in a separate copy with PowerShell 7 and Python on PATH, run

    pwsh -NoProfile -File runAB.ps1
    python -B checkAB.py

The forward program rewrites zeroAB.bin and removedAB.csv. The regenerated mask and CSV were compared byte for byte on the original platform. The independent arithmetic check relies on the earlier AA data and the mathematical reductions. It does not verify those assumptions or prove that any survivor is realizable.

## 7. What transferred from the repositories

* [FiniteFourier.lean, sum_addChar_trace_mul](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Lib/General/Analysis/FiniteFourier.lean#L108) illustrates cancellation by summing a character over a complete finite domain. Our rotation average uses a cyclic domain. Equality of restricted embeddings leaves entire fibres.
* [Orthogonality.lean, weighted_contraction](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/Analysis/MutuallyUnbiased/Moments/Orthogonality.lean#L11) expands weighted products and cancels cross terms using Hadamard orthogonality. Here the weights are free parameters on the rows. We bound the terms remaining on each fibre using Cauchy–Schwarz.
* The [Langlands comparison code](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Results/Clauses/AutomorphicForms/CuspFormCorrespondence/GaloisMain.lean) and [BSD conclusion](https://github.com/openai/math/blob/main/lean/OAI/AlgebraicGeometry/AbelianVariety/BirchSwinnertonDyer.lean) did not supply a direct implication for the common tape or these ranks.

N and R already supplied balancing and the rotation average. The work in AB is to vary the weights at fixed rank, combine that freedom with a tree of all ten rows and test its successive mergers against AA. No external theorem about Langlands, BSD or the Riemann hypothesis is assumed. No Lean proof was imported.

**Remaining gap.** The threshold lcm may include orders from mutually incompatible edges. A sharper search could keep the same first three edges throughout and require a single assignment of their endpoint intersections. Another possibility is to optimize weights on several components at once.
