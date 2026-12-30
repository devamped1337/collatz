# L11447 — Prime-power strings and simultaneous edge orders

Research note V, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). The argument assumes the earlier reductions through U, including the cutoff in N §1. The archive includes notes N through U under `prior/`. The arithmetic has a separate checker. The proof has had neither external review nor proof-assistant verification.

## Result

For a hypothetical dependence with exactly ten nonzero terms, the reduced grid denominator $D$ must lie in one of the following finite lists, according to the drift.

| Branch | Stage U | Stage V | Removed | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 1,162,753 | **1,037,423** | 125,330 (10.8%) | 51,581,215,445,760 |
| Nonzero drift | 364,839 | **81,693** | 283,146 (77.6%) | 1,411,458,048,000 |

The main improvement is in the nonzero branch. At any chosen collection of orders, all pairs with those orders merge after the same reduction of the modulus. Their combined weight is bounded by the partitions possible at that smaller modulus. Taking this constraint over intervals of orders substantially reduces the apparent supply of cheap pairs.

The counts are of distinct integers within each branch. The branches can overlap. Passing the tests gives no witnessing grid, coefficients or binary tape. Ten-row independence, full rank and the Collatz conjecture remain unresolved here.

## 1. Assumptions from earlier stages

Use N §1's sufficiently large $n$, prime $p>3$, $R=\operatorname{ord}_p(8/9)>2n$ and the common binary tape with exponents $\binom{i-k}{2}+C_{i-k}-C_0$. Keep O §1's lifted relation with ten nonzero coefficients. The oriented grid has $0=a_0<\cdots<a_9<D/2$ and gcd one. Write $m=\gcd(D,R)$, $\ell=D/m$ and $\alpha^\ell=(8/9)^f\omega$ with $\omega$ primitive of order $m$.

Use rotation at $b=D$ in zero drift. In nonzero drift use valuation at **each** $b=\ell/c$ required by R §3 and U §1. The applicable $c$ are as follows.

* When $9\nmid m$, use $\gcd(\ell,2)$ if $3\nmid m$, and $\gcd(\ell,4)$ otherwise.
* When $4\nmid m$ or $\ell$ is odd, use $\gcd(\ell,3)$.
* When $m\equiv4\bmod 8$ and $\ell$ is even, use $2\gcd(\ell,3)$.

These arguments persist on divisors of the corresponding starting modulus. Set $B=D/b$. A step is proper if $B>1$. For the occupied residue classes modulo $b$ record the profile $P$ of pairs $(n_i,r_i)$ giving class size and coefficient rank over $\mathbb Q(\alpha^b)$. Put $j=|P|$, $S=\sum_i r_i$ and $d_{ik}=b/\gcd(b,i-k)$ for distinct residue representatives. Use the mean nullity lower bound $g$ of T §1. At $B=1$ the width forces ten singletons and we take $g=1$.

For $j\ge3$ the inherited necessary condition, counting both orientations, is

$$
1\le C\,\mathbb E F(x),\qquad F(x)=\sum_{i\ne k}x_i x_k/t_{ik}.
\tag{1}
$$

| Argument | $t_{ik}$ | $C$ | Probability vector |
|---|---|---|---|
| Rotation | $\varphi(Bd_{ik})/\varphi(B)$ | $S(S-g)/g$ | $\mathbb E x_i=r_i/S$ |
| Valuation | $d_{ik}$ | $S^2/(2g)$ | $x_i=r_i/S$ |

The product remaining at $b$ is $Z=\varphi(D)/\varphi(B)$ or $Z=b$, respectively. The one-group case has $b=1$. With two groups use T §3's ceiling on $Z$. Explicitly take the minimum of $\lfloor r_1r_2/g\rfloor$ and 52 in rotation with both ranks above one, 44 in either argument with both ranks one, and 40 otherwise.

## 2. What a pair or a triangle must remove

**Lemma.** Under (1) either there is a pair of price at most $C/2$, or there are three vertices with sorted side prices $u\le v\le w$ satisfying

$$
C/2<u\le C(j-1)/j,\qquad 2vw\le C(v+w).
\tag{2}
$$

**Proof.** Take a maximizer of $F$ on the closed probability simplex. Its value is at least $1/C$. For $W_{ik}=1/t_{ik}$ off the diagonal and $W_{ii}=0$, varying two positive coordinates shows that $(Wx)_i$ is constant on the positive support. Its weighted mean is $F$. Take a cheapest edge $ab$ on this support, of price $u$. The bound $F\le(1-\sum x_i^2)/u$ gives the upper bound on $u$. If $u>C/2$, then

$$
2/C\le 2F=\sum_k x_k(W_{ak}+W_{bk}).
$$

The two endpoints contribute values $1/u<2/C$ inside the average. Some third supported vertex has $W_{ak}+W_{bk}\ge2/C$. This proves (2). In particular $v\le C$, although $w$ need not be at most $C$.

**Prime increments.** Use the primes $q=2,3,5,7,11,13,17,19,23$ in this order. At a prime with $e=\nu_q(b)>0$ write a string of $e$ prices. Valuation uses $q$ throughout. Rotation uses $q-1$ for the first letter if $q\nmid B$ and $q$ otherwise, with every subsequent letter equal to $q$. A zero exponent gives the empty string. The product of all letters is $Z$. Even a letter of cost one occupies a position.

Passing to $b/L$ removes the first $\nu_q(L)$ letters in each column, leaving the correct strings for the next step since $B$ becomes $BL$. For an edge use $L=d_{ik}$. For a triangle take the lcm of its three orders. These choices force merging of the two or three vertices respectively.

At each prime the largest order exponent $e'$ on a triangle occurs at least twice. Indeed, the three signed differences sum to zero, so a unique smallest difference valuation below $\nu_q(b)$ is impossible. The exponents therefore have the form $(e',e',r)$ up to permutation, $0\le r\le e'$. At $q=2$ with $e'>0$ we have $r<e'$ since three odd numbers cannot sum to zero. The first $r$ letters occur on all sides. The remaining $e'-r$ occur on two sides. Every nonempty removed column contributes its full cost to at least one of the two cheaper sides, so this cost is at most $C$ in (2).

For enumeration let $A$ be the product common to all sides from the first parts, and $X\le Y\le Z'$ the products from the three types of two-side tails. The prices are $AXY,AXZ',AYZ'$. The test is

$$
C/2<AXY\le C(j-1)/j,\qquad 2AXYZ'\le C(X+Y).
$$

The generator sorts the tail products after each prime. The checker separately multiplies the three side prices and tries every placement of the shorter exponent. Only the upper bound on $u$ and the reciprocal-sum requirement are used to prune partial assignments. Both remain violated once they fail since all three sorted prices can only increase.

## 3. Admissible strings for each profile

Use Q's exponent boxes $(17,10,7,5,4,3,3,3,2)$ for rotation and $(16,9,6,4,3,2,2,2,1)$ for valuation moduli. These are closed under taking divisors. Write $\mathcal A(P)$ for a set containing all possible remaining strings at a proper step with profile $P$.

Process T's 500 profiles in order of increasing group count, rank sum and lexicographic order. Include all sets obtained by reducing a positive rank by one while keeping it positive, or by merging two entries and adding both coordinates. This inclusion is transitive. If $\Pi$ is a forced partition, the actual profile after reduction can have further mergers and rank losses. Its set is contained in $\mathcal A(P/\Pi)$ by T §2, because old bases continue to span over the larger field.

For the exact profile include the following possibilities.

1. For one or two groups admit strings with product at most the ceiling in §1. The product-one relaxation for one group can also admit a single free letter.
2. For $j\ge3$ choose a pair, remove a prefix tuple of product at most $C/2$ and require the residual strings in the set for the merged pair. Alternatively choose a triple, remove a prefix tuple admitted by (2) and the prime rules of §2, and require the residual in the merged triple's set.
3. In valuation apply the additional tests of §4 to these exact-profile possibilities. Keep all the inherited sets from smaller profiles regardless.

Allowing empty prefixes in the pair enumeration enlarges the set. In the proof every actual pair has order greater than one, so its child is proper even for a free letter. Concatenation must give a legal string in every column. In particular a nonempty removed prefix cannot be followed by another discounted first letter in the same column.

For $B=1$ compute a separate entry at ten singletons with $g=1$, using proper children and no inherited alternatives at this parent. A possible initial tuple must also leave an admissible proper tuple after removing any one available first letter, since this reduction may be made before applying (1). The ten-singleton proper profile contains every proper profile by the inclusion rule.

## 4. Simultaneous orders in valuation

In this branch the strings are determined by the integer $b$. Write

$$
W(P)=\sum_{i<k}r_ir_k,\qquad
M(d)=\sum_{i<k:\ d_{ik}=d}r_ir_k .
$$

The actual mass totals $W(P)$ and (1) is exactly $\sum_{d\mid b,\ d>1}M(d)/d\ge g$.

For every divisor $y$ of $b$ define a ceiling from already computed proper children,

$$
H_P(y)=\max_{\Pi\text{ nontrivial},\ y\in\mathcal A(P/\Pi)}
\bigl(W(P)-W(P/\Pi)\bigr),
\tag{3}
$$

with zero for an empty maximum. Here nontrivial means at least one block merges. The difference counts internal rank-pair mass using the original ranks. Subsequent rank loss affects admissibility, never the weights being counted.

**Simultaneous bound.** For any nonempty collection $E$ of orders dividing $b$, all greater than one, put $L=\operatorname{lcm}(E)$. Then

$$
\sum_{d\in E}M(d)\le H_P(b/L).
\tag{4}
$$

Every counted pair coincides modulo $b/L$. If there is any such pair, take the actual partition into residues there. It is nontrivial and admissible in (3) by §3. All counted pairs lie within its blocks. The reduction is proper. This proves the bound.

The generator evaluates (3) recursively. A first merger of entries $i,k$ adds $r_ir_k$ to the internal mass. Further mergers in the child add the remaining mass by telescoping. Admissibility of a further merged profile implies admissibility of the intermediate child. The checker enumerates whole partitions instead.

**Intervals.** Use orders through 100. Omit nondivisors and any single order with $H_P(b/d)=0$, which forces zero mass. Write $d_1<\cdots<d_s$ for those left. Set $U_0=0$ and

$$
U_i=\max\left(U_{i-1},
\min\left(W(P),\min_{0\le a<i}
\left[U_a+H_P\left(\frac b{\operatorname{lcm}(d_{a+1},\ldots,d_i)}\right)\right]\right)\right).
$$

For every split $a$, (4) bounds the last interval, and $U_a$ bounds the preceding mass inductively. Thus $U_i$ bounds the cumulative mass. The outer maximum is a harmless relaxation to keep the ceilings nondecreasing. Summation by parts gives the necessary test

$$
\sum_{i=1}^s\frac{U_i-U_{i-1}}{d_i}
+\frac{W(P)-U_s}{101}\ \ge\ g.
\tag{5}
$$

Indeed all omitted orders above 100 contribute at most $1/101$ per unit, and the coefficients of cumulative masses in summation by parts are nonnegative. The implementation uses a common integer denominator. It can stop early if even charging all remaining mass at the next price gives too little.

**Divisor consistency.** At a proper profile process integers $b$ in increasing order and require $b/q\in\mathcal A(P)$ for every prime $q\mid b$. The actual profile there is covered by the same set, because extra mergers and rank losses are allowed. This is an induction on $b$ inside the profile induction. At the unrestricted start check against the proper ten-singleton set instead.

**Example.** At ten proper singletons take $b=8{,}821{,}612{,}800$. Here $W=45$ and $g=2$. The first two potentially active orders are 6 and 8. Each permits mass one individually. Their lcm is 24, and $H_P(b/24)=1$, so at most one of these two orders can occur. Holding the child sets fixed and using only separate order ceilings gives $757144253/367567200>2$. The interval test gives $386907069083/222745723200<2$, excluding this profile at that modulus. This is an example at a valuation modulus, not an assertion about every factorization of the same number as a grid denominator.

## 5. Final filtering and checks

Retain every U test. In zero drift read the initial strings at $D$ with the first letter discounted at each occupied prime. In nonzero drift work inside each surviving factorization $D=m\ell$ and check every required $\ell/c$ there. Use the proper ten-singleton set if $mc>1$ and the unrestricted test otherwise. Accept $D$ if at least one factorization passes everything together. In particular two distinct factorizations cannot supply different parts of one certificate.

The two valuation entries for proper ten singletons and for the unrestricted start contain 30,540 and 33,556 possible moduli respectively. Their largest members are 5,881,075,200 and 11,762,150,400. These numbers concern $b$, whereas the opening table concerns $D$. Even some rotation products above U's scalar limits can occur in the string relaxation. Intersecting with U is essential.

The archive contains the programs, certificates, masks and a replay log. From its root use Python 3.10 or later with assertions enabled and only the standard library.

    python -B baseS.py
    python -B verifyT.py
    python -B verifyU.py
    python -B auditU.py
    python -B verifyV.py
    python -B exampleV.py

The first four commands retain the earlier arithmetic checks. The fifth checks coverage of the necessary cases in the V certificates and recounts both lists using U's factorization data. The last reproduces the example. The optional command below regenerates the V certificates and compares them and both masks byte for byte with the supplied files.

    python -B countV.py

The files zeroV.json and driftV.json each contain 501 root indices followed as a second array by the shared nodes of a decision diagram. Node zero means rejection and node one acceptance after nine columns. At each prime the outgoing index is the exponent in valuation. In rotation it is zero for an empty string, $2e-1$ for a discounted start and $2e$ otherwise. Missing entries mean rejection.

The checker tests 215,842 rotation prefix and child combinations, including the base cases. In valuation it checks 96,028 omitted cases by the interval inequality after the exponent and divisor tests, with the same modulus counted separately at different profiles. The containment checks establish that the certificates cover the necessary cases. Extra admitted strings would only weaken the result. The final masks use U's lexicographic exponent order with 23 varying fastest. To query or export them use

    python -B listV.py zero 51581215445760
    python -B listV.py drift 1411458048000
    python -B listV.py zero > zero.txt
    python -B listV.py drift > drift.txt

**Open step.** The interval calculation can still use different maximizing partitions for overlapping collections of orders. For a single residue grid the partitions for two divisors must refine the partition for their gcd, and their common refinement is precisely the partition for their lcm. Testing this consistency across incomparable divisors would constrain the remaining candidates further. The finite checks here do not certify the earlier mathematical reductions.
