---
name: theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof
desc: |
  Retain both clocks on permanent disagreement. The arrival
  counts select the early and late readings. An exact
  subdivision of the starting angle bounds cancellation
  without a numerical cutoff on escape corrections.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]].
The probability inputs below are for shift one under the
stated Subspace Theorem. All logarithms except $\ln$ are binary.

## 1. Growth on each component

At a shortcut step $2^t T^t y$ stays fixed for an even
departure and updates by $R$ for an odd departure. Hence
$$
 R^{J_t(y)}(y)=2^t T^t y,\qquad
 F_j(y)=\log\frac{R^j(y)}{3^jy}
       =\sum_{i<j}\log\left(1+\frac1{3z_i(y)}\right),
$$
where $z_i$ is the odd part of $R^i(y)$, the next odd site
with $i$ earlier odd departures. In particular $b_i$ is
binary since the growth factor is $3+1/z_i$.

For a segment of distinct shortcut sites, the sum of the
corrections from sites above $K$ is $O(K^{-\eta})$ for an
absolute $\eta>0$. Indeed in a shell $[2^k,2^{k+1})$ look
ahead $k$ steps, omitting the final $k$ positions of a
finite segment. At most $2^k\exp(-c_1 k)$ sites have more
than $3k/5$ odd departures for an absolute $c_1>0$.
The parities through $k$ are uniform on the full shell,
since each fresh binary digit selects the next parity by
the odd slope in the unread quotient. Apply the binomial
tail bound. Every remaining image after $k$ steps is at most
$$
 2\cdot3^{3k/5}+\tfrac12\sum_{i<k}(3/2)^i
$$
by the affine formula. The images within the segment are
distinct, and $3^{3/5}<2$. Weight the resulting count,
including the omitted positions, by $O(2^{-k})$ and sum
the shells. The bound also gives $O(1)$ for a whole
distinct segment.

By [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
with empty target set, the component masses exist and
sum to one in the natural law. Every component contains
an odd site $z$ prime to three by taking the odd part after
an odd departure. [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 with modulus one]]
gives positive lower density to visitors to this fixed $z$,
since each Syracuse visit is a shortcut visit.
Consequently $d>0$, and $p,e$ are positive whenever their
respective types occur.

On escape $F_\infty$ exists by the distinct segment bound.
Approximate it by the full correction from first entry
in $\{1,\ldots,K\}$, using zero on no entry. The uniform
error is $O(K^{-\eta})$. This approximation, restricted
to escape, uses only the first-entry or component label
of L15409. The label law on the octave has the same limit
as on initial intervals by subtraction. Hence all continuous
tests of the marks on their fixed compact range have Cauchy
means as $X$ increases. This gives the claimed measure $\mu$.

On a periodic row let $r_0$ count the odd departures before
cycle entry. If the least shortcut lap has length $n$ and
odd count $q$, the $q$ odd factors multiply to $2^n$.
Thus, with $\beta=n/q-\theta>0$,
$$
 F_j=\beta(j-r_0)_++O(1).
$$
Use the distinct segment bound on the transient and one lap.
Both the remaining partial lap and its length times the mean
are bounded by a full lap. On the cycle of one $\beta=c$ and
all bits are zero.

Every odd site through 255 reaches one by at most 128
iterations of $z\mapsto\operatorname{oddpart}(3z+1)$.
For an extra cycle put $\lambda=2-n/q=c-\beta$. Then
$$
 0.413<2-\log(3+1/257)\le\lambda<c<0.416,                         \tag{4}
$$
using $772^{1000}<257^{1000}2^{1587}$ and $3^{1000}>2^{1584}$.
The mean of the cyclic bits is $\lambda$ by telescoping
the log floors. Consecutive ones would give growth below
eight in two steps, and three zeros growth above 32 in
three steps. Both are impossible since each factor belongs
to $(3,3+1/257]$. In any triple the outside product is
therefore its population minus one. Averaging over the
$q$ odd phases gives the probabilities of $11,10,01,00$
in that order as
$$
                 3\lambda-1,\quad 1-2\lambda,\quad
                 1-2\lambda,\quad \lambda.                    \tag{5}
$$

## 2. Restricting the sample

Let $\tau$ be the first shortcut date of agreement in both
site and odd count, with value infinity on failure. Put
$\gamma=c/2$, $W=\sqrt{N/2}$, and
$$
 m=\lfloor(B-B^{0.90})/\gamma\rfloor,\qquad
 m'=m-\lceil 4B^{0.60}\rceil .
$$
Use [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
with two shifts $0,1$, so its $h=2$ and its spread
constant is exactly $C_0\sqrt\pi/2$, finite and positive.
As $m'/N\to1$,
$$
 \sqrt N\,\Pr(\tau=\infty)\to C_0,\qquad
 \Pr(m'<\tau<\infty)=o(N^{-1/2}).                              \tag{6}
$$
Indeed the same asymptotic holds for survival past $m'$.
If $\tau$ is finite the two starts have the same eventual
type. Applying the conditional label law of L15410 with
target one proves the asserted asymptotic for $\pi_X$.

By [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_proof|L15412, Section 1]]
on both rows $y=x,x+1$ we may impose
$$
 |J_t(y)-t/2|\le B^{0.51},\qquad T^t y\ge 2^{B^{0.90}/2}
 \quad(0\le t\le m)
$$
outside probability smaller than every inverse power of $B$.
This is the unconditional count comparison and union bound
there. For $j<m/2-B^{0.60}$ all four counts from $j$ to
$j+3$ precede $J_m$ on both rows. Their corrections are
$O(B2^{-B^{0.90}/2})$. A difference of floors requires some
$\log x+i\theta$ for $j\le i\le j+3$ within
$O(X^{-1}+B2^{-B^{0.90}/2})$ of an integer. Each such arc
has probability of the same order by counting integers in
the octave. Thus unequal readings have probability
$o(N^{-1/2})$ uniformly here, and $A,S$ both tend to zero.

In the remaining range $j\ge m/2-B^{0.60}$, the counts at
$m'$ are at most $j$ on the good event. If $\tau\le m'$,
the lift identity makes the two $R$ iterates equal at the
common count and forever after. Even the length tags then
agree. For a test vanishing on the diagonal, (6) therefore
allows us to work conditionally on $\tau=\infty$, paying
$o(1)$ in the scaled expectation. This also handles the
dates near $m/2$ where agreement by $m$ alone might be late.

## 3. Two independent labels and a common angle

Work under this conditioning. For the rows in their original
order put
$$
 r_i=\frac{2J_m(y_i)-m}{\sqrt N},\qquad
 j_i^*=\frac N2+\frac{\sqrt N}{c}r_i,\qquad
 (y_1,y_2)=(x,x+1).
$$
Apply [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412, Sections 1 and 3]]
jointly with L15410. At $h=2=o(N/\log N)$ the initial
centering in the count sum is negligible. In decreasing
order the $r_i$ tend to
$$
                 (G+R_*,G-R_*)/\sqrt2,
$$
where $G$ is standard normal and $R_*$ has density
$r e^{-r^2/2}$ on $r>0$, independently. The higher row
is a fair choice independent of these variables by the
pair cut law of L15410. Jointly there are two independent
L15409 labels of natural law independent of these choices.
In particular the original ordered counts have limiting
density
$$
             \frac{\sqrt\pi}{2}|r-t|\phi(r)\phi(t).              \tag{7}
$$
This follows by the orthogonal change of coordinates and
the factor $1/2$ for the orientation.

For fixed $K$ take the target set $\{1,\ldots,K\}$. On a
periodic component choose a reference odd cycle site and
let the phase of a start be its count to the reference
modulo $q$. At entry in the target set, record the odd
count modulo $q$ and add the phase of the entry site.
On no entry take the difference of counts to a meeting
with the reference modulo $q$. This quotient kills the
period vector $(n,q)$ as required by L15409. Both procedures
give the same definition of phase, uniform conditionally
on the base label. On escape use the trivial quotient and
the mark approximation from Section 1. Thus both cycle
phases, including two on the same component, may be used
jointly with the counts and marks. All quotients are fixed
before passing to the limit.

The initial ratio $z=x/X$ can be appended as a uniform
variable on $[1,2]$ independent of this limit. For a fixed
$a>0$ replacing $X$ by $aX$ changes $m,N$ by $O_a(1)$,
so each scaled count changes by $o(1)$, and all labels and
the event $\tau=\infty$ are unchanged at a given start.
For $1<b<2$ subtract sums over the octaves starting at
$X/2^l$ from those starting at $bX/2^l$ for
$l=1,\ldots,H$. The result is the sum on $[X,bX)$ less
the sum on $[X/2^H,bX/2^H)$. For bounded continuous tests
of the counts and discrete labels restricted to permanent
disagreement the last sum, scaled by $\sqrt N/X$, costs
$O(2^{-H})$ in upper limit by (6). The first sums give
the common limit times $C_0(b-1)(1-2^{-H})$ by their
lengths. Send $H$ to infinity and divide by the factor
$C_0$ in (6). This proves the assertion first for intervals,
then for the joint law.

## 4. Reading the bits

By the bounded visits of L15412, for each fixed $\epsilon>0$
both first visits through $K$ have counts within
$\epsilon W$ of $j_i^*$ with probability tending to one,
taking $X$ to infinity first and then $K$ to infinity.
On periodic rows $r_0=j_i^*+o_{\Pr}(W)$ by its cycle entry
assertion. Estimates on a type count only the joint event
of that type and an error. They require no division by
a possibly zero mass.

First keep $j$ below the prediction for a row by at least
$2\epsilon W$. The four corrections through $j+3$ then tend
to zero in probability on this event. Indeed take a finite
list carrying all but arbitrarily small periodic mass and
take $K$ above all its cycle sites. Before the first visit
the sites of the retained rows are distinct and exceed $K$,
so Section 1 applies. For $j$ above the prediction by at
least $2\epsilon W$, a periodic row is on its cycle except
at vanishing probability. Its odd index at count $j$ is
$j$ minus its phase modulo $q$, with the reference indexed
zero. For an escaping row all four corrections then differ
from $F_\infty$ by $o_{\Pr}(1)$. After the bounded visit
there are at least $\epsilon W$ further odd steps. With $K$
fixed each of the finitely many possible escaping continuations
has a convergent correction series.

Take a subsequence on which $\xi$ has an extended real
limit and $s$ converges modulo one. At finite limit the
classification by $r_i<\xi$ for late and $r_i>\xi$ for early
loses arbitrarily little probability to the discarded strips
by (7) as $\epsilon\downarrow0$. At either infinite limit
use tightness. For a finite list of cycles take also a
subsequence fixing $j$ modulo their odd periods. Their phase
laws are unchanged by these shifts. For early and escaping
late rows use
$$
 \log R^{j+h}(y_i)=s+\log z+h\theta+F_{j+h}(y_i)+O(1/X)
 \qquad(0\le h\le3).
$$
The fractional part of $2\theta$ is $\delta$. The bit at
offset zero for a common correction $u$ is one precisely
when $\{s+\log z+u\}<c$, and offset two adds $\delta$.
The angle $\log z$ has bounded density $(\ln2)2^v$ at
$v\in[0,1]$, independent of the labels. With fixed $K$ the
limiting cost within distance $\rho$ of any of the finitely
many floor boundaries for a given mark is $O(\rho)$ times its
mass. Sum these masses before increasing $K$. The uniform
$O(K^{-\eta})$ mark error and the vanishing correction errors
can therefore be removed, even for atomic mark laws. This
gives precisely $U,D$ with the common angle $s+\log z$.

In (7) the probability of one late row is
$$
 \sqrt\pi\int_{r<\xi<t}(t-r)\phi(r)\phi(t)\,dr\,dt
       =\sqrt\pi\,\phi(\xi)=S(\xi).
$$
The two orders have equal mass. The probability of two
late rows is
$$
 \begin{aligned}
 \sqrt\pi\int_{-\infty}^{\xi}
             (t\Phi(t)+\phi(t))\phi(t)\,dt
 &=2\sqrt\pi\int_{-\infty}^\xi\phi(t)^2\,dt-S(\xi)\Phi(\xi)\\
 &=\Phi(\sqrt2\,\xi)-S(\xi)\Phi(\xi)=A(\xi).
 \end{aligned}
$$
Here the first equality uses $\phi'(t)=-t\phi(t)$. Two early
rows contribute zero. Multiplying by (6) proves (1) along
the subsequence. The angle integrals are continuous in $s$
by the same boundary estimate. The subsequence argument at
every possible limit proves uniformity.

If $\xi\to+\infty$, both rows are late with probability
tending to one under the conditioning. On periodic rows
$u_j(y_i)/\Delta=\beta+o_{\Pr}(1)$ by Section 1 and
$r_0=N/2+O_{\Pr}(\sqrt N)$. This gives tag $H$ on the cycle
of one and $C$ on each fixed extra cycle, since (4) gives
$0<\beta<c/2$ there. Truncate the cycle list before taking
the limit. On escape $u_j$ stays bounded by Section 1.
This proves the tagged form including tests on the same
type, since equal observed records off the conditioning
already contributed zero in Section 2.

## 5. A comparison of the signs

For each ordered choice of types, particular cycles, and
marks in the two model readings, average over the independent
cyclic phases and uniform $z$. An early reading counts here
as a fixed mark zero. Write $u,v$ for the probabilities of
products $+1,-1$. These products occur for $11$ against $00$
and $10$ against $01$, respectively, in either order. We
show $25v\le12u$. With one hit against any other reading
we also have $v=0$ and $u\ge5/27$.

Put $a=c-\delta=3c-1$. For an angular reading the pair is
$11$ on $[0,a)$ and split on $[a,c)$ and $[1-\delta,1)$,
in its own angle. Write $A_1,B_1$ for the respective
probabilities of $11$ and a split. If the initial angle
including the mark is $s'$, use $q=2^{\{s'\}}$.
The breakpoints for $q$ form
$$
 \mathcal B=\{1,32/27,4/3,16/9\}.
$$
Indeed these are two to the powers $0,a,c,1-\delta$.
On $[q,2q)$ each subinterval has probability its length
divided by $q$. Cutting at $\mathcal B$ and its doubles
shows that $A_1,B_1$ are affine in $1/q$ between consecutive
cuts, with the endpoint $2$ repeating the values at one.
Direct subtraction gives
$$
 \begin{array}{c|cccc}
 q&1&32/27&4/3&16/9\\ \hline
 A_1&5/27&5/16&5/18&5/24\\
 B_1&10/27&5/16&7/18&7/24
 \end{array}                                                     \tag{8}
$$
This proves the one-hit assertion against an angular reading.
Against an extra cycle use $3\lambda-1>5/27$ from (4) and (5).
Two hits give zero.

For two cycles of means $l,l'$ and for one cycle of mean
$l$ against an angular reading the respective pairs are
$$
 \begin{aligned}
 (u,v)&=\big((3l-1)l'+(3l'-1)l,\ 2(1-2l)(1-2l')\big),\\
 (u,v)&=\big(l A_1+(3l-1)(1-A_1-B_1),\ (1-2l)B_1\big).
 \end{aligned}                                                    \tag{9}
$$
In these cases $31v<11u$. Both coordinates are affine
separately in each mean and the angular interpolation
parameter. Substitution at $l,l'\in\{0.413,0.416\}$ and
the four columns of (8) gives positive $u$ with maximum
$v/u$ respectively $30276/98707$ and $1740/4933$ at these
vertices. The linear inequality follows throughout.

It remains to compare two angular readings, allowing any
marks. Write $[x]_2=x2^{-\lfloor\log x\rfloor}$ for $x>0$.
On $y\in[q,2q)$ take the two readings at mantissas
$[y]_2,[y/r]_2$ with relative scale $1\le r\le2$.
Write $\mathcal B_r=\mathcal B\cup\{[br]_2:b\in\mathcal B\}$.
Cut the interval at $\mathcal B_r$ and its doubles. On
each piece use the two tests
$$
 [x]_2<4/3,\qquad [9x/8]_2<4/3
$$
at $x=y$ and $x=y/r$. Add the piece length to $qu$ or
$qv$ according to the sign. For fixed $r$, $q(12u-25v)$
is affine between consecutive values of $\mathcal B_r$.
It suffices to test those values since at $q=2$ the
expression doubles its value at one.

As $r$ varies, the order of the cuts can change only at
$[b/b']_2$ for $b,b'\in\mathcal B$, including a wrap at
one. Between these values each tested $q$ and each cut
is constant or linear in $r$, the signs on the successive
pieces are fixed, and $q(12u-25v)$ is again affine.
The integrals are continuous at a collision. At a wrap
use the one-sided limits at both ends of the octave,
related by the same doubling at $q=2$. The endpoint
$r=2$ repeats $r=1$. The indicated additions give
$$
 \begin{array}{c|rrrrrrr}
 r&1&9/8&32/27&4/3&3/2&27/16&16/9\\ \hline
 |\mathcal B_r|&4&6&7&5&5&7&6\\
 \min_{q\in\mathcal B_r}(12u-25v)&0&0&364/243&0&0&364/243&0
 \end{array}
$$
The [finite check](evidence/_index.md) evaluates every cut.
Thus $25v\le12u$ in all cases.

Finally $u+v\le(37/13)(u-v)$. The one-hit terms have
mass $2d(1-d)$ for two late readings and $d$ for a split.
Using (1) gives (2). With late readings the signed lower
bound uses (6) to give the claimed bound in terms of $\pi_X$.
If any start misses, $d(1-d)>0$ by Section 1. Under universal
visitation every late draw is $00$, so the absolute mean is
$o(N^{-1/2})$ by (1). This proves both tests in (3).
