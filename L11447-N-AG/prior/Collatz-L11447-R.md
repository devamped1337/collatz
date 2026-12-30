# L11447 — Joint prime restrictions on ten rows

Research note R, 29 December 2026. A supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This is a proposed argument conditional on the previous stages through Q. The finite arithmetic is reproducible. There has been no external review or proof-assistant verification of the argument.

## Result at the cutoff of N §1

For a hypothetical dependence with exactly ten nonzero terms, let $D$ be the denominator of the reduced grid and $\ell=D/\gcd(D,R)$. The following are counts of **distinct integers** passing the stated necessary conditions, separately for each branch.

| Branch | Q | After the degree and valuation filters of R | After the integer weights of R | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 2,787,004 | 1,662,389 | **1,510,438** | 319,825,938,432,000 |
| Nonzero drift | 1,526,664 | 736,817 | **634,945** | 105,826,781,491,200 |

Every denominator counted in the last stage still needs a compatible choice of indices, drift, order and tape. The two lists can overlap. Their sizes are upper bounds on the possibilities and should not be added. Ten-row independence, full rank and the Collatz conjecture remain open in this work.

Two simple consequences illustrate what the new restrictions do. In zero drift,

$$
v_{13}(D)+v_{17}(D)+v_{19}(D)+v_{23}(D)\le 9.
$$

In nonzero drift,

$$
\sum_{p\ge5,\ p\ {\rm prime}}v_p(\ell)\le12,
$$

and 11 suffices if $m=\gcd(D,R)>1$ or $\gcd(\ell,6)>1$. Thus a collection of powers can be too large even when each individual exponent passes Q.

The proof uses the rank on a complete progression of times, followed by a count of what can be removed when residue classes of the same ten indices merge. A local calculation brings nearly the entire nonzero-drift denominator into the valuation argument, including cases where both 2 and 3 divide it.

## 1. Common setting

Use precisely the hypotheses, constants and sufficient lower bound on $n$ of N §1. The original prime is $p>3$, $q=8/9$ modulo $p$, $R=\operatorname{ord}_p(q)>2n$, and the entries are $q$ to the exponent $\binom{i-k}{2}+C_{i-k}-C_0$ on the common tape with binary increments, for $1\le i\le n$ and $2\le k\le2n$. We use O §1's lifted interval of length $\lfloor M/D\rfloor D J_0$. The ten oriented indices have gcd one and satisfy $0=a_0<\cdots<a_9=A<D/2$. From now on $q$ is rational. As in N–Q,

$$
\alpha^\ell=q^f\omega,\qquad F=\mathbb Q(\alpha),\qquad
\omega\text{ primitive of order }m,\qquad \gcd(f,\ell)=1.
$$

Zero drift has $\ell=1$, $f=0$, and $\alpha$ primitive of order $D$. In nonzero drift use the lists of $m$ in N §1. The exception means $m\equiv4\bmod8$ and $\ell$ even. Put $e=2$ there and $e=1$ otherwise.

For $b\mid D$ put $B=D/b$, $K=\mathbb Q(\alpha^b)$, group the indices modulo $b$ and write $j$ for the number of occupied residues. The groups have sizes $n_u$, dimensions $R_u$ of the spans of their lifted coefficients over $K$, and losses $k_u=n_u-R_u$. Write $S=\sum R_u$. Since the indices start at zero and have gcd one, $j=1$ implies $b=1$.

Take a basis $c_{uh}$ for each coefficient span. Let $\nu(\tau)$ be the nullity over $K$ of the list $(\alpha^{u\tau}c_{uh})_{u,h}$ and $\bar\nu$ its mean over $\tau\bmod b$. As in Q §1, on times $t\equiv\tau\bmod b$ the relation gives vectors in this kernel. Divide the group entries by $\alpha^{u\tau}$ to put them in $K$, then apply each group's coefficient coordinate matrix of rank $R_u$. The concatenated projected rank is at most $\nu(\tau)$.

We call $B>1$ a proper step. For $j\ge3$ use the following lower bound $g$ on $\bar\nu$.

* Always use $1/w$, where $w$ is the least allowance in N §2. For loss $0,1$ the allowances are $1,3/2$. For loss 2 use $9,5,4$ at sizes $3,4,\ge5$. For losses 3 and 4 use $1584,26812359$. Larger losses can be ignored.
* At a proper step also use $2-\sum k_u$. With a zero loss and maximum loss one, also use $3/2$. Take the largest applicable lower bound.

These are the two-rate and rank-one arguments of Q §4. To clarify their scope, they require only $B>1$, independent of whether $b$ is a prime power. There are at least two rates modulo $B$ by the gcd condition and the interval covers full periods. Two different rates give independent rows at a unit rotation. For the second bound choose a recoverable row and another row of different rate. That other row is recoverable or occurs in a recoverable fixed combination of two rows because its group has loss one and no zero coefficient column. Projected rank one requires the two terms in that combination to be collinear throughout the progression. Indeed three distinct rates are excluded by the cosine argument of P §4. In the two-rate case remove the repeated rotation and use that a cone of angle less than $\pi$ cannot cover a nontrivial regular polygon. If the combination is zero the collinearity is immediate. Across the interval the phase ratio has order at least three by strict width, so collinearity occupies at most half of all times. The recoverable row ensures positive rank everywhere.

## 2. Two inequalities on the same residue classes

Write $d_{uv}=b/\gcd(b,u-v)$. We use the following costs $Z$ for the current modulus and $t_{uv}$ for passing to $b/d_{uv}$. For the rotation argument put $H(x)=[\mathbb Q(\alpha^{D/x}):\mathbb Q]$.

| Argument | Allowed moduli | $Z$ | $t_{uv}$ |
|---|---|---|---|
| Rotation, zero drift | $b\mid D$ | $\varphi(D)/\varphi(B)$ | $\varphi(Bd_{uv})/\varphi(B)$ |
| Rotation, nonzero drift | $b\mid\ell$ | $H(D)/H(B)$ | $H(Bd_{uv})/H(B)$ |
| Valuation, nonzero drift | Divisors supplied by §3 | $b$ | $d_{uv}$ |

For the second row the rotation description of O §§2,5 gives full lifts or every second lift. If there are every second lifts then the cost of passing to $b/d$ is $d/\gcd(2,d)$, and otherwise it is $d$. In particular at $b=\ell$ the initial degree is $\ell/e$.

For $j\ge3$ we will have

$$
\max_{x_u\ge0,\ \sum x_u=1}
\sum_{u\ne v}\frac{x_u x_v}{t_{uv}}\ \ge\ \frac1C . \tag{R1}
$$

### Rotation

Use the embeddings over $K$ and simultaneous diagonal balancing of N §3, with unit weights on the group projections. At a given $\tau$ the concatenation of the modulated orthonormal bases has rank $S-\nu(\tau)$ by separability and invertible changes within each group. Its Gram matrix has trace $S$. Subtracting the diagonal blocks from the squared Frobenius bound gives an ordered cross sum of at least

$$
S^2/(S-\nu(\tau))-S.
$$

Convexity therefore gives a mean of at least $Sg/(S-g)$. For clarity, the upper bound uses the diagonal entries $l_{ui}$ of the balanced projections. For the pair $u,v$ only pairs of embedding coordinates agreeing on the intermediate field of degree $t_{uv}$ survive the modulation average. The fibres have size $Z/t_{uv}$. Cauchy–Schwarz on projection entries and the arithmetic-geometric mean bound the contribution by $(Z/t_{uv})\sum_i l_{ui}l_{vi}$. The sums $\sum_u l_{ui}$ approach $S/Z$ at every coordinate. Normalizing separately at each coordinate gives an upper bound of $S^2$ times the maximum in (R1). Thus $C=S(S-g)/g$ suffices.

### Valuation

Suppose the value of $\alpha$ modulo the value group of $K^\times$ has order $b$. Then $1,\alpha,\ldots,\alpha^{b-1}$ have distinct value classes and give a basis of $F/K$. Within each group choose a basis with distinct value classes by taking a least-value coordinate as pivot and recursing where that coordinate vanishes. On multiplying the basis by $\alpha^{u\tau}$, two vectors from different groups coincide in class for at most one residue modulo $d_{uv}$. One representative per occupied class is independent. A class of size $s$ costs at most $s-1\le\binom{s}{2}$ dimensions. Consequently

$$
g\le\bar\nu\le\sum_{u<v}R_uR_v/d_{uv}.
$$

Taking $x_u=R_u/S$ gives (R1) with $C=S^2/(2g)$.

### Constants

Maximizing these expressions over rank choices at proper steps gives the following table. The code tests 567 patterns up to the initial sorting of sizes.

| $j$ | Rotation | Valuation |
|---|---:|---:|
| 3 | 78 | 81/2 |
| 4 through 8 | 56 | 32 |
| 9 | 45 | 27 |
| 10 | 40 | 25 |

At $B=1$ use 90 and 50 by the original density bounds. At $j=2$ use O's ceilings 80 in zero drift and 44 in nonzero drift. The valuation case has degree $b$ and $b\mid\ell$, so the latter ceiling applies there as well.

## 3. Starting the valuation argument at a larger modulus

Assume nonzero drift. Each line below whose condition holds supplies a starting modulus $b_0=\ell/c$. Use **all** available lines. Their costs are bounds on the same $\ell$.

| Place | Condition | $c$ |
|---|---|---|
| 3 | $9\nmid m$ | $\gcd(\ell,2)$ if $3\nmid m$, otherwise $\gcd(\ell,4)$ |
| 2 | $4\nmid m$ or $\ell$ odd | $\gcd(\ell,3)$ |
| 2 | $m\equiv4\bmod8$ and $\ell$ even | $2\gcd(\ell,3)$ |

These cover the N lists. In particular $m=36$ with even $\ell$ uses the last line.

**Proof.** Work locally at the indicated rational prime $r$ with $v(r)=1$. Put $U=\mathbb Q_r^{\rm nr}(\omega)$ inside an algebraic closure, using the maximal unramified extension. Its value group is $(1/E)\mathbb Z$, where $E=\varphi(r^{v_r(m)})$ by the cyclotomic ramification calculation, with $\varphi(1)=1$. For an exponent $s$ prime to $r$, any element of $U$ whose normalized value $Ev$ is divisible by $s$ has all its $s$-th roots in $U$. After stripping the uniformizer power this follows from simple-root lifting over the algebraically closed residue field.

The order of $v(\alpha)$ modulo this value group is $\ell/\gcd(\ell,E\,|v(q)|)$ since $f$ is prime to $\ell$. At three $|v(q)|=2$ and $E=1$ or $2$ in the first line. At two $|v(q)|=3$ and $E$ is a power of two, equal to one if $4\nmid m$. Thus in the first two lines the gcd is $c$ and prime to the place. Taking a $c$-th root of $q^f\omega$ shows $\alpha^{b_0}\in U$.

In the last line $E=2$ and the gcd is again $c$. Here one cannot apply simple-root lifting to the square root. Instead $\omega$ is the product of a primitive fourth root and an odd-order root. The latter has a square root of odd order. As $f$ is odd, $q^f$ is twice a rational square. The identities $(1\pm\mathrm i)^2=\pm2\mathrm i$ show $\alpha^{\ell/2}\in U$. If $3\mid\ell$, the normalized valuation of this element is $3f$, so its cube roots also belong to $U$. This proves the assertion for $b_0$.

Now $K_0=\mathbb Q(\alpha^{b_0})\subset U$. The order modulo the value group of $K_0$ is at least $b_0$ by inclusion and at most $b_0$ by taking the power. For every $b\mid b_0$, the extension from $K_0$ to $\mathbb Q(\alpha^b)$ has degree at most $b_0/b$. The index of their value groups cannot exceed that degree, by independence of elements with distinct value classes. Thus the order over the new field is exactly $b$. This is the inheritance needed in every subsequent merger.

## 4. Bounding products and sums of prime contributions

For $2\le k\le j$ let $t_k$ be the smallest threshold for which the edges of cost at most that threshold contain a $k$-clique. The argument of O §5 gives

$$
1/C\le\sum_{k=2}^j\frac{1}{k(k-1)t_k}. \tag{R2}
$$

Indeed the ordered pair mass on a graph of clique number $a$ is at most $1-1/a$. Move mass between two nonadjacent occupied vertices to whichever has greater weighted neighbor sum until the support is a clique, then apply Cauchy–Schwarz. Integrate that bound for the graphs of reciprocal edge cost at least a variable threshold. The successive increments of $1-1/a$ are $1/(k(k-1))$.

Choose the clique for $t_k$ and let $L$ be the lcm of its edge orders $d_{uv}$. Replacing $b$ by $b/L$ merges at least $k$ vertices into one, leaving at most $j-k+1$ groups. Every prime-power increment in $L$ occurs on at least $k-1$ edges. Indeed the largest exponent of that prime in the edge orders occurs on all cross edges of a nontrivial partition, obtained by reducing the vertices modulo the first power of that prime distinguishing them. There are at least $k-1$ such edges. This argument counts increments of the actual lcm, even when the same factor occurs in several orders.

### Product bound

The quotient $Z(b)/Z(b/L)$ is a product of factors at least one, one per increment. In zero drift the first factor at a prime $p$ is $p-1$ if $p\nmid B$, and subsequent factors are $p$. In the second row of §2 the factors are the primes themselves except for the possible first free factor of two described there. In the valuation case they are just the primes. Thus

$$
(Z(b)/Z(b/L))^{k-1}\le\prod_{u<v\text{ in clique}}t_{uv}\le t_k^{\binom k2}.
$$

Let $A_i$ be the established upper bound with at most $i$ groups at a proper step. If the current $Z$ exceeds $z$, the threshold $t_k$ is at least the least positive integer $h$ with $h^k A_{j-k+1}^2>z^2$. Substitute these lower bounds in (R2). If the sum times $C$ is strictly below one, $z$ is an upper bound. Start with $A_1=1$ and the two-group ceilings. Use nondecreasing bounds. Every strict merger has $B_{\rm new}>1$, so the proper bounds apply to children even if $B=1$ at the parent. For the unrestricted starting step use 90 or 50 as appropriate and take the maximum over all possible group counts.

| $j$ at a proper step | Zero rotation | Nonzero rotation | Valuation |
|---|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 80 | 44 | 44 |
| 3 | 3,280 | 1,848 | 924 |
| 4 | 98,400 | 57,288 | 16,632 |
| 5 | 3,148,800 | 1,820,350 | 299,376 |
| 6 | 100,761,600 | 58,251,200 | 5,688,144 |
| 7 | 3,224,371,200 | 1,864,038,400 | 108,074,736 |
| 8 | 103,179,878,400 | 59,649,228,800 | 2,053,419,984 |
| 9 | 2,579,496,960,000 | 1,491,230,720,000 | 32,854,719,744 |
| 10 | 59,328,430,080,000 | 34,298,306,560,000 | 492,820,796,160 |
| **Unrestricted start** | **141,872,332,800,000** | **82,017,689,600,000** | **1,051,351,031,808** |

### Integer weights

Use this additional test for zero rotation and for valuation. Assign each possible factor $p$ or $p-1$ a nonnegative integer weight, with weight zero for 1. The score is the sum of the weights of the remaining factors of $Z$ in the increment description above. In particular a first factor $p-1$ is treated as one number, without factoring it again. The weight is independent of the order in which the different primes are processed.

Let $P(s)$ be the minimum product of factors with total weight at least $s$, allowing unlimited repetitions from the corresponding list. This relaxation can only decrease the minimum. Use $P(s)=1$ for $s\le0$, and otherwise take the minimum of $aP(s-w(a))$ over factors $a$ of positive weight. The two-group score bound is the greatest $s$ with $P(s)$ at most the two-group degree ceiling.

Use $A_i$ now for the score bounds, starting at $A_1=0$. If the current score exceeds $z$, the merger must remove at least $z+1-A_{j-k+1}$ units of weight. Every removed increment occurs on at least $k-1$ edges. Thus some edge in the clique has score at least $\lceil2(z+1-A_{j-k+1})/k\rceil$. Its product bounds the threshold from below, giving

$$
t_k\ \ge\ P\!\left(\left\lceil\frac{2(z+1-A_{j-k+1})}{k}\right\rceil\right).
$$

Use (R2) as before. The 41 rows in zeroR.json and 58 rows in driftR.json are explicit choices of weights, selected for their exclusions. No optimality is needed or claimed. Their columns, in order, are

    zero     2 3 4 5 6 7 10 11 12 13 16 17 18 19 22 23
    drift    2 3 5 7 11 13 17 19 23

For example, assigning one to factors at least 12 in the first list and zero elsewhere gives unrestricted bound 9. Exactly the primes 13, 17, 19, 23 contribute, including their first increments. Assigning one to factors at least 5 in the second list gives unrestricted bound 12 and proper bound 11. The $c$ in §3 have no prime factors above three. A proper start is available if $m>1$ or, for $m=1$, if $\ell$ is divisible by either two or three. This proves the two examples in the opening section.

## 5. Exact scope of the counts

Begin with the Q exponent boxes, prime support and filters of Q §6. In particular exclude ordinary prime powers, retain the exceptional possibility at two, use $\ell\ge26$ in nonzero drift, and impose O's ceiling 19,071,758,607,776 on the part of $\ell$ coprime to six. For each branch apply the following additional tests.

1. Apply the corresponding rotation product bound at $b=D$ for zero drift or $b=\ell$ for nonzero drift. The starting cost is $\varphi(D)$ or $\ell/e$. Use the proper bound if $m>1$ in nonzero drift. When $B=1$, also apply the proper ten-group bound after removing any single initial prime increment. Equivalently, divide the starting cost by the least available first factor and compare with the proper bound.
2. In nonzero drift apply the valuation product bound separately to every $b_0$ from §3, using the proper bound when $mc>1$ and the unrestricted bound otherwise.
3. Apply each score bound to $D$ in zero drift and to each $b_0$ in nonzero drift. Use the proper limit at proper starts. At unrestricted starts also require the score after removing any single first increment to fit the proper ten-group bound. This amounts to subtracting the smallest available first weight.

In step 1 the old Q rotation degree ceilings are already implied by the sharper ones. Step 2 uses just the displayed product bound at each starting modulus. All admissible $m$ are tried before rejecting a nonzero-drift $D$. An integer surviving for several choices is counted once. The finite filters omit many further conditions, including the actual existence of the common tape. The largest remaining values refer to these filters alone.

## 6. Reproduction and limits

Extract the archive. Use Python 3.10 or later with assertions enabled and no external packages.

    python -B costR.py
    python -B auditR.py

The second command runs the counting implementation as well. For the counts alone run `python -B countR.py`. The archive includes checkN.py and countQ.py for earlier helper definitions. The two commands above generate replayR.log on standard output when run in that order.

The first calculation splits the primes after seven, uses sorted thresholds and bit masks, and decomposes each prospective $D$ by possible $m$. The audit splits after five and packs the score inequalities into separate integer fields. It generates nonzero-drift candidates forward from $\ell$ and $m$. It compares the **sets** of integers, including every individual membership decision. It also checks the rank patterns by compositions, the product thresholds by integer powers and the score certificates by minimizing at exact weight followed by suffix minima. The two computations share the proposed mathematical inequalities and weight lists. They do not provide a formal verification of the proof or of the earlier stages.

The next open restriction is compatibility between the actual partitions. The current bounds let different cliques realize their cheapest possible mergers separately. A single grid would have to realize the relevant residue data on the same ten labeled indices at every modulus.
