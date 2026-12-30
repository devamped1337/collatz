# L11447 · Ten rows and the prime factors of the grid

Research note N, 28 December 2026. Proposed necessary conditions at large n for [the cutoff-two matrix](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This is a supplement to C–M, with arithmetic checks. It has no external mathematical review or Lean verification.

## Result

Assume an exact ten-term dependence with all coefficients nonzero at the cutoff below. Use the grid of F and H. Write D for its denominator, m = gcd(D,R), and ℓ = D/m. The drift is zero when ℓ = 1. Write a_i for the ten distinct grid indices, of gcd one with a₀ = 0.

* In zero drift, D ≤ **172147621000367908815299**. In positive absolute drift, D ≤ **2718293948971484083200000**, and the largest divisor of ℓ coprime to six is at most **191989498380894244800**.
* Call a prime dividing D large if it exceeds 79 in zero drift or 43 otherwise. If there are any large primes, **all induce the very same partition of the ten indices into exactly two residue classes**, of sizes 4+6 or 5+5. Write P for their squarefree product, counting each once. Then P ≤ **26812359**.
* If P > 6336, only 5+5 remains. On the lifted interval, the two five-term partial sums vanish separately except possibly on **one residue of time modulo P**. Even in the original finite field, each five-row block has rank at most four on the complementary times of that interval.

These are upper bounds and restrictions on a hypothetical obstruction. They do not show that any such obstruction exists. In particular, the large primes have not been excluded. The bound on D does not bound the return length by the same number or cap n. Ten-row independence, full rank and Collatz remain open here.

The idea is to hold the coefficients of a relation fixed, vary their field embeddings, and average over **time**. The main point of care is that entire groups of terms can vanish separately at some times. Treating every time as a nontrivial intersection would give unjustified prime bounds.

## 1. Inputs and an interval long enough for the lift

Use p > 3, q = 8/9 in the prime field and R = ordₚ(q) > 2n. The entries are q raised to binom(i−k,2) + C_(i−k) − C₀, where C increments by a bit on the common tape, 1 ≤ i ≤ n and 2 ≤ k ≤ 2n. As in F, reversing and scaling gives columns y_(t+h_i) with y_(u+1)/y_u = q^(u+x_u). We use only the exact support ten hypothesis, without a need to rerun M.

Take W = W₆ and M = M* from H §7 with s = 10. To specify these numbers, put M₆ = 3190574317950312750, W = M₆+9, U₆ = (6! · 9^(6M₆))^(M₆²). Put P₁ = 1 and P_k = 1023^(k−1) times the product of (P_j + W^11) over 1 ≤ j < k. M is the sum through P₉. Set J₀ = 9·5·4·1584·26812359. A deliberately loose sufficient cutoff is

    n ≥ max(U₆, 6M², 2^750, (10! · 9^(20M J₀))^M).

By H §7 and F §2, with increasing offsets before any reversal,

    h_i = g a_i,   0 = a₀ < … < a₉ = A,   gcd_i a_i = 1,
    D ≤ M,    gcd(V,D) = 1,    0 < VA < D/2,
    e = Dg − VR,    m = gcd(D,R),    ℓ = D/m,    f = |e|/m,
    2fA ≤ ℓ,    gcd(f,ℓ) = 1.

Thus f = 0 exactly when ℓ = 1. Reverse as in G if necessary so the multiplier z is q^g or its inverse and z^ℓ is q^f times a primitive m-th root. Index reversal preserves the residue partitions. Divide out the starting entries and common column factors. On T = D J₀ consecutive columns starting at zero the normalized finite-field rows are

    z^(a_i t) q^C_i(t),     0 ≤ t < T,

where C_i(t) counts the first t bits on track i. This formula needs no return at T.

Now take q rational. As in G §§2,7 choose a root α of the rational irreducible factor of q^(fφ(m)) Φ_m(X^ℓ/q^f) reducing at z. Thus α^ℓ = q^f ω with ω primitive of order m. Every submatrix on this interval has the same rank in characteristic zero at α and in the given field at z. Indeed a nonzero r-rowed square minor, after multiplying each column by 9^(2T), is an algebraic integer. The exponent C_i(t)+fa_i t/ℓ lies between 0 and 2T, so this follows by taking ℓ-th powers. The norm has magnitude at most (10! · 9^(20T))^D < p and cannot vanish modulo p. The converse follows by reduction. This uses the reduction on the ring with 6 inverted as in G §7.

Consequently the lifted matrix has a relation with every coefficient c_i nonzero in F = ℚ(α). For each coordinate its deletion leaves rank unchanged, and over the infinite field F a finite union of proper subspaces cannot cover the relation space. Fix one such relation for the rest of the argument.

### The drift parameter

For f > 0 set L = φ(m) in G's ordinary case and L = φ(m)/2 in the exception m ≡ 4 mod 8 with ℓ even. G §2 gives [F:ℚ] = Lℓ. Write B₀ = a₈ before reversal. As in J §1 compare three simultaneous returns starting at offsets 0, gA, g(A+B₀) from a common start. Among starts 0 through M³ two triples agree by H's state count. The last shift is at most 2(n−1)−g and g ≥ R/D−1, so the cutoff makes all starts eligible. By F's integer lift the bit proportions on each return differ from track zero by −e a_i/D. Shared tracks at the two joins give a total spread f(2A+B₀)/ℓ ≤ 1. Hence f(A+B₀)/ℓ ≤ 2/3.

The determinant polynomial of the first ten columns has distinct unique extreme terms by strict rearrangement. Its width is

    9A + 7B₀ + 5a₇ + 3a₆ + a₅ − a₄ − 3a₃ − 5a₂ − 7a₁
      < (25/2)(A+B₀).

The width is invariant under reversing indices. The polynomial vanishes at α, so after removing its initial monomial it has degree at least Lℓ. This yields fL < 25/3, hence fL ≤ 8. The possible m from this filter alone are

    ordinary       1 2 3 4 5 6 7 8 9 10 12 14 15 16 18 20 24 30
    exceptional    4 12 20 28 36 60

The enumeration uses φ(m)² ≥ m/2 by multiplication over prime powers. In particular every prime above 43 dividing D in nonzero drift divides ℓ.

## 2. Grouping and the times that count

For any b > 1 dividing D, put B = D/b and K = ℚ(α^b). Group the a_i by their residues u modulo b. There are j ≥ 2 groups by the gcd condition. Denote their sizes by n_u. Let r_u be the dimension over K of the span of their c_i in F, k_u = n_u−r_u and S = Σ r_u. Define

    X_u(t) = Σ_{a_i ≡ u} c_i (α^b)^((a_i−u)t/b) q^C_i(t).

Then Σ α^(ut) X_u(t) = 0. A time is active if some X_u(t) is nonzero. Let δ be the fraction of active times on the T columns. At an inactive time the vector of scalar multipliers inside each group lies in a fixed K-space of dimension k_u. Thus on all the inactive columns together that group has rank at most k_u, also after restoring the common group factor and reducing to the original field.

Each group gives δ ≥ 1/w according to the following table. Take the smallest available w across the groups.

| k_u | n_u | w | reason |
|---:|---:|---:|---|
| 0 | any | 1 | no intra-group cancellation |
| 1 | any | 3/2 | phase orders below |
| 2 | 3 | 9 | C, three rows |
| 2 | 4 | 5 | F §4, no five-column rank-two chain |
| 2 | ≥5 | 4 | E §1 |
| 3 | ≥4 | 1584 | H §6, four rows |
| 4 | ≥5 | 26812359 | H §6, five rows |

For the integer window entries, inactive times cannot fill any consecutive window of the indicated size. Since T is divisible by every such window length, disjoint windows give the stated densities. Larger nullities need no entry since a smallest group has at most five rows.

For k_u = 1 any two inactive columns on that group are proportional. Use an embedding with a unit rotation modulo D, available by G §2. For two distinct indices in the group, the phase of their ratio advances by a root of order D/gcd(D,a_i−a_l) ≥ 3 since the width is below D/2. The remaining factors are positive reals. All inactive times therefore occupy at most one residue modulo that order, which divides T.

## 3. The rotation inequality

For C dividing D put H(C) = [ℚ(α^(D/C)):ℚ]. For two distinct residues u,v write

    d_uv = b/gcd(b,u−v),      h_uv = H(B d_uv)/H(B).

The proposed inequality is

    min h_uv ≤ w S(S−1)(j−1)/j.                                      (1)

For j = 2 the stronger bound is h_uv ≤ w r_u r_v.

Here is the proof. Use all h = [F:K] embeddings over K as coordinates. Their values on α are α times distinct b-th roots, labelled by exponents l modulo b. For each u let V_u be the complex column span of the embedded coefficient vectors of that group. It has dimension r_u by separability, for example by extending a K-basis to one of F and using the embedding matrix. For each active t the subspaces

    diag(exp(2πi l u t / b)) V_u

fail to form a direct sum. Indeed the embedded relation is a nontrivial sum of vectors from those spaces. This remains true after a shared invertible positive diagonal scaling of all V_u.

### Balancing the diagonal entries

Denote the orthogonal projections onto the scaled spaces by Q_u, their diagonal entries by l_ui, and let λ_u > 0 be prescribed. We can arrange Σ_u λ_u l_ui arbitrarily close to the constant (Σ λ_u r_u)/h simultaneously on all coordinates i.

To see this, choose embedded basis matrices A_u for the V_u. Put D_x = diag(exp(x_i)) and minimize

    Σ λ_u log det(A_u* D_x A_u) − (Σ λ_u r_u / h) Σ x_i.

Its gradient is the stated difference for the scaling D_x^(1/2). By Cauchy–Binet each determinant is a positive sum of exponentials indexed by nonsingular row subsets. The Galois group of a normal closure over K is transitive on the embeddings and preserves this family of subsets, since the basis entries are embedded field elements. The uniform average of the subset indicators is therefore the constant r_u/h. The arithmetic-geometric mean inequality gives a finite lower bound for the objective. Adding ε times the squared norm of x gives a minimizer, with ε times that squared norm bounded independently of ε by comparison at zero. The original gradient tends to zero as ε decreases to zero. This proves the assertion without assuming an exact minimizer.

### Averaging the intersections

For each pair, after modulation the time average of the trace of the product of projections keeps only entries i,i' with l_i ≡ l_i' modulo d_uv. The fibres all have size h/h_uv by restriction of embeddings to K(α^(b/d_uv)). Each surviving product has magnitude at most

    √(l_ui l_vi l_ui' l_vi') ≤ (l_ui l_vi + l_ui' l_vi')/2.

Hence the average is at most (h/h_uv) Σ_i l_ui l_vi. Each trace is nonnegative. At an active time the concatenated orthonormal bases have rank at most S−1. Their Gram matrix has trace S, so its squared Frobenius norm is at least S²/(S−1). Subtract the diagonal blocks to get a lower bound S/(S−1) on the sum over ordered distinct pairs.

Use λ_u = 1. The sum over ordered pairs of products on coordinate i is at most (1−1/j)(Σ l_ui)². Passing to the balancing limit gives δ S/(S−1) ≤ (1−1/j) S²/min h_uv. This proves (1). For two groups, the two spaces intersect nontrivially at every active time. Their single trace is then at least one. With λ_u = 1/r_u the diagonal product is bounded in the limit by r_u r_v/h², proving the two-group refinement.

## 4. A valuation inequality for nonzero drift

Let b divide ℓ with gcd(b,6) = 1. A different estimate is

    1/w ≤ Σ_{u<v} r_u r_v / d_uv.                                     (2)

Use a valuation above 2 with v(2) = 1. The order of v(α) modulo v(K*) is exactly b. Here are details. Set c = ℓ/b. Enlarge K by including the roots of unity of order lcm(m,c). In that cyclotomic field the ramification index at 2 is a power of two. Indeed odd-order roots lie in an unramified extension by simple-root lifting from a finite residue field containing them, and adjoining the remaining roots has degree a power of two. Adjoining α^b next has degree dividing c since its c-th power is q^f ω and all c-th roots of unity are present. Thus the ramification index of K divides 2^a c for some a. For each prime dividing b, the denominator of v(α) = 3f/ℓ contains the full corresponding power in ℓ. Multiplying by the ramification index can remove at most the power in c. The order is therefore divisible by b, and α^b ∈ K gives the reverse divisibility.

A K-space of dimension r in F can realize at most r distinct valuation classes modulo v(K*) on its nonzero vectors. Representatives of distinct classes are linearly independent by the unique-minimum property. At an active time at least two nonzero summands α^(ut) X_u(t) tie for minimum valuation. For each prescribed pair of valuation classes a tie forces t into at most one residue modulo d_uv. Counting these possibilities over T proves (2). In particular some d_uv is at most w Σ_{u<v} r_u r_v.

## 5. Consequences and arithmetic checks

The table lists upper bounds on the minimum h_uv from §3 and minimum d_uv from §4 respectively. The second column of bounds applies only under the hypotheses of §4. Round down since both minima are integers.

| Number of groups | Rotation | Valuation |
|---:|---:|---:|
| 2 | 26812359 | 26812359 |
| 3 | 60 | 33 |
| 4 | 67 | 37 |
| 5 | 72 | 40 |
| 6 | 75 | 41 |
| 7 | 77 | 42 |
| 8 | 78 | 43 |
| 9 | 80 | 44 |
| 10 | 81 | 45 |

For two groups the bounds in both columns, by minimum nullity 0 through 4, are 25, 24, 36, 6336, 26812359. Thus exceeding 81 in the first column or 45 in the second requires a 4+6 or 5+5 split with both nullities at least three.

**Denominator descent.** Start at B = 1 for zero drift or B = m otherwise. While B < D apply §3 at b = D/B and multiply B by the d_uv obtained there. This merges at least two classes, since the new modulus b/d_uv divides u−v. It never splits any class. Only b = 1 gives a single class by the gcd condition. The successive degree ratios telescope, giving

    H(D)/H(B_initial) ≤ 22652449574762367360000.

In zero drift H(D) = φ(D). The product of p−1 over primes through 61 fits within this bound but adding 67 exceeds it. D/φ(D) is bounded by the product of p/(p−1) through 61, giving the first stated D bound. Otherwise H(D)/H(m) is ℓ or ℓ/2, giving the second bound by §1. Starting with the largest divisor of ℓ coprime to six and dividing by d_uv from §4 instead gives the stated bound on that divisor.

**Large primes.** Take b equal to the squarefree product P of all large primes if this exceeds one. In zero drift h_uv = φ(B d_uv)/φ(B) is at least p'−1 for any prime p' dividing d_uv. The first possible such prime is 83, so h_uv ≥ 82. In nonzero drift P divides ℓ, so §4 applies and every d_uv is at least 47. The two-group conclusion follows. Reduction modulo each constituent prime still gives at least two classes by the gcd, so every split is the same. Now d_uv = P. In zero drift the degree ratio is at least φ(P), and in nonzero drift the valuation bound applies directly.

If the minimum nullity is at most three this initially gives φ(P) ≤ 6336 in zero drift, or P ≤ 6336 otherwise. For the zero-drift case note that two large primes would give φ(P) ≥ 82·88 > 6336. A single prime would be at most 6337. At P = 6337 the minimum nullity must be three. In this case r_u r_v ≤ 4 and the two modulated subspaces intersect nontrivially on a set of time residues modulo P independent of the shared diagonal scaling. By the two-group trace bound in §3 that set has size at most floor(4P/6336) = 4. Its density is below 1/1584, impossible. This handles the boundary without rounding a prime down.

If the minimum nullity is four both group ranks are one. Two active times must have difference t with α^((u−v)t) ∈ K by dividing the two equations on the one-dimensional spaces. In nonzero drift §4 implies P divides t. In zero drift the embeddings over K multiply α by P-th roots whose exponents generate the full additive group modulo P. Indeed for each prime factor one can vary the unit lift modulo D fixing its residue modulo B and changing its residue modulo B times that prime, by the Chinese remainder theorem. Thus P again divides t. The active density is at most 1/P and §2 gives P ≤ 26812359. The inactive rank statement follows from §2.

## 6. Reproduction and limits

Run from the extracted supplement with Python 3.10 or later and assertions enabled.

    python -B checkN.py
    python -B auditN.py

The first program enumerates the 662 size and nullity patterns and computes the products. The second uses compositions and ranks to check the cases, recomputes the products and tests 17,482 small orbit parameters. The orbit checks are regression tests. Neither script verifies the mathematical proof, the earlier notes or the original conjecture. The earlier C–M archive is separate. For a review of this stage, the most important steps to check are the rank lift in §1, the inactive-column allowance in §2, the common diagonal scaling in §3 and the valuation classes in §4.
