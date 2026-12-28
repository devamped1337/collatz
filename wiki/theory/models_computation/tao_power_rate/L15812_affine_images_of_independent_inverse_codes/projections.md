---
name: theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/projections
desc: |
  Use the spans of subsets of the columns to test for
  singularity of a projection. Compare products across
  the entropy threshold, including the equality case.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/projections

***

This continuation of the [proof](_proof.md) treats
biases on both sides of the root $p_*$. Write
$U=\mathbb Z_3^\times$ and $\theta=\log_2 3$.
Call $0<p<p_*$ low and $p_*\le p<1$ high.
By [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] all the laws have support $U$. Low laws are
equivalent to Haar measure on $U$. The arguments below
give singularity of high laws also at equality.

## 6. Information at one high bias

Let $\pi_g=p(1-p)^{g-1}$ be the geometric probabilities
of the independent positive gaps $G_i$ between ones,
starting from zero. Put
$$
 d=\frac{H_2(p)}{p\theta},\qquad
 I_n=-\log_2\mu_p[Z\bmod 3^n].
$$
Here the bracket denotes the class of the sampled code
$Z$. Then $I_n/n\to d\theta$ almost surely.

Indeed the conditional probability
$r_k(g)=\Pr(G_1=g\mid Z\bmod3^k)$ tends to one at
the actual gap by [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] and martingale convergence.
For $L_k=-\log_2 r_k(G_1)$ the supremum over $k\ge1$
is integrable. Given $G_1=g$ the chance that any
$r_k(g)<u\pi_g$ is at most $u$ for $0<u<1$.
Sum the joint probabilities with $G_1=g$ on disjoint
classes of first crossing and divide by $\pi_g$.
Thus the excess of $\sup_k L_k$ over $-\log_2\pi_{G_1}$
has an exponential upper tail.

Writing $S$ for the gap shift, we have
$$
 I_n=\sum_{i=0}^{n-1}
       \big[-\log_2\pi_{G_{i+1}}-L_{n-i}\circ S^i\big].          \tag{9}
$$
Once the first gap $g$ is fixed, the code is
$2^{-g}(1+3Z')$ for an independent tail code $Z'$.
The observed class at depth $k$ therefore prescribes
one class at depth $k-1$ on the tail, proving (9)
by iteration.

For each fixed $K$ bound all but the last $K$ terms
in the sum of the $L$ terms by translates of
$\sup_{k\ge K}L_k$. The last fixed number are $o(n)$
almost surely by integrability and summability of
the tail probabilities at positive multiples of $n$.
The ergodic theorem bounds the upper limit of the
average by $\mathbb E\sup_{k\ge K} L_k$, tending to
zero by dominated convergence. Apply the strong law
to the first terms, of mean $H_2(p)/p$.

## 7. The rank test for a linear image

Consider
$$
               \sum_i a_i v_i X_i\in\mathbb Q_3^l
$$
with independent inputs of the specified biases, fixed
columns $v_i$ and nonzero scalars $a_i$. Quotient by
the span of the low columns. The quotient has dimension
$r$. Let $H$ index the high inputs and $w_i$ be their
quotient columns. We use the test
$$
 \begin{aligned}
  &\operatorname{rank}(w_i:i\in H)=r,\\
  &\sum_{i\in J} d_i >
      r-\operatorname{rank}(w_i:i\in H\setminus J)
           \quad(\varnothing\ne J\subseteq H),
      \qquad d_i=\frac{H_2(p_i)}{p_i\theta}.                    \tag{10}
 \end{aligned}
$$
The low input sum has a density on its span for every
scaling. Indeed one can first use any basis among its
columns and condition on the other low inputs. A
singular quotient law gives singularity by pulling
back a null set. An absolutely continuous quotient
law gives absolute continuity by slicing a Haar null
set along the span and conditioning on the high inputs.
This settles $r=0$, including the zero-dimensional
case, with Haar mass one at the unique point.

### Failure gives singularity at every scaling

A proper linear span is Haar null. Otherwise quotient
further by all columns outside a violating $J$.
The dimension left is
$s=r-\operatorname{rank}(w_i:i\in H\setminus J)>0$.
All realizations agreeing through $n$ gaps on each
remaining input project into a ball about the observed
image of radius $3^{C-n}$ for fixed integer $C$,
using the maximum norm. The mass of the ball is at
least the product probability of these gap prefixes.

The negative binary logarithm of this lower bound
is a sum of independent identically distributed
quantities with mean $\theta\sum_{i\in J}d_i\le s\theta$
per depth and finite strictly positive variance.
In the strict case the mass divided by Haar volume
is unbounded almost surely by the strong law.
At equality the centered sums are unbounded below
almost surely by the central limit theorem and
the zero-one law. Indeed for each fixed negative
threshold the probability of crossing it is at
least one half. Let the threshold decrease to minus
infinity and use that unboundedness below is a tail
event.

The set where these density ratios are unbounded
has Haar measure zero. The maximal balls at the
specified depths with ratio above $K$ are disjoint
with total volume at most $1/K$. Thus the projected
law is singular as claimed. One high input in
dimension one gives singularity of that law itself.

### Success gives absolute continuity at almost every scaling

Suppose $r>0$. Choose $0<d_i'<d_i$ still satisfying
all the strict inequalities in (10). By Section 6,
restrict each high law to increasing sets exhausting
it up to null sets on which its depth $n$ ball masses
are at most $C3^{-d_i'n}$ for all $n$. Indeed use the
set of centers satisfying all these bounds and let
the integer $C$ increase. Any ball meeting the set
has a center there.

Fix such restrictions. Choose coordinates on the
quotient and normalize so all its columns are
integral. Take $a_i$ independently Haar on $\mathbb Z_3$.
This suffices by first choosing an arbitrary bounded
ball about zero for each scalar, absorbing its radius
by scaling the corresponding column, then clearing
all denominators by a common power of three on the
output. Countably many balls suffice.

Take two inputs $x,y$ with the product of the
restricted measures. Put
$h_i=\min(n,v_3(x_i-y_i))$ for each high input,
using $v_3(0)=+\infty$. Order columns by increasing
$h_i$ and select a basis greedily, keeping a column
when it increases the rank. Condition on all
scalars outside the basis. Agreement of the two
quotient images modulo $3^n$ has probability at most
$$
        C'3^{-rn+\sum_{k=1}^n
                    (r-\operatorname{rank}(w_i:h_i<k))}.        \tag{11}
$$
Indeed replace differences zero modulo $3^n$ by
$3^n$ without changing the test. The contribution
of the selected columns to the difference is then
uniform on a lattice of volume the absolute ternary
determinant of their basis times $\prod_i 3^{-h_i}$
over the basis. Use the ratio of the ball volume
$3^{-rn}$ to this volume. There are only finitely
many possible bases. The sum of the $h_i$ on the
chosen basis is precisely the sum in (11), by the
greedy rule at each cut $k$.

The pair mass with prescribed $h_i$ is at most
$C''\prod_i3^{-d_i'h_i}$. Combine this with (11)
and put $J_k=\{i:h_i\ge k\}$. At every nonempty
$J_k$ the exponent in addition to $-rn$ gains
a fixed negative amount by (10) for the $d_i'$.
There are $\max_i h_i$ such layers. The number
of vectors with maximum $h$ is at most
$(h+1)^{|H|}$. Summing gives an expected mass
of agreeing pairs at most a constant times $3^{-rn}$.

Multiply this pair mass by $3^{rn}$ to obtain the
squared second norm of the depth $n$ density, constant
on each residue class with the correct mass there.
For each scaling the squared norms increase, so
almost surely they are bounded. The squared norm of
a difference at two depths equals the difference
of the squared norms, by averaging within classes.
Thus these densities converge in second norm and
give the full restricted quotient law. Exhaust the
restrictions to get absolute continuity. No bound
on the second norm of the unrestricted law is needed.

### The alternatives at a fixed scaling

For any fixed matrix $V$ over $\mathbb Q_3$ and
independent inputs $x$ of any biases in $(0,1)$,
the law $\nu$ of $Vx$ is either singular or equivalent
to Haar measure restricted to $S=V(U^m)$, where $m$
is the number of inputs. In the second case $S$ has
positive volume.

Indeed if a Haar null set $N$ has positive $\nu$
mass, enlarge it to
$$
                     N+V(\mathbb Z[1/2]^m).
$$
This is still a null set, by countability. Its preimage
in the sequence of independent bit vectors is invariant
under finite permutations of times. Such a change keeps
the count of each coordinate over the affected prefix.
The tail coefficients agree and the offsets differ
by dyadic rationals. The preimage thus has probability
one. To see the zero-one step, approximate it in
probability by a cylinder on the first $t$ vectors
and swap these with the next $t$. The two cylinders
are independent and both approximate the same event.
As the approximation error tends to zero, its
probability equals its square. This proves singularity.

Otherwise $\nu$ has a density. Clear denominators of
$V$ by a common output scaling. Let $E\subseteq S$
be the positive set of the resulting density with
Haar volume $c>0$, using unit volume on the integral
lattice. For any $y=Vx\in S$ and any $n\ge1$, choose
a prefix of $n$ gaps giving the class of each $x_i$
modulo $3^n$, using full support. Append zero bits
to give the words one common length $t$. The resulting
positive component of the mixture for $\nu$ is the
image of $\nu$ under
$$
                    z\mapsto y_0+3^n 2^{-t}z,
                    \qquad y_0\equiv y\bmod3^n.
$$
Hence the image of $E$ lies in $E$ up to a null set.
It occupies fraction $c$ of the ball of depth $n$
at $y$. This holds at every depth in every ball
meeting $S$. Thus $S\setminus E$ is null. Indeed
approximate it in Haar measure by finite unions of
balls meeting it and apply the same fraction bound.
Undoing the scaling gives the assertion.

## 8. Comparison with a product of arbitrary biases

First project to the high target rows. If any uses
a low input, its output has a density, giving
singularity in that row. Otherwise Sections 1 to 5
of the [proof](_proof.md) apply to these rows.
They require distinct matched high columns of the
corresponding biases. If there are no high rows
use the single empty match. If the matching fails
the laws are singular.

Fix a tuple of prefix matches at the prescribed
lengths. Its two high components share the reference
product law
$$
        \lambda=\bigotimes_j (g_{v_j})_*\mu_{q_j},
               \qquad \operatorname{supp}\lambda
                       =\prod_j g_{v_j}(U),
$$
with the weights $P,Q$ of (1) on the card.
Here $v_j$ denotes the matched output word.
Given a high output $s$ the used high inputs
are exactly the inverse scalar row functions at $s$.
Thus in the remaining $l$ low output rows we compare
$$
                    b(s)+Vx\qquad\text{with a law
                          equivalent to Haar on }U^l,
$$
where $x$ collects all $m$ unused inputs, independent
of the matched ones, with their original product law.
Apply (10) to the columns of $V$.

A singular free law, in particular from a failed
test, gives singularity by translating one fixed
supporting null set by $b(s)$ in every section. When
the free image has a density, the two full laws have
positive overlap exactly when some matched tuple
permits
$$
              s\in\prod_j g_{v_j}(U),\qquad
              x\in U^m,\qquad b(s)+Vx\in U^l.                 \tag{12}
$$
Indeed this relatively open condition on the indicated
supports gives positive joint mass in the region
where the matched target component of weight $Q$
is equivalent to $\lambda$ times Haar restricted
to $U^l$. The converse follows by the supports and
singularity of the unmatched components. For fixed
coefficients, (12) needs only sufficiently many
residue digits by compactness and continuity.
The test suffices at every scaling if the low columns
span the low output space. In general, when (10)
holds, the conclusion holds for Haar almost every
independent scaling of the free columns, with the
matched rows and the function $b$ fixed.

## 9. Equivalence and the square case

For equivalence the matching on the high rows must
use identity maps and equal biases, by projection.
After permutations let $u$ be the matched high inputs
and write $b(u)=Bu+c$. By Section 7 the free law
must have a density, and then it is equivalent to
Haar on $VU^m$, with $m$ the number of free inputs.
Equality of compact supports is necessary, giving
$$
                  VU^m+Bu+c=U^l
$$
for every high unit tuple $u$. It also suffices by
conditioning on the used inputs.

Take differences to obtain
$V\mathbb Z_3^m=\mathbb Z_3^l$ since $U-U=\mathbb Z_3$.
Thus $V$ is integral and has full row rank modulo three.
The shift $Bu+c$ is integral for all the indicated $u$.
A row with two or more nonzero entries modulo three
attains every residue on unit inputs, impossible.
Each row hence has one nonzero entry modulo three,
in a distinct column by rank. Since this entry gives
both unit residues, the shift must vanish modulo
three at every $u$. Taking differences again, this
means every entry of $B,c$ lies in $3\mathbb Z_3$.
Conversely these conditions give the support equality.
The selected square block maps $U^l$ onto itself
by its invertibility and its reduction, and the
remaining columns and shifts add only multiples
of three.

When the original dimensions agree, matching the
high rows leaves exactly $l$ free inputs. If any
are high, $r$ in (10) is at least their number.
The strict test for all of them fails since $d_i\le1$.
Otherwise the low columns must span, and in that case
a density follows for every scaling. This proves the
square assertions without an exceptional set of maps.
