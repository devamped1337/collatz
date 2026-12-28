---
name: theory/models_computation/tao_power_rate/L15404_sieving_orbit_records
desc: |
  The density of a sifted set given a quotient and several
  orbit records has bounded moments of every fixed order
  after normalization. The valuations of the input up to Z
  become independent of the records exactly for log Z=o(u),
  where u is the number of digits below the quotient.
  Both comparisons average over records.
tags: []
sources: []
id: L15404
statement: |
  Take a fixed map T of L15405 with D=1 and the certificate.
  For positive integer X tending to infinity take x uniform
  on the integers in (X,2X]. Put N=log_ell X and M=ell^u
  for integer u. Fix 0<c<C and an integer r>=1. Use r integer
  rows z_i=A_i x+I_i with c A_i X<=z_i<=C A_i X,
  A_i>=1 equal to ell^s_i times an integer prime to ell,
  s_i>=0 integral. For integers n>=u+max s_i and
  1<=K<=cX/(3M), G gives floor(x/M), each row's site and
  count J at n, and date, site and count of first entry at
  or below K, with a symbol for no entry. Logs are natural
  unless marked. (a) Fix 0<beta,nu<1, u=floor(beta N),
  log A_i<=(log X)^(1-nu). For each prime q<=X forbid
  any proper set modulo q^2 projecting onto at most B classes
  modulo q, B fixed. Let S indicate avoidance and V be the
  product of allowed proportions. Uniformly for these data,
  E[E[S/V given G]^k]=O(1) for each fixed positive integer k.
  (b) Instead take u tending to infinity, u<=(1-epsilon)N
  for fixed 0<epsilon<1, log A_i=o(u), Z>=2. For P_Z the
  valuations of x at all primes q<=Z, the law of (G,P_Z)
  tends in total variation to the product of its G marginal
  and independent valuations with tails q^(-j) at integers
  j>=0 iff log Z=o(u). The same holds with the actual P_Z
  marginal. Sufficiency extends to valuations on any fixed
  finite list of nonzero integer polynomials, with one shared
  uniform q-adic input per prime, independent across primes.
  (c) If uniformly for Y,L>=1 the number of positive x<=Y
  with min_(t>=0) T^t x>L is O(Y L^(-b)), b>0, their count
  restricted to each set below is O_a(Y L^(-a)/log(2Y)^h)
  for every 0<a<b. The sets are sums of two squares (h=1/2),
  primes x with all prime divisors of x+2 at least x^(1/10)
  (h=2), and x for which h fixed distinct integer shifts
  give primes (h>=1, including primes themselves). For
  shortcut 3x+1 one may take a=0.093689 using L15324(a)
  with its finite-place rational Subspace Theorem, integer
  checks and residue estimate T1. [map: T of L15405]
status: proved
tier: 0
depends_on: [L15324, L15401, L15405]
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15404_sieving_orbit_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_proof|_proof]]: Count the low words with a common list of sites and counts.
A translation randomizes small residues. Sieve the shared
quotient of several such words, then condition on the rare
residues needed to read the prime valuations.

[[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/evidence/_index|evidence/]]: Count residues of translated low words and compare the
moments from direct conditioning with tuple counts on
the same quotient progression.

***

**Keeping the quotient above $u$ digits gives an exact
threshold for independence of the small prime factors of
the start. A moment bound also transfers power savings to
sifted starts.**

## Statement

Use the map and hypotheses of
[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|L15405]]
with $D=1$ and the finite certificate. Thus $\ell,m\ge2$
are coprime, $p=1-1/\ell$, $\gamma=1-p\log_\ell m>0$, and
$$
 Tz=(m^{1_{j\ne0}}z+r_j)/\ell,\qquad j=z\bmod\ell ,
 \qquad J_t(z)=\sum_{0\le i<t}1_{\ell\nmid T^iz} .
$$
The integers $r_j$ satisfy $r_0=0$, $r_j\equiv-mj\bmod\ell$,
and $mj+r_j>1$ for $j>0$. The largest divisor prime to
$\ell m$ of
$\gcd((\ell-1)r_1,(r_j-r_1)_{1\le j<\ell})$
must be one. For each integer $b$ with
$0<|b|\le(\ell+1)\max_j|r_j|/(\ell^2-m)$
the certificate gives a residue of $z$ modulo $\ell^t$
at some date $t$ for which $z,z+b$ have equal sites and
counts at $t$. In particular this includes the
canonical maps $0\le r_j<\ell$, among them the shortcut
$T(2z)=z$, $T(2z+1)=3z+2$.

Take $X$ a positive integer tending to infinity and $x$
uniform on $D_X=(X,2X]\cap\mathbb Z$. Let $N=\log_\ell X$,
$u$ a positive integer, and $M=\ell^u$. Unmarked logs are
natural. Fix the map, $0<c<C$, and a positive integer $r$.
For $1\le i\le r$ use integer affine forms satisfying
$$
 \begin{aligned}
 z_i(x)&=A_i x+I_i,\qquad A_i=\ell^{s_i} a_i^0\ge1,\qquad
 s_i\in\mathbb Z_{\ge0},\quad \gcd(a_i^0,\ell)=1,\\
 c A_i X&\le z_i(x)\le C A_i X\qquad(x\in D_X).
 \end{aligned}
$$
For integers $n\ge u+\max_i s_i$ and $1\le K\le cX/(3M)$,
put $\tau(z)=\inf\{t\ge0:T^tz\le K\}$ and record
$$
 \begin{aligned}
 R(z)&=(T^nz,J_n(z),\tau(z),T^{\tau(z)}z,J_{\tau(z)}(z)),\\
 G&=(\lfloor x/M\rfloor,(R(z_i(x)))_{i=1}^r).
 \end{aligned}
$$
Use one symbol for the final triple if there is no entry.
All data are chosen before sampling. They may vary with $X$
within the indicated bounds unless fixed.

**(a) Sifted starts.** Fix $0<\beta,\nu<1$ and an integer
$B\ge1$. Take $u=\lfloor\beta N\rfloor$ and
$\log A_i\le(\log X)^{1-\nu}$. For each prime $q\le X$
take any proper set $\Omega_q$ of classes modulo $q^2$
projecting to at most $B$ classes modulo $q$. Put
$$
 S(x)=\prod_{q\le X}1_{x\bmod q^2\notin\Omega_q},\qquad
 V=\prod_{q\le X}(1-|\Omega_q|/q^2).
$$
Products and sums with prime index $q$ include primes dividing
$\ell$ unless restricted. For every fixed integer $k\ge1$,
uniformly in these data,
$$
 \mathbb E\!\left[\big(\mathbb E[S/V\mid G]\big)^k\right]
       \ll 1,\qquad
 \mathbb E[1_E S]\ll V\Pr(E)^{1-1/k}
 \quad(E\text{ determined by }G).                         \tag{1}
$$
At $k=1$ take the last power to be one. Constants may depend
on the fixed parameters and $k$.

**(b) Valuations.** Now take $u\to\infty$ with
$u\le(1-\epsilon)N$ for fixed $0<\epsilon<1$, and
$\max_i\log A_i=o(u)$. Let $P_Z=(v_q(x))_{q\le Z}$ for
$Z\ge2$. Write $\mathcal V_Z$ for the product law with
$\Pr(V_q\ge j)=q^{-j}$ at integers $j\ge0$. Then
$$
 d_{\rm TV}\big(\mathcal L(G,P_Z),
        \mathcal L(G)\otimes\mathcal V_Z\big)\to0
       \quad\Longleftrightarrow\quad \log Z=o(u).           \tag{2}
$$
Here total variation is half the sum of absolute mass
differences. The same equivalence holds with $\mathcal L(P_Z)$
in place of $\mathcal V_Z$.

For $\log Z=o(u)$ both comparisons hold for the joint list
of valuations of $f_1(x),\ldots,f_l(x)$ for any fixed finite
list of nonzero polynomials in $\mathbb Z[x]$. In the model,
at each $q$ evaluate them all at **one** uniform $q$-adic
integer, independently across primes. Use $v_q(0)=\infty$.
The convergence holds for any prescribed bounds of the
indicated little-oh sizes.

**(c) High minima.** Write $F(x)=\min_{t\ge0}T^tx$. Suppose
$\#\{1\le x\le Y:F(x)>L\}\ll Y L^{-b}$ for some $b>0$
uniformly in $Y,L\ge1$. For each fixed $0<a<b$,
$$
 \#\{1\le x\le Y:x\in\mathcal A,\ F(x)>L\}
       \ll_a \frac{Y L^{-a}}{(\log(2Y))^h} .                \tag{3}
$$
The choices of $\mathcal A$ are sums of two integer squares
with $h=1/2$, primes $x$ for which every prime divisor of
$x+2$ is at least $x^{1/10}$ with $h=2$, and the starts $x$
for which $x+d_1,\ldots,x+d_h$ are prime for fixed distinct
integers $d_i$, $h\ge1$. This includes primes at $h=1$,
$d_1=0$. Constants may also depend on the fixed data and
the assumed bound. For shortcut $3x+1$, (3) holds with
$a=0.093689$ on the inputs of L15324 (a).

## What it says

The site and count at $n$ determine the whole path and all
cumulative counts from then on. The entry record also covers
a first visit before $n$. The number $u$ of omitted input digits
can grow arbitrarily slowly in (2). The cutoff for independence
depends on that length even when $n$ is much later.

A small additive error in a comparison of laws can exceed
the probability of a rare event. In (1) the upper bound
decreases as a power of the event probability, with the
sieve factor $V$ retained.

## What it does not give

The bounds average over $G$. They need not control a single
chosen record. We give no uniform estimate as $k$ grows
and no asymptotic or lower count for prime tuples. The
necessity in (2) uses the quotient and the valuations of
$x$ itself. No such necessity is asserted for polynomial
lists or after dropping the quotient. The bounds do not
decide the fate of any individual orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|L14379]]
studies the posterior of a fixed mark or label when odd prime
valuations are read up to a moving cutoff. Its comparison
changes at the largest odd prime factor.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
keeps counts, endpoints, and first entries under conditioning
on one progression supported on fixed odd primes.
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]
compares prime and integer sampling for later records under
a hypothesis on primes in short intervals.

Here the comparison concerns **all** valuations up to $Z$,
including those at the base primes, jointly with a quotient
and the orbit records. The moment bound allows arbitrary
exclusions over a bounded number of classes at each prime.
It gives power bounds for the sifted populations without a
short-interval hypothesis.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown were searched for sieve moments,
sifted sets, prime sampling, Chen primes, prime tuples, sums
of two squares, barriers, valuations, small prime factors,
largest odd prime, Kubilius, and $\log Z=o(u)$. The comparison
concerns the results above. No external literature search or
priority claim is made.

## Standing

Recorded by Plasma AI at tier 0. The statements and arguments
come from a working text on prime starts by an Astra writer.
Separate Astra readers examined the moment and valuation
arguments independently of the writer and this card's author.
They had prior exposure to other questions and took the merger
estimate as given. The card's author (Astra) read both arguments
in full and derived (1)–(3) from the inputs below, using one
inclusion-exclusion argument for both sieves and the stronger
integer estimate for the numerical application. Those changes
are the author's. The cited results are taken as given.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|L15405 (a)]]
at initial count difference zero controls the change of the
low-word class under integer shifts. Its certificate applies
to the canonical maps.
[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_index|L15401]]
supplies only the elementary sum of $\log q/q$ in its proof.
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324 (a)]]
at offset one supplies the integer estimate for the numerical
case of (3). This case inherits its ineffective constants,
its residue input T1 at modulus three
(`ternary_digits_interval_sum` in
`paper/parts/p07_machinery/ternary_digits.tex`), and the
walk bound `walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
Its image estimate through
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
uses the three vector inequalities of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three in fixed dimension. The library
status is *claims checked*. The proof is imported. All claim
inputs are used at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_proof|proof]]
check the unconditional translation before reduction, the
prime-by-prime comparison with zero difference, and the
quotient progression shared by two resampled words.
The [[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/evidence/_index|finite checks]]
test the counting identities used in the argument.

## Roadmap

The two comparisons and the transfer are proved on the
stated inputs.
