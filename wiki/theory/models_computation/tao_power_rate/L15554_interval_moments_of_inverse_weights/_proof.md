---
name: theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_proof
desc: |
  Use a block of predecessors to spread the lower bound.
  Each inverse gap costs one ternary digit. Strict convexity
  gives a gain at every depth. Stop at a first crossing
  and condition on ternary digits to count distinct sites.
tags: []
sources: []
created: 2026-12-26T11:38:59Z
updated: 2026-12-26T11:52:35Z
---

# theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_proof

***

For the [[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_index|interval bounds]]
we first deduce (1) from (2). The moment and stopping arguments
then need only (1). Section 5 verifies that hypothesis for
the fair density. Section 6 controls overlaps between stopped
words to get the count.

## 1. From shortcut steps to gaps

Let every sufficiently late block of $m$ consecutive integers
meet the set in (2). Use
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
with $\epsilon=1/8$, its time $h=2j$, and $X=(4/3)^j$.
Fix $j$ sufficiently large that $X^c\ge m$ for the constant
$c$ there. At every unit target $y$ one of its intervals
contains a good integer $x$. Indeed the interval has length
at least $X^{7/8}$ and the exceptional count is at most its
length times $X^{-c}$. Taking the dilation exponent there to
be zero, we get
$$
 (y-1/2)X<x<yX,\qquad T^{2j}(x+i)=y\quad(0\le i<m).
$$
In particular $x$ tends to infinity with $y$. On each inverse
shortcut from $z$ to $z'$ we have
$z'+1\ge(2/3)(z+1)$. All sites on these paths therefore
tend uniformly to infinity with $y$. Choose a start $x+i$
in the lower bound set. If the domain is the units, all its
successors are units as well. Using its summand at every
step gives
$$
           F(y)\ge d\min(u,v)^{2j}.
$$

In (2) retain the odd summand and expand the even summand.
Repeating at $2y,4y,\ldots$ is allowed throughout the tail.
The odd summand after $e-1$ doublings has coefficient
$v u^{e-1}$. Discard nonunits and the last even summand,
then let the number of doublings grow. This proves (1) with
a possibly smaller $d$ on all sufficiently large units.

## 2. A gain for every inverse gap

Assume (1) on the given domain. At any unit $y$ the six
residues $2^e y\bmod9$, $1\le e\le6$, run through the units.
Exactly $4$ and $7$ give integer unit predecessors. Both
choices recur when $e$ increases by six.
Their arguments grow with $e$, so finiteness of (1) forces
$u<1$.

For a nonnegative $G$ write
$$
 JG(y)=\sum_{e:\ x_e(y)\ {\rm an\ integer\ unit}}
                 b_e^r G(x_e(y)).
$$
For sufficiently large $y$, the two indicated summands in
(1) are each at least $\delta=d v u^5$. For $a,b\ge0$ the
difference $(a+b)^r-a^r-b^r$ is increasing in both arguments.
Together with superadditivity on the other summands this gives
$$
 F(y)^r\ge J(F^r)(y)+(2^r-2)\delta^r .                         \tag{6}
$$
One can first sum over finitely many gaps and then take limits.

Let $I'$ be the upper half of $I$, fix an integer $C$ with
$3^C\ge12Q$, and set $K=\lfloor\log_3 L\rfloor-C$.
Each gap satisfies $x_e(z)+1\ge(2/3)(z+1)$.
At depths up to $K$ on paths from $I'$ all sites plus one
are at least
$$
 (2/3)^K L/2\gg L^{\log_3 2}.
$$
This holds without a bound on the number of doublings.
So for large $L$ and $y\in P\cap I'$,
$$
 F(y)^r\ge (2^r-2)\delta^r\sum_{j=0}^K J^j1(y).               \tag{7}
$$

## 3. Two classes per word

A word of $j$ gaps in inverse order sends $y$ to
$(2^H y-N)/3^j$ with $H$ the sum of its gaps. Initially
$H=N=0$, and appending $e$ replaces $N$ by $2^eN+3^j$.
Therefore
$$
 2^H y\equiv N+3^j a\pmod {3^{j+1}},\qquad a=1,2              \tag{8}
$$
gives two distinct residue classes. These are exactly the
conditions for an admissible word on positive sites, apart
from any initial parity restriction. Indeed reduction
modulo $3^j$ in the expression for a word of length $j+1$
forces the length $j$ numerator to be divisible by $3^j$.
Iterate to obtain integrality at every step. Each inverse
output is then positive and odd. Every earlier site is a
unit by $2^e z=3x_e(z)+1$, and the final site is a unit
by (8).

Write $h=v_3(Q)$ and $Q'=Q/3^h$. Starting from a positive
representative of $B$ choose $h$ admissible gaps, each at most
six. Fix this prefix, of weight product $W_0>0$. Its integrality
already forces $y\equiv B\bmod 3^h$ since $2^H$ is a unit
there. Thus for any continuation to length $h\le j\le K$
both classes (8) intersect $B\bmod Q'$ in one class each
modulo $Q'3^{j+1}$. This modulus is at most $L/4$. Each
intersection has at least $L/(4 Q'3^{j+1})$ representatives
in $I'$, for either endpoint convention.

Each summand of $J^j1$ is the $r$th power of the word weight.
Use just this prefix and all continuations. By nonnegativity
and the count just proved,
$$
 \sum_{y\in P\cap I'} J^j1(y)
 \gg L\,3^{-j} W_0^r
          \left(\sum_{e\ge1} b_e^r\right)^{j-h}
 \gg L A^{j-h}.
$$
Summing (7) proves (3). Removing a fixed number of final
terms from a geometric sum leaves a comparable sum for
each fixed $A>0$, also at $A=1$.

## 4. Weight above a threshold

Suppose $A=1$ and $D>0$. After the prefix of Section 3
keep the continuations that first reach product
$$
                  M=\max(2,t/(dW_0))
$$
within $n=K-h$ further gaps. This product excludes $W_0$.
Every stopped product $W$ satisfies $M\le W\le v M$, since
the largest factor is $v$ and positive drift requires $v>1$.

No stopped word extends another. Expand (1) from $y\in P\cap I'$
only at prefixes of retained words, discard all other branches,
and use $F\ge d$ at the stops. The height bound in Section 2
applies here too. We obtain
$$
 F(y)\ \ge\ d W_0\sum_{\text{admissible stops at }y} W.
$$
Whenever the sum is nonzero it already gives $F(y)\ge t$.
Thus the same lower bound holds with $F(y)$ replaced by
$F(y){\bf1}_{F(y)\ge t}$. Even stops at the same site add
in this inequality.

For the free gaps use independent probabilities
$$
     \pi_e=b_e^r/3=(1-u^r)(u^r)^{e-1}.
$$
The log factor $\ln b_e$ has mean $D$, positive variance
$\sigma^2$, and finite fourth moment. For the centered sum
$Z$ of $n$ log factors, independence gives
$\mathbb E Z^2=n\sigma^2$ and $\mathbb E Z^4=O(n^2)$ by
expanding the fourth power. Hence
$$
  2\mathbb E Z_+=\mathbb E|Z|
     \ge \frac{(\mathbb E Z^2)^{3/2}}{(\mathbb E Z^4)^{1/2}}
     \gg\sqrt n
$$
by Hölder's inequality. Throughout the range of (4),
$\ln M-nD$ is bounded above by a fixed $C_1\ge0$. Since
$$
 \mathbb E Z_+\le C_1+
         \sqrt{n\sigma^2\Pr(Z>C_1)},
$$
the chance of crossing by $n$ is bounded below by a positive
constant, including at the upper endpoint.

Apply the progression count of Section 3 at the length of
each stopped word. For a continuation $w$ of length $k$ its
probability is $\pi(w)=3^{-k}W^r$. We get
$$
 \sum_{\substack{y\in P\\F(y)\ge t}} F(y)
    \gg L\sum_{\text{stops }w}3^{-k}W
     = L\sum_{\text{stops }w}\pi(w) W^{1-r}
    \gg L t^{1-r}.
$$
The last step uses $W\le v M\ll t$ and disjointness of
the stopped events in the space of gap sequences.

## 5. The fair density at ordinary odd integers

Write $R_n(y)$ for the finite density in the statement.
By [[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
it has a finite limit $F(y)$ at every positive odd unit.
For $S$ the odd return of $T$, let $G_n(x)$ count shortcut
steps through $n$ returns starting from odd $x$. Then
$$
 R_n(y)=\sum_{\substack{x>0\ {\rm odd}\\S^n x=y}}
                    3^n2^{-G_n(x)}.                            \tag{9}
$$
Indeed the congruence defining $R_n$ is integrality of the
composed inverse gap word. Its numerator has
$N=\sum_{i=1}^n 3^{i-1}2^{H_n-H_i}$ in the notation of (8).
Here divisibility by $3^n$ suffices, since the last inverse
output may be a multiple of three. Each gap is exact because
its target is odd, and the starting odd integer determines
all forward gaps uniquely.

For fixed $n$, sum over all $H\ge0$ and all positive integers
$z$ with $T^H z=y$ and $n$ odd departures, giving each such
pair weight $3^n2^{-H}$. The sum is $2R_n(y)$. Indeed
$z=2^a x$ for odd $x$, and necessarily $H=a+G_n(x)$ since
$y$ is odd. The initial halvings give the factor
$\sum_{a\ge0}2^{-a}=2$. By
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
with window constant one, every $H$ with $|H-2n|\le\sqrt n$
contributes at least $c/\sqrt n$ for large $n$, uniformly
in $y$. Thus $F$ is bounded below by an absolute positive
constant on the odd units.

Finally, separating the first inverse gap in (9) gives
$$
 R_{n+1}(y)\ge
   \sum_{e:\ x_e(y)\ {\rm an\ integer\ unit}} 3\cdot 2^{-e}
        R_n(x_e(y)).
$$
Pass to the limit for any finite set of summands and then
increase that set. This is (1) at the required coefficients.

## 6. Distinct sites above the threshold

Assume $A=1$, $D>0$ and $\mu>0$. To prove (5) use the
stopping construction of Section 4, including its endpoint
estimate. The proof adapts the conditioning on ternary
digits in the [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|proof of L13779]].
Here the factor $b_e$ may differ from the affine slope $3/2^e$.
We impose a bound at every prefix, allowing a larger offset
while its weight is far below the stopping threshold.

**Retaining enough stopped words.** All words here continue
the fixed prefix of length $h$ in Section 3. Write $S_i$
for the weight product of their first
$i$ gaps, $H_i$ for the sum of those gaps, and
$$
 L_i=3^i2^{-H_i},\quad
 Y_i=\frac13\sum_{\ell=1}^i L_\ell,\quad V_i=Y_i/L_i.
$$
Thus $L_0=S_0=1$, $Y_0=0$. The inverse after $i$ gaps
is $(z-Y_i)/L_i$ starting from $z$.

Under the independent law $\pi_e=b_e^r/3$ from Section 4,
$\mathbb E\ln S_1=D>0$ and $\mathbb E\ln L_1=\mu>0$.
The gap has an exponential tail. Hence some $0<\alpha<1$
has $\mathbb E S_1^{-\alpha}<1$ and
$a=\mathbb E L_1^{-\alpha}<1$ by differentiation at zero.

For any $R>0$,
$$
 \sum_{i\ge0}\Pr(R<S_i\le2R)\ll1 .
$$
After the first visit, membership $k$ steps later needs the
next $k$ factors to have product at least $1/2$. Its probability
is at most $2^\alpha(\mathbb E S_1^{-\alpha})^k$, by conditioning
on the first visit time and the prefix through that visit.
Also
$$
 \sum_{i\ge0}\mathbb E\!\left[V_i^\alpha
                      {\bf1}_{R<S_i\le2R}\right]\ll1.           \tag{10}
$$
Indeed $V_i^\alpha\le3^{-\alpha}\sum_{k=0}^{i-1}
(L_{i-k}/L_i)^\alpha$. Fix $k$ and condition on the last
$k$ gaps. Their product of weights rescales the interval
$(R,2R]$ for $S_{i-k}$ by a fixed factor. Summing over all
prefix lengths $i-k\ge1$ costs a bounded number of visits by
the preceding bound. Integrating the common suffix law costs
the further factor $a^k$, summable over $k$.

Retain words stopped at the first $S_j\ge M$ by time $n=K-h$
only if at all $0\le i\le j$,
$$
                  V_i\le J(vM/S_i)^{r/2},                      \tag{11}
$$
with $J$ a sufficiently large fixed constant. Every such prefix
has $S_i\le vM$. In each band
$vM2^{-m-1}<S_i\le vM2^{-m}$, $m\ge0$, (10) gives probability
$O(J^{-\alpha}2^{-mr\alpha/2})$ of any violation, even when
all times are allowed. Summing over $m$ and using Section 4
shows that the retained stops still have total $\pi$ probability
bounded below by a positive constant.

**Counting distinct sites.** Take $z$ uniform modulo $3^{n+1}$
and use $\mathbb E_z$ for this average. Let $Z_i(z)$ count retained stops of length $i$
with $z\equiv Y_i\bmod3^i$, and set $Z=\sum_{i=1}^n Z_i$.
These congruences only require integrality. Let $U$ count
the same stops with the further restriction that the final
inverse output be a unit. By (8) each full stop has two
classes modulo $3^{i+1}$ for $U$. Therefore
$$
 \mathbb E_z U=\tfrac23\mathbb E_z Z,\qquad
 \mathbb E_z Z=\sum_{\text{retained stops}}3^{-i}
      =\sum_{\text{retained stops}}\pi(w)S_i^{-r}
      \asymp M^{-r} ,
$$
using $M\le S_i\le vM$ at the stop.

Condition on $z\bmod3^i$ for $1\le i\le n$. For a compatible
prefix of length $i$ the remaining inverse target
$(z-Y_i)/L_i$ is uniform modulo $3^{n+1-i}$.
A specific continuing stop $k$ gaps later therefore costs
$3^{-k}$. If its additional weight product is $W$, then
$W\ge M/S_i$ and $3^{-k}=\pi(\text{continuation})W^{-r}$.
The continuation events from this prefix are disjoint under
$\pi$ by first stopping. Their total conditional expected count
is at most $(S_i/M)^r$, including a stop at $i$ itself.

At fixed $i,H_i$ the integers $2^{H_i}Y_i$ distinguish the
words. For $i>1$, subtract $3^{i-1}$ and the exponent of
two in the result is the last gap. Divide out that power
and repeat. The known total gives the first gap.
Compatible values of $Y_i$ are thus spaced at least $L_i$
apart by the specified congruence. By (11), their number is
at most $1+J(vM/S_i)^{r/2}$, since $S_i=v^i u^{H_i-i}$ also
depends only on $i,H_i$. Summing the conditional bound over
the possible totals gives
$$
 \mathbb E_z\!\left[\sum_{j=i}^n Z_j\ \middle|\ z\bmod3^i\right]
   \ll \sum_{\substack{H_i\ge i\\ S_i\le vM}}(S_i/M)^{r/2}
   \ll 1.
$$
The last series has geometric ratio $u^{r/2}<1$.

Now $Z_i$ is determined by the conditioning digits. Ordering
a pair of lengths and using $U\le Z$,
$$
 \mathbb E_z U^2\le \mathbb E_z Z^2
       \le2\sum_{i=1}^n \mathbb E_z\!\left[Z_i\sum_{j=i}^n Z_j\right]
       \ll\mathbb E_z Z\ll M^{-r}.
$$
Cauchy-Schwarz gives $\Pr_z(U>0)\gg M^{-r}$.

Finally, as $y$ runs through $B\bmod3^h$ modulo $3^{K+1}$,
the target $z$ after the fixed prefix runs bijectively
modulo $3^{n+1}$. Indeed its change when $y$ increases by
$3^h$ is a power of two. For each $z$ with $U>0$ this gives
a full admissible word at the corresponding $y$, including
the unit condition at the end and at every intermediate site.
Intersect with $B\bmod Q'$ and count representatives in $I'$
as in Section 3. There are $\gg3^{n+1}M^{-r}$ distinct
classes, each contributing $\gg L/(Q'3^{K+1})$ sites there.
At all these sites $F(y)\ge dW_0 M\ge t$ by Section 4.
Since $h,Q'$ are fixed and $M\asymp t$, this proves (5).
