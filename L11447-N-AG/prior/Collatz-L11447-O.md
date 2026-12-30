# L11447 · Removing the large-prime exception for ten rows

Research note O, 28 December 2026. Proposed partial result for [the cutoff-two matrix at the pinned revision](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md). This supplement uses C, E, F, G, H, I and N. The numerical tests have local replays. The proof has no outside review or Lean verification.

## Claim and scope

Under the hypotheses and large cutoff of N §1, suppose a relation has exactly ten nonzero terms. Write D for the grid denominator and ℓ = D/gcd(D,R). Then the proposed bounds are

| Case | Largest possible prime divisor of D, upper bound | Upper bound on D |
|---|---:|---:|
| Zero drift (ℓ = 1) | 79 | 22,051,878,943,285,284 |
| Nonzero drift (ℓ > 1) | 43 | 215,892,786,694,682,160 |

In nonzero drift the largest divisor of ℓ coprime to six is at most 19,071,758,607,776.

In particular the possible 4+6 and 5+5 exceptions **at a prime above the indicated ceiling** in N are eliminated by the argument below. Partitions of those sizes at smaller primes are still allowed. The bounds do not establish that a ten-term relation exists or that ten rows are independent. The original full-rank statement and Collatz remain open in this work.

The key is to test a group on the complement of its few interaction times. Sparse removals cost little Fourier mass because adjacent track weights have controlled ratios. A separate argument controls the product of the degrees used to merge several residue classes at once.

## 1. Setup and a return inside the lifted interval

Let p > 3 be prime, q = 8/9 modulo p and R = ordₚ(q) > 2n. The matrix entries are q to the power binom(i−k,2) + C_(i−k) − C₀ for 1 ≤ i ≤ n and 2 ≤ k ≤ 2n, with one common bit tape giving the increments of C. Use precisely the constants and cutoff of N §1, in particular the state bound M and the window multiple J₀ = 9·5·4·1584·26812359.

Recall the following inputs of N. The integer grid indices a_i range from 0 to A < D/2 and have gcd one, with D ≤ M. Put m = gcd(D,R), ℓ = D/m and let f be the absolute reduced drift after possible reversal. Thus 2fA ≤ ℓ and gcd(f,ℓ) = 1. The lift has α^ℓ = q^f ω for ω primitive of order m, now over the rationals. In nonzero drift, N §1 gives an explicit list for m with maximum 30 in the ordinary case and 60 in the exceptional case. All its prime factors are at most 7.

Use the slight change of interval length

    T = floor(M/D) D J₀.

This is a multiple of D and every required window length. It is at most M J₀ and at least M, since floor(M/D) D ≥ M/2. Thus the same norm cutoff in N applies. The rank lift and the existence of a relation with all c_i nonzero in F = ℚ(α) apply to the columns 0 ≤ t < T. Their normalized entries are α^(a_i t) q^C_i(t), with C_i the bit count on the track. This length covers the column block of a projective return between two of the first M+1 states. A return ending at M needs the columns only through M−1.

Let its start be t₀ and length d, with D dividing d. Absorb the starting entries into the coefficients on this block. The return equations of F and G give the track proportions μ_i = μ₀ − f a_i/ℓ. After removing a common column factor the rows at a conjugate of rotation k are

    exp(2πi k a_i t / D) w_i(t),     w_i(t) = q^(C'_i(t) − μ_i t),

where t is now relative to t₀ and C'_i counts from that start. Both factors repeat with period d when the return word is repeated. The normalized relation therefore extends to all integer times. In the unnormalized formula the multiplier over d steps is common because α^(a_i d) q^(μ_i d) = q^(μ₀ d). Consequently periodic extension preserves which partial sums vanish.

For each divisor b > 1 of D put B = D/b, K = ℚ(α^b), H(C) = [ℚ(α^(D/C)):ℚ] for C dividing D, and h = H(D)/H(B). Group indices by their residues u modulo b. Use N's group sizes n_u, dimensions r_u of the K-spans of their coefficients and nullities k_u = n_u − r_u. At the start of the return the coefficients in a group have changed by a common nonzero factor times individual units in K, preserving r_u. At an inactive time every group sum vanishes separately. On all inactive times the group rows have rank at most k_u, at every embedding, by N §2. This is the rank of the entire restriction to those columns.

We will use the two-group bounds

    h ≤ 80       for zero drift, every b | D with two groups,
    h ≤ 44       for nonzero drift, every b | ℓ with two groups.        (1)

In both cases the two residues have difference coprime to b since one residue is zero and the indices have gcd one. If either nullity is at most two, N §§2–3 give h ≤ 36 using the full interval T. Otherwise the only cases are sizes 4+6 and 5+5, and r_u r_v ≤ 4. The remainder of §§2–4 proves (1) in these cases.

## 2. Counting interaction times in short windows

Call a time active when a group sum is nonzero. With two groups, both sums must then be nonzero. Write U,V for the coefficient spaces over K after moving the start, with dimensions r,s. Up to exchanging groups the necessary condition for activity is

    β^t U ∩ V ≠ {0},       β = α^(u−v).

Indeed all other factors inside the sums belong to K. Since gcd(u−v,b) = 1, K(β) = F and the degree of β over K is h.

### A short-interval lemma

In any interval of L consecutive integers with min(r,s)(L−1) < h, at most rs times meet this intersection condition.

Translate the first time to zero by scaling U. For each successful t choose nonzero vectors of K-coordinates p_t, q_t in bases of U,V witnessing the equality. Form rows

    [X^t p_t, −q_t]

over K[X]. At β the column of the actual basis elements is a solution of the homogeneous system, with every p_t evaluation on the first block nonzero. If r > s, use the inverse multiplier and reverse the roles first. Every minor has degree at most r(L−1) < h. The same is true after adjoining any one row [p_t,0]. Thus all these ranks agree between specialization at β and the rational function field K(X), because a nonzero polynomial of that degree cannot vanish at β.

Each added row increases the rank at β and hence also over K(X). Over that infinite field choose one kernel vector avoiding all the extra hyperplanes. The K-spans of its two blocks of coordinates have dimensions at most r and s. Every successful t is the difference between the orders at X = 0 of two nonzero elements of these spans. In any K-space of rational functions of dimension a, at most a orders occur since distinct orders imply linear independence by the lowest term. There are at most rs differences. This proves the lemma.

For zero drift with h ≥ 81 it follows that if rs = 1, every 45 consecutive times contain at most one active time. Otherwise every 41 consecutive times contain at most rs active times, since min(r,s) ≤ 2. These bounds include windows crossing the return boundary.

### Consecutive rotations in nonzero drift

For b | ℓ, B is a multiple of m. By the orbit description of G §2 the embeddings fixing K use precisely the exponents k congruent to the initial exponent modulo B, subject to the exceptional character condition when present. With no further restriction there are b equally spaced rotations. With the restriction, either 8 divides B and the side is fixed already, or B is 4 modulo 8 and precisely every second lift is allowed. Thus h is b or b/2 and the ratios of the images of α to α itself run over all h-th roots of unity.

Use the two-group projection argument of N §3 over a complete period of h modulation times. In detail, take the two complex spaces of embedded coefficient vectors and scale their coordinates by the same positive diagonal. With weights 1/r and 1/s the diagonal projection entries l_i,l'_i can be balanced so l_i/r + l'_i/s approaches 2/h for every i. Hence Σ l_i l'_i is at most rs/h in the limit. The time average of the trace of the product of the modulated projections equals this sum since the h phase ratios are distinct even after the power u−v. At each time of nontrivial intersection the trace is at least one, and it is always nonnegative. A field intersection implies such a complex intersection, and the common scaling preserves it. The complex intersection condition is h-periodic, so at most rs residues modulo h can be active. When h ≥ 45 this gives exactly the same 45- or 41-time window bounds as above.

## 3. Fourier test with removed columns

Assume one of these window bounds. Remove all active columns of the return. For every track and every l ≥ 1, the two weights l steps away from time t have sum at least

    w_i(t) [q^(l(1−μ_i)) + q^(l μ_i)] ≥ 2 w_i(t) q^(l/2).

This follows by using the two extreme bit counts. If every 2a+1 consecutive times have at most e active times, sum the window masses centered at the active times on the periodic word. Every weight is counted at most e times, including multiplicities across the boundary. The removed fraction on each track is therefore at most

    e / (1 + 2 Σ_{l=1}^a q^(l/2)).

The bound is below 0.0402 for one time in 45, and below 0.0421 e for e times in 41. The code uses √q > 0.9428.

For x the distance of a rotated gap to the nearest integer, take the full-period harmonic bound of I §3 without a density correction,

    y = 0.058892/(2πx),
    H₀(x) = (πx/sin(πx))² [y² coth(πy/2)/(1+y²) + 0.000326].

Here x > 0 because we use only unit rotations. This estimate comes from exponentially interpolating the weight, folding onto one phase cycle, and rearranging with the bounds on the logarithmic slopes. The linear interpolant adds the squared inverse sinc and the interpolation error bounded in I. If the removed fraction is at most ρ then the retained normalized harmonic is at most

    hρ(x) = min(1, (H₀(x)+ρ)/(1−ρ)).

This uses only the triangle inequality on the deleted mass and division by the retained mass.

For a group of n' rows of retained rank at most k', multiply the retained columns against the n' negative carriers and normalize each resulting row by its retained weight sum. The square matrix has diagonal one and rank at most k'. The trace versus Frobenius inequality gives a necessary sum of pair costs hρ² of at least n'(n'−k')/(2k'). Capping the individual costs at c lowers that necessary total at most to the minimum of c and the total **if c < 1**. For c = 1 the costs are unchanged. The following choices give a contradiction once §4's mean bounds hold.

| Sizes | Dimensions in that order | Group tested | Rank at most | ρ | Cap | Required mean at least |
|---|---|---:|---:|---:|---:|---:|
| 4+6 | 1,1 | 4 | 3 | .0402 | 5/8 | 1/16 |
| 4+6 | 1,2 | 4 | 3 | .0842 | 1 | 1/9 |
| 4+6 | 1,3 | 6 | 3 | .1684 | 1 | 1/6 |
| 5+5 | 1,1 | 5 | 4 | .0402 | 5/8 | 1/16 |
| 5+5 | 1,2 or 2,1 | 5 of dimension 2 | 3 | .0842 | 1 | 1/9 |
| 5+5 | 2,2 | 5 | 3 | .1684 | 1 | 1/6 |

Some thresholds in the last column are weakened to reuse tests. The removed columns are the same at every embedding, since a nonzero field element stays nonzero. Each rank restriction must hold at every unit rotation of the chosen orbit.

## 4. Exact arithmetic for the rotation means

By G §4 a reduced gap of denominator N' has a uniform primitive numerator after unit rotation. In an exceptional orbit with 8 dividing N' the numerator is uniform on one of the two sides ±1 or ±3 modulo 8. Every denominator is at least three. These are the largest upper bounds from checkO.py, rounded up in billionths.

| ρ | Ordinary | ±1 | ±3 | Unenumerated tail | Target |
|---:|---:|---:|---:|---:|---:|
| .0402 | .036144668 | .061619093 | .028221500 | .045908350 | 1/16 |
| .0842 | .058016567 | .085986012 | .048247467 | .076875826 | 1/9 |
| .1684 | .112678334 | .162367166 | .101512515 | .128720020 | 1/6 |

Each entry is strictly below its target, so averaging the sum over pairs contradicts §3. This proves (1).

The checker uses 50,000 cells of width 1/100000, bounding the increasing model in y at the left endpoint and the inverse sinc at the right. It uses 3.14159 < π < 3.14160, the sinc lower Taylor polynomial through degree six, and twelve positive terms for exp(0.058892/(2x))−1 rounded down in Horner form. It clips the full harmonic at one, takes backward maxima and rounds the masked cost up. The first cell is capped and the last cell also covers the right endpoint. Machin's formula uses fourteen terms for each arctangent, with the scaled remainders together below 10⁻¹⁶. The bounds for log(9/8) and the interpolation error are checked with rational inequalities.

For φ(N')/2^ω(N') ≥ 60, inclusion-exclusion on centered arcs as in G gives an upper mean of the two-sided step integral plus 2c/60. Otherwise at most five primes divide N', since the first six already give ratio 90. Thus N' < 60·32·2310/480 = 9240. There are 794 ordinary orders to check and 123 orders per character side. The audit bounds every cell using exact sums for the truncated series, factors the orders by trial division, and uses full-circle inclusion-exclusion in place of primitive half-circle enumeration.

## 5. Prime ceilings and simultaneous mergers

In zero drift, for b a prime dividing D the degree increment h is at least b−1. With at least three groups N bounds the minimum pair degree by 81. With two groups use (1). Thus no prime b ≥ 83 is possible. In nonzero drift a prime b ≥ 47 dividing D must divide ℓ and is coprime to six. For at least three groups N's valuation bound gives b ≤ 45, whereas with two groups h = b contradicts (1). This removes the large-prime exceptions of N.

To sharpen the product bounds, take any of these three settings with b the part yet to be merged. As in N write d_uv = b/gcd(b,u−v), h_uv = H(B d_uv)/H(B). Let Z be the quantity to bound at the current b, and t_uv the cost of merging two groups.

| Setting | Starting b | Z | t_uv | Constant C | Two-group ceiling |
|---|---|---|---|---:|---:|
| Zero drift | D | H(D)/H(B) | h_uv | 90 | 80 |
| Nonzero drift | ℓ | H(D)/H(B) | h_uv | 90 | 44 |
| Valuation, nonzero drift | part of ℓ coprime to six | b | d_uv | 50 | 44 |

In the last case h = b since b is odd. For any j ≥ 3 groups we claim

    max_{x_u ≥ 0, Σ x_u = 1} Σ_{u≠v} x_u x_v / t_uv ≥ 1/C.              (2)

For the first two settings retain the individual denominators in N §3. With S = Σ r_u the diagonal loads summed on each embedding tend to S/h. Normalize those loads separately at each embedding to obtain a probability vector. N's averaged trace inequality bounds δ S/(S−1) by S² times the maximum in (2), where δ ≥ 1/w is the active density on the full lifted interval. This gives the claim since w S(S−1) ≤ 90. In the valuation setting use x_u = r_u/S and N §4, giving a lower bound 2/(w S²). The bounds w S² ≤ 100 and w S(S−1) ≤ 90 for j ≥ 3 are checked by auditO.py over the group patterns. The full interval is used here, independently of the short return used for (1).

For 2 ≤ k ≤ j let t_k be the smallest threshold at which the graph of edges t_uv ≤ t_k contains a clique of size k. At any fixed threshold with maximum clique size l, the ordered pair mass on edges is at most 1−1/l. Indeed two nonadjacent positive coordinates may be combined on the one with greater weighted neighbor sum without decreasing the mass. Repeat until the support is a clique and apply Cauchy–Schwarz. Integrating this bound over thresholds of reciprocal edge costs yields

    1/C ≤ Σ_{k=2}^j 1/[k(k−1) t_k].                                   (3)

Take a k-clique achieving t_k and let L be the least common multiple of its d_uv. Replacing b by b/L merges at least these k vertices and splits none. Its cost factor Z(b)/Z(b/L) is at most t_k^(k/2). To see this, for each prime power in L the maximum exponent occurs on at least k−1 edges. Reducing the vertices modulo the appropriate power of that prime divides them into at least two classes, and every cross edge has maximum exponent. The cost is multiplicative across primes with nondecreasing local factors. In the valuation setting the cost of L is L. In zero drift it is φ(BL)/φ(B). In nonzero drift with m dividing B it is L, except that when only every second lift is allowed it is L/gcd(2,L), by projecting the equally spaced lifts onto modulus BL. Thus the product of the edge costs is at least the merger cost to power k−1 and at most t_k^binom(k,2).

Let A₁ = 1 and A₂ be the appropriate ceiling above. For j ≥ 3 choose a nondecreasing integer bound A_j so that, putting

    q_k = least positive integer q with q^k A_(j−k+1)^2 > A_j^2,

we have C Σ 1/[k(k−1) q_k] < 1. If Z exceeded A_j then the merger bound and induction would require t_k ≥ q_k for every k, contradicting (3). A single remaining group implies b = 1 by the gcd condition. The program descentO.py computes the bounds by integer comparisons and exact fractions.

| Groups | Zero drift degree | Nonzero drift relative degree | Part coprime to six |
|---:|---:|---:|---:|
| 2 | 80 | 44 | 44 |
| 3 | 3760 | 2156 | 1186 |
| 4 | 188000 | 107800 | 33208 |
| 5 | 9400000 | 5390000 | 929824 |
| 6 | 470000000 | 269500000 | 26964896 |
| 7 | 23559408000 | 13562706318 | 781981984 |
| 8 | 1201529808000 | 691698022218 | 22677477536 |
| 9 | 61278020208000 | 35276599133118 | 657646848544 |
| 10 | 3125179030608000 | 1799106555789018 | 19071758607776 |

For zero drift the first degree is φ(D). The product of p'−1 over primes p' through 43 fits the bound, but including 47 exceeds it. Hence D/φ(D) is at most the product of p'/(p'−1) through 43. For nonzero drift H(D)/H(m) is ℓ or ℓ/2, so D is at most 120 times the second bound. These give the stated results.

## 6. Replay and outstanding work

Extract the supplement and run the following commands with Python 3.10 or later and assertions enabled.

    python -B checkO.py
    python -B descentO.py
    python -B auditO.py

The audit shares the emitted step tables and the computed degree sequence with the generators. It checks the inequalities underlying both, including the rank case split. The scripts do not mechanically verify the algebraic argument or the earlier reductions. The archive is a supplement to the previous stages, with no changes to the repository or its integration files.

The next unresolved question is how to handle ten-row grids composed entirely of the allowed small primes. The size bounds alone are too large for a direct enumeration of the grids. The short-interval lemma only treats two coefficient spaces. Using it for more classes would require controlling simultaneous cancellations involving three or more spaces.
