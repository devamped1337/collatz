---
name: theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_proof
desc: |
  Match a single polynomial at the primes of all generators.
  The logarithmic losses sum over the generators even when
  their prime supports overlap. Apply the scale count to two
  sparse observation arguments at fixed accuracy.
tags: []
sources: []
created: 2026-12-26T10:15:44Z
updated: 2026-12-26T10:15:44Z
---

# theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_proof

***

For [[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_index|L15387]]
we bound the number of sizes at which frequency separation
can fail. The geometric and probabilistic choices are fixed
before the exponent on the unrestricted factor is chosen.
We use binary logs except for $\ln$.

Section 1 proves an initial count for the arithmetic
problem. Sections 2 through 6 transfer any such count
to the distribution and arrival estimates. Section 7
uses positive association to remove one logarithm.
Section 8 uses a local length estimate at different
orders of vanishing to obtain the linear bound.

## 1. An arithmetic bound for a fixed list

Fix an integer $d_0\ge1$ and real $c,\Delta>0$. Let
$\lambda_{hp}$, $1\le h\le r$, be any fixed list of finitely
supported probability distributions on the primes $p>3$.
Allow overlap. Write $P=3+r$ and $V=\{\infty,2,3\}$.

At an integer scale $T\ge2$ take $1\le d\le d_0$ nonzero
integer coordinates $x_j$ of modulus at most $2^T$, with
$$
           |v_2(x_j)-v_2(x_k)|\ge\Delta T\quad(j\ne k).
$$
At each $v\in V$ take any basis $\mathcal B_v$ of forms
with entries in $\{-1,0,1\}$ whose values on $x$ have
ordinary modulus at most $2^T$. Use $|p|_p=1/p$ and the
ordinary modulus at infinity. Choose a subset $D$ of the
coordinates and numbers $w_h\ge0$ satisfying
$$
 -\log |x_j|_p\ge T\sum_h\lambda_{hp}w_h
             \qquad(j\in D,\ p>3).                         \tag{3}
$$
Use zero weights for $D$ empty. Require
$$
 \sum_{v\in V}\sum_{L\in\mathcal B_v}\log |L(x)|_v
      -T |D|\sum_h w_h\le -cT.                            \tag{4}
$$

**Scale bound.** The number of values of $\lfloor\ln T\rfloor$
with a witness to (3) and (4) is
$O_{d_0,c,\Delta}(P\ln^2(2P))$. Apart from the fixed parameters
and the list of distributions, all data may vary with $T$.

A generator $Q_h$ in (1) gives
$$
 \lambda_{hp}=\frac{v_p(Q_h)\log p}{\log Q_h},\qquad
 w_h=\frac{k_h\log Q_h}{T}.                                \tag{5}
$$
It suffices that $\prod_h Q_h^{k_h}$ divide each coordinate
in $D$. For example with $35$ and $55$, the order at five
must cover the **sum** of the two exponents.

We use the proof of
[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof|L15365]]
with the following changes. Sections cited within this
arithmetic argument refer to that proof unless stated
otherwise. We use its height conventions and normalized
derivatives.

### 1.1. Uniform bounds for the local weights

Index the three ordinary filtrations by $V$ and the remaining
$r$ by $h$, using $v$ for any index when convenient. At an
ordinary index use the weights $-\log |L(x)|_v/T$.
Every integral relation of sup norm less than $2^{\Delta T}$
is trivial, by the unique smallest binary order among the
nonzero terms. Thus no indicated form vanishes. All these
weights are in $[-1,1]$. At $h$ use the coordinate basis,
giving weight $w_h$ to forms from $D$ and zero to the others.
These are formal weights. We will apply the product formula
only at actual places.

At block $i$ (a witness at scale $T_i$), let $a_{iv}$ be
the maximum absolute weight at index $v$. Summing (3) over
$p$ for one coordinate in $D$ gives $\sum_h w_h\le1$ by
integer factorization. Thus
$$
         \sum_v a_{iv}^2\le \sum_v a_{iv}\le4 .
$$
The whole space of forms has slope at least $g=c/d_0$ by
(4), where the degree is the sum of the filtration weights
over all indices and the slope is the degree divided by
the dimension.

As in Section 3.1 there, take the maximizing space $W_i$ of greatest
dimension. Its uniqueness follows by adding maximizers, and
conjugation gives rationality. Only finitely many such spaces
occur independently of $P$. Record the dimension and the
intersection dimensions with all spans of subsets of the
finite set of possible original forms. A second maximizer
with the same record would have equal slope and dimension
for the first system, so would be the same space. Fix an
integral basis of each possible space. Its values give
transformed integer coordinates $y_i$, with $y_i\ne0$ at
all sufficiently large scales by the relation bound.

For each possible induced flag choose an adapted rational
basis of $W_i$. Include the expressions of the basis both
in the transformed coordinates and as combinations of the
original forms of at least the assigned weight. This is a
finite collection depending only on $d_0$. One constant
$B_*\ge1$ suffices for the joint affine coefficient heights
and for the log losses in Section 3.1 at the three ordinary
places. Let $b_p$ be the log of the maximum of one and all
the $p$-adic coefficient moduli in this collection. We also
have $\sum_{p>3} b_p=O_{d_0}(1)$ by the fixed denominators.
For all $h$ use the same rational basis beginning with a
basis of
$$
 U_i=W_i\cap\operatorname{span}\{X_j:j\in D_i\}.
$$
This works also for a zero weight at some $h$.

Section 3.2 applies with $\beta=\mu+30P$ for maximal
slope $\mu$. Indeed the dimension inequalities summed over
the filtrations use the subtraction of $30$ once per index.
The metric and quotient argument uses only those inequalities
for a finite family of flags. Its conclusion is that on
every nonzero common quotient in symmetric degree $r_i$
the mean weights sum to at least $r_i\mu\ge r_i g$.
No uniform estimate for a minimizing metric enters the
argument.

### 1.2. A common cutoff

Take $m=\lceil C_1P\ln(2P)\rceil$ blocks and put $b=m^3$
in Section 5. Here $C_1$ is a sufficiently large constant
depending only on $d_0,c,\Delta$. Take positive integer
degrees $r_i$ with $r_iT_i=R$ and put $S=\sum_i r_i$.
Arbitrarily large common multiples are allowed. Let
$X=\prod_i X_i$ be as there, each factor irreducible, containing
$y_i$, with a dense set of points of affine height at most $H_i$.
Write $y=(y_i)$.

In Section 5.1 choose the counting bases simultaneously
adapted to derivative order on $X_i$ and to the local
weight filtration. For the $r$ extra indices use **one**
such basis in each block. Adapt to order and the filtration
by the number of factors from $U_i$ in a monomial. The
filtrations at all $h$ are rescalings or coarsenings of
this one. A vector of level $l$ has normalized score
$lw_{ih}/r_i$ at $h$, writing $w_{ih}$ for the weight in
block $i$. Its expansion in the common rational basis uses
only monomials with at least $l$ factors from $U_i$.

Give order $k$ mass $2^{-bk/r_i}$ per basis vector and
normalize in each block. The order law is the same at
every index. The mixture over quotients by orders $>k$
in Section 5.1 now gives
$$
           \sum_v\nu_v\ge mg
$$
where $\nu_v$ is the expected sum of normalized scores over
the blocks. Take the product law over blocks at each index.
Set
$$
 A_v=\sum_i a_{iv}^2,\qquad
 \rho_v=\sqrt{2A_v\ln(8192P)} .
$$
Call a product bad at $v$ if its score sum is strictly
below $\nu_v-\rho_v$. This has probability at most
$1/(8192P)$. Indeed each score lies in $[-a_{iv},a_{iv}]$.
The second derivative of its log moment generating function
(using $\ln$) is the variance under exponential weighting,
at most $a_{iv}^2$. Center, integrate twice and sum over the
independent blocks. For $A_v>0$ use the exponential bound
with parameter $-\rho_v/A_v$. For $A_v=0$ no product is bad.
By Cauchy-Schwarz, increasing $C_1$ as needed,
$$
 \sum_v\rho_v\le\sqrt{8Pm\ln(8192P)}\le mg/2,\qquad
                         mg/2-30P>1 .
$$

Write $D'=\sum_i k_i/r_i$ for the order of a basis product.
With $Z$ the common sum of $2^{-bD'}$, Section 5.1 bounds
the probability of $D'>1/2$ by
$2^{-b/4}(4m)^{md_0}<1/2$. For integers $1\le j\le b$ let
$J(j)$ count products with $D'\le j/b$, and $J_0(j)$ those
with $D'\le (j-1)/b$. Write $U(j)$ for the sum over indices
of bad counts through $j/b$. Geometric summation as there gives
$$
 \begin{aligned}
 \sum_j 2^{-j} J(j)&\le2Z,\\
 \sum_j 2^{-j} U(j)&\le2Z/8192,\\
 \sum_j 2^{-j} J_0(j)&\ge Z/8 .
 \end{aligned}
$$
Since $2/64+20/8192<1/8$, some $j$ gives
$J_0>J/64+10U$, suppressing $j$. Set $a=j/b$.

### 1.3. One polynomial for all the extra primes

As in Section 5.2 quotient by vanishing of all normalized
derivatives of weight $\le a$ throughout $X$. Its dimension
is $J$, and the quotient with cutoff $a-1/b$ has dimension
$J_0$. In the first quotient use at each ordinary place
the span of the images of rational local monomials meeting
its score cutoff. Its codimension is at most that place's
bad count, by expansion of the good counting basis products.

Use a fourth span if $r>0$. Require each monomial in it
to meet **all** $r$ extra score cutoffs. Indeed delete from
the common counting basis through weight $a$ the union of
the bad products over $h$. Every surviving product expands
into monomials meeting all the cutoffs, by the factor
levels of the preceding subsection and nonnegativity of $w_{ih}$.
Thus the codimension of this span is bounded by the sum
of those $r$ bad counts. This gives a common expansion
even if the supports overlap.

All codimensions sum to at most $U$. Choose independent
monomial images spanning each space. Match their linear
combinations to the one at infinity. The solutions identify
with the intersection, of dimension at least $J-U$.
Forbid zero image in the smaller quotient. This removes a
subspace of dimension at most $J-J_0$, so we can use
$u=\lceil J_0/2\rceil$ in Section 4, with $L\le4J$ unknowns
and $L/u\le512$.

Section 5.3 gives matching polynomials $F_v$ for $v\in V$
and $F_*$ for the fourth span when present. For some fixed
$C_2$ we may budget
$$
             A_0=m^{C_2}\left(B_* S+\sum_i r_i H_i\right)
$$
for their heights and the positive log costs below. Each
matching row compares only two lists, with the point and
coefficient heights as there. Take large enough multiples
after fixing the varieties to absorb the additive field
constant into $S$. We have $L\le4d_0^S$. The joint affine
height of the coefficients in the local monomial bases and
the height after expanding into standard coordinates are
covered by this allowance. Assume $A_0<R/2$.

Fix $\alpha$ with $|\alpha|_{\mathbf r}=\sum_i|\alpha_i|/r_i\le a$.
The normalized derivatives of this order at $y$ agree.
Suppose it is nonzero. At an ordinary place, using $F_v$
as in Section 5.3, the log modulus bound includes the term
$$
              -R(\nu_v-\rho_v-30|\alpha|_{\mathbf r}).
$$
Indeed each differentiated factor loses at most $30$ in
weight before multiplication by its $T_i$.

At each prime $p$ in the union of the supports use $F_*$.
For a rational adapted form from $U_i$ at $y_i$, (3)
and its expression in the original coordinates bound its
log modulus by
$$
              b_p-T_i\sum_h\lambda_{hp} w_{ih}.
$$
For the other forms the upper bound is $b_p$. Each term
in the normalized derivative removes $|\alpha_i|$ factors
in block $i$ and loses at most $|\alpha|_{\mathbf r}$ of
the normalized score at **each** $h$, since $w_{ih}\le1$.
Thus the log bound at every embedding over $p$ includes
$$
 -R\sum_h\lambda_{hp}
       (\nu_h-\rho_h-|\alpha|_{\mathbf r})+S b_p .
$$
This applies to each term before summing. In particular
we use the total valuation in (3) just once at $p$. Summing
over $p$ gives the loss for each index with coefficient
$\sum_p\lambda_{hp}=1$, and $S\sum_p b_p=O_{d_0}(S)$.

At each embedding also charge the log of the maximum of one
and all coefficient moduli on the unexpanded lists.
Use integrality of $y$ and the multinomial coefficients
at the remaining primes, charging denominators of the fixed
forms as above. The three ordinary estimates cost in addition
$O(B_* S)$ for the forms and $O(\log(2L)+S\log(2d_0))$ at
infinity for expanding and summing. Averaging over embeddings
and adding over places, all these costs fit $A_0$ with a
sufficiently large fixed exponent. The product formula gives
$$
          0\le -R(mg-\sum_v\rho_v-30P)+A_0<0 .
$$
This proves the matching conclusion of L15365 (6) for
$F=F_\infty$, since every tested derivative at $y$ vanishes
and some derivative of weight at most $a-1/b$ survives on $X$.

### 1.4. Counting scales

Use $s=4m$ increasing scales, total transformed dimension
$s\le N\le sd_0$, and in Section 6 put
$$
       h=4d_0,\qquad
       \theta=\frac1{4b(h+1)(N+1)} .
$$
The elimination bound $E$ of Section 2 satisfies
$\ln E=O(m\ln(2m))$. Require successive scale ratios at
least $(2m)^{C_3}$ with $C_3$ sufficiently large. Thus at
each persistent component in Section 6.2 the number of
blocks failing to split off individually is at most
$$
 \frac{2N\ln((N+1)N/\theta)}{C_3\ln(2m)}\le s/16
$$
by Section 2.4. Use the heights and tolerances
$$
 B_j=B_*(m^{C_4}E)^{j+1},\qquad
 \tau_{j,l}=\frac1{2b}-(j(N+1)+l)\theta
$$
for $0\le j\le h$, $0\le l\le N+1$, with $C_4>C_2+4$.
As in Sections 6.1 and 6.2 impose at height $B_j S$
the index requirements at $y$ with loss $\tau_{j,l}$,
where $S$ now uses the full $s$ blocks. All degrees admit
common multiples since the scales are integral. At each
height one of the $N+1$ successive inclusions preserves
the chosen component, giving the derivative margin $\theta$.
Its individual factors have dense points of heights at most
$H_i=E(B_j+2)S/r_i$.

At some transition from $j$ to $j+1$ at most $N/h\le s/4$
projection closures change. After discarding failures of
splitting at either height, at least $5s/8$ unchanged factors
remain. Use any $m$ in the matching argument. Its height
cost is at most
$$
 m^{C_2}\big(B_*+mE(B_j+2)\big)S\le B_{j+1}S .
$$
Since $h$ is fixed, $\ln B_h=O(m\ln(2m))$.
Require $\ln T_1\ge C_5m\ln(2m)$ with fixed $C_5$ large.
Then $B_h S/R\le B_h s/T_1<1/2$, independently of the
chosen multiple, as required. Section 6.3 now gives a
contradiction. Complete $F$ by coordinate powers nonzero
at $y$ on unused blocks. Its index at $y$ is at least $a$,
but on the next component at most $a-1/b$ since the same
product splits off there. The imposed loss is at most $1/(2b)$.

Below this initial height there are only $O(m\ln(2m))$
indices. Above it select occupied indices greedily with
gaps at least $1+\lceil C_3\ln(2m)\rceil$. There are fewer
than $4m$ selections, each covering $O(\ln(2m))$ indices.
This proves the claimed $O(P\ln^2(2P))$.

For a lower example take any odd $T\ge3$ and one generator
$2^T-1$. Use $x=(2^T,2^T-1)$ with $D=\{2\}$, exponent one
in (5), coordinate bases at two and three and
$(X_1,X_1-X_2)$ at infinity. The order gap is $T$, and
the left side of (4) is $-\log(2^T-1)\le-T/2$. Thus a
fresh generator can work at arbitrarily high indices.
Putting together $r$ such generators for $r$ distinct
indices and using one at a time shows the linear lower
bound for the arithmetic problem.

## 2. Common reduction for the two applications

Each use has a fixed finite bound on the number of
observed runs of bits. After joining touching cells, let
$l_0$ be the initial run length, zero if absent. The other
runs start at $t_i>0$ with lengths $l_i$. In the progression
variable after fixing the initial run, the frequencies are
$$
        C_i=q3^{a_i}2^{l_0-t_i-l_i}
$$
with integral $a_i\ge0$. At a failure of separation take the
nonzero terms $h_i C_i$ of the integer Fourier vector, not
all zero, and the negative of a nearest integer $M$ to their
sum if $M\ne0$. Let $B$ be the maximum modulus of these
coordinates. Clear by the largest binary denominator. If
$|h_i|\le2^{l_i+\omega}$ and the positive gaps exceed
$2\omega$, the binary orders before clearing lie in
$$
        [l_0-t_i-l_i,\ l_0-t_i+\omega]
$$
for the frequency terms, and in $[0,\infty)$ for $M$.
The gaps include that after the initial run, or from zero
when it is absent. The intervals are separated by at least
$\omega$. Clearing preserves these gaps.

Use coordinate bases at two and three. At infinity replace
a coordinate of modulus $B$ before clearing by the sum of
all coordinates. Its coefficient there is one, giving a
basis. For (3) take $D$ to consist of the frequency terms,
excluding $-M$. Each cleared frequency term is divisible by
$q$. Use (5). As the power used to clear cancels, the left
side of (4) is at most
$$
 \begin{aligned}
 &\log|\textstyle\sum_i h_i C_i-M|+
          \log\frac{\max(1,|M|)}{B}\\
 &\qquad +\sum_{h_i\ne0}\log |h_i|+d\log q_0 ,             \tag{6}
 \end{aligned}
$$
where $d$ counts all coordinates. Indeed the powers of
two and three cancel in the coordinate product, and the
subtraction in (4) pays $\sum_h k_h\log Q_h$ for every
frequency term. The largest possible remaining charge per
term from $q$ is $\log q_0$. This also works after adjoining
an arbitrary power of three to $q$.

More generally one can prescribe the list of distributions
in Section 1 and allow any masses $b_h\ge0$ with
$\sum_h\lambda_{hp}b_h\le v_p(q)\log p$ for each $p>3$.
Use $w_h=b_h/T$ and replace $\log q_0$ in the bound and
hypotheses by
$$
             \log q-v_3(q)\log 3-\sum_h b_h .
$$
This follows from (3) and the same calculation. We need only
the integer generators below.

Let $U$ be the original size, $X$ in (a) and $R$ in (c).
In each application the order gaps and the negative of (6)
are at least fixed positive multiples of $\log U$ on a
failure. The log sizes after clearing are $O(\log U)$,
including the basis values. Thus take
$T=\lceil C_6\log U\rceil$ with fixed sufficiently large
$C_6$, and positive uniform $c,\Delta$ in Section 1. One
index $\lfloor\ln T\rfloor$ covers only a bounded number
of $w(U)$. This charges all failures together, even if there
are many possible translations, moduli, bit strings or
candidate dates. The thresholds for all other estimates
will be independent of the list, adding only a bounded
number of early indices.

## 3. The comparison above the threshold

We use the joint construction in
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_proof|L14125, Sections 1 to 4]].
Its arithmetic step is the sparse observation in
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, Section 2]].
We give the new separation and specify how to fix the
comparison parameters. First take $\ell=0$ and compare
the terminal pairs only.

Write $S=N-\log q\ge(1-\beta)N$. Let $\delta_0$ be the
stopping parameter in L14125, with
$(1-\delta_0)/\nu<\eta/3$, and $\epsilon_0$ the small gap
there. Take $A=1-\delta_0-\tau>0$, $\tau=\nu\epsilon_0$ with
a bin, and $A=1-\delta_0$, $\tau=\delta_0$ without a bin.
Use $a_i=t_i/2-\lceil S^{2/3}\rceil$, nonnegative for
large $S$ at positive starts in a fixed subdivision.
The sparse budgets give
$$
 \nu t_i-\log q\le AS+O(1),\qquad
 l_0+\sum_i l_i\le\tau S/32 .
$$
Choose $\omega=\lambda S$ with $\lambda>0$ small enough
for the gap condition in Section 2 and
$l_0+\sum_i(l_i+2\lambda S)\le\tau S/16$.

At failure of L13794 (2) the distance to $M$ is at most
$2^{-(A+\tau/2)S}$. For $M\ne0$ the ratio in (6) is at most
one. For $M=0$ use $B\ge2^{-AS-\tau S/32-o(S)}$ from any
participating frequency. In either case (6) is at most
$$
                -13\tau S/32+o(S)+d\log q_0 .
$$
It suffices to require $d\log q_0\le\tau S/8$. All run
starts and lengths and $\log q$ are $O(N)$. Thus the log
sizes after clearing are $O(N)$ as well. Section 2 supplies
the exception count.

Off these indices Fejér smoothing in L13794 applies directly.
For instance the nonconstant Fourier coefficients are
$O(2^{l_0-\tau S/4})$ with at most $2^{\tau S/16}$ of them.
Subexponentially many fractional cuts per word are allowed.
If there is only an initial run, odd stride and counting
already give the estimate. Thus sparse words can be
compared with independent fair words and the bin at the
same error as there.

Here are the remaining dependencies and order of choices.
The sparse observation is for the common $x$ alone.
The carry and delay comparisons of L14125 (4), (5) and
the composition calculation in its Section 3 use that
observation and
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|the pair estimates of L13744(b1)]].
For the carries the word shifts have log cost
$O(1+S^{2/3}+\max_i\log s_i)=o(S)$ independently of the
intercepts. Each comparison uses only the indicated word
and its partition. The common resampling in L14125, Section 3
therefore retains its $O(\sqrt n)+o_n(1)$ bound on summed
squared changes at subdivision $n$, with $o_n(1)$ tending to
zero as $S$ grows for fixed $n$. In particular projection to
subsets of size at most $n^{3/4}$ costs $O(n^{-1/8})+o_n(1)$
in second norm. These arguments impose no further restriction
on $q$.

Fix the desired terminal test error. In L14125, Sections 1
and 4, first choose a small initial trimming fraction and
a small grid error $\zeta$ so the trimming and $12\zeta$
costs fit within half the allowance. Choose the finitely
many grids and then $\epsilon_0$ as there, keeping the last
delay cost within the grid error. For these choices the
number of intervals and grid itineraries is bounded before
choosing $n$. Now fix $n$ large enough for the total
projection cost to fit the remaining allowance with slack,
and for twice the number of intervals times $n^{3/4}$ cells
to obey the sparse length budget. The unbinned comparisons
of individual intervals obey their separate length budget.
All positive cell lengths and gaps are then at least fixed
positive multiples of $S$.

Only now take $\delta>0$ small enough to ensure
$d\log q_0\le\tau S/8$ throughout. The dimension is bounded and
$\tau,\lambda,S/N$ have positive uniform lower bounds.
With this fixed subdivision the remaining errors tend
uniformly to zero off the indicated indices. In L14125
the terminal bin comparison uses slope
$2^{-(1-\delta_0)S+o(S)}$ in the progression variable.
Neither the number of test values nor the translations
enter its floor-jump bound. Thus the terminal
test comparison between classes, and then against their
mixture, holds at the fixed accuracy. For even slopes
remove $v_2(s_i)=o(N)$ deterministic steps in each argument
as in L14125, Section 4. The transformed odd slopes still
have uniformly sublinear log, and the earlier common date
still works with half the margin.

### 3.1. Low bits and visit records

Use L14125, Section 6. Replacing the observed bits by
uniform bits costs $O(2^\ell q/X)=o(1)$ per experiment.
Given those bits write $x=x_0+2^\ell v$ with $x_0$ the first
allowed integer in the unrestricted interval and $0\le v<M$,
$M=X2^{-\ell}+O(1)$. Outside a set of bits of probability
$o(1)$ we have $g_i=J_\ell(Y_i)=\ell/2+o(N)$ for all $i$,
by parity coding after at most $v_2(s_i)$ fixed letters.
A deviation allowance $N^{2/3}$ beyond those letters gives
a deterministic envelope. Put $u=\min_i g_i$. The arguments
after $\ell$ steps become
$$
        T^\ell(Y_i(x_0))+s_i3^{g_i-u}z,\qquad z=3^u v .
$$
On $[0,3^u M)$ compare the two classes of moduli $3^u$ and
$3^u q$ against the full interval. The log length
$N'=\log M+u\log 3$ satisfies
$$
 \begin{aligned}
 N'-\log(3^u q)&=N-\ell-\log q+o(1)\ge(1-\beta)N+o(1),\\
 p-\ell&\ge\log(3^u q)/\nu+\eta N-o(N).
 \end{aligned}
$$
Thus $N'\asymp N$, the slopes still have sublinear log,
and both comparisons work with fixed smaller margins.
Use a small enough error for each. Decrease $\delta$ to
meet the new residual budgets in terms of the original $N$.
The extra powers of three are free in (6). Restore the
counts and average over the observed bits.

For first visits use L14125, Section 7, at
$$
 h=\lceil(\ell+\log q)/\nu+\sigma N\rceil,\qquad
 0<\sigma<\min(\eta,(1-\beta-\xi)/\nu).
$$
In that proof (9) bounds the unrestricted probability of any
set $V$ of endpoints of one argument by
$$
             o(1)+|V|2^{-N+\nu h+o(N)} .                    \tag{7}
$$
This uses only its Section 5 with $q=1$. A visit to a
designated site by $h$ puts the endpoint in a set of at
most $(h+1)X^\xi$ sites per form, of total probability
$o(1)$ by (7). Use the upper comparison at $h$ for the
joint pairs and bits with error at most $e/4$. The union
of these endpoint events thus has probability at most
$e/4+o(1)$ in the prescribed class. Off the events, the
pairs at $h$ determine the terminal data and every first
visit by deterministic continuation, including absence.
This proves (a) after absorbing the small errors. There
were only finitely many fixed margin and error choices, so
we take their minimum exponent and sum the exceptional counts.

## 4. The unrestricted lower comparison

For (b) the distance is at most the input distance
$1-1/q+O(1/X)$. Consider one $Y=sx+a$. Pass to any
subsequence along which $(\log q)/N$ has a limit.

If the limit is zero, no prime restriction enters L14125 (8).
The initial block there uses only odd stride after removal
of the even part of $s$. At each subsequent boundary $t\asymp N$
the step bound in its proof uses
$q s 2^{-\nu t+o(N)}=2^{-\Omega(N)}$. Thus continue the
observed endpoint to $h=\lfloor\ell/\nu-\eta N/2\rfloor$,
which satisfies $h\ge p$ and $h\asymp N$ in the nonempty
lower range. The recovery argument at the end of Section 6
of L14125 now applies in both experiments. In detail,
given the endpoint $z$ and the low bits $b_0$, list
candidates $(Y,j)$ with
$$
 \begin{gathered}
 Y\equiv sb_0+a\bmod 2^\ell,\qquad |j-h/2|\le\epsilon' N,\\
               0\le z-3^j2^{-h}Y\le2^{\epsilon'N}.
 \end{gathered}
$$
Use $(1+2\log 3)\epsilon'<\nu\eta/2$. The true pair is
present with probability $1-o(1)$ by that estimate.
Two candidates of counts $j,j+d$ with $d\ge0$ satisfy
$$
        |Y-3^dY'|\le H_1=2^{\nu h+(1+\log 3)\epsilon'N}.
$$
For $d=0$ the congruence forces equality. For $d>0$ the
distance of $(1-3^d)(sb_0+a)$ to zero modulo $2^\ell$
must be at most $H_1$. Counting the translated residue
subgroup bounds the cost for uniform bits by
$(2H_1+3^d s+1)2^{-\ell}$. Sum over $d\le2\epsilon'N$
and use the bit marginal estimate to obtain $o(1)$. Thus
we can recover $x$ and test its residue up to vanishing error.

If the limit is positive, take $\log q\ge c_1 N$ for fixed
$c_1>0$ and continue to
$$
 h=\lfloor(\ell+\log q)/\nu-\lambda' N\rfloor,\qquad
 0<\lambda'<\min(\eta,c_1/\nu).
$$
Use the low bit reduction with $u=J_\ell(Y)$. For typical
bits $h-\ell$ lies above the threshold for $3^u$ and below
that for $3^u q$, with linear margins. For the first class
use the terminal comparison of Section 3 with the empty
list, $q_0=1$. Its error tends to zero because each fixed
tolerance has only finitely many exceptional indices and
$N'\asymp N$. For the second class use only its support size,
at most $2^{N'}/(3^u q)+1$. Under the unrestricted law of
the lifted interval its endpoint support has probability
at most
$$
  o(1)+\left(\frac{2^{N'}}{3^u q}+1\right)
             2^{-N'+\nu(h-\ell)+o(N)}=o(1)
$$
by (7) on that interval. Hence the endpoint laws are
asymptotically disjoint given typical bits. The bits are
observed, so averaging gives distance $1-o(1)$. In both
cases continuation cannot increase distance. This proves
(b) by the subsequence test for uniform convergence.

## 5. Guarded counts and strict first visits

We give the arithmetic and precision changes to
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_proof|L14134's first visit proof]].
The paper inputs below are in `paper/parts/p04_backward_tree/`.
We use the proof of the guarded comparison in
`predecessor_local_limit.tex` and the reduction in
`first_arrivals_uniform.tex`. We first work at the inner
duration and count $H,n$. Write $\theta=\log 3$,
$N=H-\theta n$ and $K=N-\log q$ locally, so $K$ here
denotes the remaining log sample size. In this application
$H\asymp N\asymp K$, $H=2n+O(\sqrt n)$.

### 5.1. The frequency loss

Prime support is used in `ll_observations` for the step
between runs. There the frequencies in Section 2 have
$a_i=t_i/2+o(K)$, integral and eventually nonnegative. At the
fixed observation budget $\xi>0$ and log sample span $G$
in the progression variable, the hypotheses give
$$
 G\ge20\xi K,\qquad G+\log q-\nu t_i\ge20\xi K,\qquad
                       \sum_i l_i\le\xi K .
$$
Choose $\omega=\delta' K$ with $\delta'>0$ small enough
for the gap condition and $\sum_i(l_i+2\delta' K)\le2\xi K$.
At failure of the distance estimate $2^{-G+6\xi K}$,
(6) is at most
$$
    -G+8\xi K+\log\frac{\max(1,|M|)}{B}+d\log q_0 .
$$
Before the last charge this is at most $-12\xi K$ if $M\ne0$,
and at most $-11\xi K+o(K)$ otherwise, since
$B\ge2^{-G+19\xi K-o(K)}$ from any nonzero frequency.
Thus $d\log q_0\le\xi K$ suffices. This covers the single-run
variant with changes of exponent bounded by $H^{4/5}$ in
`ll_cover`. All log sizes after clearing are $O(K)$.

### 5.2. Why a fixed error suffices

Use `ll_odd_modulus` (2) with target $y'$ and a class of
starts modulo odd $q$. We want a lower bound of order
$2^N/(q\sqrt H)$ for the number of guarded words, uniformly
in $y'$ above the offset bound in the ternary class
of `ll_guarded_counts`.
Write $\beta(y')$ for its unrestricted coefficient and
$p_H(n)=2^{-H}\binom Hn$. In units $2^N/q$ the main term is
$\beta(y')p_H(n)$. The reduction selects $\beta(y')\ge1/4$.
For $|H-2n|\le A\sqrt n$ the central binomial estimate gives
$p_H(n)\ge c_A/\sqrt H$ with $c_A>0$. Total normalized error
at most $c_A/(8\sqrt H)$ leaves at least half the main term.

In `predecessor_local_limit_comparison` take the guarded
offset interval $I=[0,M_0+1)$ with $M_0$ the uniform bound
on the offsets. Its two row bounds hold with parameters
$B=w=M_0+1$ in the paper's notation. Thus
$\Delta=B/(w\sqrt H)=1/\sqrt H$. The unrestricted estimate
in `ll_guarded_counts` has normalized error $o(\Delta)$.
For the class comparison the weighted trial error is
$O(\zeta\Delta)+o_\zeta(\Delta)$ with trial tolerance $\zeta$.
Take $\zeta$ small first, then choose the grids and final
gap in that proof. At these fixed choices the number of
lists and blocks is bounded. Fix the subdivision $p$ large
enough for the sparse length budget and to fit the sum of
$O(p^{-1/8}\Delta)$ replacement errors inside the remaining
tolerance with slack. The other errors at fixed subdivision
are $o_p(\Delta)$.

These steps use `ll_observations` with $\xi=1/1000$ or
$\xi=\nu\varepsilon_1/100$ where $\varepsilon_1>0$ is the
fixed final gap ratio. The numbers of runs are bounded,
and positive gaps have fixed positive lower bounds in units
of $K$. Thus a single sufficiently small positive bound
on $\log q_0/K$ ensures the required loss in Section 5.1
for every use. Outside the exceptional indices the
separation estimate gives the exponentially small smoothing
errors of `ll_observations`. Those errors absorb the
subexponential partitions and polynomial candidate counts.
All remaining estimates are uniform in the prime list. For
$q=1$ the unrestricted estimate alone suffices.

### 5.3. Restoring the prefix and the final segment

Return to duration $H_0$, count $n_0$ and modulus $m=2^jq$
as in `eng_first_visit_supply`. Use $W=2^{H_0}/3^{n_0}$,
$i=J_j(a)$ and fixed $A_0'>0$, $0<\eta<1$ with
$$
 \begin{gathered}
 |H_0-2n_0|,\ |2i-j|\le A_0'\sqrt{n_0},\\
 m\le W^{1-\eta},\qquad 2^{-\sqrt{n_0}}\le\zeta\le1/4.
 \end{gathered}
$$
Here $\zeta$ is the desired offset width. The prefix
bijection `ll_words_progressions` in `inverse_words.tex`
reduces to a class modulo $Q=3^i q$. Use the last $g$ steps
of `first_visit_guard_reduction`. Their start is
$y'=(2^g y-1)/3>M_0+1$ in the fixed class with
$\beta(y')\ge1/4$. This is possible with
$g=\log(1/\zeta)+O(1)$ since two generates the units modulo
each power of three. The segment takes one odd step followed
by $g-1$ halvings. At $H=H_0-j-g$, $n=n_0-i-1$ the inner
budget is exactly
$$
 K=H-\theta n-\log Q=\log W-\log m-g+\theta.
$$
We have $K\gg\log W$ since $g=O(\sqrt{n_0})$. Also
$n\ge(1-\nu)n_0-O(\sqrt{n_0})$ and
$|H-2n|=O(\sqrt n)$, so $H\asymp n\asymp\log W$.

The extra factor in $Q$ is a power of three. Thus
$q_0\le W^{\delta'}$ with a sufficiently small fixed
$\delta'>0$ ensures the budget of Section 5.1.
Section 2 applies with original size $W$ uniformly over
these choices. Outside the resulting exceptional indices
Section 5.2 gives the required lower count. In fact
`first_visit_guard_reduction` uses only half the guarded
main term. The normalization is
$$
              \frac{2^{H-\theta n}}Q
              =3\cdot2^{-g}\frac Wm\asymp\frac{\zeta W}m .
$$
The reduction therefore gives $\gg\zeta W/(m\sqrt{n_0})$
starts in the prescribed class with
$$
 \begin{gathered}
 T^{H_0}x=y,\quad J_{H_0}(x)=n_0,\quad (y-\zeta)W<x<yW,\\
 T^{H_0-b}x>2^{b/16}y\qquad(1\le b\le H_0).
 \end{gathered}
$$
Here the guard bounds the number of odd departures in every
suffix of length $b$ of the inner word by $11b/20+32$. The
offset and height inequalities in that reduction use only
this guard, the central bounds and the full margin on $m$.
They make no further demand on prime factors.

### 5.4. Placing the first visits

As in L14134 put $L=\log R$ and choose $0<\zeta\le1/4$ and
$0<\sigma<1$ with $(1-\zeta)2^{-\sigma}>\alpha$.
Use $v_1,v_2$ trisecting $(u_1,u_2)$. Take all integers
$n_0$ with
$$
 \begin{gathered}
 v_1\sqrt L\le\theta(n_0-L/(2\nu))\le v_2\sqrt L,\\
 b=\{L+\theta n_0\}\in(0,\sigma),\qquad
 H_0=\lfloor L+\theta n_0\rfloor .
 \end{gathered}
$$
There are $\gg\sqrt L$ choices. Indeed a fixed multiple of
irrational $\theta$ is at distance strictly between zero
and $\sigma$ from an integer, and finitely many multiples
of that step leave all circular gaps below $\sigma$.
This proves a uniform bound on the waiting time for the
fractional part condition.

For each choice $W=2^{-b}R$, and
$H_0-L/\nu=\theta(n_0-L/(2\nu))-b$ gives the desired window.
The central and prefix conditions hold with fixed $A_0'$.
Use $\eta=\epsilon/2$, since $R/2<W\le R$.
Likewise $q_0\le R^{\delta'/2}$ suffices. The inner scales
are all comparable to $\log R$. Thus we enlarge the
exceptional index set by a bounded distance once, without
multiplying by the number of counts. Each choice contributes
$\gg R/(m\sqrt L)$ starts with
$x>(1-\zeta)yW>\alpha X$ and $x<yW\le X$.
Strict first visits make the resulting sets disjoint,
even for a periodic target. Summing proves (c).

## 6. Consequence for a progression

In [[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_proof|the proof of L15017(i)]]
fix $A,B,d$ as there and write $N$ for the sample count.
For a fixed list, allow (1) with $q_0\le N^\rho$ for some
fixed $\rho>0$, keeping $m\le N^B$. Indeed that proof
uses the odd modulus $Q=3^i q$ and a target $w$ prime to
three after the prefix. Its size parameter satisfies
$$
 R=2QN/w,\qquad R/Q\ge N^{1-d}/2,\qquad
 R\le2N^{1+B\log 3}.
$$
Apply (c) at $j=0$, $\alpha=3/4$, with the fixed margin
and upper time window of that proof. For the resulting
$\delta$ take $\rho=(1-d)\delta/2$. This gives the same
lower supply and hence the same conclusion of (i) for all
sufficiently large $N$ at each fixed list. If one needs
every fixed $A$, the analogue of (2) in $N$ suffices by
choosing a finite prime set separately for each $A$.
This argument supplies no positive $\rho$ uniform over
unbounded $A$.

## 7. A smaller exceptional set by positive association

The scale bound in Section 1 holds with
$$
                  O_{d_0,c,\Delta}(P\ln(2P))
$$
in place of $O_{d_0,c,\Delta}(P\ln^2(2P))$. Hence the
exceptional sets in (a) and (c) can each be taken to have
size at most $CP\ln(2P)$ with the same parameter dependence.
The list of distributions may still have overlapping supports.

We keep a smaller fraction of the products at the extra
indices. This fraction can be exponentially small in $r$.
We choose the three ordinary cutoffs so that the fraction
lost at the ordinary places is even smaller. The resulting
increase in the height allowance fits the scale bound.

### 7.1. The two probability estimates

Use Section 1.1 and put
$$
 t=\min(g/16,1/8),\qquad \pi=t^r,\qquad
 m=\lceil C_1P\rceil,\qquad b=m^3 .
$$
Here $g=c/d_0$ and $P=3+r$. Choose $C_1\ge1$ large enough
in terms of the fixed parameters that for every $P\ge3$
$$
 \begin{gathered}
  3\exp(-t^2m/2)\le\pi/8192,\qquad
  2^{-b/4}(4m)^{md_0}\le\pi/2,\qquad
  mg/2-30P>1 .
 \end{gathered}
$$
This is possible since $\ln(1/\pi)=r\ln(1/t)$.

Take the $m$ blocks, degrees $r_i$, product $X$ and counting
bases of Section 1.2 with these new parameters. Give a
product of order $D'=\sum_i k_i/r_i$ probability
$2^{-bD'}/Z$ in its basis. As there, $Z$ and the law of
$D'$ are common to all bases. The blocks are independent
in each basis. The expected sums of scores satisfy
$$
             \sum_{v\in V}\nu_v+\sum_{h=1}^r\nu_h\ge mg .
$$
Here $v$ indexes the three ordinary places and $h$ the
extra filtrations, treated as separate indices.

At an ordinary place call a product bad if its score sum
is below $\nu_v-tm$. Scores in each block lie in $[-1,1]$.
The exponential estimate of Section 1.2 with parameter
$-t$ bounds the bad probability by $\exp(-t^2m/2)$.
The three bad probabilities thus sum to at most $\pi/8192$.

Use the common counting basis for all extra indices.
Write $V_i$ for the level of its sampled vector in block
$i$ divided by $r_i$, so $0\le V_i\le1$. Put
$$
 Y_h=\sum_i w_{ih}V_i,\qquad W_h'=\sum_i w_{ih}.
$$
Require the common product to pass every test
$$
                       Y_h\ge\nu_h-tW_h' .
$$
Each test passes with probability at least $t$. Indeed
$0\le Y_h\le W_h'$ and $\mathbb E Y_h=\nu_h$. If the
threshold is nonpositive the test is automatic. Otherwise
$$
 \nu_h\le\nu_h-tW_h'+W_h'\Pr(Y_h\ge\nu_h-tW_h'),
$$
which gives the bound.

All tests are increasing in the same independent variables
$V_i$ because $w_{ih}\ge0$. Their joint probability is at
least the product of their probabilities, hence at least
$\pi$. To see this, for two increasing functions of one
variable take two independent copies of that variable.
The expected product of the two function differences is
twice their covariance and is nonnegative. For several
independent variables condition on the last one and apply
induction to the others. The two conditional means are
increasing functions of the last variable, so the same
inequality holds after averaging. Apply this to the test
indicators successively, since a product of increasing
indicators is increasing. For $r=0$ take any counting basis
adapted to order and let every product pass.

### 7.2. Matching with a smaller fourth space

For $1\le j\le b$ retain $J(j)$ of Section 1.2, the number
of basis products through $D'\le j/b$. Let $U(j)$ now sum
the bad counts through this cutoff at the three ordinary
places only. Let $K(j)$ count passing common products
through the **smaller** cutoff $D'\le(j-1)/b$. The order
tail bound of Section 1.2 gives $\Pr(D'>1/2)\le\pi/2$.
Thus passing common products with $D'\le1/2$ have mass at
least $\pi/2$, without any independence from order. Hence
$$
 \begin{aligned}
  \sum_j2^{-j}J(j)&\le2Z,\\
  \sum_j2^{-j}U(j)&\le2\pi Z/8192,\\
  \sum_j2^{-j}K(j)&\ge\pi Z/8 .
 \end{aligned}
$$
The first two bounds sum the geometric tail from
$\max(1,\lceil bD'\rceil)$. The third uses just
$j=\lceil bD'\rceil+1$ for each retained product, with
weight at least $2^{-bD'}/4$. Since $2/64+20/8192<1/8$,
some $j$ gives
$$
                   K>\pi J/64+10U ,
$$
suppressing $j$. Put $a=j/b$.

Use the two derivative quotients of Section 1.3 at $a$
and $a-1/b$. The $K$ products have independent images
already in the smaller quotient by the order argument
of L15365, Section 5.2. Expand them in the common rational
monomials. Every monomial occurring passes all the tests,
since each block level can only increase. Select $K$ such
monomials with independent images in the smaller quotient.
For $r=0$ one can use the ordinary coordinate monomials.
In the larger quotient their span has dimension $K$ and
maps injectively to the smaller quotient.

Intersect this span in the larger quotient with the three
ordinary spans from Section 1.3, using the new ordinary
cutoffs. Their codimensions sum to at most $U$. Thus the
intersection has dimension at least $K-U>9K/10$. Every
nonzero vector in it has nonzero image in the smaller
quotient. Choosing independent monomial images as before,
the matching system has $L\le4J$ unknowns. We may forbid
just the zero solution in L15365 (5) and use
$$
                u=\lceil K/2\rceil,\qquad L/u\le512/\pi .
$$

### 7.3. Heights and the scale count

With $r_iT_i=R$ and $S=\sum_i r_i$ on the selected blocks,
take the height allowance
$$
       A_0=\pi^{-1}m^{C_2}\left(B_* S+\sum_i r_iH_i\right).
$$
Indeed the row estimates of Section 1.3 are unchanged,
and the bound in L15365 (5) is linear in $L/u$. Again
choose the degree multiple after fixing the varieties so
that the additive field constant is at most $S$. The same
allowance covers the joint coefficients before expansion,
the expanded polynomial heights and the positive log costs
in the product formula for a sufficiently large fixed $C_2$.

In Section 1.3 use $\rho_v=tm$ at ordinary places and
$\rho_h=tW_h'$ at extra indices. Since $\sum_h w_{ih}\le1$
in each block, the sum of these losses is at most
$3tm+tm\le mg/4$. The common polynomial meets every extra
cutoff term by term, so the estimate at each actual prime
and the derivative loss of at most $30P$ still apply.
If $A_0<R/2$, a nonzero common derivative of weight at
most $a$ at $y$ would give
$$
                 0\le -R(3mg/4-30P)+A_0<0 .
$$
The smaller quotient supplies the required derivative on
$X$ of weight at most $a-1/b$.

Now use $s=4m$ blocks as in Section 1.4, with $h=4d_0$,
the same $\theta$, tolerances and elimination bound $E$,
and the heights
$$
         B_j=B_*(\pi^{-1}m^{C_4}E)^{j+1},
         \qquad 0\le j\le h,\qquad C_4>C_2+4 .
$$
Writing $S$ now for the sum of degrees over all $s$ blocks,
the matching cost on the selected $m$ factors is at most
$$
       \pi^{-1}m^{C_2}\big(B_*+mE(B_j+2)\big)S
                   \le B_{j+1}S .
$$
Since $\ln(1/\pi)=O(m)$ and $h$ is fixed, still
$\ln B_h=O(m\ln(2m))$. In particular,
$\ln T_1\ge C_5m\ln(2m)$ gives $B_h S/R\le B_hs/T_1<1/2$ for a
sufficiently large fixed $C_5$. The same split count at
successive scale ratios at least $(2m)^{C_3}$ applies
with a sufficiently large fixed $C_3$. The contradiction
in Section 1.4 therefore excludes $4m$ such scales.

Both the initial indices and the later indices covered
by the greedy selection cost $O(m\ln(2m))$. Here $m=O(P)$,
giving the asserted bound. Section 2 and the applications
use only bounded enlargements of the exceptional sets
and finitely many choices of fixed parameters. They
preserve this count.

## 8. A linear bound for the exceptional set

Under the hypotheses of Section 1, the number of occupied
values of $\lfloor\ln T\rfloor$ is
$$
                       O_{d_0,c,\Delta}(P).
$$
Here $P=3+r$ and the same list of $r$ finitely supported
probability distributions on primes above three is used at
all scales. The constant is independent of the sizes and
identities of the primes. The supports may overlap.
The bounds in (a) and (c) therefore hold with at most $CP$
exceptional indices each, with the same dependence on the
fixed data as before.

We first separate the two derivative cutoffs by a fixed
positive multiple of the number of blocks. This lets us
use equations with different orders of vanishing on one
component. Their orders give a factorial in its local
length. This improves both the height and the separation
needed to count the scales.

We use the algebra and heights of
[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof|L15365, proof Section 1]].
In block $i$ the degree $r_i$ satisfies $r_iT_i=R$ for a
common multiplier $R$. Write $S=\sum_i r_i$. The normalized
derivative with multi-index $\alpha$ takes the coefficient
of $u^\alpha$ after translation by $u$. Its weight is
$|\alpha|_{\mathbf r}=\sum_i|\alpha_i|/r_i$, grouping the
coordinates by block. The index on a set is the least
weight of a derivative nonzero somewhere on the set.

### 8.1. A larger gap between the two cutoffs

Use the transformed blocks of Section 1.1 and put, as in
Section 7,
$$
 g=c/d_0,\qquad t=\min(g/16,1/8),\qquad \pi=t^r,\qquad
 m=\lceil C_1P\rceil.
$$
We now choose a **fixed** positive integer $b$ and then a
fixed $\varepsilon>0$ satisfying
$$
 bt/4>d_0\log(4/t)+1,\qquad
 \varepsilon<t/8,\qquad b\varepsilon\ln 2<t^2/8 .
$$
Put $D_0=\lceil b\varepsilon m\rceil$ and
$\pi'=\pi 2^{-D_0}$. Choose $C_1$ sufficiently large that
for every $P\ge3$
$$
 \begin{gathered}
  \ln(1/\pi)\le t^2m/8,\qquad
  3\exp(-t^2m/2)\le\pi'/8192,\qquad 2^{-m}\le\pi/2,\\
  \lceil btm/2\rceil+D_0\le\lfloor btm\rfloor,\qquad mg/2>1 .
 \end{gathered}
$$
Indeed $\ln(1/\pi)=r\ln(1/t)$, and the first inequality
implies $\ln(1/\pi')\le t^2m/4+\ln 2$.

For now take $m$ blocks. Use the product $X=\prod_i X_i$
of Section 1.2. Each $X_i$ is irreducible, contains the
transformed nonzero point $y_i$, and has a dense set of
points of affine height at most $H_i$. Put $y=(y_i)$.
Use the same counting bases and score tests as in Section
7.1, with probability $2^{-bD'}/Z$ for a product of order
$D'=\sum_i k_i/r_i$. For any $b>0$ the weights in each block
are decreasing in the order, so the same mixture of initial
segments applies. By L15365, Sections 3.2 and 5.1, the sum
of the expected normalized scores over the indices is at
least $mg$. The three ordinary bad probabilities now sum
to at most $\pi'/8192$. Positive association in the common
basis still gives passing probability at least $\pi$.

Write $p_i\le d_0$ for the dimension of block $i$ and put
$z=t/4$, $l_i=\lfloor zr_i\rfloor$. Testing derivatives
at $y_i$ as in L15365, Section 5.1 gives a fraction at
least
$$
          \prod_{j=1}^{p_i-1}\frac{l_i+j}{r_i+j}
$$
of its counting vectors at orders at most $l_i$. If the
product is nonempty, the first factor exceeds
$zr_i/(r_i+1)\ge z/2$. All later factors are at least
$z$ since $j(1-z)\ge1$ for $j\ge2$. The product is then
at least $z^{p_i-1}/2\ge z^{d_0}$ as $z\le1/32$. The
empty product is one. Restricting every block this way
gives $D'\le tm/4$.
Comparing these products' contribution to $Z$ with the
tail gives
$$
 \Pr(D'>tm/2)\le2^{-btm/4}(4/t)^{md_0}\le 2^{-m}\le\pi/2.
$$
Thus the passing products with $D'\le tm/2$ have probability
at least $\pi/2$, without conditioning on order.

Use the counts $J(j)$ and $U(j)$ of Section 7.2 through
$D'\le j/b$, counting failures only at the ordinary places.
Let $K(j)$ count common passing products through
$D'\le(j-D_0)/b$. Sum over $D_0\le j\le\lfloor btm\rfloor$.
As in Section 7.2 we have
$$
 \begin{aligned}
  \sum_j2^{-j}J(j)&\le 2Z,\\
  \sum_j2^{-j}U(j)&\le 2\pi' Z/8192,\\
  \sum_j2^{-j}K(j)&\ge \pi' Z/4 .
 \end{aligned}
$$
For the last estimate every passing product through
$tm/2$ enters at $j=\lceil bD'\rceil+D_0$ with weight at
least $2^{-D_0-1}2^{-bD'}$. Choose $j$ with
$K>\pi' J/64+10U$ and put $a=j/b$.

### 8.2. Matching and the cost of derivatives

Use the two quotients of Section 7.2 at $a$ and $a-D_0/b$.
These cutoffs may exceed one. The independence proof in
L15365, Section 5.2 uses the least order among the terms
present and works for all cutoffs from zero through $m$.
The $K$ passing products are independent in the smaller
quotient. Every monomial in their common expansions passes
the same tests. Choosing $K$ of those monomials independent
in the smaller quotient gives a span in the larger one
mapping injectively to the smaller. The three ordinary spans
have total codimension at most $U$. As in Section 7.2 the
matching space has dimension at least $K-U>9K/10$, and we
can forbid just zero. For $r=0$ the fourth span can use
coordinate monomials.

Apply L15365 (5) with $L\le4J$ unknowns and
$u=\lceil K/2\rceil$, so $L/u\le512/\pi'$. Use
$$
 A_0=(\pi')^{-1}m^{C_2}\left(B_*S+\sum_i r_iH_i\right)
$$
in Section 7.3, with $C_2$ a sufficiently large fixed
constant. The height proof in L15365, Section 5.3 still
applies. The matching and vanishing rows use evaluations
on the product of the dense small point sets. Their span
is defined over a field of definition of the varieties.
Each derivative row uses at most $(2d_0)^S$ terms per
monomial by expansion in translated coordinates, even at
these larger orders. The row height bound does not sum
over derivative orders. With the varieties fixed, take
the degree multiple large enough to absorb the additive
field constant into $S$.

Assume $A_0<R/2$. Consider a common derivative at $y$ of
weight $|\alpha|_{\mathbf r}\le a$. In the product formula
of Section 1.3 the cutoff losses total at most
$3tm+t\sum_h W_h'\le4tm$ in score. Each ordinary filtration
has all its actual weights in $[-1,1]$, so the three
ordinary derivative losses total at most
$3|\alpha|_{\mathbf r}$ in score. At a prime $p>3$ the
loss in the log estimate from removing factors is at most
$$
              R\sum_h\lambda_{hp}\sum_i
                       w_{ih}|\alpha_i|/r_i .
$$
This holds term by term in the one common expansion, since
at most $|\alpha_i|$ factors from $U_i$ have been removed
in block $i$. Summing over the actual primes and using
$\sum_p\lambda_{hp}=1$ and $\sum_h w_{ih}\le1$ gives at
most $R|\alpha|_{\mathbf r}$. The coefficient costs are
covered by $A_0$ as in Section 1.3. Hence a nonzero value
would give
$$
          0\le -R(mg-4tm-4a)+A_0
             \le -Rmg/2+A_0<0 .
$$
Here $a\le tm$ and $8t\le g/2$.

The polynomial $F$ from the list at infinity has a surviving
derivative on $X$ through weight $a-D_0/b$. Since
$D_0/b\ge\varepsilon m$, this proves the matching conclusion
$$
 \begin{gathered}
  \varepsilon m\le a\le tm,\qquad h_1(F)\le A_0,\\
  \operatorname{ind}_X F\le a-\varepsilon m,\qquad
  \operatorname{ind}_y F\ge a .
 \end{gathered}                                             \tag{8}
$$
It holds at all sufficiently large common multiples whenever
$A_0<R/2$. This last condition is independent of the multiple.

### 8.3. Components at several tolerances

Take $s=4m$ blocks in increasing order of scale. Let $N$
be the total transformed dimension, $s\le N\le sd_0$.
From here on $S$ sums the degrees over all $s$ blocks.
We modify the nested sets in L15365, Section 6.1. Put
$$
 \begin{gathered}
  H=4d_0,\qquad L_0=4(N+1),\qquad
  \theta=\frac{\varepsilon m}{4(H+1)L_0},\\
  \tau_{j,l}=\frac{\varepsilon m}{2}
                    -(jL_0+l)\theta,\qquad
  0\le j\le H,\quad 0\le l\le L_0 .
 \end{gathered}
$$
Then $\varepsilon m/4\le\tau_{j,l}\le\varepsilon m/2$ and
$$
            \theta\ge\theta_*=
             \frac{\varepsilon}{16(H+1)(4d_0+1)}>0 .
$$

Use increasing positive height allowances $B_j$ specified
in Section 8.6. Over $\overline{\mathbb Q}$ define $Z_{j,l}$
by imposing the following conditions on a point $z$.
Use every common degree multiplier, every nonzero polynomial
$F_0$ homogeneous in each block of degree $r_i$ there with
$h_1(F_0)\le B_j S$, and every $\varepsilon m\le a\le tm$.
Require
$$
 \operatorname{ind}_z F_0\ge a-\tau_{j,l}
       \quad\text{if}\quad \operatorname{ind}_y F_0\ge a .
$$
Here $y$ is the point on all $s$ blocks. Each condition
requires vanishing of normalized derivatives of weight
strictly below the indicated threshold. Thus the sets are
closed, contain $y$ and decrease in lexicographic order of
$(j,l)$. In particular $\tau_{j,L_0}=\tau_{j+1,0}$ for $j<H$.

Choose one component $X(j)$ at each height working backwards
from $H$. At height $H$ require it to contain $\{y\}$, and
at each earlier height require it to contain the already
chosen $X(j+1)$. Write $A$ for this required irreducible set.
It lies in every $Z_{j,l}$ at the present height. Let $d(l)$
be the largest dimension among **all** components of $Z_{j,l}$
containing $A$. Choose $l$ maximizing $d(l)+l/2$ and take
$X=X(j)$ to be a component attaining $d=d(l)$. Comparison
with $L_0$ gives $l\ge L_0-2N>N$. Comparison with $l-k$
gives
$$
               d(l-k)\le d+\lfloor k/2\rfloor
                     \qquad(1\le k\le N).                 \tag{9}
$$
Every irreducible subset of $Z_{j,l-k}$ containing $X$
is in a component containing $A$, so (9) bounds its
dimension as well. These facts persist under extension of
algebraically closed fields by L15365, Section 1.

Put $q=N-d$ in this elimination argument. For $q=0$ the
component is the whole space and no elimination is needed.
Otherwise take a finite defining family for each $Z_{j,l-k}$,
$1\le k\le q$, by finite generation. For every polynomial
and threshold represented in that family restore all the
derivatives required by its index condition. They vanish on
the entire set. Take one common multiplier across all the
families by raising the underlying polynomials to positive
integer powers. This is possible since all degree multipliers
have rational ratios. Form the full required derivative
lists anew. As in L15365, Section 6.2, the zero sets are
preserved because powering a polynomial and scaling its
degrees by the same integer preserves its index at every
point. The lowest weighted Taylor part has nonzero power.

Denote the resulting family at $l-k$ by $\mathcal F_k$,
omitting zero equations. Write $r(i)$ for the block degree
in coordinate $i$. Each equation has individual degree at
most $r(i)$ there and $h_1\le(B_j+1)S$, by subadditivity
under powering and the binomial cost at most $2^S$ for a
normalized derivative. The threshold at $l$ exceeds the
one at $l-k$ by $k\theta$. Thus every equation of
$\mathcal F_k$ vanishes on $X$ with all its derivatives
of weight strictly less than $k\theta$. Successive normalized
derivatives give an integer multiple of the derivative
with summed orders.

### 8.4. One local length for all projections

Divide every equation by a nonzero coefficient. Starting
with $k=q$ and proceeding down to $1$, take a linear
combination $f_k$ of $\mathcal F_k$ with a fresh independent
indeterminate for every input in this combination. At
each step adjoin the parameters and pass to an algebraic
closure.

Just before choosing $f_k$, every component of the preceding
common zero set containing $X$ has dimension at most $d+k$.
This holds initially in the full ambient space. A component
of dimension $d+k$ containing $X$ cannot be contained in
the zero set of $\mathcal F_k$ by (9). Some input is
nonzero on it, hence so is $f_k$ by independence of its
coefficients over the preceding field. Cutting by $f_k$
lowers its dimension by at least one. Smaller components
already satisfy the next bound. Every new component
containing $X$ lies in a previous one containing $X$, by
irreducibility and finite decomposition. Since all $f_k$
vanish on $X$, after the last cut $X$ itself is a component.

Write $k'$ for the purely transcendental field over
$\overline{\mathbb Q}$ generated by the coefficient
indeterminates alone, $\mathbf x$ for the ambient
coordinates and $\mathfrak p$ for the extended prime of
$X$ in $k'[\mathbf x]$. Keep this same array for every
maximal algebraically independent list $Y$ of coordinates
on $X$. As in L15365, Section 2.1, use the length $M$ of
$$
          k'[\mathbf x]_{\mathfrak p}/(f_1,\ldots,f_q).
$$
Indeed the localization inverts all nonzero polynomials
in $Y$ over $k'$. The residue field is finite separable
over $k'(Y)$. At any lift to an algebraic closure of
$k'(Y)$ the generic point is isolated among the common
zeros in the remaining $q$ variables. The other components
miss the generic point by polynomials separating them from
$X$, and $X$ has a finite generic fibre. The lifted
coordinates in $Y$ are still algebraically independent
over an algebraic closure of $k'$, so the point lies in
no proper closed subset of $X$ defined over that closure.

Field extension and localization at one lift preserve
the dimensions of the successive maximal ideal quotients
over their respective residue fields. The residue field
splits and the chosen lift retains one copy, so the
extended maximal ideal generates the new one. Isolation
gives nilpotence there. As in L15365, Section 2.1, a
vanishing successive quotient before extension then gives
nilpotence by the finite module determinant argument.
Thus $M$ is finite and equals the dimension of the formal
power series quotient at **one** lift. There is no factor
for the projection degree.

Freeze $Y$ and translate the complementary coordinates to
this lift. Give the translated variable $z_i$ weight $1/r(i)$.
The vanishing on $X$ gives every monomial of $f_k$ weight
at least $k\theta$. Choose formal representatives
$g_1,\ldots,g_M$ of a vector space basis of the quotient
by the $f_k$ over the field of the lift. Modulo all
monomials of weight at least $B>0$ the full series ring is
spanned by
$$
       g_j\prod_{k=1}^q f_k^{\alpha_k},\qquad
       1\le j\le M,\qquad \sum_{k=1}^q k\theta\alpha_k<B .
$$
Indeed express any series as a scalar combination of the
$g_j$ plus $\sum_k f_k h_k$. Repeat on the $h_k$. After
$\lceil B/\theta\rceil$ stages every remainder has weight
at least $B$. Spanning suffices, so for nonnegative integer
multi-indices
$$
 \#\left\{\beta:\sum_{i\notin Y}\beta_i/r(i)<B\right\}
 \le M\,\#\left\{\alpha:\sum_{k=1}^q k\theta\alpha_k<B\right\}.
$$
For fixed positive weights $c_i$ the count for
$\sum c_i n_i<B$ is asymptotic to $B^q/(q!\prod_i c_i)$.
The unit cubes at the counted points contain the positive
simplex of radius $B$ and lie within that of radius
$B+\sum_i c_i$, up to boundaries. Send $B$ to infinity
with all degree data fixed. The simplex factorials cancel,
leaving the factorial from $\prod_{k=1}^q k$. We obtain
$$
               M\ge \theta^q q!\prod_{i\notin Y}r(i).      \tag{10}
$$

### 8.5. Two uses of the factorial

Apply L15365, Sections 2.2 and 2.3 to the $q$ equations
$f_k$ in the $q$ complementary variables. They have an
isolated common zero at the lift and individual degrees
bounded by the $r(i)$. The perturbations have independent
coefficients for the whole box of complementary monomials.
These steps need no common choice of the input family for
the different $f_k$. They produce $M$ distinct perturbed
solutions reducing to the lift. The divided differences
separate their evaluation rows on the determinant box
of individual degrees $(q+1)r(i)-1$. Hence
$$
 \begin{aligned}
 M&\le J_Y=(q+1)^q\prod_{i\notin Y}r(i),\\
 \frac{J_Y}{M}&\le\frac{(q+1)^q}{\theta^q q!}
               \le \left(\frac{2\exp(1)}{\theta_*}\right)^q .
 \end{aligned}                                              \tag{11}
$$
The second line uses (10) and $q!\ge(q/\exp(1))^q$.

**Heights.** Fix a complementary coordinate $i$.
Clear its minimal equation over $\overline{\mathbb Q}(Y)$
to a primitive polynomial $A(Y,U)$ over $\overline{\mathbb Q}[Y]$.
The initial coefficient of the determinant in the
perturbation parameter is divisible by $A^{M r(i)}$ as in L15365,
Section 2.3. Each evaluation row supplies the factor
$(U-x_i(w))^{r(i)}$ at its solution $w$, even when these
coordinates coincide. Remove the initial parameter power
before monic division and reduction. The free parameters
are purely transcendental, so separability and primitivity
give the polynomial divisibility, which survives extraction
of a nonzero coefficient in the free parameters.

Write $J=J_Y$. In this extraction each parameter monomial
still specifies how often each normalized input equation
occurs, since every occurrence in a combination has its
own parameter. Thus the coefficient bound of L15365,
Section 2.3 applies with input height $(B_j+1)S$. At
infinity its count of at most $J!(2J+2)^J$ permutations
and assignments costs $O(J\log(2J))$ in log height, with
no dependence on the number of input equations. The
extracted polynomial has individual degrees at most
$Jr(i')$ in a coordinate $i'$ of $Y$ and $Jr(i)$ in $U$.
The factor bound of L15365, Section 1 gives
$$
        h_1(A)\le C\frac{J}{M r(i)}
              \big((B_j+1)S+NS+\log(2J)\big).
$$
Since $\log(2J)\le1+N\log(N+1)+NS$, by (11) the height
is at most $E(B_j+2)S/r(i)$ with $E=\exp(C'N)$ for a
sufficiently large constant. Dividing the individual
degree bounds by $M r(i)$ gives the degree estimates of
L15365 (2) with this $E$ as well.

When block $i$ splits off as an individual factor, complete
a maximal independent coordinate list of that factor to a maximal
one using an independent list of the complementary factor.
The added coordinates are algebraically independent over
the first factor's function field, so its minimal equations
stay the same. L15365, Section 2.4 now gives a dense set
on the factor of affine height at most
$$
                     H_i=E(B_j+2)S/r_i .                   \tag{12}
$$
Indeed one specializes the free coordinates to roots of
unity away from the leading coefficient zero sets and uses
the root height bound, increasing $C'$ to cover the sum
over dependent coordinates. Here $i$ indexes a block, so
its degree is $r_i$.

**Splitting.** Order the blocks by decreasing $r_i$.
Take the forward and reverse greedy maximal independent
lists $I_+,I_-$ of L15365, Section 2.4. Compare (10) for
$I_-$ with the first line of (11) for $I_+$. Since the
same $M$ occurs in both,
$$
 \frac{\prod_{l\in I_+}r(l)}{\prod_{l\in I_-}r(l)}
     \le\frac{(q+1)^q}{\theta^q q!}
     \le\left(\frac{2\exp(1)}{\theta_*}\right)^q .
$$
For a cut after block $i$ let $\kappa_i$ be the sum of
the dimensions of the two projection closures minus $d$.
It is the excess of the forward list size in that prefix
over the reverse list size there. Partial summation gives
$$
 \sum_{i<s}\kappa_i\ln(r_i/r_{i+1})
                 \le N\ln(2\exp(1)/\theta_*).
$$
A zero cut gives $X$ as the product of its two projection
closures by irreducibility and equality of dimension. All zero cuts
split simultaneously by projecting to either side of a
first split. Each block failing to split off individually
is adjacent to a positive cut, whose rank excess is at
least one. Thus with
$$
   G=32d_0\ln(2\exp(1)/\theta_*),\qquad
   \ln(T_{i+1}/T_i)=\ln(r_i/r_{i+1})\ge G
$$
at most $s/16$ blocks fail to split, since $N\le sd_0$.
For $q=0$ all cuts split and roots of unity give (12)
directly.

### 8.6. Finishing the count

The estimates for $E$ and $G$ hold uniformly in the
components and height allowances, so before choosing
the components we may take
$$
        B_j=B_*\big((\pi')^{-1}m^{C_4}E\big)^{j+1},
        \qquad 0\le j\le H,\qquad C_4>C_2+4 .
$$
Since $H$ is fixed, $N\le4md_0$, $\ln E=O(N)$ and
$\ln(1/\pi')=O(m)$, we have $\ln B_H=O(m)$.
Require $\ln T_1\ge C_5m$ with a sufficiently large
fixed $C_5$, along with the successive gaps in Section 8.5.
This ensures the transformed points are nonzero and
$$
                B_H S/R=B_H\sum_{i=1}^s1/T_i
                         \le B_Hs/T_1<1/2 .
$$

The projection closures of the nested $X(j)$ on each
block are nested and irreducible. Each strict change
costs at least one dimension. Over $H$ transitions there
are at most $N$ changes in total. Hence for some $j$ at
most $N/H\le s/4$ blocks change from $X(j)$ to $X(j+1)$.
Discard those and at most $s/16$ failures of splitting at
each end. From at least $5s/8$ unchanged individual factors
choose $m$ and denote their product by $X'$. It splits
off at both heights.

Use (12) from height $j$ for these factors. The quantity
$S/r_i=T_i\sum_{l=1}^s1/T_l$ is independent of the common
multiple. At sufficiently large multiples for the full
list the allowance in (8) on these factors is at most
$$
    (\pi')^{-1}m^{C_2}\big(B_*+mE(B_j+2)\big)S
                   \le B_{j+1}S<R/2 .
$$
Here $S$ uses all $s$ blocks. The choice of $C_4$ suffices
after increasing $C_1$ if needed. As in L15365, Section 6.3,
complete the resulting polynomial by the $r_i$-th power
of a coordinate nonzero at $y_i$ in each unused block.
This preserves its coefficient height and its index at
$y$. At a point of $X'$ witnessing index at most
$a-\varepsilon m$, keep all unused coordinates fixed at
their values at $y$. This gives a point of $X(j+1)$
with the same small index. But the completed polynomial
has index at least $a$ at $y$, so Section 8.3 requires
index at least $a-\varepsilon m/2$ everywhere on $X(j+1)$.
This is a contradiction.

There are thus fewer than $4m$ witnesses with the
prescribed initial height and spacing. The indices below
that height cost $O(m)$. Above it select occupied integer
indices greedily with gaps at least $1+\lceil G\rceil$.
The actual log scale gaps then exceed $G$, and each chosen
index covers at most a fixed number of indices. The total
is $O(m)=O(P)$, as claimed. The example in Section 1.4
gives a matching linear lower bound for the general
arithmetic problem.

Section 2 transfers this count to (a) and (c), since
each internal index covers only a bounded number of
original indices and only finitely many fixed choices
of margins and tolerances are used. Part (b) needs no
exceptions. On $L\le w(U)<2L$ it now suffices that
$P=o(L)$ to discard only $o(L)$ indices at fixed accuracy.
For (a) with uniformly subpower residuals the same
diagonal choice of tolerances as in the statement page
gives vanishing error there. This gives no uniform
location of the last exceptional index.
