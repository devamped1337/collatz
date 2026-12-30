# L11447 — Five classes with two fixed edge orders

Research note AA, 30 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This argument assumes the reductions through Z, including the large cutoff of N §1. The archive contains notes N through Z. The finite calculations have separate checks. The mathematical argument has had neither external review nor proof-assistant verification here.

## Result

| Drift branch | Stage Z | Stage AA | Removed | Largest remaining denominator |
|---|---:|---:|---:|---:|
| Zero | 916,985 | **913,595** | 3,390 | 24,198,594,900,480 |
| Nonzero | 44,535 | **44,535** | 0 | 20,756,736,000 |

The five-class rotation table shrank by 798,498 combinations of profile and prime strings. To test a combination, fix the two cheapest labelled edges and use them to constrain each of the other eight. A bound from threshold graphs then tests all ten edges together. This avoids a search over the full Cartesian product of ten order lists. Only the zero-drift test changes.

A separate calculation resolves the maximum in Z §4's five-cycle example to 60 decimal places. It uses five triangular faces of the simplex. The large table search uses the less expensive threshold bound.

The table counts distinct reduced grid denominators $D$ in each branch. The two rows may overlap. No surviving integer is asserted to come from a realizing grid, tape or dependence. Ten-row independence, full rank and the Collatz conjecture remain unresolved here.

## 1. Rotation input

Keep N §1's prime $p>3$, $R=\operatorname{ord}_p(8/9)>2n$, the common tape with binary increments and O §1's lifted relation with ten nonzero coefficients. Use the oriented grid $0=a_0<\cdots<a_9<D/2$ with gcd one.

At $b\mid D$ write $B=D/b$. The five-class test is applied at a proper step, $B>1$. Each occupied residue $z_i$ has a class size $n_i$ and coefficient rank $r_i$ over $\mathbb Q(\alpha^b)$. Put $P=((n_i,r_i))_{i=0}^4$ up to permutation, $S=\sum_i r_i$, $\mu_i=r_i/S$, and $Z=\varphi(D)/\varphi(B)$. The letter $Z$ in formulas here denotes this product. For each unordered edge $e=ij$ define
$$
d_e=\frac b{\gcd(b,z_i-z_j)},\qquad
t(d)=\frac{\varphi(Bd)}{\varphi(B)},\qquad
h(d)=\frac Z{t(d)},\qquad h_e=h(d_e).
$$
All $d_e>1$ divide $b$. A low price $t$ means a high weight $h$. The prime string at $q^a\parallel b$ consists of $a$ copies of $q$, with the first replaced by $q-1$ if $q\nmid B$. Removing the first $v_q(d)$ positions in every column leaves a tuple denoted by $W_d$ with product $h(d)$. A first letter equal to one still consumes a position. In particular $h$ is integral and depends on the initial tuple.

Let $g$ be T §1's lower bound on mean nullity. Set $k=\lfloor g\rfloor$ and
$$
\eta=\frac{k}{S(S-k)}+\frac{g-k}{(S-k)(S-k-1)}
$$
with the second term omitted when $g$ is integral. W §4 requires a random probability vector $X$ with
$$
\mathbb E X_i=\mu_i,\qquad
Z\eta\le\mathbb E\sum_{i\ne j}h_{ij}X_iX_j . \tag{1}
$$
Both orientations contribute.

Write $P/F$ for the profile formed by adding both size and rank along the components of a set $F$ of edges. At modulus $b/L$ with $L=\operatorname{lcm}_{e\in F}d_e$ all endpoints in each component agree. The enlarged coefficient field can lower ranks, and extra classes may coincide. By the inheritance convention of Y §2, $W_L$ must belong to the upper table for $P/F$. This argument concerns one fixed set of original coefficients. Entries through four classes are unchanged from Z.

## 2. A bound for all ten weights

Suppose $U_{ij}\ge h_{ij}$ are nonnegative integer bounds for the ten pairs. For vertex $i$ and $m=2,3,4,5$ put
$$
A_{i,m}=\max_{T\ni i,\ |T|=m}\ \min_{\{j,k\}\subseteq T}U_{jk}.
$$
Here the inner minimum is over distinct unordered pairs. The necessary test is
$$
\boxed{\displaystyle
60SZ\eta\le\sum_i r_i(30A_{i,2}+10A_{i,3}+5A_{i,4}+3A_{i,5}).} \tag{2}
$$

For a positive integer threshold $v$ keep every edge with $U_{ij}\ge v$. Let $\kappa_i$ be the size of a largest clique through $i$, allowing one. The ordered edge mass of a simplex point $x$ is at most $\sum_i x_i(1-1/\kappa_i)$. To prove this, subtract the linear bound from the edge mass. For two supported nonadjacent vertices, the difference is affine in their split at fixed total. Move the mass to an endpoint without reducing the difference. Repeat until the support is a clique of size $a$. The ordered edge mass there is at most $1-1/a$, and each supported $\kappa_i\ge a$.

Now $\kappa_i\ge m$ exactly up to threshold $A_{i,m}$. The successive increments of $1-1/\kappa_i$ are $1/2,1/6,1/12,1/20$. Sum over thresholds, take expectations and apply (1). This proves (2). Every operation defining its right side is monotone in the edge bounds, so the individual maxima need not be attained simultaneously.

On a five-cycle alone the ordered edge mass is at most $1/2$. For the weights of Z §4, threshold 1 gives a complete graph, thresholds 2 through 25 give triangle-free graphs with no isolated vertex, and 26 through 27 give two disjoint edges. With uniform means this gives $4/5+24/2+2(4/5)/2=68/5$, improving the previous $69/5$. Section 5 gives a closer bound for those specific weights.

## 3. Fixing two edges

Choose an ordered pair of distinct labelled edges $e,f$ with the largest and second largest weights. Ties are allowed. Try orders $u,v>1$ dividing $b$ with $H=h(u)\ge K=h(v)$. Write $L=\operatorname{lcm}(u,v)$. Check the three requirements
$$
W_u\in\mathcal A(P/e),\qquad W_v\in\mathcal A(P/f),\qquad
W_L\in\mathcal A(P/\{e,f\}),
$$
where $\mathcal A$ denotes the earlier upper tables. These use four, four and three classes respectively.

For each remaining edge $a$, consider possible orders $w>1$ dividing $b$ with $h(w)\le K$. Require all of the following.

1. The suffix $W_w$ is allowed at $P/a$.
2. The suffixes at $\operatorname{lcm}(u,w)$ and $\operatorname{lcm}(v,w)$ are allowed at $P/\{e,a\}$ and $P/\{f,a\}$ respectively.
3. If $e,f,a$ form a triangle, both of these lcms must equal $L$. The three 2-adic order exponents cannot all equal the same positive number. The first condition follows by writing any side as a signed sum of the other two. The second follows because three odd differences cannot sum to zero after removing the common power of two.
4. Otherwise the three edges form a forest with two components. For $M=\operatorname{lcm}(L,w)$ require $h(M)$ to be at most the largest product in the two-class entry for $P/\{e,f,a\}$. This uses only a ceiling on the suffix.

An empty list for any $a$ rules out this choice of $e,f,u,v$. Otherwise use the maximum $h(w)$ of each list as $U_a$, set $U_e=H$ and $U_f=K$, and apply (2). If no choice survives, the exact profile is excluded. Indeed, a real configuration provides the two selected edges and places every other real order in its corresponding list. This also explains why independent choices on the remaining eight edges can leave false positives.

### Safe shortcuts

For $e=ij$ the bound in (2) is at most
$$
48SK+30(r_i+r_j)(H-K). \tag{3}
$$
Above threshold $K$ only $e$ can remain, and at lower thresholds the graph has clique size at most five. A fortiori the bound is at most $48SH$. The search can stop scanning decreasing weights when either upper bound becomes too small. If just $30(r_i+r_j)H$ reaches the target, the forward code conservatively accepts the case without testing the other edges. This shortcut can only retain extra cases. The audit checks every omitted case using the full bounds.

The two labelled edges may share a vertex or be disjoint. Relabelling vertices of identical size and rank preserves all these tests. The forward code uses the multisets on the intersection and the two ordered differences of the endpoints to group equivalent choices. The audit independently enumerates the actual permutations preserving the profile.


## 4. A small exclusion at modulus 507

Take $P=((1,1),(1,1),(1,1),(1,1),(6,1))$, $b=507=3\cdot13^2$ and $3,13\mid B$. Then $\eta=1/20$, $Z=507$, and each price equals its order. The earlier four-class children at indices 256 and 258 permit exactly the orders $13,39,169,507$ among divisors greater than one. In particular order 3 would leave modulus 169, which neither child permits. The five-class string belonged to Z and none of the smaller inherited entries admitted it.

**Direct proof.** Every price is at least 13. By the primitive gcd condition there is a nontrivial split modulo 13. Take one occupied residue modulo 13 against all the others. Every crossing difference is prime to 13, so each crossing price is at least 169. Suppose the two parts have sizes $a$ and $5-a$ and let $y$ be the mass on the first part. Put $c_s=(1-1/s)/13$. The ordered form divided by $Z$ is at most
$$
c_a y^2+c_{5-a}(1-y)^2+2y(1-y)/169
\le c_a y+c_{5-a}(1-y),
$$
since $c_a+c_{5-a}\ge2/169$. Uniform means give $\mathbb E y=a/5$. The resulting upper bound is $3/65<1/20$ for every split.

This proof uses the least price allowed by the children in place of the least first letter. The separate program **pivotAA.py** takes the general route of §§2–3 and explicitly checks all ordered choices without symmetry reduction. The 54 choices left after the preliminary conditions and nonempty lists give a largest normalized bound of $25/507<1/20$. These are two proofs of the same local exclusion. Neither excludes 507 from every possible denominator factorization.

## 5. The five-cycle moment problem to 60 decimal places

For Z §4 take the five residues $(7452,2025,13825,4051,7751)$ modulo 15,525, with all three supporting primes dividing $B$. Let $H$ have zero diagonal and off-diagonal entries $\gcd(15525,z_i-z_j)$. Its cyclic edges $01,12,23,34,40$ have weights $27,25,27,25,23$. All five diagonals of the pentagon have weight one. Here we work with the **unscaled** form $F(x)=x^\top Hx$ and uniform means. Write $V$ for the maximum of $\mathbb E F(X)$ subject to these means on the simplex. The following is a rational enclosure, with a truncated decimal as the lower endpoint.
$$
\begin{aligned}
L&=12.903020910974281328983807577956697165420219380603198197557260,\\
L&\le V<L+10^{-60}.
\end{aligned}
$$

### Why five faces suffice

Let $T_k=\{k-1,k,k+1\}$ with indices modulo five. For any linear functional $\lambda^\top x$, a maximizer of $F(x)-\lambda^\top x$ must be supported inside some $T_k$.

To see this, any other triple has one cyclic edge of weight $u\ge23$ and two edges of weight one. Give the endpoints of the cyclic edge direction coefficients $1,1$ and the third point coefficient $-2$, with other entries zero. The direction sums to zero and the quadratic form on it is $2(u-4)>0$. A point supporting this triple has a feasible small segment in both directions, and a strictly convex quadratic on that segment cannot be maximal at its midpoint. Every set of four vertices contains such a triple. Every pair is contained in at least one $T_k$.

On each remaining triangular face the form is strictly concave. For its three weights $s\le t\le u$, use the common vertex of the edges of weights $s,t$ as the eliminated coordinate. The two-variable Hessian has diagonal $-4s,-4t$ and off-diagonal $2(u-s-t)$. Here $4st>(s+t-u)^2$ on all five faces. An affine tangent therefore majorizes the form on that face.

### Verifiable lower and upper bounds

For each face choose a probability vector $x^{(k)}$ supported on it and define
$$
g_i^{(k)}=2(Hx^{(k)})_i-F(x^{(k)}),\qquad
\lambda_i=\max_{k:\ i\in T_k}g_i^{(k)} .
$$
On the face $T_k$ the tangent equals $\sum_i g_i^{(k)}x_i$ because the coordinates sum to one. Thus $\lambda^\top x\ge F(x)$ on all five faces, hence everywhere by the support argument. The upper bound is $\sum_i\lambda_i/5$.

The exact integer rows are in **cycleAA.py**. Use $K=10^{65}$ and its four integers $a,b,c,d$. The three active rows are
$$
\begin{aligned}
y_0&=(a,b,0,0,d),\\
y_1&=(K-a,K-b,c,0,0),\\
y_3&=(0,0,K-c,K,K-d).
\end{aligned}
$$
Each column sums to $K$. Normalize each row by its sum $m_k$ and give the resulting point probability $m_k/(5K)$. This realizes the prescribed uniform means and gives the lower bound $\sum_{k\in\{0,1,3\}}m_k F(y_k/m_k)/(5K)$. Use these same three normalized points for tangents, plus the two auxiliary rows at indices 2 and 4 normalized by their own sums. The last two have no probability mass in the lower law.

The checker verifies the two rational bounds and their inclusion in the displayed decimal interval. The exploratory coordinate search and decimal refinement are included as **solveCycleAA.py** and **polishAA.py**. The proof needs only the integer rows and exact comparisons. This calculation pertains to the fixed weight matrix and means. It makes no assumption that a law is realizable by a Collatz grid.

## 6. Propagation and independent checks

The forward enumeration starts from the 171,369 distinct strings in the five-class entries of Z. Each can occur at several profiles. At a proper profile, first retain the refined children from mergers and rank decreases as in Y §2. For the remaining exact cases use the Y split and the two-edge rule. Intersect with Z. The 6,245,650 retained combinations comprise 4,882,986 inherited and 1,362,664 direct admissions.

The second enumeration rebuilds the omitted region from Z and **fiveAA.dat**, verifies inclusion of inherited entries, and checks the omissions on 126,819 distinct strings. It confirms 798,469 exclusions by the two-edge test and 29 by the split. The generator uses gcds of remaining divisors and explicit clique formulas. The audit works with lcms of orders and visits every vertex subset of size at least two. Both use checked integer arithmetic. No contribution from the high-precision example in §5 is subtracted from these counts.

For six or more classes propagate through W's pair-or-triangle rule, W's additional nine-class test and the Y split. Retain smaller profiles at proper steps and use only the exact test for the unrestricted start. The separate diagram checker tests all 501 entries and finds exactly 127 strict subsets of Z.

| Classes | Z combinations | AA combinations |
|---|---:|---:|
| 5 | 7,044,148 | 6,245,650 |
| 6 | 19,110,435 | 18,030,478 |
| 7 | 36,107,844 | 35,328,114 |
| 8 | 54,733,741 | 54,355,712 |
| 9 | 48,923,323 | 48,709,675 |
| 10 proper | 55,371,206 | 55,136,042 |
| Unrestricted start | 67,966,135 | 67,763,905 |

For the final lists keep the filters and factorizations of Y §6. In zero drift require the unrestricted entry and the proper entries after each available first letter is removed. Count each $D$ once when some permitted factorization passes. The direct recount over U's factorization data reproduces both serialized masks byte for byte. Nonzero drift uses Y's unchanged mask and diagram. **removedAA.csv** gives the 3,390 removed zero-drift integers and their prime exponents. They range from 1,250,132,089,024 to 22,044,268,646,400. Both previous branch maxima survive.

### Which start tests made the difference?

The two final conditions play different roles. Of the 3,390 losses, 3,269 still pass the unrestricted start but fail a proper start after deleting one first letter. Another 105 fail both, and only 16 fail the unrestricted start alone. Thus 3,374 of the removals involve a proper start.

| Prime whose first letter was removed | Failed proper tests |
|---|---:|
| 2 | 2,667 |
| 3 | 672 |
| 5 | 44 |
| 7 through 23 | 0 |

An integer can fail at more than one prime. These counts describe the difference between Z and AA, without implying any similar distribution among the remaining candidates. They suggest inspecting proper starts at 2 and 3 first in a follow-up search.

## 7. Reproduction

Extract the package and work in its root. Use Python 3.10 or later with assertions enabled and PowerShell 7 with pwsh on PATH for the C# audit. The Python scripts use the standard library. The full check runs in a temporary copy.

    python -B replayAA.py

The four portions may also be run separately. Each compares its output with the corresponding included log.

    python -B replayAA.py examples
    python -B replayAA.py five
    python -B replayAA.py tables
    python -B replayAA.py lists

To reproduce the attribution of removed denominators to the start tests, run the following additional diagnostic.

    python -B originAA.py

The optional forward regeneration below rewrites the five-class table. Use a separate fresh copy. The last command compares regenerated diagrams and masks against the supplied data.

    python -B prepAA.py inAA.dat
    pwsh -NoProfile -File runAA.ps1
    python -B countAA.py

For single-integer lookup or export, only **listAA.py** and the corresponding mask, **zeroAA.bin** or **driftY.bin**, are needed.

    python -B listAA.py zero 24198594900480
    python -B listAA.py zero 1250132089024
    python -B listAA.py drift 20756736000
    python -B listAA.py zero > zero.txt

**Open step.** The eight remaining edge maxima in §3 may come from incompatible order choices. Fixing a third labelled edge, or eliminating options that cannot complete their other triangles, could close some of this gap. The face method of §5 suggests a different improvement when the weight bounds leave only a few possible supports.
