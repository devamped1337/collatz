# L11447 — One distribution for all six edges

Research note Z, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). The application assumes the reductions through Y and the large cutoff in N §1. The archive includes notes N through Y. There has been no external review or proof-assistant verification of this argument.

## Result

**The best squared-distance bound is exact for the four-class problem with prescribed means.** A single configuration controls all six edges. The corresponding equality fails on five classes, even for weights from actual residues. The computational search uses sufficient certificates and makes no claim to find every optimum.

| Drift branch | Stage Y denominators | Stage Z denominators | Removed | Largest remaining denominator |
|---|---:|---:|---:|---:|
| Zero | 923,774 | **916,985** | 6,789 (0.735%) | 24,198,594,900,480 |
| Nonzero | 44,535 | **44,535** | 0 | 20,756,736,000 |

The previous zero-drift maximum, 26,302,820,544,000, is excluded. Only the rotation test changed. Each row counts distinct reduced grid denominators $D$ within its branch, and the rows may overlap. Passing the tests does not supply a realizing tape, grid or dependence. Ten-row independence, full rank and the Collatz conjecture remain unresolved here.


## 1. A single distance bound

Work at one of the proper four-class profiles in Y §§2–4. Keep the cutoff of N §1, ten nonzero coefficients, the common binary-increment tape, the oriented grid of O §1 and the reduction to zero drift. For $b\mid D$ write $B=D/b>1$ and $Z=\varphi(D)/\varphi(B)$. At this step there are four occupied classes with residues $z_i$ and ranks $r_i$ over $\mathbb Q(\alpha^b)$. Put $S=\sum r_i$, $\mu_i=r_i/S$ and
$$
d_{ij}=\frac b{\gcd(b,z_i-z_j)},\qquad
t_{ij}=\frac{\varphi(Bd_{ij})}{\varphi(B)},\qquad
h_{ij}=\frac Z{t_{ij}},\qquad h_{ii}=0 .
$$
Each $h_{ij}$ off the diagonal is a positive integer. Write $H=(h_{ij})$. Let $g$ be the mean nullity lower bound of T §1, $k=\lfloor g\rfloor$ and
$$
\eta=\frac{k}{S(S-k)}+\frac{g-k}{(S-k)(S-k-1)}
$$
with zero second term at integer $g$. W §4 requires a random probability vector $X$ with
$$
\mathbb E X=\mu,\qquad \mathbb E X^\top H X\ge Z\eta. \tag{1}
$$
The quadratic form counts both orientations. Y §4 estimated the contribution of each threshold graph separately.

**Distance bound.** For arbitrary points $p_i$ in Euclidean space put $D_{ij}'=\|p_i-p_j\|^2$, and let $\epsilon\ge0$ satisfy $h_{ij}\le D_{ij}'+\epsilon$ off the diagonal. A necessary condition is
$$
Z\eta\le 2\sum_{i<j}\mu_i\mu_j D_{ij}'+\frac34\epsilon. \tag{2}
$$

Indeed, for any probability vector $x$,
$$
\sum_{i,j}x_ix_jD_{ij}'=
2\sum_i x_i\|p_i\|^2-2\left\|\sum_i x_ip_i\right\|^2 .
$$
The right side is concave. Evaluate it at the mean to bound its expectation, and use $1-\sum_i x_i^2\le3/4$ for the error. This uses one and the same $X$ on all six edges. The same argument works on $j$ vertices with $1-1/j$ replacing $3/4$.

## 2. Why the best four-point bound is exact

Here we isolate the optimization problem in (1). The statement holds for every strictly positive probability vector $\mu$ of length four and every real symmetric zero-diagonal $H$ with nonnegative entries.

**Proposition.** Among all probability laws on the simplex with mean $\mu$,
$$
\max \mathbb E X^\top H X
=\min_{\|p_i-p_j\|^2\ge h_{ij}}2\sum_{i<j}\mu_i\mu_j\|p_i-p_j\|^2. \tag{3}
$$
Three Euclidean coordinates suffice on the right. This asserts exactness only for the specified moment problem. A law satisfying (1) need not come from the rotation construction.

### Which second moments are possible?

Put $M=\mathbb E XX^\top$. It is positive semidefinite, entrywise nonnegative and satisfies $M\mathbf1=\mu$. For at most four coordinates the converse holds. Here is a short argument for the small-dimensional matrix fact used in this step.

First, every positive semidefinite entrywise nonnegative matrix of size at most four is a sum of outer products $u u^\top$ with $u\ge0$. Discard zero rows and columns and write it as $V V^\top$ with $V$ of full column rank $r$. For $r\le2$ the nonzero row vectors have pairwise nonnegative dot products. In the plane choose a reference direction among them and represent all angles in the interval from $-90^\circ$ to $90^\circ$ around it. The two extreme angles differ by at most $90^\circ$. Rotate the vectors into one quadrant. The columns then give the required sum. The same argument covers rank one.

For $r\ge3$, let $z$ count unordered off-diagonal zeros. If $z\ge5$ there is at most one nonzero off-diagonal pair, so the matrix splits into blocks of size at most two. Otherwise $1+z\le5<r(r+1)/2$. Choose a nonzero symmetric $r$ by $r$ matrix $A$ for which $VAV^\top$ has zero trace and vanishes at all those zero positions. These are at most $1+z$ homogeneous equations. The perturbation is nonzero by full column rank. Along $V(I+tA)V^\top$ both signs of small $t$ are feasible. The closed feasible interval is bounded since trace is fixed and the matrix remains positive semidefinite. At each endpoint the rank falls or a new zero appears. The original matrix is a convex combination of the two endpoints. Repeat on both, with zeros preserved and rank nonincreasing. This terminates since only finitely many rank drops and new zeros are possible.

Apply the decomposition to $M$. For each nonzero $u$, give $u/(\mathbf1^\top u)$ probability $(\mathbf1^\top u)^2$. The probabilities sum to $\mathbf1^\top M\mathbf1=1$, the mean is $M\mathbf1=\mu$, and the second moment is $M$.

### From moments to distances

Let $C=\operatorname{diag}(\mu)-\mu\mu^\top$, $L_{ij}=(e_i-e_j)(e_i-e_j)^\top$ and $\langle A,B\rangle=\operatorname{tr}(AB)$ for symmetric matrices. A Gram matrix $G$ of the points has $\langle L_{ij},G\rangle=D_{ij}'$. Half the minimum in (3) equals
$$
c_*=\min_{G\succeq0}\{\langle C,G\rangle:
                 \langle L_{ij},G\rangle\ge h_{ij}\}.
$$
The corresponding maximum is
$$
\max_{\lambda_{ij}\ge0}\left\{\sum_{i<j}\lambda_{ij}h_{ij}:
                \sum_{i<j}\lambda_{ij}L_{ij}\preceq C\right\}. \tag{4}
$$

For clarity, equality of these two values follows by finite-dimensional separation. Center all points by subtracting their arithmetic mean, so $G\mathbf1=0$. This preserves all distances and the cost. On $\mathbf1^\perp$ the matrix $C$ is positive definite since all $\mu_i>0$. Thus bounded cost bounds the centered positive semidefinite Gram matrices and the minimum is attained. The cone of pairs $(u,c)$ for which some such $G$ has $u_{ij}\le\langle L_{ij},G\rangle$ and $c\ge\langle C,G\rangle$ is closed by the same compactness argument. A supporting hyperplane through the boundary point $(h,c_*)$ gives $\lambda\cdot u\le a c$, with equality there. The signs $\lambda\ge0$, $a\ge0$ follow from downward freedom in $u$ and upward freedom in $c$. The cone contains points with all $u_{ij}$ arbitrarily large by scaling a regular simplex, so $a>0$. Normalize $a=1$. Testing rank-one centered $G$ yields the matrix inequality in (4), since both matrices kill $\mathbf1$. Conversely that inequality gives the cost bound for every feasible $G$.

Finally, the correspondence
$$
M=\operatorname{diag}(\mu)-\sum_{i<j}\lambda_{ij}L_{ij}
$$
takes (4) to precisely the feasible second moments. The off-diagonal entries are $\lambda_{ij}$, the row sums are $\mu$, and $M\succeq\mu\mu^\top$ gives positive semidefiniteness and nonnegative diagonal. Conversely any such second moment satisfies this last inequality by covariance. The expected quadratic form is $2\sum_{i<j}\lambda_{ij}h_{ij}$. This proves (3), with dimension at most three by centering. The computation below uses only the easy direction (2), and accepts four coordinates for convenience.


## 3. A case with a sharp 20% deficit

Consider the proper profile $((1,1),(1,1),(1,1),(7,1))$ and $b=50$ with $2,5\mid B$. Thus $Z=50$, $h_{ij}=\gcd(50,z_i-z_j)$, $g=1$, $\eta=1/12$ and all four means are $1/4$. Give the size-seven class label 3. At the other three labels use one singleton each.

The Y three-class children allow remaining divisors $1,2,5,10$ for every edge. The two-class ceilings for a triple containing label 3, a pair of disjoint pairs, and the triple avoiding 3 are respectively $3,4,9$. These give a short classification.

* Group the four points modulo 5. The primitive gcd condition excludes a block of four. Two blocks of size two would have opposite edges with common residual divisor at least 5, above 4. A triple containing label 3 similarly exceeds 3.
* With at most one pair together, every other edge has $h\le2$. The sum of the four largest incident weights (one per vertex) is at most $24$, all triangle minima are at most 2, and the smallest edge is at most 2. The right side of Y (2) is then at most $6\cdot24+2\cdot8+4\cdot2=168$, below the required $12SZ\eta=200$.
* This leaves a triple of singletons. They cannot all have equal parity, since the triple would have common divisor at least 10, above 9. Label the same-parity pair 0 and 1. Then $h_{01}=10$, $h_{02}=h_{12}=5$. If label 3 agrees in parity with label 2, the other weights are $1,1,2$ and Y's score is 198. Otherwise they are $2,2,1$ and the score is exactly 200.

For a concrete example the four residues in label order are $(0,10,5,2)$. The surviving pattern, in edge order $01,02,03,12,13,23$, is
$$
h=(10,5,2,5,2,1).
$$
The older test permits equality. Take instead the following four points in the plane,
$$
p_0=(3/2,1/2),\qquad p_1=-p_0,\qquad
p_2=(-1/2,3/2),\qquad p_3=p_2/3.
$$
Their squared distances are $(10,5,25/9,5,25/9,10/9)$, each at least the corresponding weight. By (2) the normalized expected form is at most
$$
\frac{2}{16\cdot50}\left(20+\frac{60}{9}\right)=\frac1{15}<\frac1{12}.
$$
This upper bound is attained for the abstract problem. Use $X=(1/3,1/3,1/3,0)$ with probability $3/4$ and $X=(0,0,0,1)$ with probability $1/4$. The four means are correct and the normalized expected form is $(3/4)(40/9)/50=1/15$. The shortfall is exactly one fifth of the requirement.

The direct enumeration in **exampleZ.py** fixes label 3 at zero and takes the three singletons unordered. There are 16,320 primitive configurations, 12,140 after the stated child checks and 120 on the boundary. The program checks the weaker sufficient upper bound $3/40$ on every boundary case using integer points. **sharpZ.py** verifies both sides of the exact calculation above with rational arithmetic. This excludes one table entry for this profile and string. It does not by itself exclude the integer 50 as a grid denominator.

### A way to recognize sharp examples

Partition the labels into blocks. Give each block its total mean mass as probability and use the normalized means within that block. Suppose each block has a law and points attaining matching lower and upper bounds at its normalized means. Translate the points of each block so its weighted centroid is zero and place the blocks in mutually orthogonal subspaces. If for all cross pairs
$$
h_{ij}\le\|p_i\|^2+\|p_j\|^2,
$$
then all cross constraints hold. Mixing the block laws with the given probabilities attains the combined upper bound, since the expected squared norm at the combined mean is the sum of the block contributions with those same probabilities. This proves exactness whenever the stated certificates exist, in any dimension. In the example the two blocks are $\{0,1,2\}$ and $\{3\}$. The singleton sits at the first block's centroid.


## 4. A five-class obstruction with actual residue weights

The upper bound in §1 extends to larger profiles. Equality in (3) can fail already on five vertices, even using the arithmetic of the prime columns.

Take $b=15525=27\cdot25\cdot23$, with $3,5,23\mid B$, and use residues
$$
(7452,2025,13825,4051,7751).
$$
They are distinct, and their differences have gcd one with $b$. Here $Z=b$ and $h_{ij}=\gcd(b,z_i-z_j)$ off the diagonal. Around the cycle $01,12,23,34,40$ the weights are $27,25,27,25,23$. Every other edge has weight one. Use uniform means.

For every simplex vector $x$, the ordered mass on the five-cycle is at most $1/2$. Move mass between supported nonadjacent vertices at fixed sum to an endpoint where the mass on edges does not decrease. Repetition ends on a clique, of size at most two. The ordered mass on all pairs is at most $4/5$. Charging one on every pair and at most 26 extra on cycle edges gives
$$
x^\top H x\le 4/5+26/2=69/5=759/55 .
$$

On the other hand let $A$ be the adjacency matrix of the five-cycle and $M=(5I+3A)/55$. It is entrywise nonnegative with row sums $1/5$. The successive leading principal minors of $5I+3A$ are $5,16,35,31,11$, so it is positive definite. The covariance inequality $M\succeq\mu\mu^\top$ follows by Cauchy–Schwarz in the $M$ inner product against $\mathbf1$. Therefore every point configuration with squared distances dominating the weights satisfies
$$
2\langle C,G\rangle \ \ge\ \sum_{i,j} M_{ij} D_{ij}'
\ \ge\ \langle M,H\rangle
=\frac{6(27+25+27+25+23)}{55}=\frac{762}{55}.
$$
For the first inequality, expand the distance sum as $2\langle\operatorname{diag}(\mu)-M,G\rangle$. Thus the best distance bound exceeds even the pointwise upper bound by at least $3/55$. The explicit matrix satisfies the relaxed moment conditions but cannot be a simplex second moment.

The program **fiveZ.py** checks these numbers and the presence of this string in the upper tables at the profiles of five identical pairs of size two and rank one or two. Table membership allows inheritance. This example concerns the optimization method. It establishes neither feasibility of these exact profiles nor the existence of a ten-row dependence.

For five or more groups, one way to strengthen the relaxation is to add inequalities
$$
\sum_{i,j:\,ij\in E(C_5)} M_{ij}\le \tfrac12\,\mathbb E\Big(\sum_{i\in V(C_5)} X_i\Big)^2
=\tfrac12\sum_{i,j\in V(C_5)} M_{ij}
$$
on every selected five-cycle, with the left sum ordered. This is the same clique argument applied after normalizing the mass on the five vertices, with zero contribution when the mass is zero. It directly removes the displayed false moment matrix. These extra inequalities were not used for the counts in this note.


## 5. How the finite exclusions were certified

As in Y §3, the six orders must agree on every triangle, satisfy the full spanning lcm and the binary and ternary restrictions, and pass the tests at the forced three-class and two-class children. Keep the Y score and split test. An exact four-class assignment passing these old tests is now also subject to (2).

**Search.** The forward program chooses a cheapest pair and extends its two triangles. For a surviving assignment it searches for short point configurations. It initializes a vector for each unordered edge, with opposite signs at the two endpoints, and forms each point as its signed incident sum divided by its rank. Updating one edge temporarily removes that edge's contribution. If the resulting displacement is $y\ne0$, the new vector is
$$
\frac{\max(0,\sqrt{h_{ij}}/\|y\|-1)}{1/r_i+1/r_j}\,y.
$$
This tries to meet the specified separation using that edge alone. Other separations can change. The update has no assumed convergence guarantee. The search tries up to 24 passes and rounds coordinates at selected passes. If it finds no certificate the assignment is allowed to survive.

**Exact check.** Write $K=32768$, use four integer coordinates $u_i$ per point and put
$$
d'_{ij}=\|u_i-u_j\|^2,\qquad
\Delta=\max(0,\max_{i<j}(K^2h_{ij}-d'_{ij})),\qquad
J=\sum_{i<j}r_i r_j d'_{ij}.
$$
Store the target as $n/d=12SZ\eta$. Apply (2) with $p_i=u_i/K$ and $\epsilon=\Delta/K^2$. The integer rejection test is precisely
$$
d(24J+9S^2\Delta)<n S K^2 .
$$
Equality survives. There is no floating-point comparison in this rejection criterion. The independent checker uses checked integer arithmetic and the different formula
$$
J=S\sum_i r_i\|u_i\|^2-\left\|\sum_i r_i u_i\right\|^2 .
$$
It checks 209,112 records indexed by labelled ranks and weights, using any simultaneous relabelling. The target is recomputed at use. The catalogue can safely be shared across profiles. The generator's intermediate file stores repeated records, and the compaction step keeps the lowest cost per identical labelled key.

**Exhaustion.** The other enumeration uses the three orders incident to a vertex, then fills in the opposite three edges. It reconstructs the omitted cases from the difference between Y and Z. It covers 2,884,721 ordered search hits, counting repeats, on the way to verifying 73,886 four-class exclusions by the six-edge search and two by the split. The two split cases became removable after inherited alternatives vanished. The 73,888 exclusions are spread across 16,112 distinct strings. The retained four-class entries consist of 1,318,658 inherited combinations and 300,195 direct admissions.

At larger profiles repeat the W pair-or-triangle and nine-class tests and the Y split with the refined children. At every proper profile adjoin the smaller profiles allowed by mergers and rank decreases, then intersect with Y. The unrestricted start has no inherited alternatives. The independent diagram check verifies containment and inheritance and tests each omitted region. Across 501 rotation entries, 251 are strict subsets of Y.

| Class count | Stage Y combinations | Stage Z combinations |
|---:|---:|---:|
| 4 | 1,692,741 | 1,618,853 |
| 5 | 7,273,401 | 7,044,148 |
| 6 | 19,552,059 | 19,110,435 |
| 7 | 36,705,389 | 36,107,844 |
| 8 | 55,328,544 | 54,733,741 |
| 9 | 49,426,698 | 48,923,323 |
| 10 proper | 56,025,880 | 55,371,206 |
| Unrestricted start | 68,489,485 | 67,966,135 |

To count denominators use the same arithmetic filters and factorizations as Y §6. Test the unrestricted start and the proper entries after deleting each available first letter. Count a denominator once if any permitted factorization succeeds. The recount traverses U's factorization data directly and compares the serialized masks byte for byte. The nonzero-drift lists and diagrams are reused from Y.


## 6. Reproduction

Extract the archive and work in its root. These checks use Python 3.10 or later with assertions enabled, the standard library, and PowerShell 7 with its C# compiler available through Add-Type. The main replay uses a temporary copy and requires pwsh on PATH.

    python -B replayZ.py
    python -B sharpZ.py
    python -B fiveZ.py
    python -B removedZ.py

The first command checks the exhaustive example, regenerates the independent audit input, validates the point catalogue, checks the four-class exclusions and the larger profiles and recounts both branches. It compares the output against replayZ.log. The next two commands check the sharp two-sided calculation and the five-class obstruction. The last checks **removedZ.csv**, which lists all 6,789 newly excluded zero-drift denominators in increasing order with their prime exponents. The smallest is 2,605,468,437,000. The largest surviving denominator fell by exactly 8%. Prior stages retain their own logs.

Single-integer lookup and list export need only Python, listZ.py and the relevant mask, zeroZ.bin or driftY.bin.

    python -B listZ.py zero 24198594900480
    python -B listZ.py zero 26302820544000
    python -B listZ.py drift 20756736000
    python -B listZ.py zero > zero.txt

For optional forward regeneration use a separate fresh extraction. The search rewrites fourZ.dat and produces a large temporary fourZ.dat.txt, about 333 MB in the recorded run. The compactor rewrites pointsZ.dat. Keep the supplied files in a separate copy for comparison. The search uses floating point to propose coordinates, so a different runtime could produce a different catalogue. Only integer-checked inequalities are used for exclusions.

    python -B prepZ.py inZ.dat
    pwsh -NoProfile -File runZ.ps1
    python -B compactZ.py
    python -B countZ.py

The last command compares regenerated diagram and mask bytes with the supplied ones. The catalogue is a proof input for the separate checker. No numerical optimizer or third-party Python library is needed.

**Next question.** Can the five-cycle inequalities be applied before enumerating all ten edge orders of five classes? A useful first test would fix a common subset of cheap edges, bound the remaining weights through the corresponding child entries and check the resulting five-variable moment bound. The example in §4 shows why the cycle inequalities can matter.
