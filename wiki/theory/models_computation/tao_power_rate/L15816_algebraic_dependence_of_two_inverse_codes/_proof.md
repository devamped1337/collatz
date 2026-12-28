---
name: theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/_proof
desc: |
  Read the bias from a minimum duration and remove
  exceptional pairs on lines and curves by Borel tests.
  Give a quadratic obstruction to a uniform rate at
  the threshold.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/_proof

***

We prove the [claim](_index.md) with one set for
all the biases. First we read the bias itself from
the ternary digits. This allows Borel tests that
depend on the bias without taking an uncountable
intersection of full sets.

Write $p_*\le p<1$ and
$s(p)=H_2(p)/p\le\log_2 3$. The reference law
$\mu_p$ uses independent geometric gaps of parameter
$p$. Its binary representation has independent bits
of bias $p$, with one at each cumulative gap duration.

## 1. The least possible duration

Let $D_n(x)$ be the minimum duration of $n$ positive
gaps giving $x$ modulo $3^n$, or infinity if there is
no such word. For fixed $p$ and $\epsilon>0$, every
list of at most $2^{(s(p)-\epsilon)n}$ classes modulo
$3^n$ has exponentially small $\mu_p$ mass. Indeed,
otherwise we could condition on hits of probability
$2^{-o(n)}$ along a subsequence. The divergence from
the reference gap law would be $o(n)$ and the offset
entropy at least $s(p)n-o(n)$, impossible on the list.
Here we use Section 1 of the proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]]. Its
argument through the conditional entropy lower bound
holds also for $s(p)=\log_2 3$, since [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] gives
the required limit even at equality for a single
geometric gap per symbol. This step uses no strict
trit entropy deficit.

For rational $1<c<1/p$ let $A_{n,c}$ be the residues
with $D_n\le cn$. Count the choices for the positions
of $n$ ones among $\lfloor cn\rfloor$ places to get
$$
 |A_{n,c}|\le\binom{\lfloor cn\rfloor}{n}
             \le 2^{(s(1/c)+o(1))n},\qquad s(1/c)<s(p),         \tag{1}
$$
since $s$ is strictly decreasing. Almost surely these
lists are eventually avoided for every such $c$, by
summability. The generating gaps give
$\limsup D_n/n\le1/p$ by the strong law. Hence
$$
               D_n(x)/n\longrightarrow 1/p
                         \quad\text{for }\mu_p\text{-a.e. }x.   \tag{2}
$$
On the Borel set where the limit exists and has
reciprocal in $[p_*,1)$ write $p(x)$ for that
reciprocal. Equation (2) gives the correct value
almost surely at **each** bias.

## 2. Dependence forces equal tags

Fix a countable subfield $K$ of $\mathbb Q_3$. We
construct a Borel set $E$ of pairs $(p,x)$ whose
section $E_p$ has full $\mu_p$ measure for every
$p$. First require that $p(x)=p$ and $x$ be
transcendental over $K$. The excluded algebraic
points form a countable set, null by [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]].

Take all nonzero polynomials in $K[X,Y]$, multiplying
each by a power of three to make its coefficients
integral at three. For $P$ on this countable list,
$r\ge0$ integral and $c\in(1,1/p_*)$ rational, define
$B_n(P,r,c)$ for $n>2r+1$ as the list of residues
$x$ admitting some $y$ in $A_{n,c}$ with
$$
        P(x,y)\equiv0\bmod3^n,\qquad v_3(P_X(x,y))\le r.
$$
Each $y$ supplies at most $3^{2r+1}$ residues.
In one class modulo $3^{r+1}$ the valuation of a
polynomial difference at distinct arguments is the
valuation of their difference plus the derivative
valuation there, when that valuation is at most $r$,
by Taylor expansion. Thus solutions in the class
agree modulo $3^{n-r}$.

Require $x$ to avoid $B_n(P,r,c)$ eventually for each
such triple with $c<1/p$. By (1) and the list bound
this countable Borel test is full at every bias.
If two retained points are dependent with $p(x)<p(y)$,
choose a polynomial relation of least total degree
over $K$. It involves both variables by transcendence.
Its partial in $X$ is nonzero at the point, since
otherwise differentiation would give a relation of
smaller degree in characteristic zero. After the
fixed scaling use $r=v_3(P_X(x,y))$. Choose
$1/p(y)<c<1/p(x)$ rational. The defining limit puts
$y$ in $A_{n,c}$ eventually, contrary to the test
for $x$. Reversing the variables excludes the
opposite order.

## 3. Affine exclusions

Choose a factorization of each polynomial on the
list over $\mathbb Q_3$. The factors still form
a countable family. Exclude the finitely many roots
of each univariate factor. For the lines $Y=f(X)$
among the factors take all with nonzero slope and
at least one nonrational coefficient. Include also
every nonidentity rational affine map with unit
slope at two and intercept integral there.
For each of the resulting maps, $\mu_p$ and $f_*\mu_p$
are mutually singular by [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]], including Section 3
of its proof.

At depth $n$ take the union of integral trit classes
where the original mass is strictly larger than the
image mass. The sum of the original mass outside and
the image mass inside this union is the finite overlap.
It tends to zero by singularity and approximation by
finite unions of balls on the compact union of the
supports. Class probabilities are Borel in $p$, being
countable sums of geometric word weights. This also
holds for affine images, using a sufficiently deep
input cut to determine an output class.

For $j\ge1$ take the least $n\ge j$ with error at
most $2^{-j}$. This choice is Borel in $p$. Eventual
membership in these unions defines $E_{p,f}$, full
under $\mu_p$ and null under $f_*\mu_p$ by summability.
Require
$$
                         x\in E_{p,f}\setminus f^{-1}E_{p,f}   \tag{3}
$$
for every listed map at this same $p$. Two points
of the same section cannot be related by one of
these maps.

## 4. Nonlinear factors at strict bias

At $p>p_*$ take each irreducible factor of degree at
least two depending on both variables with a point in
$\mathbb Q_3^2$. Scale it to integral coefficients
at three. The [plane curve estimate](plane_curves.md)
gives an exponentially small upper bound on the mass
of a measure supported on its congruence at depth $n$
with both marginals dominated by $\mu_p$. The same
estimate applies to a matching of residue masses.
Indeed one may lift each matched edge using the
original conditional laws on its two classes.

Process the edges of the congruence relation on two
copies of the finite residue set in lexicographic
order. Begin with the original masses on both sides.
On each edge match the lesser of the two residual
masses and deduct it from each. Remove all exhausted
vertices on both sides, including those of initial
mass zero. No edge remains between survivors. The
removed union has $\mu_p$ mass at most twice the
total matched mass, hence exponentially small.

Require eventual survival at this factor. At each
depth all operations are finite and Borel in $p$.
For each fixed strict $p$ the requirement is full
by summability. Apply it to the countable family.
The estimates need no uniformity in $p$. No exact
nonlinear factor on this list can contain a pair
from a surviving strict section, since its congruence
would hold at every depth. This completes the
construction of $E$.

The [plane curve estimate](plane_curves.md) separately
proves the asserted uniform bound for absolutely
irreducible integer polynomials of small logarithmic
height. Such polynomials of degree at least two
necessarily depend on both variables.

## 5. A decoder on the sections

Starting at $x\in E_p$, read the unique bit $e$
for which $g_e^{-1}(x)$ belongs to $E_p$, where
$g_e(z)=(3^e z+e)/2$. Replace the point by that tail
and keep $p$ fixed. At most one bit can work, since
$g_0^{-1}g_1(z)=3z+1$ is among the excluded maps
of (3). Require that this procedure succeed forever
and that the limiting frequency of ones be $p$.
These are Borel tests. They hold almost surely
because each actual tail has law $\mu_p$ and the
actual bits have this limiting frequency. The bits
reconstruct the original point, since the remaining
term $3^{J_u}2^{-|u|}z$ after a prefix $u$ tends
to zero in $\mathbb Q_3$ as the number $J_u$ of
ones tends to infinity.

Define $S$ by applying these requirements, including
$(p,x)\in E$, at $p=p(x)$. This is one Borel set full
at every bias. Its decoded tails remain in $S$ with
the same parameter. If $x,y\in S$ satisfy an affine
relation over $K$ with nonzero slope, the parameters
agree by Section 2 and (3) excludes a nonrational
line. For rational coefficients, cut at the two
lengths of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]]. The rational map on the tails now
has binary unit slope and intercept integral at two.
By (3) it is the identity. The unique continuation
gives the same suffix on each track. Conversely equal
suffixes give the rational map $g_v g_u^{-1}$ from
the two prefixes.

At a strict parameter, Section 4 shows that only a
line factor can vanish at the selected pair. Thus
dependence is equivalent to the same common tail
condition whenever either parameter is strict. The
endpoint argument below concerns the rate alone.

## 6. A fixed nonlinear obstruction at equality

Now use $p=p_*$, $\mu=\mu_p$, $F(x)=x+3x^2$.
The factor $1+3(x+y)$ in $F(x)-F(y)$ after dividing
by $x-y$ is a ternary unit. Thus $F$ permutes
residues at every depth.

Every unit class at each depth has positive $\mu$
mass. Indeed for a desired unit $z$, choose a positive
first gap $g$ with $2^g z\equiv1\bmod3$ but
$2^g z\not\equiv1\bmod9$. This is possible since
two generates the units modulo nine. The remaining
target $(2^g z-1)/3$ is a unit. Induct on the
remaining depth using the positive gap weights.

Let $\mu_n$ be the law modulo $3^n$ and
$\theta=\log_2 3$. By [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]],
$H(\mu_n)=n\theta-o(n)$. For fixed $\epsilon>0$
discard atoms larger than $M=3^{-n}2^{\epsilon n}$.
Their total mass tends to zero. Indeed their uniform
probability is at most $2^{-\epsilon n}$, so binary
data processing bounds their $\mu_n$ probability by
$$
                  \frac{n\theta-H(\mu_n)+1}{\epsilon n}.
$$
The same holds after applying $F$.

Fix a residue $b_0\bmod3^r$ divisible by three,
$r\ge1$. Choose compatible unit classes of $F(X)$
and $Y$ with $Y-F(X)\equiv b_0\bmod3^r$. Each has
positive fixed mass, say $\alpha,\beta$, since
$F$ preserves the units. After discarding the large
atoms each class retains at least half its mass for
large $n$. Average the overlap of $\mu_n$ and the
image under $F+b$ over the $3^{n-r}$ lifts $b$ of
$b_0$. Each pair of remaining atoms in the two
classes contributes its lesser mass on one lift.
This is at least their product divided by $M$.
The average is therefore at least
$$
                    3^r\alpha\beta\,2^{-\epsilon n}/4.
$$
Choose $n$ large enough also to absorb the fixed
prefactor into another $2^{-\epsilon n}$, and take
a lift attaining the average or better. Starting
with $b_0=0\bmod3$, repeat with increasing depths
and $\epsilon$ decreasing to zero. The nested lifts
give one $b\in3\mathbb Z_3$ with the asserted zero
lower limit of the exponential rate. The graph
$Y-X-3X^2-b=0$ is absolutely irreducible. This
construction gives no positive lower bound on
the exact common mass.
