# L11447 — A common merger for different orders

Research note W, 29 December 2026. Supplement to [the cutoff-two matrix problem at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This is a proposed argument using the earlier reductions through V. Notes N through V are included in the archive. Separate programs check the new finite exclusions. The mathematical argument awaits independent review and has no proof-assistant verification.

## Result

Assume a dependence with exactly ten nonzero terms under the hypotheses and sufficiently large cutoff in N §1. Then its reduced grid denominator $D$ must pass the following refined filters.

| Branch | Stage V | Stage W | Removed | Largest remaining $D$ |
|---|---:|---:|---:|---:|
| Zero drift | 1,037,423 | **976,792** | 60,631 (5.84%) | 40,367,907,740,160 |
| Nonzero drift | 81,693 | **54,072** | 27,621 (33.81%) | 62,270,208,000 |

The largest remaining nonzero-drift denominator fell from 1,411,458,048,000. The main change in this branch is to fix the identity of one cheapest pair of residue classes and use that very pair in every subsequent bound. In zero drift we use integrality of the nullity and a prescribed mean of a coordinate of the rotation inequality.

Each count is of distinct positive integers in that branch. The branches can overlap. None of the survivors is asserted to have a realizing grid, tape or dependence. Ten-row independence, full rank and the Collatz conjecture remain open here.

## 1. Common inputs and induction

Use N §1's prime $p>3$, $R=\operatorname{ord}_p(8/9)>2n$, and the common tape with binary increments and exponents $\binom{i-k}{2}+C_{i-k}-C_0$. Keep O §1's fixed lifted relation with ten nonzero coefficients, oriented grid $0=a_0<\cdots<a_9<D/2$ of gcd one, $m=\gcd(D,R)$ and $\ell=D/m$. As in V, $\alpha^\ell=(8/9)^f\omega$ with $\omega$ primitive of order $m$.

For $b\mid D$ write $B=D/b$. A step is proper if $B>1$. The $j$ occupied classes modulo $b$ have sizes $n_i$ and coefficient ranks $r_i$ over $\mathbb Q(\alpha^b)$. Let $P$ be their profile, $S=\sum r_i$, and $g$ the lower bound on mean nullity from T §1. Use $g=1$ and ten singletons at $B=1$. With residue representatives as labels, put $d_{ik}=b/\gcd(b,i-k)$ for distinct classes.

Use all 500 proper profiles in T's order and a separate unrestricted entry. Start from V's sets. In valuation an entry is a set of moduli. In rotation it is a set of tuples of prime-power strings as defined in V §2. At each proper profile include all the new sets for smaller profiles obtained by decreasing a rank while keeping it positive or by merging entries with addition of both coordinates. These inclusions are transitive.

Write $P/\Pi$ for a profile merged along a partition $\Pi$ of the vertices, and $P/e$ for one pair merger. At a reduced modulus the field grows and old bases still span. Thus a forced partition gives an upper profile $P/\Pi$, even if additional mergers or rank losses occur. This use of T §2 always concerns the same original coefficients. The unrestricted entry uses proper children but has no inherited alternatives at the parent.

For exact profiles with at most two groups retain V. For larger profiles intersect V with the union of the inherited alternatives and the exact-profile tests below. This preserves every actual case by induction. The valuation test also uses increasing order of $b$ within each profile.

## 2. Nonzero drift and a fixed cheapest pair

Use valuation at every modulus $\ell/c$ in V §1 and its divisors. Write $\mathcal A(P)$ for the refined proper valuation entry, and define

$$
W(P)=\sum_{i<k}r_i r_k,\qquad
H_P(y)=\max_{\Pi\ \mathrm{nontrivial},\ y\in\mathcal A(P/\Pi)}
\bigl(W(P)-W(P/\Pi)\bigr).
$$

The empty maximum is zero. A nontrivial partition merges at least one pair. The difference counts the mass of pairs internal to its blocks using the original ranks. For computation one can enumerate partitions, or take the maximum of $r_i r_k+H_{P/e}(y)$ over pairs $e=ik$ with $y\in\mathcal A(P/e)$, using zero if there is no such pair. These agree by telescoping the added masses along a sequence of mergers and using the inclusions in §1.

The inherited necessary inequality is

$$
\sum_{i<k}\frac{r_i r_k}{d_{ik}}\ge g. \tag{1}
$$

For an order collection $E$ let $L$ be its lcm and $x=b/L$. All pairs with order in $E$ coincide modulo $x$. By V §4 their total mass is at most $H_P(x)$. Orders in a collection need not be consecutive.

**Fixed-pair lemma.** Suppose $e=ik$ is a cheapest pair, with order $u$, mass $w=r_i r_k$, and $z=b/u$. Necessarily

$$
2\le u\le\lfloor W(P)/g\rfloor,\qquad u\mid b,\qquad z\in\mathcal A(P/e).
$$

The first upper bound follows from (1). Remove only this one labelled pair from the sum, keeping any other pairs of the same order. For any nonempty collection $E$ of remaining orders the mass of the remaining pairs it covers is at most

$$
J_e(x)=\min\{H_P(x),\,H_{P/e}(\gcd(x,z))\}. \tag{2}
$$

**Proof.** The first bound follows by ignoring $e$. For the second, reduce modulo $\gcd(x,z)=b/\operatorname{lcm}(L,u)$. The chosen endpoints coincide, as do all pairs counted by $E$. If any remaining pair is counted, the actual partition makes a nontrivial further merger after $e$. Its merged profile is admissible at this common modulus by §1. If the full partition is $\Pi$, its internal mass less the specified pair is exactly

$$
W(P)-W(P/\Pi)-w=W(P/e)-W(P/\Pi).
$$

This bounds the mass being counted and proves (2). If no remaining pair is counted, the result follows from nonnegativity. In particular (2) remains valid when $u\in E$. No new relation with altered coefficients is required.

## 3. Using nonconsecutive collections together

Retain V's interval inequality through order 100, now with the refined children. Apply a second calculation with capacity $H_P$ and then require that at least one admissible cheapest pair and order pass the same calculation with capacity $J_e$. Tests of identical pair types can be shared. In the first calculation set $T=W(P)$ and start at 2. For a fixed pair set $T=W(P)-w$ and start at $u$. The remaining target is then $g-w/u$.

For the current capacity $J$ process orders in increasing order through 100. Ignore nondivisors of $b$ and orders of zero individual capacity. Keep a list of disjoint collections of the processed orders. Each collection is represented by $x=b/\operatorname{lcm}(E)$. On adding a new order $d$, begin with $x=b/d$. For each old collection $y$ the saving obtained by joining it to the new one is

$$
J(x)+J(y)-J(\gcd(x,y)).
$$

Choose the largest strictly positive saving, taking the first in list order on ties. Remove that old collection, replace $x$ by the gcd, and repeat. Append the result when no saving remains. Collections keep their relative order until removed. This greedy choice only selects upper bounds. Its optimality is unnecessary.

After price $d$ let $U_d$ be the smaller of $T$ and the sum of the capacities of the current collections. The actual cumulative mass through $d$ is at most $U_d$ by (2) or the unconditional bound. Use zero before the start price $s$ and retain the previous ceiling at skipped prices. For the remaining sum use

$$
\frac{T}{101}+\sum_{d=s}^{100}U_d\left(\frac1d-\frac1{d+1}\right).
\tag{3}
$$

This follows by summation by parts with all larger orders charged at $1/101$. Every coefficient of a cumulative ceiling is nonnegative. Even if regrouping makes a ceiling decrease, (3) remains valid. Equivalently charge the increments of $U_d$ at $1/d$ and the unassigned mass at $1/101$. The same argument permits early rejection by charging everything left at the next possible price. Early acceptance is a relaxation.

As in V, check each $b/q$ for primes $q\mid b$ against the same proper profile set, or against the proper ten-singleton set at an unrestricted start. This uses the induction on smaller moduli from §1.

### A case where the pair matters

Take the proper ten-singleton profile at $b=283{,}866$. It has $W=45$ and $g=2$. It passes the prime reductions, the interval check and the unconditional collection check. The last gives $872019/434401>2$. The admissible cheapest orders and the resulting **total** upper bounds, including the specified pair and rounded upward to six decimals, are

| Cheapest order | Upper bound |
|---:|---:|
| 3 | 1.953136 |
| 6 | 1.831033 |
| 11 | 1.552861 |
| 17 | 1.234679 |
| 22 | 1.054895 |

All five possibilities contradict (1). This excludes the specified profile at that valuation modulus. The example alone makes no conclusion about all factorizations of the integer as a grid denominator.

## 4. Zero drift and integer nullity

Use rotation at $b=D$ and its divisors. For $j\ge3$ write $t_{ik}=\varphi(Bd_{ik})/\varphi(B)$ and $F(x)=\sum_{i\ne k}x_i x_k/t_{ik}$. In R §2's balanced projection argument the lower bound on the ordered cross sum at an individual time is

$$
\frac{S^2}{S-\nu}-S=S\frac{\nu}{S-\nu},
$$

where $\nu$ is the nullity and $0\le\nu\le S-1$. The mean upper bound in the balancing limit is $S^2\mathbb E F(x)$, with $\mathbb E x_i=r_i/S$ as in T §1.

Put $h=\lfloor g\rfloor$, $\theta=g-h$. For $f(t)=t/(S-t)$ the linear interpolation between successive integer values is increasing and convex since its successive slopes increase. It agrees with $f$ at every possible integer nullity. Jensen's inequality on that interpolation, and $\mathbb E\nu\ge g$, give

$$
\mathbb E F(x)\ge\frac{(1-\theta)f(h)+\theta f(h+1)}S=\frac1{C_*}.
\tag{4}
$$

At integer $g$ use only $f(g)$. For example at $S=9$ and $g=3/2$ the previous constant was 45. Now $C_*=1008/23$, so the cheap-pair threshold in V §2 drops from 22 to 21. The triangle alternative must still be tested. At $S=3$ and $g=1/9$ the constant drops from 78 to 54.

Use the unchanged prime strings of V §2. In the ordinary test use $C_*$ for the pair-or-triangle lemma. In particular a pair must cost at most $C_*/2$, or a triangle must have sorted prices $u\le v\le w$ with

$$
C_*/2<u\le C_*(j-1)/j,\qquad 2vw\le C_*(v+w).
$$

Prefixes consume the actual initial letters at each prime and the remainder must belong to the corresponding W child. For a triangle, at each prime its largest exponent occurs on at least two sides, and for 2 a positive largest exponent cannot occur on all three. This is V's signed-difference condition.

## 5. A second rotation test at nine groups

There is one distinguished group of size two. Give it multiplier $a_i=3/2$ and the eight others multiplier one. Write $r$ for the distinguished rank. For each probability vector $x$ put $A=\sum a_i x_i$ and $y_i=a_i x_i/A$. With adjusted prices $t'_{ik}=a_i a_k t_{ik}$, let $F'$ denote the same ordered form with those prices. Then

$$
F(x)=A^2 F'(y),\qquad
\mathbb E A^2\le\mathbb E\sum_i a_i^2x_i=1+\frac{5r}{4S}.
$$

The inequality is the weighted mean-square bound. Combining with (4) gives

$$
\max_y F'(y)\ge 1/C',\qquad
C'=C_*\left(1+\frac{5r}{4S}\right).
$$

V §2's proof on the simplex applies to any positive symmetric prices. Run the pair-or-triangle test again using these adjusted prices and $C'$. An incident pair now needs unscaled price at most $C'/3$ in the pair alternative, and an ordinary pair at most $C'/2$. For a triangle containing the distinguished vertex, multiply the two incident prices by three and the third by two and compare with $2C'$. This clears the scale denominator. The prime strings consumed are still the original ones. The two tests need not use identical witnesses.

The ordinary and adjusted tests are intersected for the exact profile before adjoining inherited cases. This distinction matters when the specified ranks are upper bounds. The checker finds 288 strict set reductions in 501 rotation entries. These include improvements propagated from children.

## 6. Arithmetic and reproduction

Keep all previous conditions. In particular, at zero drift use the unrestricted root and the proper test after any available first letter. In nonzero drift test each surviving factorization $D=m\ell$ separately at every required $b=\ell/c$ of V §1. Use a proper start if $mc>1$, otherwise the unrestricted test with the additional first-letter checks. One factorization must satisfy all the tests together. The two resulting masks are checked to be subsets of V's masks.

The valuation checker classified omissions from V in this order, counting a modulus separately at every profile where it was removed.

| First sufficient reason | Profile and modulus cases |
|---|---:|
| Missing prime reduction | 127,535 |
| Interval test with W children | 45,793 |
| Nonconsecutive collections | 19,542 |
| Specifying the cheapest pair | 16,827 |
| **Total** | **209,697** |

The proper ten-singleton valuation entry contains 17,895 moduli with maximum 259,459,200. The unrestricted entry contains 20,759 with maximum 518,918,400. These are moduli $b$. The opening table instead counts grid denominators $D$.

Use Python 3.10 or later with assertions enabled. The following commands reproduce the W log with only the standard library.

    python -B exampleW.py
    python -B checkMassW.py
    python -B checkRotationW.py
    python -B recountW.py

The valuation checker builds capacities by single mergers instead of enumerating whole partitions, and combines orders by lcm instead of reducing moduli by gcd. The rotation checker takes the difference between the V and W decision diagrams and checks the inadmissibility of omitted tuples by matching prefixes and suffixes. It uses V's separate literal-side enumeration for ordinary triangles. The recount reads the U factorization data and checks both W masks byte for byte with direct membership tests. The original V programs and log are included to replay the assumptions about the earlier tables.

Optional forward regeneration and lookup commands follow. The first two compare the supplied diagrams and masks to regenerated versions.

    python -B countW.py
    python -B tiltW.py
    python -B listW.py zero 40367907740160
    python -B listW.py drift 62270208000
    python -B listW.py zero > zero.txt
    python -B listW.py drift > drift.txt

The W diagrams and masks retain V's encoding. The finite checks concern these tables and the arithmetic conditional on the mathematical reductions. They do not establish the reductions themselves.

**Remaining issue.** The cheapest pair is now common to the valuation bounds, but different collections may still choose incompatible later partitions. Fixing a second pair would distinguish a shared endpoint from disjoint endpoints. A shared endpoint would also force a third side with the prime-exponent pattern in V §2. Both restrictions could be used before bounding the remaining mass.
