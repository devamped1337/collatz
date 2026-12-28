---
name: theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/_proof
desc: |
  Exclude close integer approximations to sums of two slopes.
  Average count tests by independent shifts and keep rare events
  on a common covering set. A negative remainder delays the
  exceptional progressions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/_proof

***

Use the [claim](_index.md) notation. Constants may depend
on the fixed parameters. In estimates of exponential errors
$c>0$ can change from use to use.

## 1. Paths and inputs

An $l$-bit parity word is a class modulo $2^l$. A lift by
$2^l$ preserves the word and shifts $T^l$ by $3^{J_l}$,
which is odd and therefore toggles the next parity. This
proves the assertion by induction. On this word
$$
 T^l x=3^{J_l}2^{-l}x+U_l,\quad
 U_l=\sum_{b=1}^l \mathbf1_{\{\text{odd at }l-b\}}3^{k_b-1}2^{-b},
$$
where $k_b$ counts the ones among the last $b$ departures. In particular $0\le U_l<3^{J_l}$.
The formula holds also for signed inputs. Nonpositive inputs
stay nonpositive, so an integer preimage of a positive
endpoint is positive.

Use two estimates from the paper, with no growing number
of tracks.

- By `predecessor_local_limit_pair` in
  `paper/parts/p04_backward_tree/predecessor_local_limit.tex`,
  compare the inputs $3^{a_i}v+b_i$ with integer $b_i$,
  $a_1\ge a_2\ge0$ integral, and $v$ uniform modulo $2^r$.
  Add $a_i$ to each odd count. With $d=a_1-a_2$, the
  probability of unequal sites or adjusted counts after
  $r$ steps is
  $O((1+d+\sqrt{\ln(2+|b_1-3^d b_2|/(1+3^d))})/\sqrt r)$.
  Agreement persists and depends only on the residue of $v$
  because equal adjusted counts give equal shifts of the sites.
- By `prop_low_frequency_mass` in
  `paper/parts/p02_two_starts/shifts_and_residues.tex`,
  at even length $l$, any function bounded by one of a
  fixed number of counts $J_l(v+b_i)$ has sum of squared
  normalized Fourier coefficients $O_A(l^{-A})$ over
  $0<\|h/2^l\|\le2^{-\gamma l-l^{0.8}}$, uniformly in
  integral translates, for every fixed $A>0$. Use slopes
  one and exponents zero, duplicating a track if needed.
  Thus averaging over any $M\ge2^{\gamma l+2l^{0.8}}$
  consecutive shifts gives the full mean up to
  $O_A(l^{-A})$ in $L^2$ of the uniform base $v\bmod2^l$.
  This follows by Parseval and the bound $O(2^{-l^{0.8}})$
  for the averaging multiplier on the other nonzero modes.

## 2. A bound for two frequencies

Adjoin infinity to the fixed prime set $S$ when taking
products of absolute values, normalized by $|p|_p=1/p$.
Use the rational Subspace Theorem stated in the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|library result]].
In fixed dimension $r\ge2$, a product over these places
of $r$ independent rational linear forms per place bounded
by a fixed negative power of the real maximum norm confines
nonzero integral vectors to finitely many proper rational
subspaces. In particular, for vectors of height $2^{O(n)}$
a product $\le2^{-cn}$ forces a recurrent fixed relation
along any infinite sequence. Multiplying every coordinate
by the same $S$-unit preserves the product.

Fix a sufficiently large $C_0$ depending only on $C$.
There exists $\eta>0$ such that for all large $n$ and
$$
 F=\sum_{i=1}^r X_i,\quad X_i=c_i3^{k_i}2^{-t_i},\quad
 r=1,2,\quad 0\le t_i\le C_0n,\quad
 |k_i-t_i/2|\le n^{0.9},
$$
with nonnegative integer dates and counts, nonzero dyadics
$c_i$ of numerator and denominator at most $2^{\eta n}$
in absolute value, and **distinct negative** two-adic
valuations of the $X_i$, one has
$$
 |uF-m|\ge 2^{-(1-\delta/3)n}                                 \tag{8}
$$
for odd $1\le u\le2^{C_0 n}$ with $R(u)\le P^{1-\delta}$
and nonzero integer $m$. Equality $uF=m$ is impossible by
the valuation of the sum.

Suppose otherwise, taking a sequence with $\eta\to0$,
$n\to\infty$, fixed $r$, $t_i/n\to a_i$, $\log u/n\to U$.
Pass diagonally to a subsequence on which every rational
polynomial identity among $X_i,m/u$ holds eventually or
fails eventually. Modulo eventual equality the polynomials
in these sequences form a domain. For the span of monomials
in the $X_i$ through degree $d$ let $s_d$ be its dimension.
Since $1\le s_d\le(d+1)^2$ choose a fixed $d$ with
$s_{d+1}\le(1+\delta/4)s_d$. Use monomial bases. Form the
vector of $uB$ for the larger basis and $mB$ for the smaller.
At finite places use coordinates, at infinity replace each
$mB$ by $(m-uF)B$. The resulting triangular map is fixed
and invertible by the definition of the two spaces. Clear
denominators by a power of two. Height is $2^{O_d(n)}$ and
each monomial has $S$-product $\le2^{o(n)}$, so the form
product is at most
$$
 2^{o(n)}R(u)^{s_{d+1}}|m-uF|^{s_d}\le2^{-cn}.
$$
The theorem gives a relation. Each basis is independent,
so both parts are present with nonzero evaluations. Hence
$m/u=N(X)/D(X)$ for fixed rational polynomials.

If all $a_i=0$, $F-N/D$ has height $2^{o(n)}$, impossible
by the failed bound. Otherwise give $X_i$ weight $a_i$.
For two rationally independent weights cancel common
polynomial factors of $N,D$. For rank one write $a_i=e_i a$
with $a>0$ and nonnegative integers $e_i$, and substitute
$X_i=b_i Z^{e_i}$, $Z=(3/4)^{\lfloor an/2\rfloor}$.
All $b_i$ have height $2^{o(n)}$. Collect equal powers,
cancel polynomial factors of $N,D$ at each $n$, and pass
to fixed supports. The resulting coefficients and those
of a polynomial Bezout identity have height $2^{o(n)}$
by bounded-degree Euclidean division. Combine powers also
in $F$, nonzero by the valuations. Give $Z$ weight $a$.
In either case distinct monomials now have distinct weights.

For $A=N,D$ write $l_A,h_A$ for its least and greatest
weights. At infinity, two, and three respectively the log
absolute values are
$$
 -\gamma l_A n+o(n),\qquad h_A n+o(n),\qquad
 -(\theta/2)l_A n+o(n),
$$
by unique extremal terms. At any other fixed prime of $S$
the log absolute value of $D$ is $o(n)$. Indeed each
individual term has this property. If the sum lost a linear
amount there, use the vector of terms with one coordinate
replaced by their sum at that prime only. The product is
exponentially small since the individual $S$-products are
$2^{o(n)}$. Denominators outside $S$ cost only $2^{o(n)}$
on clearing. The resulting fixed relation is impossible
by distinct weights at two. For one term no theorem is
needed. Thus the log of the part of $D$ outside $S$ after
clearing denominators by $S$-units and a factor $2^{o(n)}$
is $(h_D-l_D)n+o(n)$ by the product formula.

Only $2^{o(n)}$ of that part can cancel against $N$.
In one variable this follows from the Bezout identity
since $Z$ is integral outside $S$. In two variables consider
the space in the ideal $(N,D)$ of total degree at most $j$.
It has bounded codimension among such polynomials, since
Bezout over each rational function field and clearing
denominators gives a nonzero polynomial of each variable
alone in the ideal. Fix an integral polynomial basis of
size $s\asymp j^2$. At each place of $S$ order all monomials
by decreasing absolute value at the point and row-reduce
the basis in that order. Pass to fixed orders at fixed $j$.
Each transformed row at the point is bounded by a fixed
constant times its pivot monomial. The log of the form
product is at most $O(jn)+o_j(n)$, with the first constant
independent of $j$. Indeed the full monomials have log
$S$-products $o_j(n)$ and only boundedly many pivots are
omitted per place, each costing $O(jn)$. Outside $S$ the
variables are integral, and every basis value shares the
common factor of $N,D$ there up to fixed denominators by
its expression in the ideal. Clear by $S$-units and fixed
constants and divide the vector by this common part after
the fixed loss. If the log of that factor were $\ge c n$
infinitely often, the product would have log at most
$O(jn)-scn+o_j(n)$, negative linear for large fixed $j$.
Height remains $2^{O_j(n)}$. The theorem gives a recurrent
relation between the evaluated basis elements, impossible
by unique real dominance in each nonzero fixed polynomial.

It follows that $h_D-l_D\le1-\delta$ since the outside
denominator divides $R(u)$. Also $h_N\le h_D$ by oddness
of $u$. Subtract $l_D$ from all weights of both $N,D$.
They now have maximum weight at most $1-\delta$ and $D$
has minimum zero. By the real size of $F-N/D$ the least
surviving weight in $DF-N$ must be at least
$(1-\delta/3+U)/\gamma>3$. If $a'$ is the smallest
weight of $F$, its leading term must therefore match a
term of the nonzero $N$ and $a'\le1-\delta$. For one
weight this forces $DF=N$, impossible. With two weights
the product of $D$ and the first term minus $N$ is nonzero
since that term has negative two-adic valuation and $m/u$
does not. Its maximum weight is at most $2(1-\delta)$,
so the second weight cannot exceed $2(1-\delta)$. Now
$DF-N$ has maximum weight at most $3(1-\delta)$, again
impossible. This proves (8).

## 3. Exceptional moduli and sampling

Decrease $\eta$ so that even including $O_C(n)$ choices
of $i\ge0$ with $3^i\le P^C$ the list of frequencies
$F'=3^iF$ in Section 2 has size at most $P^{\delta/4}$.
This follows by counting coefficients and dates. Exclude
odd $q\le P^C$ if for one such frequency and nonzero integer
$m$,
$$
 |qF'-m|<\omega=P^{-1+\delta/6}.                               \tag{9}
$$
By (8) with $u=3^i q$ no allowed factorization is excluded.
Choose $C_0$ large enough for these products and all dates
below, for example $100(C+2)/\gamma$.

For each frequency in an octave, gaps larger than
$P^{1-\delta}$ give at most $1+Q/P^{1-\delta}$ solutions.
Otherwise a positive difference $v\le P^{1-\delta}$ has
$|vF'-b|<2\omega$. Reduce $b/v=A/d$. For $A=0$ we have
$|F'|\le2\omega$ and, if any solutions exist, $Q|F'|\gg1$.
Count $O(Q|F'|)$ possible integers, each with
$O(1+\omega/|F'|)$ solutions. For $A\ne0$ an odd $d$
contradicts (8) with $u=3^id$. For even $d$ put
$E=dF'-A$. Then $|E|\le2\omega$ and each solution has
$|qE-(dm-qA)|<d\omega=o(1)$ with $dm-qA$ odd. Thus
$Q|E|\gg1$ if a solution exists. Each of $O(Q|E|)$
integers prescribes one class modulo $d$ on an interval
of length $2d\omega/|E|$. The bound in either counting
case is $O(Q\omega)$. Summing proves the exceptional bound.

For a modulus passing (9), including a factor $3^i$ when
needed and renaming the product $q\le P^C$, sample $x=qz+a$
over consecutive integers $z$. For even $t$ put
$$
 A(t,j)=3^{t/2+j}2^{-t},\quad b(t,j)=qA(t,j),\quad
 z(t,j)=\lfloor A(t,j)x\rfloor.
$$
Use $|j|\le2n^{0.82}$, with $j=0$ at zero, and positive
observation times comparable to $n$. Put $s=\lceil n^{0.8}\rceil$.
Choose a fixed $\chi<\min(\eta,\lambda)/10^5$, decreased
below as necessary. Observe the low $l$ bits of $z(t,j)$
for $l\asymp n$, $l\le\chi n$, via the coordinate
$A(t,j)x/2^l$ modulo one. At zero use the discrete grid.

On any $z$-interval of length $\lfloor2^G\rfloor$,
$G\ge(1-2\lambda)n$, suppose
$G+\log q-\gamma t\ge\lambda n/20$ at each observation.
For one or two observations with the intervals $[t,t+l]$
separated by at least $20s$, each nonconstant joint character
with $|h_i|\le2^{l_i+4s}$ has average $O(2^{-\lambda n/40})$.
Use reduced representatives in the discrete coordinate.
Indeed the increment is $qF$ with $c_i=h_i2^{-l_i}$.
Omit zero terms. Valuations are distinct and negative,
between $-t-l$ and $-t+4s$ at positive times, and between
$-l$ and $-1$ at zero. For a nonzero nearest integer use
(9). For nearest integer zero,
$$
 |F|\ge 2^{-\lambda n/100}\max_i |X_i|
$$
eventually. Otherwise replace the larger coordinate at
infinity by the sum, leaving all others at all places
unchanged. Each $S$-product is at most $2^{l_i+4s}$ and
powers of two clear denominators. The theorem forces a
recurrent relation contradicted by the growing valuation
gap. The one-term bound is immediate. Now
$|X_i|\ge2^{-\gamma t_i-l_i-o(n)}$, so geometric
summation gives the assertion in both cases. It is uniform
in translations and fixed shifts.

We use two consequences. In each the error is
$O(2^{-s/2})$.

- A single coordinate couples to uniform measure within
  $2^{-l-2s}$, exactly on the discrete grid. This includes
  equality of the low bits after discarding rounding errors.
- For two coordinates there is a distribution of integral
  shifts of $z$ through $\lfloor2^G\rfloor$ preserving the
  second coordinate to $2^{-l_2-s}$ (exactly if discrete),
  with the same uniform coupling for the increment of
  the first as in the preceding assertion.

For the first use the positive Fejér kernel of order
$M=2^{l+4s}$, of integral one, Fourier coefficients bounded
by one, and value at $v$ at most $1/(4M\|v\|^2)$ off zero.
Adding this noise gives density exponentially close to one
by summing the character bounds. Its tail past $2^{-l-2s}$
is $O(2^{-2s})$. Under the uniform law the same bound
covers crossing a bounded number of cuts per word. At
zero use finite Fourier inversion. For the second weight
uniform shifts by the Fejér kernel of order $2^{l_2+3s}$
on the second increment, or $2^{l_2}$ times the indicator
of zero increment if discrete. The mean is exponentially
close to one, and the same Fourier estimate on products
gives exponentially small low coefficients for the first
increment. Indeed the total number of terms times the
character error is exponentially small by the choice of
$\chi$. In the continuous case an unweighted arc of length
$d\ge2^{-l_2-s}$ has mass $O(d)$ by the following direct estimate.
Convolve the indicator
of the arc enlarged by $d$ with the order $2^{l_2+4s}$
kernel. This is at least $1/2$ on the original arc by
the kernel tail, and has expectation $O(d)$ by the
smoothed density bound. Summing the weighting kernel's
pointwise bound on doubling arcs now costs $O(2^{-2s})$
past $2^{-l_2-s}$. This proves the second assertion.

## 4. A weighted count comparison

Choose $t_*$ even with
$\gamma t_*=\log q+(1-\lambda)n+O(1)$. Leave a final
gap of even length $g=n^{0.95}+O(1)$. Split the time
through $t_*-g$ into a fixed number $m$ of almost equal
even blocks, with starts $t_j$ and lengths $L_j\asymp n$
at most $\chi n/3$. Choose $m$ after $\chi$, using the
upper bound $(C+1)n/\gamma+O(1)$ on $t_*$. Use any fixed
indices $|i_j|,|i_*|\le\sqrt n\log^2 n$ with $i_1=0$.
Let $F_j$ test membership of $J_{L_j}(z(t_j,i_j))$
in an integer interval, and $B$ be any test bounded by
one of $z(t_*,i_*)$. On each interval of $\lfloor2^{G_c}\rfloor$
consecutive $z$, $G_c=(1-7\lambda/8)n$,
$$
 \mathbb E B\prod_j F_j
    =\mathbb E B\prod_j\mathbb E_* F_j+O(n^{-b}),\qquad
 b=\min(1/40,2^{-m}/10),                                    \tag{10}
$$
where the starred means use separate fair words.

Shorten each block at its end by $n^{0.9}+O(1)$ even steps,
retaining its start, and add half the deleted length to the
test count. Under fair bits this changes an interval decision
with probability $O(n^{-0.04})$ by a tail at $n^{0.45}\log n$
for the deleted count deviation and the $O(n^{-1/2})$ peak
of the retained count. Section 3 transfers this to each
interval since the time margin is at least $\lambda n/8-O(1)$.
The shortened lengths $l_j$ now give the required gaps.
Telescope the product against its comparison means. It
suffices to treat one centered test $f$ on a chosen block
$d$ against arbitrary bounded functions of the other
shortened words and $B$.

For each of these $m$ other factors use an independent
integer shift of $z$. For $B$ take a uniform shift through
$\lfloor2^{G_f}\rfloor$ with
$G_f=(1-\lambda)n-n^{0.86}$. For every other block use
the second construction of Section 3 at $G_c-s$ preserving
that block and randomizing $d$. Its time margin still exceeds
$\lambda n/20$. Average the product after all shifts.
The change at the ends of the sampling interval costs
$O_m(2^{-s/2})$. In every factor except $f$ remove its
own shift only. The probability of a changed word is
$O(2^{-s/2})$ by the single-coordinate estimate on the
translated base and the shift bound. For $B$ the probability
of crossing an integer boundary is at most
$$
 O((2^{G_f}+1)(b(t_*,i_*)+2^{-G_c})),
$$
by counting boundaries. This is $O(2^{-s/2})$ since
$b(t_*,i_*)=2^{-(1-\lambda)n+O(\sqrt n\log^2 n)}$.
These estimates are uniform after fixing the other shifts.

Each of the $m$ factors is now independent of its own
variable as a function on the product space. Apply
Cauchy–Schwarz successively in all variables except that
one, dropping the factor and duplicating its variable.
After $m$ steps the $2^m$-th power of the absolute mean
is bounded by the absolute expectation of the product of
$f$ at
$$
 z+\sum_{j=1}^m h_j^{\omega_j},\qquad \omega\in\{0,1\}^m,
$$
with two independent copies of every shift. The test is real.
For the coordinate of $d$ replace the base and all shifts
except those for $B$ by independent uniforms using Section 3.
In units of one word integer the space is the circle of
length $2^{l_d}$, discrete at date zero. The displacement
errors cost $O_m(2^{-s/2})$ including rounding, since
the new base is independently uniform.

For the shifts of $B$ the same argument applies at $G_f$
when $t_d=0$ or $\log b(t_d,i_d)\ge -n^{0.8}$ by the
time margin. Otherwise replace each by a continuous
uniform displacement of length
$$
 R=b(t_d,i_d)\lfloor2^{G_f}\rfloor
       \ge 2^{\gamma l_d+\gamma n^{0.95}/2},
$$
since $t_*-t_d\ge L_d+g$. The mesh at most $2^{-n^{0.8}}$
costs a negligible boundary error against the independent
base. Replace one such displacement at a time. Fix the
other shifts and the fractional parts of the base and
this displacement. Its integer part is uniform on
$R+O(1)$ consecutive integers and its fractional density
is $1+O(1/R)$. In the half of the product using this shift
the resulting function is a bounded test of $2^{m-1}$
translated counts of length $l_d$, with all carries fixed.
Use the $L^2$ assertion of Section 1 against the other half,
averaging over the uniform base integer. This replaces the
shift by a uniform circle variable at cost $O_A(n^{-A})$
for every $A$. Repeat for the other shift.

We now have a uniform base and $m$ independent uniform
increments (subtract the first copy in each pair and absorb
it in the base). Condition on all fractional parts. This
leaves independent uniform integers modulo $2^{l_d}$ and
one fixed integral translate per vertex. Reveal low bits
of these integers successively. Conditional on the past,
the next parity bit at a vertex is the next base bit plus
the selected increment bits plus a known bit, by the
parity property of Section 1. Distinct vertices use distinct
nonzero linear forms over the field of two elements. Thus
the bits are conditionally pairwise independent and fair.

Compare the vector of counts, centered and scaled by
$\sqrt{l_d}$, with independent binomial counts. Replace
the date increments from last to first. Taylor expansion
against the already independent future through degree two
cancels by the conditional means and covariances. For a
smooth test the total error is
$O_m(l_d^{-1/2}\|\nabla^3 f_{\rm test}\|_\infty)$.
Approximate rectangle indicators above and below at width
$l_d^{-1/8}$ by smooth cutoffs. The binomial marginal
peak and the derivative bound give error $O_m(l_d^{-1/8})$.
Expand the centered product. The independent expectation
vanishes, so taking the $2^m$-th root proves (10).

## 5. One bound for all successful indices

Alongside a bounded state test at $D$ we need a test at a
specified target $Y>0$, date $H$ and count $k$. Here the
modulus is again called $q$. Write $N=H-\theta k$ and
assume $N=\log(qP)+O(n^{0.85})$. Sample in
$2^N(Y-I)\subset(0,\infty)$, width $w2^N$, where
$2^{-A_0\sqrt n}\le w\le A_0$ with constants freely enlarged.
Thus the offset test is imposed by the sample from the start.
Use one of the following two cases.

- A central count $|H-2k|\ll\sqrt H$ and a test on the
  parity word. Accepted words ending at $Y$ pass on every
  suffix. For length $l\asymp n$ and count in
  $[0.49l,0.51l]$ the converse holds upon deleting at most
  $l/100$ initial positions.
- All words at fixed $Y$, allowing any $H$ with
  $\gamma H\ge\log q+(1-9\lambda/16)n$.

For even $t$ at or beyond $t_*$ up to
$\gamma t=\log q+(1-5\lambda/8)n+O(1)$, the candidate
at index $j$ accepts an integer input if it reaches $Y$
in $l=H-t$ steps with $h_j=k-t/2-j$ odd departures and
the suffix word passes. Use zero for invalid counts and
nonpositive inputs. Let $V_l(h)$ count accepted starts
of length $l$ and count $h$ with offsets in an enlargement
of $I$ by at most $2^{-c_0n}$ at each end, weighted by
$3^h2^{-l}$. Write $V_l(h\mid W)$ for its part beginning
with $W$. Assume, for each fixed $c_0>0$ and some
$r_0=\lfloor c_2 n\rfloor\le l/100$ with sufficiently
small fixed $c_2>0$,
$$
 \max_j V_l(h_j)\ll B/\sqrt n,\qquad
 \sum_j V_l(h_j\mid W)\ll 2^{-r_0} B                           \tag{11}
$$
for every $W$ of length $r_0$, $|j|\le n^{4/5}$,
and $B\ge w$. Section 7 checks these hypotheses. Let
$\Delta_0=B/(w\sqrt n)$.

Write $\mathsf A$ for success from $x$ and $\mathsf A_i^*$
for success from $z(t_*,i)$ with the assigned count.
For the state test take any event of $Z_D$, advancing from
each candidate for $D-t_*$ more steps, adding its assigned
count. In this case set $\Delta_0=1$. In both experiments
the interval of $z$ has length $2^{n+O(n^{0.85})}$. Divide
it into complete bins of length $\lfloor2^{G_c}\rfloor$,
losing exponentially little at the ends. There is a union
of complete bins of probability $O(\Delta_0)$ outside which
$$
 \Pr\left(\mathsf A\text{ or some }\mathsf A_i^*,
                   \ |i|\le\lceil n^{2/3}\rceil\right)
       \ll n^{-10}                                            \tag{12}
$$
as a joint probability with lying outside the union.
For the state test take all bins.

For the path test choose even $a',b'$ with
$\gamma a'=\log q+(1-3\lambda/4)n+O(1)$ and
$\gamma b'=\log q+(1-5\lambda/8)n+O(1)$.
At any even $t\in[a',b']$ and fixed bounded displacement
$u$, take the union of suffix successes from
$z(t,j)+u$ over $|j|\le n^{4/5}$. Its probability is
$O(\Delta_0)$. Indeed $V'_j=l-\theta h_j=N-\gamma t+\theta j
\gg n$ and $b(t,j)$ is exponentially small. Each integer
fiber has mass $O(2^{-V'_j}/w)$ by counting the progression
and lies within the allowed offset enlargement on success,
since the offset differs from $Y-2^{-N}x$ by at most
$(1+|u|)2^{-V'_j}$. At the least index use the peak
bound in (11).

For a change between adjacent indices, the inputs are
$v,3v+c'$ with $c'\in\{-2u,1-2u,2-2u\}$. They give the
same decision if the sites and counts adjusted by $0,1$
agree after $r_0$ steps. Indeed their required counts
differ by one, and the deletion rule applies in the central
case. The pair estimate shows that failure for any of the
three carries occupies $O(n^{-1/2})$ of the parity prefixes
of **either** input, since three permutes binary residues.
This exceptional set of words is common to all $j$. At
each change one input succeeds on an exceptional prefix.
Thus the fiber bound and the sum in (11) cost
$O(w^{-1}2^{r_0}n^{-1/2}2^{-r_0}B)$ for all changes together.
Any nonpositive candidate has bounded size and negligible
probability here. This proves the union estimate.

Average the indicators of these unions over the even dates,
including all $|u|\le c_3$ for a fixed large constant.
The result has mean $O(\Delta_0)$ and is constant on complete
bins except for an exponentially small fraction. Indeed each
floor changes within at most a fraction
$O(2^{G_c}b(t,j)+2^{G_c-n+O(n^{0.85})})$ of bins by
counting jumps, and there are polynomially many floors.

To see that the average is bounded below by a fixed positive
constant on success outside a set of probability $O(n^{-10})$,
split the times through $b'$ into a fixed number of blocks
of lengths comparable to $n$ and at most $\chi n$, with
even endpoints including $t_*,a',b'$. For each block start
test all candidates $z(t,j)$ with $|j|\le n^{4/5}$ plus
integer shifts of polynomial size. At zero test only $x$.
The single-word estimate of Section 3 applies on the full
interval. At each block, except with total probability
$O(n^{-10})$, every prefix count differs from half its
length by at most $n^{0.7}$ and every subinterval longer
than a sufficiently large multiple of $\log n$ has odd
fraction at most $0.55$. These follow by binomial tails.
Choose the multiple after fixing the entering polynomial
bound. All subinterval multipliers and offsets are then
polynomially bounded, giving a new polynomial bound for
the displacement at the next start by the affine formula.
There are only a fixed number of blocks. Counts deviate by at most
$\lceil n^{2/3}\rceil+O(n^{0.7})<n^{4/5}$ along all paths
under consideration. Nonpositive floors through $b'$ are
avoided by excluding a fraction exponentially small near
zero, since $N-\gamma b'\gg n$.

From $a'$ follow $0.55l-J_l$ along each such path.
It finishes above $0.04(b'-a')$ and rises by at most
$1.1$ per two steps. A positive fraction of even dates
are strict even-date records above $0.02(b'-a')$.
On these dates every suffix back to $a'$ has at most
$0.55l+1$ odd departures for length $l$ (use a neighboring
even date). The incoming polynomial displacement contracts
below one, and the accumulated offset is absolutely bounded
by the geometric series since $0.55\theta<1$. Thus some
fixed $c_3$ suffices. Each accepting path accepts on its
remaining suffix at all these dates. Taking bins where
the average exceeds a smaller fixed positive constant
proves (12).

## 6. Rounding and agreement

Use the blocks in (10) followed by the gap $g$. Take an
even delay $r\asymp n$ so small that lengths including the
delay are at most $\chi n$. Choose $\chi$ initially so
$\chi n<(H-t_*)/100$ and $\chi n<D-t_*$ in the respective
tests, possible with the fixed margins. On a block starting
at $t$ of length $L$, given index $i$, propose
$$
 f=i+J_L(z(t,i))-L/2.
$$
Round to the nearest point $i'$ of a deterministic ordered
grid with ties down. In the final gap instead keep $i'=i$.
Compare the two candidate paths by testing
$$
 \begin{aligned}
 T^{L+r}z(t,i)&=T^r z(t+L,i'),\\
 i+J_{L+r}(z(t,i))&=L/2+i'+J_r(z(t+L,i')) .                   \tag{13}
 \end{aligned}
$$
On agreement the decisions coincide. The counts at either
input in the central test, if successful, must be central
to $o(n)$ and the deletion through agreement uses at most
one percent of the remaining length. Thus acceptance of
either implies acceptance of the other by inheritance and
restoration. For the other tests equality is immediate by
continuation. This compares successive decisions even though
the next proposal is taken **before** agreement is due.

For a fixed incoming index use a uniform low word of length
$L+r$ and an independent uniform fractional part of $A(t,i)x$
(zero fraction at time zero). Conditional on the first $L$
bits and the fraction $v$, the unread quotient is uniform
modulo $2^r$. Writing $z_0=z(t,i)$ and $a_L=3^{L/2}2^{-L}$,
the inputs to the delay are
$$
 3^{f-i}a_L z_0+U_L(z_0),\qquad
 \lfloor3^{i'-i}a_L(z_0+v)\rfloor.
$$
In the unread quotient they have exponents of three
$J_L(z_0)$ and $L/2+i'-i$, both nonnegative on our grids.
Their difference is $f-i'$. When $3^{f-i}a_L\le1$,
the normalized intercept difference of Section 1 is at most
$U_L+2$. Indeed, subtract the two expressions after equalizing
slopes and divide by $1+3^{|f-i'|}$. The excluded case
has exponentially small probability in $L$. Hence failure
on a range of rounding error at most $h$ costs
$O((1+h)/\sqrt r)$, by the pair estimate. Here
$\mathbb E\sqrt{U_L}$ is bounded uniformly, since the
mean square-root multiplier is $(1+\sqrt3)/(2\sqrt2)<1$
and $\sqrt{a+b}\le\sqrt a+\sqrt b$ for nonnegative terms.
For the final gap replace $h$ in the estimate by $O(\sqrt g)$
by the binomial first absolute moment. For a fixed low word
the dependence on the fraction requires at most one further
cut since $3^{i'-i}a_L<1$ throughout the grids. Agreement
depends only on the unread residue by Section 1. Thus
Section 3 applies on each complete bin to these failure
tests with negligible error, since through $t_*$ the bin
time margin is at least $\lambda n/8-O(1)$.

Choose $e>0$ with $m(m+1)e<\min(b/4,1/200)$ where $b$
is from (10). Grid $j$ after block $j$, $1\le j\le m$,
has integer points including both rounded endpoints of
the interval of radius $j\sqrt n\log^2 n/(m+1)$ centered
at zero, spacing at most $2n^{1/2-je}$, and
$O(n^{je}\log^2 n)$ points. Start at zero. Overflow from
any point in the preceding grid has probability smaller
than every inverse power under fair bits. On the selected
bins of (12), sum the failure estimates over **incoming**
points, without conditioning on how they were chosen.
The cost per block is $O(\Delta_0 n^{-e}\log^2 n)$,
and in the final gap $O(\Delta_0 n^{me-0.025}\log^2 n)$.
Outside these bins use (12) once. For the final selected
index $i(x)$ we obtain
$$
 \mathbb E|\mathsf A-\mathsf A^*_{i(x)}|\ll\Delta_0 n^{-c}.
$$
The indicator of a list of choices is a product of interval
tests as in (10), including the unbounded end intervals.
Apply (10) with $B=\mathsf A^*_{i_{\rm last}}$ on the
selected bins and sum over the
$O(n^{em(m+1)/2}\log^{2m}n)$ lists. The errors are still
$O(\Delta_0 n^{-c})$. The product probabilities under
fair words sum to one, so (12) permits extending the main
terms back to the whole sample. We have proved
$$
 \mathbb E\mathsf A=
 \sum_{\rm lists}\left(\prod_j\mathbb E_*F_j\right)
       \mathbb E\mathsf A^*_{i_{\rm last}}+O(\Delta_0 n^{-c}). \tag{14}
$$
These coefficients are common to every class. Pair classes
using $0\le a<q$ and the same $z$, losing at most two
endpoints. A final floor changes on a fraction at most
$O(b(t_*,i)+2^{-n+O(n^{0.85})})$ by counting its jumps.
This is exponentially small. Averaging by actual class sizes
therefore compares each success probability to the unrestricted
one at the error of (14). This proves (1) for states. For
the local tests it compares the count in each class to the
unrestricted count divided by $q$, at cost
$$
 O\left((2^N/q) B n^{-1/2-c}\right),                          \tag{15}
$$
since the sample has $w2^N/q+O(1)$ members per class and
$B\ge w$.

For the entrance assertion take the first eligible $D$.
Apply the full-sample block argument of Section 5 through
$D$, where the final time margin remains $\lambda n/2+o(n)$.
Rounding $D$ up to an even date for this estimate costs
at most one step. Except for $O(n^{-10})$ probability all
prefix counts are within $O(n^{0.7})$ of half. Remove also
$x<q2^{(1-\lambda/16)n}$ at exponentially small cost.
By the nonnegative offset, through $D$ every remaining
site has log at least $7\lambda n/16-O(n^{0.7})$.
Thus the entry record is read from $Z_D$ outside this
exception. The component is always read from the state.
Its unrestricted distribution on the octave converges by
L13806 (no defects) and differencing.

Under the factor bound apply (1) to successive half-open
subintervals of length $q2^{n'}$ with
$n'=\lceil\log R(q)+\epsilon n/4\rceil$. Here $n'\asymp n$,
$q\le2^{C'n'}$, $R(q)\le2^{(1-\delta')n'}$ for fixed
$C',\delta'>0$. The shorter date in the card is eligible.
Full subintervals have identical mixture weights under
both samples and the remainder costs exponentially little.
For the higher entry cutoff apply concentration on the
**original** interval through the first eligible shorter date,
with time margin at least $(\delta-\epsilon/2)n-O(1)$.
Discarding $x<q2^{(1-\epsilon/8)n}$ gives the claimed
height bound by the same calculation.

## 7. Strict counts

Set $s_0=1/16$, $\alpha_0=(1-s_0)/\theta$. For a strict
arrival at $y$ the suffix counts satisfy $k_b<\alpha_0 b$,
so the offset is at most $1/(3(2^{s_0}-1))<8$. If an
inequality first fails going backwards at distance $b$,
then $k_b\ge\alpha_0 b-O(1)$. Indeed the product of
$(1+1/(3v))^{-1}$ over odd departures in this suffix
is bounded below by $(3/4)\exp(-8)$ by the preceding
height tests and the possible failed site $v\ge1$.
It equals $3^{k_b}2^{-b}$ times the failed site divided
by $y$. In particular the deletion rule holds since
$0.99\alpha_0>0.51$.

We use the following estimates from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
“Strict arrival and its offset”, equations
`strict_bands_residue` and `strict_bands_convolution`
and proposition `strict_bands_measure`. For every interval
$I$ of width $w>0$ the limit $B_y(I)$ exists, is bounded
absolutely, and $B_y((0,w))\gg w$ for $3\nmid y$ and
$w\le1/4$. For $l\ge m\ge\max(1,24\log(1/w))$,
$$
 \|D_l^I-p_{l-m}*D_m^I\|_1+
 \left|\sum_h D_m^I(h;y)-B_y(I)\right|\ll w m^{-4}.
$$
For some absolute $\delta_4>0$, odd $p\le2^{\delta_4 l}$
and $0\le h\le\alpha_0 l+1$,
$$
 p D_l^I(h\mid a,p)=D_l^I(h)+O(w l^{-4}+2^{-l/20}),
$$
where the left row restricts starts to one class modulo $p$
and all bounds are uniform in the target.

First remove the binary prefix in (3). Its image modulus is
$M$, tested in (9) by including $3^i$. We verify (11) at
remaining length $L$, count $r$, $N=V$, and $B=B_y(I)+w$.
If necessary translate $y$ to $Y>\sup I+2$ by a positive
multiple of $3^L M$. For each length $l\le L$ and count $h$
this adds $2^l3^{-h}(Y-y)$ to the start, preserving its
word, offset, and class. The bijection holds both ways
because a positive endpoint forces a positive preimage.
Test the strict word at the original target $y$.
All estimates use $L\asymp n$, following from centrality
and $\log M\le Cn$.

For $l\asymp L$ use the convolution at the card's $m$.
The error is $O(w/L)$, so the sum and peak of the row
are $O(B)$ and $O(B/\sqrt L)$ by the binomial peak.
An exponentially small enlargement costs exponentially
little even relative to $w$, since at each count the offset
spacing equals the weight $3^h2^{-l}\le2^{-s_0l}$.
For prescribed initial word of length $r_0$ with $v$ ones
the suffix starts in one class modulo $p=3^v$ by Section 1.
Take $c_2$ small enough for $p\le2^{\delta_4(l-r_0)}$.
The prefix adds at most $3^h2^{-l+r_0}$ to the offset,
exponentially small at the central counts. Dropping its
height tests thus bounds the weighted contribution by
$2^{-r_0}pD_{l-r_0}^{I^+}(h-v\mid a,p)$ for a common
enlargement. The residue bound applies since
$h\le0.51l<\alpha_0(l-r_0)$. Sum over distinct $h-v$
using the mass bound at length $l-r_0$ to obtain (11).
Equation (15) now compares the image class with the
unrestricted strict count.

To restore the prefix, its word maps the original class
bijectively to the positive image class by Section 1.
If a height test failed for the first time at $L+b$,
$1\le b\le j$, the excess above $\alpha_0(L+b)$ of
the suffix count would be at most
$$
 r+\min(b,i)-\alpha_0(L+b)\le r+i-\alpha_0(L+i).
$$
Here $i\le L/\theta-r$ since $3^i\le M\le2^V$.
Multiplying the last bound by $\theta$ gives at most
$(s_0-(1-s_0)\gamma/\theta)L+O(\sqrt L)$, negative
linear since $\theta<8/5$. This contradicts the first
failure bound. The prefix adds $2^{-V}U_j(a)<2^{-V}M$
to the offset. This is below the spacing in the image
class, so at most one point at each end changes.
The normalized error is exponentially small. Convolution
at length $L$ gives (3), decreasing $c$ to absorb $w/L$.
For $(0,w)$ the mass at $m$ is $B_y(I)+O(w/L)$, and
each binomial factor is comparable to $L^{-1/2}$ since
$m=O(\sqrt L)$. For $m=o(\sqrt L)$ its ratio to $p_L(r)$
tends uniformly to one by Stirling.

Under (4), $j\le N$, $L\asymp H$, $|2r-L|=O(\sqrt L)$,
$V-\log M=K\asymp H$. Take $n=\lfloor K\rfloor$ and
fixed $C$ sufficiently large, decreasing $\delta$ and
enlarging $A_0$ if needed. All upper statements hold under
every fixed gap from the square-root exponent at $j=0$
in the indicated central setting since
$\log q\le(1/2-\eta)N$ leaves
$K\ge(1/2+\eta)N$. For (5) select a closed interval
of positive length less than one in $(\log\alpha,0)$.
Choose $0<w<1/4$ so $(1-w)2^s>\alpha$ throughout it.
Take $k$ in the block for which $W+\theta k$ lies in a
fixed interior subwindow of the required dates. There are
$\gg\sqrt W$ pairs with $H-\theta k-W$ in the chosen
interval, since a fixed open arc is hit in every bounded
number of steps of this irrational rotation by compactness.
They are central with a slightly smaller fixed exponent gap.
Each gives $\gg2^W/(q\sqrt W)$ starts by (4), all in
the required interval by the offset formula. The dates
are distinct since $\theta>1$, and strict visits are first
visits. This proves (5).

## 8. Fixed targets and very late visits

For ordinary visits to fixed $Y$ put
$\Pi_l(h)=3^h2^{-l}\#\{x\ge1:Z_l(x)=(Y,h)\}$ with
zero extension. Uniformly in $l$,
$$
 \sum_h\Pi_l(h)\ll_Y1,\qquad
 \Pi_l(h)\ll_{Y,c_1}n^{-1/2}\quad(l-\theta h\ge c_1 n)        \tag{16}
$$
for any fixed $c_1>0$. Here is a derivation to cover
arbitrarily large $l$. Let $u(i,j)=\Pi_{i+j}(j)$, zero
off the quadrant. Remove the convolution of $u$ with the
fair steps $(1,0),(0,1)$ and call the difference $B(i,j)$.
Besides $B(0,0)=1$ the only terms are
$$
 B(i,j+1)=2^{-V-1}
 \sum_{x:Z_{i+j}(x)=(Y,j)} (3\mathbf1_{x\equiv2\bmod3}-1),
 \qquad V=i+j-\theta j ,
$$
by prepending a step. For $a\le V<a+1$, $a\ge4$ integral,
their absolute sum is $O_{Y,A}(a^{-A})$ for every $A>0$.
Indeed all the starts lie through $Y2^{a+1}$. Each occurs
in boundedly many of these cells since repeated visits
are separated in $V$ by the fixed positive period excess
(the period has positive offset). The signed sum choosing
each cell's sign to give absolute values is therefore
a bounded test of $Z_{\lfloor a/4\rfloor}$ after including
factors $2^{a-V}$ and removing the common normalization.
Apply L13897 at step one and modulus three, with the
endpoint rounding error $O_Y(2^{-a})$. For $V<4$ only
finitely many starts and visits occur by the same observation.
Thus $B$ is absolutely summable. Convolve it with all
lengths of the fair walk. At a fixed total date each atom
has at most unit row contribution per unit mass. At
$l-\theta h\ge c_1 n$ terms leaving at least $c_1 n/2$
steps cost $O(n^{-1/2})$ by the binomial peak. The
remaining terms require the source's scale exponent at
least $c_1 n/2$ and have negligible mass by the band bound.
This proves (16).

In the second case of Section 5, $V'_j=N-\gamma t+\theta j$
is between fixed positive multiples of $n$ irrespective
of $H$. Consequently (16) gives the peak in (11) with
$B=\max(1,Y,w)$, dropping the offset restriction.
A prefix of length $r_0$ with $v$ ones selects one class
modulo $3^v$ of suffix starts. The unrestricted suffix
event with count $h_j-v$ is a test on the state after
$l-r_0\gg n$ steps. Its starts lie through
$Y2^{V'_j-r_0+\theta v}$ with log comparable to $n$.
Choose $c_2$ sufficiently small for L13897 at step one
with this modulus and power five. Dropping the offset
restriction, the weighted contribution is at most
$$
 2^{-r_0}(\Pi_{l-r_0}(h_j-v)+O_Y(n^{-5})).
$$
Invalid counts give zero. Sum over the distinct counts
by (16) to prove (11). No estimate here grows with $H$.

We can now apply (15) to ordinary visits, restricted to
any interval of starts inside $(0,Y2^N]$. For intervals
shorter than $2^N n^{-10}$ use the trivial count length
divided by $q$ plus one instead. To pass to first visits
for a periodic $Y$, subtract ordinary visits one least
period earlier with the corresponding odd count removed.
This is exact since once visited, $Y$ is revisited exactly
at multiples of its period. Intersect the interval with
the possible positive range for that earlier test.
The change in $N$ is fixed. In the central setting, and
for $H$ above the first date in (1), even the earlier test
has the required margin for Section 5. For nonperiodic
targets use ordinary visits directly. This gives the
additive comparison with error $O_Y((2^N/q)n^{-1/2-c})$.
For central pairs the unrestricted first-visit count is
$\gg 2^N/\sqrt n$ by (3) applied to modulus one at its
own scale $\lfloor N\rfloor$ with fixed positive width.
This proves the relative assertion (2).

For (6), remove $x<qP n^{-10}$ at cost $O(n^{-10})$
in both samples. On any path through first visit the sites
are distinct. The elementary bound of L14150 integrated
against $du/u^2$ from one to infinity bounds their reciprocal
sum absolutely. Therefore the product of the factors
$(1+1/(3v))^{-1}$ over odd departures is bounded below by
an absolute $D_*>0$. This product is $D_y$. Consequently
$N=\log(qP)+O_y(\log n)$ and $2^N\ll_y qP$. At fixed cost
the possible $N$ are spaced by $b_0+(\theta-1)a_0>0$
since the cost coefficients are coprime. There are only
$O_y(1+\log n)$ pairs. Earlier dates through the first
date of (1) together cost $O(n^{-10})$ by the no-entry
estimate in Section 6. For later dates apply the interval
comparison just proved. At fixed $(H,k)$ any interval
restriction on $D_y$ is one on $x$, so partial summation
gives the same error for the stated variation norm.
Normalize by the class size $P$ and sum, decreasing $c$.
The total variation assertion follows from the entrance
law because the cutoff eventually includes $y$, and the
entry record determines every subsequent visit.

## 9. An exponential concentration estimate

For the lower examples we need a stronger tail, with no
rare terminal test. Fix $C_1>1$, $0<D_0<1$, $e>0$, and
a fixed positive factor margin $\delta_1$. Suppose $M$
is odd, $1\le M\le P^{C_1}$, passing the exclusion test
(9) at these parameters $C_1,\delta_1$ for $i=0$. This is the
only value of $i$ needed at $M$ here. In Section 10 the test
at $m$ uses $i=j-a$ to cover $M=m3^{j-a}$.
For every integer
shift $w$, on any interval of $\asymp P$ integers $z$,
except for $O(P^{1-\rho_0})$ of them,
$$
 |J_s(Mz+w)-s/2|\le en\qquad
 \left(0\le s\le(\log(MP)-D_0n)/\gamma\right) .                \tag{17}
$$
Here $\rho_0>0$ is uniform for the given fixed data and
the exception may depend on $w$.

Split into blocks of length $l=\lfloor\chi' n\rfloor$
using the full final block. Choose $\chi'>0$ sufficiently
small relative to $\eta,\delta_1,D_0$ of this invocation.
At each positive block start $r$ test every count $k$
within $e_* n$ of $r/2$, with $e_*$ sufficiently small
relative to $\chi'$ and $D_0$. The low $l$ bits of
$\lfloor3^k2^{-r}(Mz+w)\rfloor$ are uniform up to
$O(2^{-cn})$ in total variation. Use the one-coordinate
argument of Section 3 with $s'=\lfloor\chi'n/100\rfloor$
in place of $s$. At nonzero nearest integer take date
$2k$ and dyadic coefficient $h2^{2k-r-l}$ for frequency
$0<|h|\le2^{l+4s'}$. Its term has negative valuation
since $r\ge l$, and the numerator and denominator fit
the cutoff. At nearest integer zero the direct budget
is at least $D_0 n-\theta e_*n-l-O(1)$ in the log of
the interval length times the absolute increment.
The frequency count is absorbed by the margins when
$\chi'$ is small. At zero use complete periods and oddness.
These bounds also apply to each fixed integer displacement
of the floor.

For a fixed bound $J$ on the number of blocks choose
$e_0=0<e_1<\cdots<e_J\le\min(e_*,e)$ backwards.
If the preceding global prefix deviations are at most
$e_i n$, every suffix ending at this cut has multiplier
at most $2^{2\theta e_i n}$. Thus the actual start differs
from the tested floor by between zero and
$1+r2^{2\theta e_i n}$. For each possible count and
displacement, the probability of deviation exceeding
$e_{i+1} n/2$ in any prefix of the next block is bounded by
$2l\exp(-e_{i+1}^2 n^2/(2l))+O(2^{-cn})$. Choose
$e_i<e_{i+1}/2$ sufficiently small for the union over
counts and displacements to retain exponential decay.
This proves (17) without conditioning on any earlier path.

## 10. Delaying entire runs of classes

Let $0<u<\min(1,\Delta)$ as in the claim and set
$$
 t=\lfloor(1+u/2)n\rfloor,\qquad D_0=\gamma u/20,\qquad
 a=\lfloor(1-\xi)n/2\rfloor,\qquad b=\lfloor(1-\xi/2)n\rfloor.
$$
Choose small fixed $\xi>0$ last. Put $Q_m=3^aQ/2^t$.
Use odd $m\in[5Q_m/4,7Q_m/4]$ with $2^t m\equiv1\bmod3^a$,
giving $\gg Q/2^t$ distinct odd $q=(2^tm-1)/3^a$ in
$[Q,2Q]$.

Keep those $m$ for which every $M=m3^{j-a}$,
$a\le j\le t$, passes the test in Section 9 with
$e=D_0/20$, $C_1=C+6$ and sufficiently small fixed
$\delta_1>0$. Indeed Section 3 counts the excluded $m$
simultaneously over the added powers of three, at most
$$
 O((1+Q_m/P^{1-\delta_1})P^{\delta_1/4})=o(Q_m/3^a).
$$
Use $Q_m/3^a\gg P^{\Delta-u/2}$ and $3^a\le P^{1-\gamma}$,
taking $5\delta_1/4<\gamma$ and $\delta_1/4<\Delta-u/2$.
There is no dependence of $\rho_0$ on $\xi$.

Choose fixed $0<c_1<1<2<c_2$ enclosing also
$[D_*2^{-B},2^B]$ in the interior of $[c_1,c_2]$.
For each class in the statement write
$x=qz+2^t v+w$, $c_1P<z<c_2P$. Its low $b$ bits are
uniform up to $O(2^{b-n})$ by oddness. Apart from a
power-small fraction in $P$,
$|J_i(x)-i/2|\le\xi n/100$ for all $i\le b$ by the binomial
tail. Thus $j_b=J_b(x)\ge a$ and
$$
 \begin{aligned}
 T^b x&=2^{t-b}(m3^{j_b-a}z+3^{j_b}v)+V,\\
 V&=U_b(x)-3^{j_b-a}(z-3^a w)2^{-b}.
 \end{aligned}
$$
Here $3^a w/P\le2^{-\theta\xi n/2}$. The subtracted term
is $\gg2^{n-b}$ and $\ll 2^{n-b+\theta(0.26\xi n+2)}$.
The offset is at most $b2^{2\theta\xi n/100}$ by the
suffix bound. Thus the integer $V$ lies in $[-2^{2\xi n},-1]$.
The next $t-b$ parities are those of $V$, which remains
strictly negative under $T$. With $j=J_t(x)$,
$$
 T^t x=Mz+3^j v+W,\qquad M=m3^{j-a},\quad W=T^{t-b}V<0.
$$
The nonnegative offset in the original affine expression
at $t$ gives $1\le|W|\le3^{j-a}z2^{-t}$. Hence
$j\ge a+(t-n-O(1))/\theta$ and
$$
 \log(MP)\ge\log(qP)-\gamma t+
          (\gamma u/2-\theta\xi/2)n-O(1).
$$
Indeed $\log m=\theta a+\log Q-t+O(1)$ and
$\log q=\log Q+O(1)$. Also $T^t x\ge c_1 MP/2$
since $|W|/(Mz)\le2^{-t}/m$.

Take $\xi<\min(D_0,\rho_0/4)$ and apply (17) for all
possible $j,V$ in each class. The shifts $3^jv+W$
are fixed given these two integers and the class. The
union over at most $(t+1)2^{2\xi n}$ possibilities leaves
a power-small exceptional fraction in $P$. For the remaining
starts,
$$
 \log T^{t+s}x\ge\log(MP)-\gamma s-\theta e n-O(1)
 \quad(0\le s\le(\log(MP)-D_0 n)/\gamma).
$$
Before $t$ all sites exceed $2^{-t}q c_1P$.
The gain in $\log(MP)$ is at least $8D_0 n$ for large $n$.
Thus (7) holds with $d=D_0/2$ throughout this larger
$z$-interval. In particular it holds on the specified octave.
All first visits in the tested central pairs at target one
come from this larger interval by the product bound in
Section 8, and their dates are $\log(qP)/\gamma+O(\sqrt n)$.
The class count is $O(P^{1-\rho})$ against an unrestricted
count divided by $q$ of order at least $P/\sqrt n$ by the
modulus-one lower bound. Such a pair exists by taking
$H=2k$ and $2\gamma k$ nearest to $\log(qP)$.

For the ordinary octave sample at date $p$ of the claim,
use (17) with base exponent $n'=\lceil\log(2qP)\rceil$,
$M=1$ and zero shift. The octave length is comparable
to $2^{n'}$, and one passes (9) for $M=1$ by (8).
Take tolerances $D',e'>0$ so small that $D'n'<dn/8$
and $2\theta e'n'<dn/8$ uniformly in this range. Thus
$p$ is covered. Outside a power-small fraction,
$$
 T^p x\le 2^{n'-\gamma p+\theta e'n'}+
                   p2^{2\theta e'n'}<P^{d/2}
$$
by the same suffix estimate. This separates the endpoint
laws, reducing $\rho$ if needed.

Finally (2), with $C$ enlarged to cover the octave, bounds
the number of failing moduli by
$O((1+Q/P^{1-\delta})P^{\delta/4})$ for each fixed small
$\delta>0$. Together with the lower construction for every
fixed $u$ this gives $QP^{-1+o(1)}$. No uniform delay or
tail exponent is asserted as $u$ tends to zero. For a given
$1/2<\beta<1$ choose $1<\alpha<\beta/(1-\beta)$,
$Q=P^\alpha$, $\Delta=\alpha-1$, $C>\alpha$, and fixed
$u<\min(1,\Delta)$. Then $2Q\le P^{\beta/(1-\beta)}$
eventually and the lower count is $\gg P^{\Delta-u}$.
This proves the final assertion.
