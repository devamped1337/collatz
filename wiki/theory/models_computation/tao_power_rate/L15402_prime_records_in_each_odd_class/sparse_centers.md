---
name: theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/sparse_centers
desc: |
  A second comparison for bounded trigonometric polynomials.
  Short additive relations between rationals force exact
  relations between dyadic truncations. This saves a power
  in the number of admissible non-dyadic numerators.
tags: []
sources:
  - "Evertse (1984), On sums of S-units and linear recurrences, Theorem 2"
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/sparse_centers

***

The [class comparison](_proof.md) only needs the phases
after projection. Here is a different estimate for a whole
set of frequencies. It permits a fixed power cost in the
Fourier expansion and saves every logarithmic power in the
prime comparison. It requires global boundedness of each
polynomial and additional hypotheses on zeros stated below.
The main proof of [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]]
does not use this estimate.

## 1. Few non-dyadic rational centers

Put $N=\log_2 X$, $\gamma=1-(\log_2 3)/2$, $Q=X^{1/100}$,
and $\Delta=X^{-99/100}$. Here $Q$ is a denominator bound.
For fixed $m\ge0$ take the set of frequencies modulo one
$$
 \mathcal S=\left\{\frac{a}{2^r}
       +\sum_{i=1}^m b_i\frac{3^{v_i}}{2^{t_i+u_i}}:
       0\le a<2^r,\quad |b_i|\le 2^{u_i}X^{\epsilon_i}\right\}.
$$
Take nonnegative integer exponents, integer coefficients,
and $\epsilon_i\ge0$. Fix one list of parameters per set with
$$
 r\le N/10000,\qquad t_i\le5N,\qquad
 v_i=t_i/2+O(N^{2/3}),\qquad
 \sum_i(u_i/N+\epsilon_i)\le1/10000.
$$
Fix the implicit constant. With
$\delta=1/(100000(m+1))$, for every $q\le Q$ whose odd part
exceeds one we have
$$
 \#\{0\le a<q:(a,q)=1,\ \|\xi-a/q\|\le 2\Delta
                         \text{ for some }\xi\in\mathcal S\}
                    \ll qX^{-\delta}.                            \tag{1}
$$

For this assertion assume
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse's Theorem 2, display (14)]]
with positive constant, over the rationals, $S=\{\infty,2,3\}$,
$T=\{\infty\}$. The library has checked the statement, leaving
the proof unverified. For a fixed number of terms
$z_i=c_i3^{v_i}2^{-t_i-u_i}$ with nonzero integer coefficients
of modulus at most $X$, assume no nonempty subsum vanishes.
For every fixed $\alpha>0$ and large enough $X$,
$$
       \left|\sum_i z_i\right|\ge
                    X^{-\alpha}\frac{\max_i|z_i|}{\prod_i|c_i|}. \tag{2}
$$
We allow an extra dyadic term of denominator at most $Q$
at date zero. Multiply by a common power of two to make
all terms integral of height at most $X^{12}$. The product
at the three places per term is at most $|c_i|$, and the
common factor cancels from the two real magnitudes. Use the
theorem with loss $\alpha/24$ and absorb its constant. For a
single term the inequality is immediate.

Use the displayed real representatives of $\mathcal S$.
Put $H=\lfloor X^\delta\rfloor$. Consider all signed sums
of at most $10H$ such representatives, an integer of
modulus at most $X^{1/1000}H$, and at most one dyadic
fraction of modulus at most $H$ and denominator at most
$Q$. Combine terms of like index, combining the prefix,
integer, and extra dyadic fraction at date zero over their
largest denominator. Put
$$
 s_0=0,\quad w_0=12/1000,\qquad
 s_i=t_i/N,\quad w_i=u_i/N+\epsilon_i+3\delta\quad(i\ge1).
$$
Then $\sum_i w_i<13/1000$, $|c_i|\le X^{w_i}$, and, after
dropping zeros,
$$
        X^{-\gamma s_i-w_i-o(1)}\le|z_i|
                       \le X^{-\gamma s_i+w_i+o(1)}.
$$
The same bounds include the combined term at date zero.

In each minimal vanishing subsum on indices $I$, move the
smallest term in absolute value to the other side and apply
(2) to the rest. The largest-to-smallest ratio is at most
$X^{\sum_I w_i+o(1)}$. Comparing the earliest and latest
terms shows
$$
          \gamma(\max_I s_i-\min_I s_i)\le2\sum_I w_i+o(1).
$$
Here arbitrarily small fixed losses in (2) suffice because
there are only finitely many index subsets. Since $\gamma>1/5$
and the weights have fixed positive lower bounds, each such
span is at most $11\sum_I w_i$ for large $X$. Over every
allowed choice of coefficients select disjoint closed spans
greedily in decreasing order of length. Their concentric
triples cover all spans. Selected spans have disjoint index
sets, so the covered length is at most $33\sum_i w_i<1$.
Choose one cut in $[1,2]$ outside the spans and away from
the finitely many dates.

If the whole sum has modulus at most $X^{-19/20}$, delete
minimal vanishing subsums successively. No remaining term
can have date $\le2$, since (2) would give a lower bound
$X^{-2\gamma-2\sum_i w_i-o(1)}>X^{-19/20}$. No deleted
subsum crosses the cut. Thus the part before the cut sums
**exactly** to zero. Truncating any one representative to
this part gives a dyadic value within $X^{-9/50}$ of it.

## 2. Counting the numerators

Write $q=2^e d$ with $d>1$ odd. Select one real representative
$\xi_a$ per counted numerator and write $v_a$ for its
truncation. Take $n_a\in\mathbb Z$ with
$|\xi_a-a/q-n_a|\le2\Delta$. For $d\le H$ the sum
$d\xi_a-a/2^e-d n_a$ has modulus at most $2H\Delta$.
Its early part gives $d(v_a-n_a)=a/2^e$. Clearing powers
of two forces $d\mid a$, impossible.

For $d>H$, in each nonempty class of $a\bmod 2^e$ translate
the fractions by one of them to form a set $A$ in
$(1/d)\mathbb Z/\mathbb Z$ containing zero. Associate the
same differences of the $v_a$ modulo one. Equal sums of up
to $2H$ elements on each side have equal dyadic associates,
by the cut with at most $8H$ original terms and error
at most $16H\Delta$. The integer lifts fit the allowed
range since $|\xi_a|\le1+mX^{1/10000+o(1)}$.
Distinct sums have distinct associates because their
separation is at least $1/d$ and
$8H(X^{-9/50}+2\Delta)=o(1/d)$.

Thus the map on the $H$-fold sumset $HA$ is injective and
preserves every relation $x+y=z$ within it. If $A$ is not
a singleton, $HA$ cannot equal the subgroup $G$ generated
by $A$. Otherwise it embeds a nontrivial finite group of
odd order into the dyadic rationals modulo one.

For clarity an elementary growth bound suffices here.
For $S=A$ or $-A$ minimize $|U+S|-|U|$ over nonempty
$U\subset G$ with $U+S\ne G$. The minima are the same,
say $\kappa$, since the complement of $U+S$ has boundary
at most that of $U$ for $-S$. Choose a smallest minimizer
over both signs and translate it to contain zero. By the
same complement argument $2|U|\le |G|-\kappa$. If $U$ and
$U-x$ differ for $x\in U$, their nonempty intersection
has boundary greater than $\kappa$ by minimality of size.
By submodularity their union has boundary below $\kappa$,
since adding $S$ distributes over unions and sends an
intersection inside the intersection of the sums. Yet the
union has size below $2|U|$ and cannot fill $G$ upon adding
$S$ with that boundary. This contradicts minimality of
$\kappa$. Thus $U$ is a subgroup. Since $S$ generates $G$
and contains zero, $U+S$ has at least two cosets. Hence
$\kappa\ge |U+S|/2\ge |A|/2$.

Apply this growth bound from $\{0\}$ through $HA$ to get
$d\ge1+H|A|/2$ for a nonsingleton. In all cases
$|A|\le1+2d/H$. Summing over the $2^e$ classes proves (1).

## 3. A comparison with every logarithmic saving

Partition $(X,2X]$ into at most $X^{1/1000}$ intervals.
On each use a trigonometric polynomial
$f_I(n)=\sum_\xi c_\xi e(\xi n)$ with frequencies in one
set as in Section 1, $\sum|c_\xi|\le X^{1/1000}$, and
$|f_I(n)|\le1$ for **every integer** $n$. The lists may
vary by interval with fixed bounds on $m$ and the constants.
Write $f$ for the resulting function on the partition.
For every fixed $A>0$, uniformly on every subinterval $J$
of $(X,2X]$,
$$
 \sum_{n\in J}(\Lambda(n)-2\mathbf1_{\{n\ {\rm odd}\}})f(n)
                  \ll_A X N^{-A}.                                \tag{3}
$$

In addition to (2) use the following explicit hypotheses.
Write $T=X^{1/20}$. For each primitive Dirichlet character
$\chi$ of conductor $r_0\le Q$, including the trivial one
of conductor one, use its nontrivial zeros $\rho$ through
height $T$, counted with multiplicities. Assume uniformly
for $X/2\le u\le v\le4X$ the difference formula
$$
 \sum_{u<n\le v}\Lambda(n)\chi(n)
 =\mathbf1_{\{r_0=1\}}(v-u)
  -\sum_\rho\int_u^v t^{\rho-1}\,dt
  +O(XT^{-1}N^C)
$$
for a fixed $C$. Assume also, over all these primitive
characters, the total count $O(Q^2TN^C)$ and the bounds
$$
 \begin{aligned}
 \#\{\rho:\Re\rho\ge\sigma\}&\ll (QT)^{8(1-\sigma)} N^C
                               &&(1/2\le\sigma\le1),\\
 1-\Re\rho&\gg (N\ln N)^{-3/4}
                               &&(r_0\ \text{a power of two, including }1).
 \end{aligned}                                                     \tag{4}
$$
These analytic estimates are hypotheses throughout. In
particular a near-real exceptional zero at an odd conductor
is allowed. No estimate for such a zero is inferred here.

Together they imply
$$
 \sum_{\chi,\rho}X^{\Re\rho-1}\ll N^{C+1},
 \qquad
 \sum_{\substack{\chi,\rho\\ r_0\ {\rm dyadic}}}
                   X^{\Re\rho-1}\ll_A N^{-A}.                    \tag{5}
$$
Below $1/2$ use the total count. Above it split
$1-\Re\rho$ into bins of width $1/\ln X$. The resulting
geometric series has ratio $\exp(-1+12/25)$ by (4).
In the second sum the first occupied bin tends to infinity
faster than $\ln N$ by the zero-free region.

These assumptions alone suffice for (D) on the main card.
For an odd class modulo $R\le X^{1/12500}$ a power of two,
use character orthogonality, replacing each character by
its primitive inducing character at cost $O(\log X)$ per
character from powers of two. No primitive character occurs
twice. For length $h$ the zero contribution after division
by $h/\varphi(R)$ is bounded by the second sum of (5)
times a constant. The remaining relative error is
$O(RXT^{-1}N^C/h)=o(1)$ for $h\ge X^{199/200}/4$.
Only (D) itself is needed in the main proof.

## 4. Separating the rational arcs

Take a smooth bump $\phi$ valued in $[0,1]$, one on
$[-1,1]$ and zero off $[-2,2]$. For each reduced center
$\alpha=a/q$ modulo one with $q\le Q$ take the multiplier
$\phi((\xi-\alpha)/\Delta)$ using the short signed difference.
The supports are disjoint by the separation $Q^{-2}$.

For a frequency with nonzero remaining multiplier, Dirichlet
approximation with denominator bound $\lceil1/\Delta\rceil$
gives reduced $a/q$ with $Q<q\le\lceil1/\Delta\rceil$ and
$|\xi-a/q|\le q^{-2}$ modulo one. On each interval the
Mangoldt exponential sum is $O(X^{199/200+o(1)})$. We give
the details to isolate the analytic hypotheses in Section 3.
Repeat the convolution argument of
[the two phase estimates](phases.md) with no progression
restriction, variation bounded by a constant, and
$V=X^{1/100}$. In any block of at most $q/2$ consecutive
integers the values $k\xi$ are separated modulo one by
at least $1/(2q)$, by comparison with $ka/q$. Thus through
$K$ positive integers,
$$
      \sum_{k\le K}\min(U,\|k\xi\|^{-1})
                      \ll (K/q+1)(U+q\ln q).
$$
For $K\le q/2$ the term $U$ can be dropped since the values
are separated from zero too. For type I before normalization
use dyadic $d\sim D\le V^2$ and $U=X/D$. The cost apart
from $X^{o(1)}$ is $O(q\ln q)$ if $2D\le q/2$, and
$O(X/q+D\ln q)$ otherwise. In type II use (3) of the phase
page with the progression modulus one and $H\asymp L$,
$\Delta$ there of order $1/M$, with $ML\asymp X$,
$M\ge L\ge V/2$. The squared normalized bound, including
the diagonal, is
$$
          X^{o(1)}(1/q+1/L+1/M+q/X)\ll X^{-1/100+o(1)} .
$$
This gives the claimed sum. The weight
$2\mathbf1_{\rm odd}=1-e(n/2)$ costs $O(1/\Delta)$ by
geometric summation since the centers zero and $1/2$ have
been removed. Paying the coefficient norms and number of
intervals gives $O(X^{997/1000+o(1)})$.

For a single interval and real $t$ put
$$
 P_\alpha(t)=\sum_\xi c_\xi
     \phi((\xi-\alpha)/\Delta)e((\xi-\alpha)t).
$$
Uniformly in $t$,
$$
                   \sum_\alpha |P_\alpha(t)|^2\ll1.              \tag{6}
$$
To see this, on the circle take the function
$K(s)=\phi(s/\Delta)e(st)$ supported near zero, using
the signed representative. Let $k_n$ be its Fourier
coefficients and $w_n=1+\Delta^2(n-t)^2$. The sequences
$(\sqrt{w_n} k_n e(-\alpha n))_n$ have squared norm
$O(\Delta)$ and are mutually orthogonal. Indeed Parseval
gives the ordinary part from the translates of $K$ and
the other part from translates of
$\Delta((2\pi i)^{-1}K'-tK)$, also bounded and supported
in the same arc. The translates for distinct centers
have disjoint supports. Fourier inversion gives
$P_\alpha(t)=\sum_n k_n e(-\alpha n) f_I(n)$.
Apply Bessel's inequality using
$\sum_n|f_I(n)|^2/w_n\ll1/\Delta$. This step uses the
polynomial bound outside its own interval.

## 5. The remaining integrals

On units modulo $q$, expand $e(an/q)$ in characters.
For a character induced by the primitive $\chi$ of
conductor $r_0\mid q$ its coefficient $b_{\alpha,\chi}$
has modulus at most $\sqrt{r_0}/\varphi(q)$ and for
$r_0=1$ equals $\mu(q)/\varphi(q)$. Indeed inclusion and
exclusion in the Gauss sum leaves only the divisor
$q/r_0$, which must be squarefree and prime to $r_0$.
For each other divisor prime to $r_0$ the remaining
complete residue blocks modulo $r_0$ cancel by the
geometric sum. The primitive Gauss sum has modulus
$\sqrt{r_0}$ since its Fourier transform vanishes on
nonunits by primitivity and has equal modulus on the
units, so Parseval gives the value. For vanishing at a
nonunit, multiply the summation variable by a unit fixing
the frequency on which the character is nontrivial. Such
a unit exists because otherwise the character factors
through the smaller denominator.

Dropping prime powers over primes dividing $q$ and lifting
the characters to their primitive versions costs
$O(q\log^2 X)$ per mode. Apply the difference formula of
Section 3 to each primitive character with twist
$e((\xi-\alpha)t)$ by partial summation. The error grows
by $O(1+X\Delta)$. Over all characters, intervals, and
coefficient norms the resulting error is at most
$$
                X^{1-1/20+1/100+1/100+2/1000+o(1)} .
$$
The comparison weight on centers $0,1/2$ gives the same
principal integrals with signs $+1,-1$ up to
$O(1+X\Delta)$ per mode by summation versus integration.
Other centers cost $O(Q)$ per mode for this weight.
The principal coefficient vanishes at dyadic denominators
larger than two.

Fix a primitive $\chi$. Use only centers whose supports
meet the frequency set on this interval. For centers whose
denominator has odd part greater than one, (1) gives
$$
 \sum_{\alpha\ {\rm restricted}} |b_{\alpha,\chi}|^2
 \ll \sum_{\substack{q\le Q\\r_0\mid q}}
       q X^{-\delta}r_0/\varphi(q)^2\ll X^{-\delta}N^3 .
$$
Here $q/\varphi(q)\ll\ln(2q)$ follows by expanding the
product $\prod_{p\mid q}(1+1/p)$ into a harmonic sum and
bounding $\prod_p(1-1/p^2)^{-1}$. The unrestricted bound
is $O(N^3)$ by counting all numerators. By (6) the sum of
$b_{\alpha,\chi}P_\alpha(t)$ has modulus
$O(X^{-\delta/3})$ on the restricted set and $O(N^2)$ on
the whole set. These are pointwise bounds. Integrate on
each interval and sum their lengths only once.

This controls the remaining principal integrals by the
restricted bound. In the zero terms a non-dyadic conductor
occurs only at restricted centers and the total zero weight
is bounded by the first sum of (5). For a dyadic conductor
the second sum of (5) pays for the unrestricted bound.
This proves (3) with all constants depending on the fixed
parameters. In particular partial summation removes the
prime logarithm on a subinterval. For a function supported
on an event of odd-integer probability at least $N^{-A_0}$
with $A_0$ fixed, this gives error little-oh of that
probability after normalization on primes and on odd inputs.
Indeed $1/\ln n$ varies by relative $O(1/N)$, and (3)
applied to the constant one gives the normalizing prime
count after discarding higher powers.

This comparison concerns a specified spectrum. It supplies
no uniform estimate over unrestricted bounded tests of the
input integer.

## 6. Applying (3) to the late records

Here is a second proof for a restricted part of the card.
Use (2) and the character hypotheses of Section 3 in place
of a direct phase separation assumption. Retain the notation
$u,n,c,\epsilon$ of the card and fix $A_0>0$. For the same
finite list of shifts $d$ in all classes, retain the prefix
$x\bmod 2^u$ and all the pairs $(T^n(x+d),J_n(x+d))$.
Then (1) of [the card](_index.md) holds for this record
whenever $\mu_E=\Pr_O(E)\ge N^{-A_0}$. It includes the
subsequent pairs at every later date. In particular it
covers both selections $E_\pm$ in
[the length proof](neighboring_lengths.md) with even $u$
obtained by rounding $\epsilon N$ down, since changing
$u$ by one leaves their leading asymptotics unchanged.
The independent component law used for the lengths still
has its own Subspace Theorem input.

We give the details because summing an error of order
$N^{-A}$ once per prefix would fail. The character hypotheses
give (D) by Section 3. In particular either population gives
each odd class mass $(1+o(1))2/2^u$ uniformly. Discard
prefixes for which some initial count $j_0=J_u(x+d)$ has
$|j_0-u/2|>N^{5/9}$. This costs $o(\mu_E)$ in both laws.
Indeed over all uniform residues the count in each shifted
row is binomial, and restriction to odd residues costs at
most a factor two. The tail is at most $2\exp(-2N^{10/9}/u)$
by the exponential moment bound
$\cosh(t/2)^u\le\exp(ut^2/8)$.

Use [Sections 2–5 of the class proof](_proof.md) on each
remaining prefix with just the terminal history in each
row. The hold, run lengths, grids and cell subdivisions
can be chosen identically for the classes. The accumulated
count $j_0$ adds a constant to the relative count, and
all single-run and rounding errors there are uniform.
Use only one projection per run, with $m=M$ in Section 5
there, choosing the numbers of cells successively to make
the sum of selected lengths at most $\epsilon N$ in each
term. This is possible since the cost in length per run
is $O(lM^{-1/6})$ even after squaring. The errors can
be made arbitrarily small multiples of $\mu_E$ after
summing over prefixes with their probabilities.

Group the retained prefixes in $E$ by the vector of initial
counts, giving $N^{O(1)}$ groups. Within one group and one
term of the squared expansion, fix the history in each row.
On a prefix $a$ extend
$$
         Y_a(x)=3^{j_0}(x+d)2^{-u}+U_u(a+d)
$$
affinely to all $x$, using the offset specified by the
first $u$ bits. The terminal rounded site in each row is
a monotone step function with $O(X^{c/6+2\epsilon})$
changes by Section 4 of the class proof. Refine the
interval simultaneously at these changes for **every**
prefix in the group. There are at most $2^u$ prefixes, so
the number of intervals is $O(X^{c/6+3\epsilon})<X^{1/1000}$.

On each resulting interval, at a fixed assignment of selected
cell words the term is a bounded function of the prefix,
of modulus at most one by the squared expansion. Use zero
off the group. For a selected cell of length $f_i$ at
relative date $s_i$ write
$$
       t_i=u+s_i,\qquad v_i=j_0+s_i/2-\lceil N^{2/3}\rceil .
$$
Its word is the index of a $2^{-f_i}$ arc containing
$3^{v_i}x/2^{t_i+f_i}$ plus a prefix-dependent translation,
by (9) of the class proof. We have $t_i\le5N$ and
$v_i=t_i/2+O(N^{2/3})$ by the retained count bound.
The $v_i$ are nonnegative integers for large $X$ because
all selected runs start a positive multiple of $N$ after
the prefix.

Regard the function as a function of the prefix and $m'$
circle variables, using the indicated translated arcs.
Smooth in each variable with the normalized Fejér kernel
of order $\lfloor 2^{f_i}X^\zeta\rfloor$ with
$\zeta=\epsilon/(m'+1)$. Its bound one and its prefix
support are preserved on the whole product. As in Section 6
of the class proof the mean error is $o(1)$ on each
class, by the single-run bound at $s_i$. The cuts for
each variable are the same on all the intervals for a
given prefix. Thus the boundary error is charged only
once per variable, and the total smoothing cost is
$o(\mu_E)$ at fixed projection parameters.

Expand in characters of the prefix group $\mathbb Z/2^u$
and in the circle variables, then substitute the actual
arguments. Each coefficient has modulus at most one.
The number before combining equal frequencies is at most
$$
           2^u\prod_i (1+2^{f_i+1}X^\zeta)<X^{1/1000}.
$$
These frequencies belong to the family of Section 1 with
$r=u$, $u_i=f_i$, $\epsilon_i=\zeta$, as
$\sum_i(f_i/N+\zeta)\le2\epsilon$. On every integer the
polynomial for this interval is bounded by one, since
before substitution the function was bounded everywhere.
This also applies when no cell is selected.

Use (3) with arbitrarily large fixed $A$ and sum over
the polynomially many count vectors and the fixed number
of histories and terms. The weighted difference after
normalization is $o(\mu_E)$. The whole approximation
vanishes outside $E$ and is bounded by a fixed constant
since the count groups have disjoint prefix supports.
Replacing prime weights by uniform primes therefore
costs $o(\mu_E)$ by (D), the relative variation of $\ln x$
and the negligible higher powers. Send the original
approximation error to zero. This proves the restricted
late comparison.
