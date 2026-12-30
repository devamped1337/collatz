# L11447 · A proposed 23-smoothness restriction for ten rows

Research note P, 28 December 2026. A supplement to [the cutoff-two prime-support problem](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This argument depends on the previous stages, especially N and O. It has local arithmetic replays, with no external review or Lean verification.

## Claim

At the large cutoff of N §1, a dependence with exactly ten nonzero terms requires a grid denominator D with **no prime divisor greater than 23**, in either drift case. Equivalently, its only permitted prime factors are

    2, 3, 5, 7, 11, 13, 17, 19, 23.

This would lower the ceilings of O from 79 and 43 to 23. It does not bound the exponents by one. In particular it does not reduce the search to the divisors of the product of those nine primes. The bounds on D from O still apply. Ten-row independence, full rank and the Collatz conjecture remain open here.

The new ingredient in zero drift is a rank estimate at a prime divisor of D, using a cyclic choice of valuation representatives and a determinant of derivatives. In nonzero drift a simpler valuation count suffices. Both estimates exploit the fact that one residue of time contains many columns of the same relation.

## 1. Setup

Use the hypotheses and constants of N §1, including p > 3 prime, q = 8/9 in the prime field, R = ordₚ(q) > 2n and the common binary tape of the cutoff-two matrix. The matrix has entries q raised to binom(i−k,2) + C_(i−k) − C₀, with binary increments of C. We use the lifted interval of O §1, of length floor(M/D) D J₀, with the existing norm cutoff. Recall the main inputs.

* The indices a_i have gcd one, start at zero and end at A < D/2. Write m = gcd(D,R) and ℓ = D/m. In the oriented grid 2fA ≤ ℓ. The lifted multiplier satisfies α^ℓ = q^f ω, with ω primitive of order m and q now rational. In zero drift α is a primitive D-th root. In nonzero drift all primes of m are at most seven by N §1.
* The lifted relation over F = ℚ(α) has all ten coefficients nonzero. On the interval its rows are α^(a_i t) q^C_i(t) with integer track counts. On the projective return inside the interval, of length d divisible by D, remove common column factors and starting factors as in O §1. At a unit rotation the rows become positive periodic weights times exp(2πi k a_i t/D). At least one such unit rotation exists. In ordinary orbits every unit occurs. In exceptional orbits the prescribed character side modulo 8 occurs, m ≥ 4 and A/D ≤ 1/8.
* For a prime b dividing D put K = ℚ(α^b). Group the ten indices by residue u modulo b. There are j ≥ 2 groups. Let n_u be their sizes, r_u the K-dimensions of their coefficient spans, k_u = n_u−r_u, S = Σ r_u and C = Σ_{u<v} r_u r_v. Here C counts cross pairs of basis vectors, independently of the track count notation.

By O it suffices to consider primes 29 ≤ b ≤ 79 in zero drift and 29 ≤ b ≤ 43 in nonzero drift. In the latter case b divides ℓ. Our claim will follow by contradiction for all these primes.

### A fixed matrix for each residue of time

Choose a K-basis (c_uj) of each coefficient span. At a time t ≡ τ modulo b expand the relation in the list of S field elements

    L(τ) = (α^(uτ) c_uj)_(u,j).

Its nullity ν(τ) means the dimension of the K-linear relations on this list. In each group, to get the vector of multipliers apply the rank-r_u coefficient matrix (whose columns express the row coefficients in the chosen basis) to the column of lifted row entries after division by α^(uτ). These divided entries belong to K. In particular, a time with ν(τ) = 0 is inactive in the sense of N §2, meaning every group sum vanishes separately.

For fixed τ all those multiplier vectors belong to the same kernel. Consequently ν(τ) bounds from above the rank across the columns t ≡ τ after applying the group maps just described. They are fixed maps on this progression, each with nullity k_u. This also holds over ℂ at a chosen embedding, since the multiplier matrix has entries in K. A group with k_u = 0 retains its full row space. A group of original rank a retains at least a−k_u dimensions. Starting factors and common column scalings on the return do not affect these rank arguments.

The density of times with ν(τ) > 0 is at least 1/w on the full interval, where w is the minimum of N's window allowances. This interval has length divisible by b. On a restricted set of times with ν(τ) = 0 the rows in group u have rank at most k_u at every embedding, by the same fixed map. On the return the restriction repeats periodically. We can discard **all** residues with ν(τ) > 0 even when some individual times there are inactive.

## 2. Valuations and rank

### Nonzero drift

Use the valuation above 2 of N §4. Since b | ℓ and gcd(b,6) = 1, the class of v(α) modulo v(K*) has order b. Here [F:K] ≤ b, so the powers 1,α,…,α^(b−1) give a basis with distinct valuation classes. Each coefficient space admits a basis with distinct classes within that space. Indeed in the power basis each vector has a unique term of least valuation. Use it as a pivot and recurse on the subspace where that coordinate vanishes.

For L(τ), different groups shift their classes at different rates. Two selected basis vectors in different groups can agree in class at only one τ modulo b. Vectors with distinct classes are independent. Thus

    Σ_{τ mod b} ν(τ) ≤ C.                                              (P1)

An occupied class of size a loses at most a−1 dimensions and costs binom(a,2) pairs.

### Zero drift

Here h = [F:K] is b−1 when b divides D only once, and b otherwise. Complete at a prime over b. The local degree is also h and the extension is totally ramified. For clarity, write D = b^a D' with b prime to D'. The roots of order D' lie in an unramified extension by simple-root lifting. For a primitive b^a-th root ζ the polynomial Φ_(b^a)(1+X) is Eisenstein at b, since the reduction is a monomial and the constant is b. The same calculation at level a−1, or the trivial field when a=1, gives the asserted relative degree. Thus a K-basis of F stays a basis locally. In particular ranks of lists in F are unchanged on completion.

Choose ζ to be the b-primary component of α. Set π = ζ−1. The prime-to-b component of α belongs to K, so in the test L(τ) it suffices to use (1+π)^(uτ). In the local extension, normalized so π has value one, the base uniformizer has value h. The powers of π from 0 through h−1 have distinct classes and give a basis. As before choose bases with distinct valuation residues within each group, allowing local scalars. We may multiply the entire list by a common power of π, then normalize each vector separately by a base-field power to put its valuation e_i in [0,h−1]. This rotates all the residues by the same offset modulo h.

Modulo the base uniformizer, the ring of integers upstairs becomes κ[X]/(X^h), where κ is the residue field of characteristic b and X represents π. Indeed the powers just listed form an integral basis by distinct valuations, and π^h generates the extended uniformizer ideal. The reduced columns are

    X^e_i f_i(X) (1+X)^(u_i τ),       f_i(0) ≠ 0,                      (P2)

with the exponent e_i attached to the whole column. Here u_i is its group's residue. The notation X^e_i means X raised to e_i. For row index d ≥ e_i the coefficient of X^d is a polynomial in τ of degree at most d−e_i. Its leading coefficient at that degree is f_i(0) u_i^(d−e_i)/(d−e_i)!, since d < h ≤ b. Lower rows d < e_i give zero.

The next lemma supplies a minor whose leading coefficient survives. It applies to the whole list or to any sublist, using its own counts.

## 3. A cyclic choice of exponents

Let N be the number of selected columns, N < b, and c the number of their pairs with unequal slopes u_i. Suppose c < b. Assume distinct exponents within each slope, as above. If c < h, some common rotation of the exponent residues makes the leading columns

    X^e_i exp(u_i X) modulo X^h

independent over κ. Here and below only factorials of orders less than b are used. If c = h, the conclusion still holds unless the multiset of exponents has exactly one extra copy beyond its distinct values.

### Proof of the degree budget

Fix any placement in [0,h−1]. Use polynomials P_i = X^e_i Σ_{l=0}^c (u_i X)^l/l!. Form the determinant with rows j = 0,…,N−1 and entries X^(j−e_i) P_i^(j)(X), using ordinary derivatives. Entries have no negative powers. Modulo X^(c+1), multiplying each column by the inverse truncated exponential gives entries

    Σ_{l=0}^j binom(j,l) (e_i)_l (u_i X)^(j−l),

where the falling factorial is zero for l > e_i. This follows by comparing coefficients through degree c, including when a derivative crosses degree b in characteristic b.

The determinant of these last entries has degree exactly c. Within a block of r equal slopes, the chosen l values must be distinct for a nonzero expansion term, since the column vector for a fixed slope and l is shared up to a scalar. The smallest possible sum in the block is binom(r,2), using l = 0,…,r−1. The coefficient at that extreme factors up to sign into the Vandermonde determinants of the exponents within each block and the determinant of the columns binom(j,l) u^(j−l) across blocks. The latter is invertible by polynomial interpolation with multiplicities. A polynomial of degree below N vanishing to all the specified multiplicities must be zero. Thus the coefficient is nonzero, and the degree is binom(N,2) minus the within-block pair count, namely c.

It follows that the original determinant has a nonzero coefficient at some degree ≤ c. Expand it through the coefficient matrix of the P_i using Cauchy–Binet. A contributing row set d₁ < … < d_N has nonsingular coefficient minor and

    Σ d_i − Σ e_i ≤ c.

For the following prefix argument use the full polynomials X^e_i Σ_{l=0}^{b−1} (u_i X)^l/l! instead. The normalized derivative determinant through degree c is unchanged, since terms l > c cannot enter. This ensures the first h coefficient rows are the desired truncated exponential rows.

For a cut after row d let the deficit be the number of starts e_i ≤ d minus the rank of rows 0 through d of that full coefficient matrix. It is nonnegative. The sum of deficits for 0 ≤ d < h is at most c. Indeed each prefix has rank at least the number of selected d_i in it. Summing the resulting differences of counts over all d gives Σ d_i − Σ e_i. The bound on a partial sum follows since the selected-row count never exceeds the start count, by support of the independent rows.

### Choosing the cut on the circle

Start with h one-site blocks on the cyclic list of exponent positions. Call a block deficient when its columns starting there are dependent on its own rows after numbering the block consecutively from zero. If there is a deficient block, merge it into its successor, retaining the order. Every internal cut of the merged block now has a deficient prefix. This holds by induction, since a dependence on a later prefix extends backwards by zero entries before its starts. The new cut between the old blocks is deficient by the merge rule.

If no deficient block remains, put the origin at any block boundary. Full independence follows by block triangularity. Otherwise a final single deficient block would have deficit at least one at **every** cut including its end. This requires c ≥ h. At equality every deficit is exactly one. The first site must contain two starts, since the constant row there has rank one. Each later site contains at most one start because a single row increases rank by at most one. This proves the stated exception.

For a successful placement the first h rows contain an independent minor. Taking the greedy independent rows gives Σ d_i − Σ e_i ≤ c by the same deficit sum, since after full rank is reached the deficit stays zero. In (P2) the determinant on these rows is a nonzero polynomial in τ with this degree or less. Its top coefficient is the leading minor times the product of the f_i(0). A specialization with rank defect r in the selected list gives a root of multiplicity at least r, by constant row operations at that point. A defect over the local field forces at least that defect after reduction by the minor criterion. Thus on a successful placement the sum of the selected list's nullities over τ is at most c. In particular it is independent for some τ if c < b.

## 4. Ranks on progressions

Call indices in the same phase class if they agree modulo D/b. At a unit embedding, sampling at τ + b l makes the phases rotate at distinct rates for distinct classes. Across the return l covers a full period of these rates, because D divides d. Positive amplitudes can vary without affecting the next statements.

1. Two rows of distinct rates are independent. Three rows of distinct rates are independent as well. Otherwise a three-term relation with all coefficients nonzero gives three directions at each l admitting a positive combination equal to zero. The sum of their three pairwise cosines is at most −1. To see this, take the three successive angular gaps, each at most π and totaling 2π. Their cosine sum is −1 minus four times the product of the cosines of their half angles. Yet each pairwise cosine averages to zero over l, a contradiction.
2. On a set of at least two consecutive whole residues τ of time, a group of rank at most two must occupy one phase class if it contains at least three rows. Indeed any two rows are independent on that set by their distinct phases of advance per single time step. If three rows use exactly two rates, the same cosine argument forces the equal-rate pair to be antipodal at each of the consecutive residues, impossible since the phase difference advances by a nontrivial factor. Three different rates were just excluded.
3. Suppose b² does not divide D. For a group of two indices of residue u with r_u = 1, its projected row and an uncompressed singleton row are independent on each τ progression. The two indices in the group have different rates, with relative order D/gcd(D,a_i−a_j) ≥ 3 since their difference is divisible by b and has size less than D/2. The projection combines them with fixed nonzero coefficients. It cannot vanish identically. If proportional to the singleton, three distinct rates are impossible by item 1. If the singleton shares a rate with one of the pair, those two directions are fixed after removing their shared rotation. Their nonnegative span lies in a closed half-plane. The remaining term runs through a rotated regular polygon of order at least three, which cannot lie in the opposite half-plane.

### Excluding excessive concentration of the indices

In an ordinary orbit the unmasked test J §2 applies unchanged to ten rows. For a gap x at a unit rotation let H₀ be the full harmonic bound of O §3 and put

    G(x) = min(28, (280/3)(√(H₀(x)+2/5)−√(2/5))²).

The sum over the 45 pairs must be at least 28 at each rotation. This follows from the unit-vector inequality Σ t_ij²/(2−t_ij) ≤ 1 for t_ij = 2v_i v_j, and the scalar dual bound of J. That derivation is independent of the number of rows.

For b ∈ {29,31,37,41,43}, checkP.py bounds the ordinary primitive means as follows. The order of a gap is its reduced denominator.

| Order condition | Strict upper bound |
|---|---:|
| Any | 1.10 |
| Divisible by b | 0.83 |
| Exactly b | 0.26 |
| Exactly 29 | 0.20 |

Within a phase class all orders are b. For a point outside a fixed class, at most one edge to that class has order prime to b. Otherwise subtracting the two gaps would give an order prime to b inside the class.

Consequently two phase classes or fewer are impossible. There are at least 20 internal edges and at most five cross edges of order prime to b, by counting from the smaller class. The total is bounded by 20·0.26 + 20·0.83 + 5·1.10 < 28. Seven points in one class at b = 29 are impossible too, by using those seven against the other three, giving at most 21·0.20 + 18·0.83 + 6·1.10 < 28. Eight points in one class for any b on the list are already excluded by 28·0.26 + 17·1.10 < 28.

In an exceptional orbit the width bound A/D ≤ 1/8 allows at most floor(b/8)+1 points per phase class. In particular eight in one class are impossible, and two classes cannot suffice for b = 29 or 31.

## 5. Three or more groups modulo b

First suppose all k_u are positive. Then S ≤ 7 and C ≤ 21, so the zero-drift estimate of §3 applies to the full list. In either drift the sum of nullities is at most C. But at least b/w residues are active in the sense of N, and w C ≤ 27 in these patterns, checked in checkP.py. This is impossible.

Now some k_u is zero, so every residue requires positive nullity. In zero drift b ≥ 47 is immediately excluded by §3 since C ≤ 45 < h. For the remaining primes consider the following cases.

* S ≤ 8. In nonzero drift (P1) suffices since C ≤ 28 < b. In zero drift §3 gives the same contradiction except possibly at b = 29, S = 8, C = 28. In this case all r_u = 1. The sizes are one triple with seven singletons or two pairs with six singletons. Seven aligned singletons are excluded by §4. With two pairs, if b² divides D then distinct singleton residues give distinct rates. Otherwise §4 item 3 applies. In every case the projected rank is at least two at every τ. Yet any seven basis elements have c ≤ 21 < h and are independent at some τ, giving nullity at most one there.
* S = 9. There is one group with k_u = 1 and the rest are uncompressed. The projected rank is at least two on every progression. Indeed if b² divides D, two uncompressed groups have distinct rates. Otherwise a compressed group of size at least three has at least three distinct rates, losing at most one dimension. If it has size two, the eight other rows cannot all be in one phase class. In nonzero drift this contradicts 2b > C. In zero drift use the eight-element selection below.
* S = 10. All groups are uncompressed. In zero drift §4 excludes two or fewer phase classes, so the projected rank is at least three and the eight-element selection gives a contradiction. In nonzero drift, if there is only one class then D/b divides every index. The gcd condition forces D = b, hence m = 1. The orbit is ordinary and all pairs have order b, contradicting 45·0.26 < 28. With at least two classes the projected rank is at least two on every progression, contradicting 2b > 45 in (P1).

For the zero-drift selection at S = 9 or 10 take nine basis elements. Choose eight among them whose exponents have repeated excess different from one. If all nine are distinct any omission works. If there is exactly one extra copy, remove that copy. If there are two extra copies there is a singleton to omit, and for larger excess any omission leaves at least two extra copies. This is checked for every partition of nine. Now c ≤ 28 ≤ h, with the equality exception of §3 avoided. These eight elements are independent for some τ. The nullity is at most S−8 there, contradicting the lower bounds in both cases.

## 6. Two groups modulo b

N §3 gives b−1 ≤ w r_1 r_2 since [F:K] is at least b−1. Retain only patterns with w C ≥ 28. Here C = r_1 r_2 ≤ 9, so (P1) or §3 gives at most C residues with positive nullity.

When both k values are two, C ≤ 9 and w C ≤ 36. There are consecutive residues with zero nullity because b ≥ 29. By §4 item 2 both groups lie in one phase class each. These cases are excluded by §4, since the exceptional case would have b ≤ 37 by the initial bound, and in fact b ≤ 36 by (P1) and the density 1/w. Thus only 29 and 31 need consideration for that orbit.

In the other cases remove all times with ν(τ) > 0. On the retained part of the return each group's rank is at most its k value. Use the following choices, verified in checkP.py. Order the two groups by size and then nullity for this table.

| Sizes | Nullities | Residues removed at most | Rows tested | Retained rank at most |
|---|---|---:|---:|---:|
| 3+7 | 2,3 | 4 | 3 | 2 |
| 4+6 | 2,3 | 6 | 4 | 2 |
| 4+6 | 3,3 | 3 | 6 | 3 |
| 4+6 | 3,4 | 2 | 4 | 3 |
| 4+6 | 3,5 | 1 | 4 | 3 |
| 5+5 | 3,3 | 4 | 5 | 3 |
| 5+5 | 3,4 | 2 | 5 | 3 |
| 5+5 | 4,4 | 1 | 5 | 4 |

For one removed residue the fraction of a track's mass it carries is at most

    m_b = 1 / (1 + 2 Σ_{i=1}^{(b−1)/2} (8/9)^(i/2)),

by O §3 on windows of length b. In particular m_b < 0.0513 for b ≥ 29. Let e be the removal allowance, rounding three up to four. With ρ = e m_b, the crude retained harmonic is at most min(1,(H₀(x)+ρ)/(1−ρ)). For ordinary orbits the means of its square with the caps below suffice.

For character-restricted means we use a refinement. On one residue the consecutive weights separated by b satisfy a one-sided inequality w(t+b) ≥ a w(t) or w(t−b) ≥ a w(t), with the direction fixed on that track and a = (8/9)^(b/2). This follows from the bounds on the bit counts by choosing the direction with smaller exponent loss. Subtract a times the corresponding cyclic shift. The remainder is nonnegative of mass (1−a) times the original mass. Thus the harmonic of the removed residue divided by its own mass is at most

    F_b(x) = (1−a) / √((1−a)²+4a sin²(π b x)).

This works for the sum of the removed residues as well. Use min(1,(H₀(x)+ρ F_b(x))/(1−ρ)) as the retained harmonic bound. For e = 1 cap its square at 5/8, and otherwise at 1. The following strict upper means apply in all orbits.

| e | Order other than 120 | Order 120 |
|---:|---:|---:|
| 1 | .060 | .064 |
| 2 | .110 | .110 |
| 4 | .1515 | .1765 |
| 6 | .333 | .333 |

For n' rows of rank at most k' the necessary total of the uncapped squares over unordered pairs is at least n'(n'−k')/(2k') by O §3. At cap 5/8 the necessary total can be weakened to 5/8. Comparing the table with these totals suffices immediately except for five rows at e = 1 or 4. Edges of order 120 form a triangle-free graph since the sum of two fractions with odd numerators over 120 has reduced order dividing 60. Thus there are at most six such edges among five vertices by the elementary triangle-free edge bound. The resulting totals are bounded by

    6·.064 + 4·.060 = .624 < 5/8,
    6·.1765 + 4·.1515 = 1.665 < 5/3.

Averaging over allowed unit rotations contradicts the necessary total in every case. This completes the proposed restriction.

## 7. Replay and limits

The supplement includes the two unchanged arithmetic helpers checkN.py and checkO.py. From the extracted directory use Python 3.10 or later, assertions enabled.

    python -B checkP.py
    python -B sideP.py
    python -B auditP.py

The programs use O's 50,000 cells and 10⁹ scale. checkP.py rounds the square root in the subtracted term of J's cost down and takes backward maxima. For a decreasing envelope of cap c the unenumerated primitive mean is bounded by its integral plus c·2^ω(N)/φ(N) in ordinary orbits, or twice that error in the signed case. The ordinary J tests use φ(N)/2^ω(N) cutoffs 75 and 250. The ordinary masked tests use 60. sideP.py uses 110, first testing the monotone crude envelope, then using the sharper frequency-dependent expression only on the orders needing it. With ratio below 250 at most six primes occur, and N/φ(N) ≤ 30030/5760. This justifies the sieve endpoints. Side means use primitive numerators ±1 or ±3 modulo eight when 8 divides the order. Else they are ordinary by the orbit argument of G.

For the refined calculation the code rounds √(8/9) down to .9428, uses the decreasing dependence of F_b on a, and bounds sin from below through degree seven after reflection to [0,π/2]. auditP.py uses a tighter rational base, a degree-eleven sine bound and full numerator lists to recheck the 25 character-side refinements. It also runs 7,496 finite tests of the exponent-placement lemma. These tests are diagnostic. The mathematical proof of the lemma, the previous inputs and the ten-row conclusion have not been verified by a proof assistant.

The next problem is to control repeated powers of the remaining nine primes and their simultaneous effect on the grid. Nothing in these tests gives a practical exhaustive search up to the cutoff.
