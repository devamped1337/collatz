# L11447 — One set of six orders for four residue classes

Research note Y, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This proposed argument assumes the reductions through X, including N §1's large cutoff. Notes N through X are included. Separate implementations check the new finite exclusions. The mathematical reductions have had neither external review nor proof-assistant verification here.

## Result

For a hypothetical dependence with exactly ten nonzero terms the reduced grid denominator $D$ must pass the filters below in its branch.

| Branch | Stage X | Stage Y | Removed | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 940,106 | **923,774** | 16,332 (1.74%) | 26,302,820,544,000 |
| Nonzero drift | 46,892 | **44,535** | 2,357 (5.03%) | 20,756,736,000 |

The four triangles on four vertices now use the same six edge orders. A second test propagates the residue split of X §5. Of the 468 previously identified local cases, 215 disappear from the tables. The remaining 253 must stay under the inheritance rule because a smaller profile still allows the tuple.

Counts are distinct integers within each branch. The lists can overlap. None of the survivors is asserted to have a realizing grid, coefficients or tape. Ten-row independence, full rank and the Collatz conjecture remain unresolved here.

## 1. A four-class example

At the proper valuation profile $((1,1),(1,1),(1,1),(7,1))$, consider modulus $b=35$. The required sum of reciprocal orders is at least one. An edge has order 5 if its endpoints agree modulo 7, order 7 if they agree modulo 5, and order 35 otherwise. The four residues are distinct modulo 35 and cannot all agree modulo either prime by the gcd-one condition.

An equivalence relation on four points with at least two classes contains at most three internal pairs. Three internal pairs require a triple. If that occurs for one prime, the three points are all distinct modulo the other prime. The fourth point can then agree with at most one of those three. If neither partition contains a triple, each has at most two internal pairs. Thus at most four edges in total have order 5 or 7 and at most three have order 5. The normalized sum is at most

$$
\frac35+\frac17+\frac2{35}=\frac45<1.
$$

The residue set $\{0,5,7,14\}$ attains this bound. The example program checks all 5,960 translated, unordered configurations with zero included and gcd one with 35. This modulus was present in the X entry and is absent from the Y entry. That is a local statement for the specified profile.

## 2. Common inputs

Use N §1's prime $p>3$, $R=\operatorname{ord}_p(8/9)>2n$, the common tape with binary increments and the exponents $\binom{i-k}{2}+C_{i-k}-C_0$. On O §1's interval use the same lifted ten-term relation and oriented grid $0=a_0<\dots<a_9<D/2$ with gcd one. Put $m=\gcd(D,R)$, $\ell=D/m$, and $\alpha^\ell=(8/9)^f\omega$ with $\omega$ primitive of order $m$.

At a modulus $b\mid D$ put $B=D/b$. A step is proper for $B>1$. Each occupied class has a size $n_i$ and coefficient rank $r_i$ over $\mathbb Q(\alpha^b)$. Let $P$ be the multiset of these pairs, $j$ the number of classes and $S=\sum_i r_i$. Take the mean nullity lower bound $g$ of T §1. At the unrestricted start $B=1$ use ten singletons and $g=1$.

Use the same 500 proper entries plus the unrestricted entry as X. The entries up to three classes are unchanged. In rotation an entry stores tuples of prime strings. In valuation it stores moduli. A forced block of classes is merged by adding sizes and ranks. At a reduced modulus the coefficient field grows and the old bases still span, so additional mergers and decreases in rank must be allowed.

For a proper profile keep the union of the refined sets for all its one-step rank decreases and mergers. Then add cases passing the exact-profile test. Intersect with X throughout. The unrestricted entry has only its exact-profile test. This inductive construction means that a rejection of a profile *at its exact stated ranks* can coexist with inclusion of the same tuple in its table.

## 3. Joint arithmetic of the six orders

Label the four occupied residues $0,1,2,3$ as vertex names and denote their representatives by $z_i$. For each of the six pairs put

$$
d_{ik}=b/\gcd(b,z_i-z_k),\qquad y_{ik}=b/d_{ik}.
$$

The following conditions characterize the six orders of four distinct residues with $\gcd(b,z_1-z_0,z_2-z_0,z_3-z_0)=1$. This characterization concerns only the residue geometry.

1. Each $d_{ik}>1$ divides $b$.
2. In each triangle the three pairwise lcms are equal. At the prime 2 a positive largest order exponent cannot be attained by all three sides.
3. The lcm of all six orders is $b$.
4. When $3\mid b$, at least one $y_{ik}$ is divisible by 3.

**Necessity.** At a prime $q$, the largest order exponent on a triangle occurs at least twice, since a unique smallest valuation in a sum of three signed differences cannot occur. At 2 the three differences after dividing by their common power cannot all be odd. This proves condition 2. The gcd condition gives 3. The pigeonhole principle modulo 3 gives 4.

**Sufficiency.** Fix $q^e\parallel b$ and put $h_{ik}=v_q(y_{ik})$. At level $s=0,\ldots,e$ group points by $h_{ik}\ge s$, with every point equivalent to itself. The triangle condition says that the minimum of the three heights occurs at least twice. Hence these are nested equivalence relations. There is a genuine split at level one by condition 3.

Every block at every level splits into at most $q$ children at the next level. For $q\ge5$ this follows from the number of vertices. For $q=3$ condition 4 prevents four children at the first split, and subsequent blocks have size at most three. For $q=2$ three children would give a triangle with three equal heights strictly below $e$, violating condition 2. Give the children of each block distinct next digits in base $q$, starting with the least significant digit. The resulting residues modulo $q^e$ have exactly the required agreement heights. Combine these assignments by the Chinese remainder theorem and translate one point to zero. Conditions 1 and 3 give distinctness and the required gcd.

The lcm of the orders on any spanning tree is also $b$. Indeed, upon reduction modulo $b$ divided by this lcm, all tree endpoints coincide, so all four points coincide. Conversely it suffices to impose the tree requirement for one tree together with the triangle conditions. The programs use these equivalent tests in different ways.

### Required children

An edge of order $d$ forces its pair to merge at modulus $b/d$. Check the corresponding three-class entry. Two adjacent edges force a triple and two disjoint edges force two pairs. For either type use the child at modulus $b/\operatorname{lcm}(d_1,d_2)=\gcd(y_1,y_2)$. This gives four triple checks and three checks of opposite pairs. In valuation use actual two-class entries. In rotation use the product ceiling of each two-class entry, as in X §3. Further forced coincidences are covered by inheritance.

## 4. Rotation in zero drift

For $q^e\parallel b$ use V's $e$ letters, all $q$ except that the first is $q-1$ when $q\nmid B$. Write $Z=\varphi(D)/\varphi(B)$ for the total product. An edge consumes the first $v_q(d)$ letters in each column, has price $t=\varphi(Bd)/\varphi(B)$ and leaves product $Z/t$. If $y=b/d$, write $H(y)=Z/t$. This depends on the original tuple as well as $y$. When part of a column has been consumed, only full-price letters remain there. A free first letter still occupies a position.

W §4 gives a distribution of probability vectors with $\mathbb E x_i=r_i/S$ and

$$
\eta\le\mathbb E\sum_{i\ne k}\frac{x_i x_k}{t_{ik}},
\qquad
\eta=\frac{k}{S(S-k)}+\frac{g-k}{(S-k)(S-k-1)},\qquad k=\lfloor g\rfloor .
\tag{1}
$$

Omit the second term for integer $g$. Both orientations are counted.

### A bound computed from all six edges

Put $h_{ik}=H(y_{ik})$ in this paragraph. For vertex $i$ let $A_i$ be its largest incident $h_{ik}$. Let $C_i$ be the largest, over triangles containing $i$, of the least of the three edge values on that triangle. Let $L$ be the minimum over all six edges. A necessary inequality is

$$
12 S Z\eta\ \le\ \sum_i r_i(6A_i+2C_i+L).
\tag{2}
$$

To see this, at every positive integer threshold $v$ keep the edges with $h_{ik}\ge v$. Let $\kappa_i$ be the largest clique size through vertex $i$, allowing one. The ordered edge mass is at most $\sum_i x_i(1-1/\kappa_i)$ by T §5. Briefly, subtract that linear bound and maximize on the simplex. Between two supported nonadjacent vertices the objective is affine when their total is fixed. Move their mass to an endpoint without decreasing the objective. Iteration leaves a clique of size $a$, where the ordered mass is at most $1-1/a$ and every supported $\kappa_i\ge a$.

For each vertex the coefficient increases by $1/2$, $1/6$, $1/12$ as its permissible clique size rises to two, three and four. Summing the threshold bounds therefore gives $A_i/2+C_i/6+L/12$ for that vertex. Taking expectations and using $1/t_{ik}=h_{ik}/Z$ proves (2). The right side is nondecreasing in each edge value. Replacing an unassigned edge value by an upper bound is therefore safe during search.

### Residue split

Use X §5 at every tested exact rotation profile with at least four groups. Here $T$ is the least first letter among occupied prime columns and $U$ the largest whole-column product. Every edge consumes a nonempty prefix in some column and has price at least $T$. Splitting by residues modulo the prime giving $U$ separates the groups into two nonempty parts with cross prices at least $U$. When $U\ge4T$ we require

$$
T\eta\le \max_{\varnothing\ne J\subsetneq\{1,\ldots,j\}}
\frac{(1-1/|J|)s_J+(1-1/(j-|J|))(S-s_J)}{S},
\qquad s_J=\sum_{i\in J}r_i .
\tag{3}
$$

For completeness, if one part has size $a$ and coordinate sum $y$, write $c_a=(1-1/a)/T$. The quadratic form is at most $c_a y^2+c_{j-a}(1-y)^2+2y(1-y)/U$. Since $c_a+c_{j-a}\ge 1/(2T)\ge 2/U$, the chord $c_a y+c_{j-a}(1-y)$ is an upper bound. Take expectations and maximize over possible splits. For an empty tuple the split is skipped.

### Search and propagation

The forward search chooses a cheapest edge, keeping ties, and enumerates the two triangles containing it. It then checks the final edge against both remaining triangles. It uses residual divisors and gcds. The other implementation first chooses three edges of a spanning star, works with orders and lcms, and checks all three remaining edges. The search uses integer comparisons, including the ceiling of the left side of (2). The small two-class ceilings never exceed 52.

For larger profiles use the refined children in W's pair-or-triangle calculation, including the second test at nine groups. Intersect the exact-profile possibilities with (3) before adding the inherited alternatives. The four-class search need not be repeated at each larger profile.

| Proper group count | X profile and string combinations | Y profile and string combinations |
|---:|---:|---:|
| 4 | 2,244,580 | 1,692,741 |
| 5 | 8,563,018 | 7,273,401 |
| 6 | 21,492,011 | 19,552,059 |
| 7 | 38,781,330 | 36,705,389 |
| 8 | 57,116,008 | 55,328,544 |
| 9 | 50,585,148 | 49,426,698 |
| 10 | 57,154,006 | 56,025,880 |
| Unrestricted start | 69,789,806 | 68,489,485 |

At four groups there are 30,960 distinct X tuples. The verifier checked 551,651 exclusions by searching for a common six-edge assignment and 188 by the split inequality. At 1,380,854 combinations an inherited entry sufficed. A further 311,887 passed directly. These are counts of intermediate combinations. Each tuple may occur in many profiles.

The earlier 468 cases concerned single-prime strings only. Some have already been eliminated through smaller children, and some stay in the tables exclusively through inheritance.

| Groups | X §5 local exclusions | Removed from table | Kept by inheritance |
|---:|---:|---:|---:|
| 4 | 281 | 139 | 142 |
| 5 | 143 | 63 | 80 |
| 6 | 38 | 13 | 25 |
| 7 | 6 | 0 | 6 |
| **Total** | **468** | **215** | **253** |

## 5. Valuation in nonzero drift

Use every valuation start $\ell/c$ from V §1 and its divisors. At four classes require the same geometric and child conditions of §3 and the exact rank-weighted inequality

$$
\sum_{i<k}r_i r_k\frac{b}{d_{ik}}\ \ge\ \lceil bg\rceil .
\tag{4}
$$

This is X §2's necessary inequality multiplied by $b$, with integer left side. Use all six edges from a single assignment. The program selects the three orders of a spanning star and completes its three triangles, then checks the fourth. The checker instead uses remaining divisors, builds a triangle first and introduces the fourth vertex last.

Retain the prime reduction checks at proper and unrestricted entries. At more than four groups apply the X interval, cover and two-fixed-pair tests using the new children. The four-class entries fall from 40,374 to 38,462 profile and modulus combinations. The proper ten-singleton entry contains 14,223 moduli with maximum 86,486,400. The unrestricted entry contains 16,715 with maximum 172,972,800. These are moduli $b$, distinct from the grid denominators $D$ in the opening table.

## 6. Final lists and reproduction

Keep the earlier arithmetic filters. In zero drift use the unrestricted start and require the proper test after removing any available single first letter. In nonzero drift use all required valuation starts in the same factorization $D=m\ell$. Use the proper entry when $mc>1$, otherwise the unrestricted entry with the first-letter checks. Count $D$ once if some factorization passes every applicable test.

The archive includes the two masks, decision diagrams, four-class table, source code, earlier notes and a log of checks. Use Python 3.10 or later with assertions enabled. The larger four-class rotation enumeration uses C# compiled by PowerShell 7 through Add-Type. No Python packages are required. For the complete verification run from the archive root, with pwsh on PATH, use

    python -B replayY.py

This runs the examples, regenerates the audit input from X, checks the four-class omissions, verifies inheritance and higher-profile propagation, checks valuation exclusions and recounts the two lists from U's factorization data. It uses a temporary copy of the files. Earlier checks through X retain their own logs. The arithmetic is conditional on the underlying mathematical reductions.

For optional forward regeneration, extract a fresh copy. The second command rewrites the intermediate four-class table. The last two commands compare regenerated diagrams and masks to the supplied data.

    python -B prepY.py inY.dat
    pwsh -NoProfile -File runY.ps1
    python -B countY.py
    python -B driftY.py

For single-integer lookup or export only Python and the corresponding mask are needed.

    python -B listY.py zero 26302820544000
    python -B listY.py drift 20756736000
    python -B listY.py zero > zero.txt
    python -B listY.py drift > drift.txt

**Remaining issue.** Equation (2) uses the same six orders, but estimates the quadratic form separately at each threshold. Its maximizing vectors can disagree across thresholds. A stronger four-class test would optimize the combined quadratic form with one distribution and the prescribed mean, extending X §3. Another remaining freedom is the choice of compatible child witnesses for different reductions of the same grid.
