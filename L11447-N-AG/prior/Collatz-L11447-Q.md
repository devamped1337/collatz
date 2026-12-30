# L11447 — Repeated prime factors in a ten-row dependence

Research note Q, 29 December 2026. Supplement to [the cutoff-two matrix problem](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). The proof below is proposed, conditional on the preceding work through P. The arithmetic has local replays. The mathematical argument has had neither external review nor proof-assistant verification.

## Result

At the large cutoff in N §1 suppose there is a dependence with exactly ten nonzero terms. Write $D$ for its grid denominator, $m=\gcd(D,R)$ and $\ell=D/m$. P restricts the prime divisors of $D$ to the nine primes below. I obtain the following **upper bounds on the exponents**.

| Prime $r$ | Zero drift $v_r(D)$ | Nonzero drift $v_r(\ell)$ | Nonzero drift $v_r(D)$ |
|---:|---:|---:|---:|
| 2 | 17 | 16 | 20 |
| 3 | 10 | 9 | 11 |
| 5 | 7 | 6 | 7 |
| 7 | 5 | 4 | 5 |
| 11 | 4 | 3 | 3 |
| 13 | 3 | 2 | 2 |
| 17 | 3 | 2 | 2 |
| 19 | 3 | 2 | 2 |
| 23 | 2 | 1 | 1 |

In particular $23^3$ cannot divide $D$ in either branch, and $23^2$ cannot divide it in nonzero drift. Also an **ordinary orbit** cannot have $D$ a prime power. A pure power of two in the exceptional orbit remains a possibility.

The coarse filters in §6 leave **2,787,004** distinct denominators in zero drift and **1,526,664** in nonzero drift. These are separate upper bounds. They count neither grids nor relations. The two lists can overlap. No existence claim follows. Ten-row independence, full rank and Collatz remain open in this work.

## 1. Setup and what is being averaged

Use N §1 in full, including its sufficient cutoff on $n$. Thus $p>3$ is prime, $q=8/9$ modulo $p$, $R=\operatorname{ord}_p(q)>2n$, and the entries are $q$ to the exponent $\binom{i-k}{2}+C_{i-k}-C_0$, for $1\le i\le n$ and $2\le k\le2n$ on a single tape with binary increments. We use the grid and the characteristic-zero lift on the interval of O §1, of length $T=\lfloor M/D\rfloor D J_0$. This length covers a projective return and is divisible by $D$ and the window lengths used below.

After orientation the distinct indices run from $a_0=0$ to $a_9=A<D/2$ and have gcd one. We have $2fA\le\ell$, $\gcd(f,\ell)=1$ and

$$
\alpha^\ell=q^f\omega,\qquad F=\mathbb Q(\alpha),
$$

where $q$ now means the rational number and $\omega$ is primitive of order $m$. At zero drift $\ell=1$, $f=0$ and $\alpha$ is primitive of order $D$. In nonzero drift the lists of $m$ are given by N §1. The exception is $m\equiv4\bmod8$ with $\ell$ even, in nonzero drift only.

Fix the lifted relation with all ten coefficients $c_i\ne0$ in $F$ on $0\le t<T$. Its row entries are $\alpha^{a_i t}q^{C_i(t)}$. At an available unit rotation $s$, the direction of each entry is $\exp(2\pi\mathrm i s a_i t/D)$ and the amplitude is positive. On the return of length divisible by $D$ we may use O's periodic normalization. All unit rotations are available in the ordinary case.

Let $b=r^k$ divide $D$, $k\ge1$. Put $K=\mathbb Q(\alpha^b)$. Group the indices by $u=a_i\bmod b$ using representatives in $[0,b)$. There are $j\ge2$ occupied groups by the gcd condition. Let $n_u$ be their sizes, $R_u$ the dimensions of their coefficient spans over $K$, $k_u=n_u-R_u$, $S=\sum R_u$. Choose a basis $c_{uh}$ of each such span. Define $\nu(\tau)$ to be the nullity over $K$ of the list

$$
(\alpha^{u\tau}c_{uh})_{u,h},\qquad 0\le\tau<b,
\qquad \bar\nu=b^{-1}\sum_\tau\nu(\tau).
$$

For $t\equiv\tau\bmod b$ divide each row entry in group $u$ by $\alpha^{u\tau}$ to put it in $K$. Apply the $R_u$ by $n_u$ matrix expressing the coefficients in the chosen basis. Each matrix has rank $R_u$ with no zero column. The concatenated multiplier vector is a relation on the displayed list. Hence the projected rank across that progression is at most $\nu(\tau)$, also at any complex embedding. The division is fixed on each group for the progression. In particular $\nu(\tau)=0$ forces all group sums to vanish separately. This is the progression argument of P §1.

## 2. A determinant bound at a prime power

Call the layer $b$ full here if the $K$-embeddings of $F$ are indexed by $l\bmod b$ with $\alpha\mapsto\alpha\zeta^l$ for a primitive $b$-th root $\zeta$, and an inertia element over $r$ permutes these embeddings by a single cycle $l\mapsto1+c l$ with $c\equiv1\bmod r$. The element fixes $K$ pointwise. We claim that on such a layer

$$
\boxed{\displaystyle
\bar\nu\le\sum_{u<v}R_uR_v\,\frac{\gcd(b,v-u)}{b}.}\tag{Q1}
$$

The point is that the cost of a pair depends on how long its indices stayed together modulo successive powers of $r$.

### Reduction of each group

Work inside a finite local Galois extension of $\mathbb Q_r$ containing the images and roots in question, with residue field $\kappa$. For each $u$ take the $b$ by $R_u$ matrix with entries the embedded values of $c_{uh}$. It has full column rank by separability, as one sees by extending to a basis of $F/K$ and using the invertible embeddings matrix.

Make a column basis change over the extension to turn a maximal minor of largest absolute value into the identity. All entries are integral by Cramer's rule. The resulting columns reduce to an independent list. They span after reduction exactly the reductions of all integral vectors of the original column space, since the coordinates of any such vector are read off on the identity rows.

Inertia acts trivially on $\kappa$. Applying the chosen element entrywise to the original matrix permutes the rows by the cycle. Thus the reduced column space is invariant under that cycle. In characteristic $r$ a cycle of length $b=r^k$ has exactly one invariant subspace of each dimension. Indeed, the permutation module is the regular module $\kappa[Y]/((Y-1)^b)$ and its submodules are the powers of $(Y-1)$.

For dimension $R_u$ this unique space is spanned by the functions

$$
l\longmapsto\binom{l}{h}\pmod r,\qquad 0\le h<R_u.
$$

They are periodic modulo $b$ by $(1+X)^b=1+X^b$ in characteristic $r$ and independent on the first $R_u$ rows by triangularity. For invariance, take a positive representative of $c$ and extract $X^h$ from $(1+X)(1+((1+X)^c-1))^l$. Only the functions of index at most $h$ occur. Lift a final invertible change of reduced basis so the integral columns $V_{uh}$ reduce to those functions in order.

### Counting multiplicities

Use rows $l=0,\ldots,S-1$ and columns $(u,h)$ to form the square determinant

$$
P(Z)=\det\left[V_{uh}(l\bmod b)\,Z^{lu}\right].
$$

Even if $S>b$, the exponent uses the unreduced $l$. At $Z=\zeta^\tau$ the rows come from the embeddings matrix of the list in §1, allowing selection or repetition of rows, removal of the nonzero factors $\alpha^{u\tau}$ and invertible column changes within each group. Thus the defect is at least $\nu(\tau)$. Constant row operations make that many rows vanish at this point, so the multiplicity is at least $\nu(\tau)$.

Up to sign the reduction of $P$ is

$$
\prod_u (Z^u)^{\binom{R_u}{2}}
\prod_{u<v}(Z^v-Z^u)^{R_uR_v}.
$$

For a direct derivation take the ordinary Vandermonde in variables $X_u+T_{uh}$ and extract the coefficient of $\prod_{u,h}T_{uh}^h$. The within-group differences consume the entire degree in $T$, leaving the cross differences evaluated at zero perturbation. On the matrix side the columns are $\binom{l}{h}X_u^{l-h}$ with zero for $l<h$. Multiply each by $X_u^h$ and set $X_u=Z^u$. This integral identity requires no division by factorials in $\kappa$.

The reduced polynomial is nonzero. The product of the distinct linear factors $Z-\zeta^\tau$ to the respective powers $\nu(\tau)$ divides $P$ integrally by monic division. All these roots reduce to one. For $0<v-u<b$ the multiplicity at one of $Z^v-Z^u$ in characteristic $r$ is $r^{v_r(v-u)}=\gcd(b,v-u)$. Comparing multiplicities proves (Q1).

## 3. Which layers are full?

**Zero drift.** Put $a=v_r(D)$ and $B=D/b$. Take $k\le a-1$ for odd $r$, or $k\le a-2$ for $r=2$. The exponents $1+B l$ are units modulo $D$. They give all $b$ embeddings over $K$, with $\zeta=\alpha^B$. The automorphism of exponent $1+B$ fixes the prime-to-$r$ roots in the field and is available in inertia by total ramification of the $r$-power cyclotomic field and unramifiedness of the prime-to-$r$ part. Its action is $l\mapsto1+(1+B)l$. The $n$-th iterate of zero is $((1+B)^n-1)/B$ and has valuation $v_r(n)$. This follows by the binomial expansion for a step prime to $r$ and for a step of size $r$, using $4\mid B$ at two. Thus there is one cycle.

**Nonzero drift.** Put $a=v_r(\ell)$. Take $k\le a$ for odd $r$ or $k\le a-1$ for $r=2$. In a local algebraic closure let $L$ be the maximal abelian extension of $\mathbb Q_r$. It contains all roots of unity and the maximal unramified extension. Choose $x^\ell=q$. Then $\alpha=x^f$ times a root of unity. The Galois group of $L(x)/L$ acts by a subgroup of the $\ell$-th roots of unity, of order $d$, so $x^d\in L$. If $r^j\mid\ell/d$, then $L$ contains an $r^j$-th root of $q$.

For odd $r$ on our list no $r$-th root of $q$ belongs to $L$. At three its valuation is $-2/3$, forcing degree three. For the other odd primes the check $8^{r-1}\not\equiv9^{r-1}\pmod{r^2}$ makes $(X+q)^r-q$ Eisenstein at $r$. In both cases a degree-$r$ extension inside $L$ would be normal and contain a primitive $r$-th root of unity, of degree $r-1$, which is impossible.

At two a fourth root would have degree four by valuation $3/4$. Normality would force the field to contain $\mathrm i$ and $\sqrt q$ and hence to equal the biquadratic field $\mathbb Q_2(\sqrt2,\mathrm i)$. Here $\mathbb Q_2(\sqrt2)$ and $\mathbb Q_2(\mathrm i)$ are distinct since $-2$ has odd valuation. Writing a candidate as $u+\mathrm i v$ over $\mathbb Q_2(\sqrt2)$, its square being $\pm\sqrt q$ forces $uv=0$. But neither sign of $\sqrt q$ is a square in that quadratic field, by odd normalized valuation.

Consequently $b\mid d$ in the stated ranges. An automorphism over $L$ can rotate $x$ by a primitive $b$-th root. Its action on $\alpha$ has order $b$ since $\gcd(f,b)=1$. It fixes $\alpha^b$, belongs to inertia and gives the required translation after choosing $\zeta$ to be its multiplier. These $b$ distinct images exhaust the embeddings since $\alpha$ satisfies a degree-$b$ equation over $K$.

## 4. Lower bounds for the same average

Suppose the first $L$ layers are full in the ranges of §3. We may assume $D>r^L$. Equality is excluded by the ranges themselves except in nonzero drift at an odd prime, with $m=1$. That ordinary prime power is ruled out by §5, independently of the layer calculation. This step is needed because a progression with step $D$ would have only one phase rate.

On each progression of times the phase rates are indexed by the residues of $a_i$ modulo $D/b$. At a unit rotation every relative phase runs through a whole period because $D\mid T$. There are at least two rates by the gcd condition and $D/b>1$. When $2k\le L$, $b\mid D/b$, so different groups have different rates from one another.

Two rows of different rates are independent since they have positive amplitudes. Three rows of three distinct rates are independent by P §4. Briefly, in a relation all three coefficients would be nonzero. At each time the three directions including coefficients would admit a positive combination giving zero. Their successive gaps sum to $2\pi$ with each at most $\pi$, so the sum of the three pairwise cosines is at most $-1$ by the half-angle identity. Yet each cosine averages to zero on the progression.

We use the maximum of the following lower bounds.

* **Density.** By N §2, $\bar\nu\ge1/w$, where $w$ is the minimum of the group allowances. For $k_u=0,1$ the allowances are $1,3/2$. For $k_u=2$ they are $9,5,4$ according as $n_u=3,4,\ge5$. For $k_u=3,4$ they are $1584,26812359$. Larger losses can be ignored since at least one group has size at most five. Indeed every active time has positive nullity and $T$ is divisible by $b$.
* **Loss of rank.** Always $\bar\nu\ge2-\sum k_u$. When $2k\le L$ use $\min(3,j)-\sum k_u$ and also $\min(3,\#\{u:k_u=0\})$. These hold separately on every progression by the preceding independence arguments and the dimensions lost under projection.
* **A rank-one exception.** If at least one $k_u=0$ and $\max k_u=1$, then $\bar\nu\ge3/2$, as shown next.

Choose a recoverable row $v$ in an uncompressed group. If another recoverable row has a different rate, the projected rank is at least two. Otherwise choose a row $i$ of different rate. Its group's projection has a one-dimensional kernel with generator $z$. If $z_i=0$ the row is recoverable. Otherwise some other $z_j\ne0$ since the coefficient matrix has no zero column. Thus the projected space contains the combination $z_j\,\mathrm{row}_i-z_i\,\mathrm{row}_j$ up to a common group scalar. The two coefficients are fixed across residues of time.

On a progression with $\nu(\tau)=1$ this combination must be proportional to $v$, possibly with zero proportionality constant. Its two terms must be collinear at every time on the progression. This is immediate if the sum vanishes. Otherwise three different rates are impossible. If the two terms have a common rate, remove that rotation. Two fixed nonopposite directions span a cone of angle strictly below $\pi$, which cannot contain all directions of the rotating right side, even at relative order two. Thus the two terms must be opposite. If the second term shares the rate of $v$, bring $v$ to that side and use the same argument on the two stationary directions. Their being opposite forces the remaining term onto that same line.

Across the entire interval the relative phase of the two fixed terms has order $N'=D/\gcd(D,a_i-a_j)\ge3$ by the strict width bound. Collinearity can hold on at most one residue per period of odd order or two of even order. Its density is at most $1/2$. Since $\nu(\tau)\ge1$ everywhere from $v$, the average is at least $3/2$.

**Two groups.** In any full layer with just two groups we require $b\le44$. The difference of the residues is a unit modulo $b$. By (Q1) at most $R_1R_2$ time residues have positive nullity. For either loss at most two, the density test already gives $b\le36$ as in N §3. Otherwise the only sizes are $4+6$ or $5+5$ and $R_1R_2\le4$. If $b\ge45$, every 45 consecutive times have at most one active time when the product is one, and every 41 consecutive times have at most the product otherwise. This applies across the periodic return boundary since its length is divisible by $b$. O §§3–4 give the contradiction for precisely these windows in both orbit types. This also explains the use of 44 in zero drift for full layers.

## 5. Ordinary prime powers

Here we use the signed test of J and the single large edge argument of K §§1–2. We spell out the transfer to ten rows, as well as which bounds were recomputed. Write $H_0$ for O §3's full harmonic bound, capped at one, at the distance $x$ of a rotated gap to the nearest integer. Put

$$
G(h)=\frac{280}{3}\big(\sqrt{h+2/5}-\sqrt{2/5}\big)^2.
$$

Use the decreasing step majorant $E$ of $\min(28,G(H_0))$ from pureQ.py, with 40,000 cells on $[0,1/2]$. We claim that at every available unit rotation

$$
\sum_{i<j}\min(15,E(x_{ij}))\ge28. \tag{Q2}
$$

Before capping at 15 this is J §2 as used in P §4. Its scalar inequality for a nonnegative unit vector $v$, with $t_{ij}=2v_i v_j$, is $\sum_{i<j}t_{ij}^2/(2-t_{ij})\le1$. For example $2v_i v_j\le v_i^2+v_j^2$ and convexity of $1/(1-s)$ give $2/(2-t_{ij})\le(1/(1-v_i^2)+1/(1-v_j^2))/2$. Summing gives the result, treating a single nonzero coordinate separately. The singular matrix construction and scalar estimate apply at ten rows.

If (Q2) fails there is exactly one edge with $E>15$. The other costs sum to less than 13. The cell checks force the special distance below $.0069$ and the others at least $.0069$. Use K's common Gaussian window, centered to put the special pair near opposition including its coefficient phases. Its signed harmonic is at most $.245$, with cost less than $2.9$. Each other cost is at most $1.92E$ by the window check. Thus the required total of 28 is impossible since $2.9+1.92\cdot13<28$. No step in the window bound depends on the number of other edges.

For precision, pureQ.py uses O's rational harmonic enclosure at cell width $1/80000$, rounds the subtracted square root down, rounds costs up in billionths and takes backward maxima. The window checks use K's bounds with Gaussian $\exp(-t^2/882)$ through $|t|=180$, bounding the two tails by geometric sums. Outward factors $.941$ and $1.062$ are used after the exponential tilt. The frequency step is $1/20000$, with a $.000410$ allowance for linear interpolation. The special phase grid uses steps of $1/160$ turn about opposition and an additional $.000200$ allowance. The general phase grid uses $1/32$ turn and the factor $.995$ for the nearest direction. The 2,363 special and 167,671 general node inequalities are checked with integers, Taylor bounds and the same window argument as K. The general bound uses the right endpoint cost of each frequency cell. This replay checks the numerical bounds, relying on K for the window construction.

If $D$ is a prime power, all reduced gap orders $N'$ are powers of the same prime, at least three. An ordinary orbit averages each edge uniformly over primitive numerators by G §4. The two-sided integral of the capped majorant is below $.595$. For $\varphi(N')\ge6000$, the ordinary discrepancy bound of P §7 adds at most $30/\varphi(N')$, so the mean is below $.600$. For smaller totients direct summation gives the following bounds.

| Order | Strict upper bound for the mean |
|---|---:|
| Odd prime power from P's list | .620 |
| Power of two other than 128 | .600 |
| 128 | .634 |

Odd powers contradict (Q2) since $45\cdot.620<28$. The order-128 edges form a triangle-free graph, since adding two odd numerators over 128 gives an even numerator. There are at most 25 such edges on ten vertices by the triangle-free edge bound. Now $25\cdot.634+20\cdot.600<28$ as well. This proves the ordinary exclusion. The restricted unit rotations in an exceptional orbit do not justify this averaging. Among prime powers only powers of two can be exceptional.

## 6. Finite calculation and denominator counts

Assume the first $L$ layers exist as in §4. The partition at layer $k$ refines the previous one. Use the score

$$
M_k=\sum_{u<v} n_u n_v\,\frac{\gcd(r^k,v-u)}{r^k},\qquad M_0=0.
$$

Each parent splits into between one and $r$ children. Let $X$ be the sum of $n_u n_v$ over distinct children of a common parent, counting each unordered pair once. Let $Y$ be the corresponding sum with $R_u R_v$. For each parent $P$ put $\rho_P=(\sum_{u\in P}R_u)/(\sum_{u\in P}n_u)$. Let $\beta$ be the largest $\rho_P\rho_{P'}$ for distinct parents, or zero for a single parent. Then

$$
M_k=(M_{k-1}+X)/r,\qquad
\bar\nu\le(\beta M_{k-1}+Y)/r .
$$

Indeed different parents retain the valuation of their difference, so their previous weights divide by $r$. Within a split the new weight is exactly $1/r$. For each pair of distinct parents the replacement of sizes by ranks multiplies its contribution by the product of their two ratios. This proves the formulas by (Q1).

Start with the single size 10 and score zero. Enumerate all unordered splits for each parent. Discard two-group destinations if $r^k>44$. Try every integer $1\le R_u\le n_u$. Require the last upper bound to reach the maximum lower bound of §4 for at least one choice. Keep only the largest resulting score for each sorted destination partition. All further tests are monotone in the old score, so this relaxation can only admit extra possibilities. It also ignores any compatibility of coefficient ranks across layers. For a single parent replacing $\beta$ by one is harmless because the old score is zero.

| $r$ | Tested $L$ | Partitions at $L-1$ | Partitions at $L$ |
|---:|---:|---:|---:|
| 2 | 16 | 4 | 0 |
| 3 | 10 | 3 | 0 |
| 5 | 7 | 5 | 0 |
| 7 | 5 | 9 | 0 |
| 11 | 4 | 2 | 0 |
| 13 | 3 | 17 | 0 |
| 17 | 3 | 6 | 0 |
| 19 | 3 | 3 | 0 |
| 23 | 2 | 4 | 0 |

Thus $L$ full layers in the given ranges are impossible. In zero drift §3 guarantees $a-1$ layers for odd primes and up to $a-2$ for two, ignoring nonpositive numbers. This yields caps $L$ and $L+1$, respectively. In nonzero drift the corresponding caps for $\ell$ are $L-1$ and $L$. The final column of the opening table adds the maximum individual valuations of $m$ from N §1. It does not allow arbitrary combinations of those valuations.

### Counting distinct denominators

The following are the exact filters used by countQ.py in addition to the opening table and prime support.

* In zero drift require $\varphi(D)\le3,125,179,030,608,000$ from O §5. Drop one and all prime powers. The program splits the primes after seven and counts pairs of totients by binary search.
* In nonzero drift require at least one factorization $D=m\ell$ with $\ell\ge26$. The latter follows from $f(2A+B_0)\le\ell$ in N §1 since $A\ge9$ and $B_0\ge8$. Let $e=2$ when $m\equiv4\bmod8$ and $\ell$ is even, and $e=1$ otherwise. Require $\varphi(m)\le8e$, $\ell\le1,799,106,555,789,018\,e$ and the part of $\ell$ coprime to six at most $19,071,758,607,776$ by N and O. Exclude a prime power unless $e=2$. The union of the two lists in N gives 21 possible values of $m$, all supported on $2,3,5,7$. For each choice of those four exponents in $D$ test whether the remaining factor fits any of the allowed intervals, counting it once.

The rectangular exponent ranges for $D$ contain 9,123,840 and 2,612,736 integers respectively before these filters. The resulting counts are 2,787,004 and 1,526,664. Further restrictions on the offsets, the tape, $f$, and the actual order $R$ have deliberately been omitted. The next mathematical issue is compatibility of the partitions for different primes on the **same** ten indices.

## 7. Replay

Extract the archive and use Python 3.10 or later with assertions enabled. There are no external packages.

    python -B layersQ.py
    python -B auditQ.py
    python -B pureQ.py
    python -B countQ.py

The included checkN.py and checkO.py are earlier arithmetic helpers. The first layer implementation uses scaled integer scores $r^k M_k$ and precomputed thresholds. The second generates partitions from cuts of compositions, tests rational inequalities directly and compares all layer counts. It also runs 294 finite checks of the cycle and binomial subspace calculation. The log records the window checks, direct means and counts. The finite examples are diagnostic. Replaying the arithmetic does not verify the proof of (Q1), the earlier inputs or the interpretation of the bounds. The archive supplements the previous notes and makes no repository changes.
