# L11447 — Two fixed pairs and the three-class rotation bound

Research note X, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This proposed argument assumes the reductions through W. The archive includes the earlier notes N through W. The arithmetic has separate checkers. The mathematical reductions have no proof-assistant verification or external review here.

## Result

Under N §1's hypotheses and cutoff, a dependence with exactly ten nonzero terms must have its reduced grid denominator $D$ in the corresponding list.

| Branch | Stage W | Stage X | Removed | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 976,792 | **940,106** | 36,686 (3.76%) | 28,407,046,187,520 |
| Nonzero drift | 54,072 | **46,892** | 7,180 (13.28%) | 31,135,104,000 |

In nonzero drift, fixing the two cheapest pairs distinguishes two disjoint mergers from a triangle. In zero drift, the entire three-class problem admits an explicit maximum for the quadratic form under its prescribed mean. Both refinements pass to larger profiles through the same coefficient ranks as before.

These are counts of distinct positive integers within each branch. The branches may overlap. Survival supplies neither a realizing grid nor a tape. Ten-row independence, full rank and the Collatz conjecture remain open in this work.

## 1. Setting and the triangle arithmetic

Use N §1's prime $p>3$, $R=\operatorname{ord}_p(8/9)>2n$, and the exponents $\binom{i-k}{2}+C_{i-k}-C_0$ on the common tape with binary increments. On O §1's interval take the fixed lifted relation with ten nonzero coefficients. The oriented grid satisfies $0=a_0<\cdots<a_9<D/2$ and has gcd one. Write $m=\gcd(D,R)$, $\ell=D/m$, and $\alpha^\ell=(8/9)^f\omega$ with $\omega$ primitive of order $m$.

At modulus $b\mid D$ put $B=D/b$. The step is proper if $B>1$. Each occupied residue class has a size $n_i$ and a coefficient rank $r_i$ over $\mathbb Q(\alpha^b)$. The profile $P$ records these pairs, with $j$ classes and $S=\sum r_i$. Use T §1's lower bound $g$ on mean nullity. At $B=1$ there are ten singletons and $g=1$. For representatives $i,k$ of distinct classes their edge order is

$$
d_{ik}=b/\gcd(b,i-k).
$$

For a partition $\Pi$ of the classes let $P/\Pi$ add sizes and ranks within each block. At a divisor of $b$ the coefficient field grows, so earlier bases still span. Thus when the partition is forced, further mergers and decreases in rank cover every actual child as in T §2. Use the 500 proper profiles in T's order and the extra unrestricted entry. Start from W's sets. For proper profiles retain every new set obtained by decreasing a rank while keeping it positive or by merging two entries. The exact-profile tests below are applied in addition to these inherited alternatives, always intersecting the result with W. At the unrestricted entry there is no inherited alternative. Keep the one- and two-group entries unchanged.

**Triangle rule.** If three sides have orders $u,v,w$ then all three pairwise lcms agree. At every prime $q$ the largest order exponent must occur at least twice. Otherwise one signed difference would have strictly smaller $q$-adic valuation than the other two, contradicting their zero sum. At 2 a positive maximum cannot occur three times, since three odd integers cannot sum to zero after division by their common power of two.

When $j=3$, the common lcm is exactly $b$. In fact reducing modulo $b/\operatorname{lcm}(u,v)$ makes all three classes equal. Since the original indices include zero and have gcd one, this reduced modulus is one. With more vertices the same reduction need only merge the three vertices in question.

## 2. Nonzero drift with two fixed pairs

Use every valuation start $\ell/c$ from V §1 and its divisors. Let $\mathcal A(P)$ be the current proper set of admissible moduli and define

$$
M(P)=\sum_{i<k}r_i r_k,\qquad
H_P(y)=\max_{\Pi\ {\rm nontrivial},\ y\in\mathcal A(P/\Pi)}
\bigl(M(P)-M(P/\Pi)\bigr)
$$

with zero for an empty maximum. A nontrivial partition merges at least one pair. The difference of masses counts all internal pairs of the merged blocks with the original ranks. W §2 gives the necessary condition

$$
\sum_{i<k}r_i r_k/d_{ik}\ge g.\tag{1}
$$

Keep the W interval, collection and first-pair tests with the new children, and check every prime reduction $b/q$ as in W §3. Process proper moduli in increasing order inside each profile.

### The two cases

Choose two distinct labelled edges $e,f$ in ascending order of their orders $u\le v$, breaking ties arbitrarily. They are the two cheapest edges. Write $a,c$ for their respective rank products and $L=\operatorname{lcm}(u,v)$. Necessarily

$$
gu\le M(P),\qquad (g-a/u)v\le M(P)-a.
$$

The first inequality bounds every term using $u$. The second removes the first term and bounds the rest using $v$. Require $b/u\in\mathcal A(P/e)$ and $b/v\in\mathcal A(P/f)$.

* For disjoint edges the partition $Q$ has the two pairs as blocks, with all other classes single. The fixed mass is $a+c$.
* For a shared endpoint let $h$ be the rank product on the third side $t$. The partition $Q$ has one triple and the other classes single. Enumerate its order $w\ge v$ by the triangle rule. At unequal exponents of $u,v$ use their maximum. At equal exponents choose any exponent up to that maximum, excluding equality for a positive common exponent at 2. Require $b/w\in\mathcal A(P/t)$. Charge the third side at its actual trial order $w$. The fixed mass is $a+c+h$.

In both cases require $b/L\in\mathcal A(P/Q)$. Here $Q$ is a partition and $P/Q$ its profile. Pair assignments are enumerated before identification under permutations of identical vertex types. The cases include $u=v$.

### Capacity for all other edges

Let $I$ be the set of fixed internal edges of $Q$, either two or three, and write $o_s$ for the order of $s\in I$. For any collection $E$ of residual orders set $x=b/\operatorname{lcm}(E)$. The mass of remaining edges with order in $E$ is bounded by

$$
J(x)=\min\left\{
 H_P(x),\
 \min_{s\in I} H_{P/s}(\gcd(x,b/o_s)),\
 H_{P/Q}(\gcd(x,b/L))
\right\}.\tag{2}
$$

The first term ignores the fixed edges. For each individual term reduce modulo the indicated gcd. The chosen edge and all counted edges merge there. W §2 bounds the mass excluding that chosen edge and thus also the counted residual mass.

For the last term reduce modulo $\gcd(x,b/L)$. Every fixed block is already internal. Any counted residual edge makes a further merger, as all nontrivial internal pairs of $Q$ were removed. The actual partition $\Pi$ has admissible profile there and the internal mass after removing the fixed blocks is $M(P/Q)-M(P/\Pi)$. This proves the last bound. With no counted edge the inequality follows from nonnegativity. The proof does not assume the child retains all its nominal ranks.

Use W §3's collection algorithm with $J$. Start at $v$, since any remaining pair can tie the second pair. Insert each order through 100, combining collections by the largest positive capacity saving and taking the first on ties. The new representative modulus is the gcd of the two old ones. Skip nondivisors and orders with zero individual capacity. If $T$ is the residual mass and $U_d$ the smaller of $T$ and the sum of current capacities through $d$, require

$$
\sum_{s\in I}\frac{\operatorname{mass}(s)}{o_s}
+\frac{T}{101}+\sum_{d=v}^{100} U_d
\left(\frac1d-\frac1{d+1}\right)\ge g.\tag{3}
$$

The upper bound follows by summation by parts. The collection rule only chooses valid covers. Optimality is unnecessary. For the finite cutoff, the profile tables check $M(P)/g\le100$ throughout the tested range. Whenever $a/u+(M(P)-a)/101\ge g$ the program can retain the case without testing the second order. Otherwise $v>100$ is impossible. A forced third side may exceed 100 and is charged separately. Its order divides $L$.

### Example at 391

Take the proper profile $((3,1),(3,1),(4,1))$, with $g=1/9$. At $b=391=17\cdot23$ two sides cannot both have order 17 or both order 23, since any two must have lcm 391. If orders 17 and 23 occur, the third order must be 391. The maximum of the left side of (1) is at most

$$
1/17+1/23+1/391=41/391<1/9.
$$

The W entry contains this modulus and the X entry excludes it. This is a statement at the given profile, not an exclusion of all grid denominators with a factor of 391.

## 3. Zero drift with exactly three classes

Use the rotation argument for $b\mid D$ with prices $t_{ik}=\varphi(Bd_{ik})/\varphi(B)$. W §4 gives a distribution on the simplex with coordinate means $r_i/S$ and

$$
\mathbb E F(x)\ge \eta,\qquad F(x)=\sum_{i\ne k}x_i x_k/t_{ik}.
\tag{4}
$$

Writing $k=\lfloor g\rfloor$, use $\eta=k/[S(S-k)]$ plus $(g-k)/[(S-k)(S-k-1)]$ when $g>k$. This is W's integral-nullity interpolation.

For three classes, order the **prices** as $u\le v\le w$ and label the vertices so that the corresponding edges are $12,13,23$. Write $(r,s,t)$ for the ranks, $S=r+s+t$, and $A=1/u$, $C=1/v$, $E=1/w$. Hence $A\ge C\ge E>0$ and

$$
F(x)=2(Ax_1x_2+Cx_1x_3+Ex_2x_3).
$$

We need an upper bound over all distributions with the prescribed mean. The following formulas give the exact maximum **for this mean constraint alone**.

### Concave case

If $\sqrt A\le\sqrt C+\sqrt E$, the maximum is

$$
\frac{2}{S^2}(rsA+rtC+stE).\tag{5}
$$

Indeed, after putting $x_3=1-x_1-x_2$, the Hessian is negative semidefinite precisely when $(A-C-E)^2\le4CE$. The other triangle inequality follows from the ordering. Jensen's inequality gives (5), with equality at the constant mean.

### One dominant edge

Suppose $\sqrt A>\sqrt C+\sqrt E$. Put $K=r+s$, $p_0=s\sqrt A/K$, $q_0=r\sqrt A/K$ and

$$
\delta=\max(0,\sqrt C-p_0,\sqrt E-q_0).
$$

The maximum is

$$
\frac{2rsA}{SK}+\frac{2Kt}{S^2}\delta^2.\tag{6}
$$

**Proof.** The Hessian now has a positive direction on the simplex plane. Every interior point lies on a chord in that direction. Replacing the point by a mixture of the two endpoints preserving its mean can only increase the quadratic form on average. Equivalently an affine majorant valid on the boundary holds throughout by convexity on these chords.

For nonnegative $p',q',h'$ with pairwise sums at least $\sqrt A,\sqrt C,\sqrt E$ in edge order, the affine function

$$
2\bigl((p')^2x_1+(q')^2x_2+(h')^2x_3\bigr)
$$

majorizes $F$ on the boundary. For example on edge 12 the difference after division by two is at least $(p'x_1-q'x_2)^2$, using $x_1+x_2=1$.

When $\delta=0$, take $(p',q',h')=(p_0,q_0,0)$. If $\delta=\sqrt C-p_0>0$, take

$$
p'=p_0+t\delta/S,\qquad q'=q_0-t\delta/S,\qquad h'=K\delta/S.
$$

Then $p'+q'=\sqrt A$, $p'+h'=\sqrt C$ and $q'>\sqrt E$ by dominance. The other positive case exchanges the first two vertices and $C,E$. Both deficits cannot be positive. Substitution at the prescribed mean gives (6).

For equality when $\delta=0$, mix $(r/K,s/K,0)$ with the third vertex using masses $K/S,t/S$. In the positive $C$ case distribute the required second-coordinate mass $s/S$ on edge 12 with $p'x_1=q'x_2$, and the required third-coordinate mass $t/S$ on edge 13 with $p'x_1=h'x_3$. The total first-coordinate mass is $(s q'+t h')/(S p')=r/S$, so these two mixture weights sum to one. Each point gives equality. The other case is symmetric.

All comparisons are exact. The dominant case is recognized by $A>C+E$ and $(A-C-E)^2>4CE$. When the baseline in (6) is too small, compare the necessary positive correction with a squared difference of square roots. Check signs before squaring. The generator clears denominators and the checker uses rational arithmetic.

### Enumerating the actual triangle

Use V's remaining prime strings, with one letter per exponent. In column $q$ the first price is $q-1$ if $q\nmid B$ and $q$ otherwise. All later prices are $q$. The total product is $Z=\varphi(D)/\varphi(B)$. A cost of one still occupies a position.

By §1 the lcm of the three orders is $b$. Thus in each nonempty column two sides consume the whole column and the third consumes a prefix, possibly the whole column except at 2. Enumerate which side takes the shorter prefix separately for each prime. This enumeration uses order exponents before converting to prices. The resulting price triples are tested in all assignments to the ranks.

For each side with price $u$ require $Z/u$ to be at most the product ceiling of the corresponding two-class child. Use T §3 with its monotonicity closure. The largest such ceiling is 52. This bound remains necessary if all classes merge. A surviving assignment must also allow (4) by (5) or (6). Above three classes propagate the refined entries with W's ordinary pair-or-triangle rule and the additional nine-class test. At every stage retain the inherited alternatives from §1.

### Example at 361

Again take $((3,1),(3,1),(4,1))$, now in rotation with $b=19^2$ and $19\mid B$. The prices equal the orders. At least two prices are 361 and the remaining one is at least 19. Here $\eta=1/54$. Putting all the mass evenly on the endpoints of an order-19 pair would give $1/38$, but it violates the prescribed mean.

To see the obstruction directly let $y$ be the total coordinate on the cheapest pair. Then

$$
F(x)\le y^2/38+2y(1-y)/361\le y/38.
$$

Since $\mathbb E y=2/3$, this gives $\mathbb E F\le1/57<1/54$. The full-price tuple for this profile occurred in W and is absent in X. The example concerns an intermediate modulus and a specified first-letter status.

## 4. Checks and reproduction

Intersect with all the earlier filters. In zero drift use the unrestricted root plus the proper test after each single first letter. For nonzero drift use every valuation start $\ell/c$ of V §1 within the same factorization $D=m\ell$. Use the proper root if $mc>1$ and otherwise the unrestricted root with its first-letter checks. Accept $D$ once when some factorization passes all requirements.

The valuation checker counts omissions from W separately for each profile and modulus. The first sufficient reason is recorded.

| Test | Cases |
|---|---:|
| Prime reduction | 13,035 |
| Interval or unconditional collection | 24,925 |
| One fixed pair | 8,710 |
| Two fixed pairs, including forced triangles | 11,247 |
| **Total** | **57,917** |

The final proper and unrestricted valuation roots contain 14,979 and 17,561 moduli. Their maxima are 129,729,600 and 259,459,200. These are values of $b$, distinct from the grid denominators counted at the start.

The three-class rotation entries shrink from 405,752 to 234,072 profile and string combinations. The same string can occur in several profiles. The checker compares the W and X decision diagrams and tests the omitted tuples. It enumerates side prices directly, whereas the forward program generates the three residual products $Z/u,Z/v,Z/w$. The valuation checker uses labelled edges and lcm tests instead of the generator's vertex-type patterns and prime-by-prime third-side construction. The separate recount uses U's factorization data and compares the complete masks byte for byte.

From the archive root, run Python 3.10 or later with assertions enabled. These commands use only the standard library.

    python -B examplesX.py
    python -B checkRotationX.py
    python -B checkPairsX.py
    python -B recountX.py
    python -B splitX.py

The first program checks both worked examples by enumerating residue triples after translation. Optional regeneration and lookup commands follow.

    python -B countX.py
    python -B threeX.py
    python -B listX.py zero 28407046187520
    python -B listX.py drift 31135104000
    python -B listX.py zero > zero.txt
    python -B listX.py drift > drift.txt

The first two commands compare regenerated diagrams and masks with the supplied files. The encoding is unchanged from V. The programs check finite arithmetic assuming the earlier reductions. They do not prove those reductions.

## 5. An additional split by residue classes

This test was obtained after constructing the X masks. The counts above do not include it.

At a rotation step let $q^e$ be the exact power of a prime $q$ in $b$. The original indices have gcd one and include zero, so there are at least two distinct residues modulo $q$. Separate the $j$ vertices into two nonempty parts by putting whole residue classes modulo $q$ on either side. Cross pairs have order divisible by $q^e$, hence price at least
$$
H=(q-\mathbf 1_{q\nmid B})q^{e-1}.
$$
Write $T>0$ for any common lower bound on prices. Let $a$ and $j-a$ be the part sizes, $s$ the first part's rank sum, and $y$ its coordinate sum. Put $c_k=(1-1/k)/T$. Bounding the sum of squares in each part from below gives
$$
F(x)\le c_a y^2+c_{j-a}(1-y)^2+2y(1-y)/H.
$$
If $H\ge4T$ and $j\ge3$, at least one part has size at least two, so $c_a+c_{j-a}\ge 1/(2T)\ge2/H$. The right side is then at most $c_a y+c_{j-a}(1-y)$. Taking expectations yields the necessary condition
$$
\eta\le\max_{\varnothing\ne J\subsetneq\{1,\ldots,j\}}
\frac{(1-1/|J|)s_J+(1-1/(j-|J|))(S-s_J)}{ST},
\qquad s_J=\sum_{i\in J}r_i.
$$
The maximum allows more splits than the actual residues might realize. With equal ranks it simplifies to $(j-2)/(jT)$, independent of the split.

For instance, take $P=((1,1),(1,1),(1,1),(7,1))$, $b=49$ and $7\mid B$. All prices are at least 7 and the cross prices are 49. The bound gives $1/14$ against a required $1/12$. This exact profile is impossible there, even though the corresponding X entry admits the tuple.

As a separate check, consider all proper profiles with $j\ge4$ and remaining strings supported at a single prime $q$ with exponent $e\ge2$ in Q's box. Use $T=q-\mathbf 1_{q\nmid B}$ and require $q^{e-1}\ge4$. The two possible first letters are counted separately. Among tuples present in the X entries the new inequality excludes 281 exact-profile cases at four groups, 143 at five, 38 at six and 6 at seven. These **468 local exclusions** concern intermediate profiles and strings. Some entries can still be needed for smaller inherited profiles. No direct subtraction from the denominator totals is valid.

The next step is to propagate the split test with the inheritance rule of §1 and to treat several prime columns at once. For four classes, all four triangles must also agree on their shared sides. Every spanning tree of the four classes must have order lcm $b$ by the same gcd argument as in §1.
