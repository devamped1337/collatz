---
name: theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_proof
desc: |
  Count possible sites by stopping at first contraction and
  fill a smaller interval of targets by strict inverse paths.
  For Shannon entropy, one additional trit controls the effect
  of removing a residue class in a translated interval.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_proof

***

We prove the [window laws](_index.md). All estimates for a fixed
anchor are uniform over its location. The only additional hypothesis
in part (c) enters in Section 3.

## 1. Sites, multiplicities, and first contraction

Let $e_i(y)$ be the parity of $T^i y$. Iteration gives
$$
 T^t y=2^{-W_t(y)}y+
          \frac13\sum_{0\le i<t}e_i(y)2^{W_i(y)-W_t(y)}.            \tag{2}
$$
Each length $t$ word occurs on exactly one residue class modulo
$2^t$. In fact changing the input by $2^i$ preserves its first
$i$ bits and changes site $i$ by the odd number $3^{J_i}$,
proving the assertion by induction. A word and its endpoint
determine the input.

At first contraction $t=\tau(y)$ one has $L\le W_t<L+1$ since
each increase is at most one. At fixed $t,k=J_t$ the site lies
between $2^{-W_t}x$ and $2^{-W_t}x+1+t/3$ by (2). Thus the
starts contracted by date $n$ occupy $O((1+n)^3)$ classes at
$n$, since equal pairs stay equal. For starts still uncontracted
at $n$ with count $k$, all $W_i<L$ through $n$. Their number
of distinct classes is at most
$$
                 O((1+n)2^{L-n+\theta k}),                        \tag{3}
$$
by the same formula, with $2^{L-n+\theta k}>1$.

In the other direction fix $0<p<p_*$. For $t\to\infty$ and
$k=\lfloor pt\rfloor$, L14148 with all profile entries $k/t$
gives, at each odd $v$ prime to three, at least
$2^{t f(k/t)-o(t)}$ different starts reaching $v$ at $t$ with
count $k$ and every prior site strictly above $v$. Uniformity
holds in $v$ since $k/t$ stays in a compact interior range.
Write $A=2^{t-\theta k}$. For every such start $y$,
$$
                     W_i<W_t\ (i<t),\qquad A(v-t/3)\le y\le Av.    \tag{4}
$$
Indeed the suffix multiplier from $i$ to $t$ must be below one
by positivity of the correction in (2), where a zero correction
is also allowed. Then apply (2) to the full path.
Whenever $tA=o(2^L)$, take targets with
$x+2^L/4\le Av\le x+3\cdot 2^L/4$. There are $\gg2^L/A$
such units and all supplied starts belong to the window. They
give that many distinct classes, each with the stated multiplicity.

In particular take
$$
 t=\left\lfloor\frac{L-4\log L}{1-\theta p}\right\rfloor .
                                                                    \tag{5}
$$
Here $A\asymp 2^L/L^4$ and $W_t<L$. This forces $D>t$ at every
anchor. Letting $p$ increase to $p_*$ gives the lower bound
of (b). Strict concavity, $f(0)=0$, $f(1/2)>0$, and
$f(1/\theta)<0$ ensure the stated uniqueness and interior range.

## 2. Lower bounds at small orders

Let $n/L\to c$ with $c$ finite. For $c=0$ the entropy lies
between $L-n$ and $L$ at every order, since at most $2^n$ starts
reach any one pair. Suppose $c>0$ and $0\le s<1$. With $m_i$
the class sizes,
$$
 H_s(n)=\frac{\log\sum_i m_i^s-sL}{1-s}.
$$
A positive rate requires $1-c(1-A_s)>s$. Otherwise the desired
lower bound is automatic. Under the strict inequality choose
$0<p<p_*$ arbitrarily close to a maximizer with
$$
              1-c+c(sH(p)+(1-s)\theta p)>s.
$$
Since $H(p)\le1$ this implies $c(1-\theta p)<1$.
Taking $t=n$ in Section 1 gives $nA=o(2^L)$ and
$$
 \log\sum_i m_i^s\ge L-n+\theta k+sn f(k/n)-o(L).
$$
Let $p$ tend to the maximizer to get the desired lower bound
uniformly in $x$. This argument includes $s=0$.

## 3. Upper counts and small orders

For a uniform integer on any block of length $2^b$ the parity
words up to length $n\le b$ are exactly fair. Thus for
$1/2\le p\le1/\theta$,
$$
 \Pr(J_n\ge pn)\le2^{-n(1-H(p))}.                                 \tag{6}
$$
For part (c) assume the finite-place rational Subspace Theorem
at $\infty,2,3$. We use L14538 (2) for $b<n\le142b/95$.
In its notation take $m=b$, $\ell=n-b$, $K=0$, $M=n$,
one free interval, $x_0$ the left end, and its loss parameter
$47/142$. Indeed $(n-b)/n\le47/142$ and the loss function
vanishes. Under independent parity letters of bias $p$, the
chance that the unique index $0\le v<2^n$ giving that word
at $x_0+v$ satisfies $v<2^b$ is at most $2^{b-n+o(b)}$.
Every word with count at least $pn$ has probability at least
$2^{-nH(p)}$. Counting these words with $v<2^b$ gives (6)
with an added $o(b)$ in the exponent, uniformly in $p$ and
location.

For $c>C$ the number $p_c=(1-1/c)/\theta$ lies strictly above
$p_*$ and $c(1-H(p_c))>1$ since $H$ decreases above $1/2$.
For $n=\lceil cL\rceil$ the event $\tau(y)>n$ forces
$J_n(y)>(n-L)/\theta$. Apply (6) at each of the $2^L$ offsets
of the random anchor and sum the probabilities. Take $c$ as close
to $C$ as needed so $n\le b$ under the margin of (b) or
$n\le142b/95$ under that of (c). In the latter case $b<n$
implies $b=O(L)$, so the error is $o(L)$. Thus the chance
of $D>n$ is exponentially small in $L$. Together with (5) this
proves both limits for $D$.

For the entropy bound take $n\le CL$ and $0\le s<1$ fixed in
order. For count $k$ write $p=k/n$ when $n>0$. At $n\le b$,
the expected total number of starts of this count is at most
$2^{L-n+nH(p)}$ by the binomial coefficient. At $b<n\le142b/95$
use the extended (6) with $\min(p,1/\theta)$ when $p\ge1/2$.
It gives the same bound with $H(\min(p,1/\theta))$ and an
$o(L)$ loss. At $p<1/2$ in this latter case the trivial total
$2^L$ suffices. By Markov's inequality, with probability
at least $1-2^{-\Omega_\delta(L)}$ the corresponding bounds
hold for all counts and allowed dates with an added $\delta L$
in the exponent, for each fixed $\delta>0$. There are only
$O(L^2)$ tests.

Split the classes at $n$ into contracted and remaining parts.
Subadditivity of the $s$th power on nonnegative masses bounds
the original sum by the two separate sums, counting only positive
parts at order zero. The contracted classes contribute at most
$2^{sL+o(L)}$. For the rest at one count, concavity bounds
the sum by the class count to power $1-s$ times the total to
power $s$. By (3) and the preceding estimates for $p\le p_*$,
the logarithm is bounded by
$$
  L-n+n\big((1-s)\theta p+sH(p)\big)+\delta L+o(L)
  \le L-n+n A_s+\delta L+o(L).                                     \tag{7}
$$
When using the trivial total at $p<1/2$, replace $H(p)$ by one
and $\theta p$ by $\theta/2$ in the first bound, so the second
still holds. At $p>p_*$ each positive integer size to power
$s$ is at most that size. Use the total count bound and
$H(\min(p,1/\theta))\le H(p_*)= \theta p_*\le A_s$.
Summing over counts and choosing $\delta$ sufficiently small
for this order yields the upper bound in (1) at any given
positive tolerance. Date zero is exact.

For every fixed anchor $x$ and $n\le142L/95$ use exactly the
same proof with the uniform sample now a member of its window.
Apply (6) and its extension with $b=L$, $x_0=x$. Multiplying
the resulting probability by $2^L$ bounds the actual total at
each count, so no Markov step or $\delta L$ loss is needed.
This proves the fixed-order estimate in (c).

## 4. Shannon entropy for every translation

Here we derive the comparison needed for order one from L15366 A
alone. First consider a uniform integer $y$ in a real interval
$I$ of length $X$ with positive left endpoint, closed on the
left and open on the right. For an integer $d$ large with
$2^d\le X/2$, the law of $(Z_d(y),y\bmod3)$ differs in total
variation from the product of its state marginal and a uniform
residue by
$$
                         O_A(d^{-A}+2^d/X)                         \tag{8}
$$
for every $A>0$, uniformly in the interval.

To see this, fix a word of $d$ bits with $k$ ones. Read the ones
from the right at positions $s_i$ starting with position one.
Set $Y_k=\sum_{i=1}^k3^{i-1}2^{-s_i}$. By (2) the output site
$z$ runs once over the integers of the class $Y_k\bmod3^k$
in $3^k2^{-d} I+Y_k$. Indeed inputs of this word form one
class modulo $2^d$, giving an output progression of step $3^k$.
Each point has mass $1/\#(I\cap\mathbb Z)$ and its input
residue is
$$
                        2^d(z-Y_k)/3^k\bmod3 .
$$
Thus we need only the residue of $Y_k$ modulo $3^{k+1}$ after
replacing the output interval by $3^k2^{-d}I$. This replacement
costs $O(2^d/X)$ in total absolute mass, since $0\le Y_k<3^k$
and at most two points per word change.

Give every word mass $2^{-d}$ for this calculation. The measure
restricted to $k$ ones, for $k\ge1$, is obtained from $k$
independent fair geometric gaps by weighting by
$2^{s_k-d}1_{\{s_k\le d\}}$. This supplies the necessary zeros
after the last one in the reversed order. The weight is bounded
by one and depends only on the duration. For $k\ge d/4$ use
L15366 A with $q=n=k$, one extra trit, and $\delta=1/2$.
Replacing that trit by an independent uniform one, retaining the
lower $k$ and the duration, costs $O_A(d^{-A-1})$ in summed
absolute mass for the restricted law. The remaining $k<d/4$ have exponentially small
total mass. Summation and the transfer to outputs preserve the
bound $O_A(d^{-A})$, since each word contributes at most
$(X/2^d+1)/\#(I\cap\mathbb Z)=O(2^{-d})$ after the interval
replacement. The new trit randomizes the input residue while
leaving $k,z$ unchanged. Undoing the interval error gives (8).
Consequently restricting the input to any one class modulo
three costs the same order for the state law, since the class
has probability $1/3+O(1/X)$.

Let $n/L\to c$ with $0<c<1/\gamma$. Choose $d=\lfloor L^{1/4}\rfloor$
and fix $0<\xi<(1-\gamma c)/2$. Replace the first $n-d$ input
parities successively by independent fair bits. At stage $j$,
given the fair prefix with count $a$, the comparison start
is uniform in the interval
$$
                     I_j=3^a2^{-j} I_0,\qquad
                     I_0=\{u\in\mathbb R:x\le u<x+2^L\}.
$$
It has the prefix count $a$ added. Stop replacing if the width
falls below $2^{\xi L}$. For one replacement the even image
has the unrestricted law on $I_j/2$ and the odd image the law
on $(3I_j+1)/2$ restricted to class two modulo three. The two
parity probabilities differ from $1/2$ by $O(2^{-\xi L})$.
Deleting the translation of $1/2$ in the odd image costs the
same order. By (8) the restricted class can then be removed
after $d$ more steps, retaining both site and count, at cost
$O_A(d^{-A}+2^{d-\xi L})$.

More precisely, conditional on the prefix, couple the old state
after $1+d$ steps to that after a fair replacement and $d$ steps
from the new uniform interval, adding the replacement bit to
the count. Match the common mass of the state laws, then sample
the inputs conditionally. Use the resulting transition given the
current start. Averaging over that start recovers the prescribed
new joint law, so the next bit is fair and the new start is
uniform given the longer prefix. This induction never conditions
on earlier matches. Matched states persist until date $n$.
Summing the errors over $O(L)$ steps gives $o(1)$ with $A>4$.

With probability $1-o(1)$ all fair prefix counts differ from
half their lengths by at most $L^{2/3}$ by binomial concentration.
Then no width stop intervenes and the final interval has log
width $L-\gamma n+o(L)$ uniformly. On this event of typical
bits the comparison records range over at most
$2^{L-\gamma n+o(L)}$ pairs, since there are only $n+1$ possible
prefix counts and each specifies the whole interval. For each
prefix the mass at one pair is at most
$2^{-L+\gamma n+o(L)}$, since at most $2^d$ inputs give any
one site in the remaining steps. This bounds the joint mass of
a specified actual pair with typical bits and all matches, by
averaging before imposing the matches. Conditional on this good
event of probability $1-o(1)$, the same bounds on support and
largest mass give entropy $L-\gamma n+o(L)$. The bad event
contributes at most its probability times $L$, and its indicator
costs at most one bit. This proves the Shannon formula. For
$c\ge1/\gamma$ use that pairs only merge and approach the
threshold from smaller $c$. The case $c=0$ was already covered.

## 5. Large orders and uniformity

Fix finite $s\ge\theta/(\theta-1)$ and $0<c\le1/(1-\theta/3)$,
with $n/L\to c$ and $n/L$ within this range. Let
$p_0=\max(0,(1-1/c)/\theta)\le1/3$. At one count $k=np$ and
one endpoint, L15025 with the full level gives the uniform
upper bound $2^{ng(p)+o(n)}$ on class size, where
$$
 g(p)=
 \begin{cases}
 f(p),&p\le1/3,\\
 (1-p)(\theta-1),&p\ge1/3.
 \end{cases}
$$
For an endpoint divisible by three only the all-even word can
arrive, so the same bound holds. In the uncontracted part
$p\ge p_0-o(1)$. By (3) the logarithm of its sum of $s$th powers
of class sizes is bounded above by
$$
           L-n+n\max_{p_0\le p\le1}\{\theta p+s g(p)\}+o(L).
                                                                    \tag{9}
$$
Above $1/3$ the slope is $\theta-s(\theta-1)\le0$. Below it
the unconstrained peak is $p_s\le1/3$ by differentiation, so
$u=\max(p_s,p_0)$ is a maximizer.

If $n\ge L$, the contracted part comes from polynomially many
pairs of sites and counts over all first contraction dates
$L\le t\le n$. At each such date the frequency differs from
$p(t)=(1-L/t)/\theta$ by $O(1/t)$, so the logarithm of the
total number of those starts is at most
$$
           \max_{L\le t\le n} t f(p(t))+o(L)=n f(p_0)+o(L).
$$
Indeed the derivative is $H(p)-1+(1/\theta-p)H'(p)>0$ for
$0<p\le1/3$, by the tangent inequality at $1/2$ and
$1/\theta>1/2$. The value at zero follows by continuity.
Thus raising the entire contracted total to power $s$ still
fits (9) by testing $p_0$. For $n<L$ the part is empty.
Combining parts costs at most $2^{s-1}$ by convexity.

For the lower bound on this moment choose $p$ arbitrarily close
to $u$ from above, with $p<p_*$. Then $c(1-\theta p)<1$.
Apply (4) at $n$ and sum the supplied multiplicities to power
$s$ over the supplied targets. Sending $p$ to $u$ gives
$L-n+n(\theta u+s f(u))+o(L)$ as the log moment of cardinalities.
Subtract $sL$ and divide by $1-s$ for (d). The inequality
$H_\infty\le H_s\le sH_\infty/(s-1)$, from bounding the sum
of powers by the largest mass and its powers, yields the
endpoint at infinity.

For uniformity, $H_s(n)$ decreases weakly in $n$ by merging
and in $s$ by convexity of $\log\sum w_i^s$ and its secant
slopes through one. For $0<s<1$ the maximizer in $A_s$ is
$\min(p_*,1/(1+3^{-(1-s)/s}))$. This gives continuity of
$a_s$ through zero and one, with the derivative of $A_s$ at
one equal to $1-\theta/2$. Also $a_s\ge1/C$ because
$sH(p)+(1-s)\theta p\le s+(1-s)\theta p_*$.
The rate functions on the compact rectangles for $(n/L,s)$
in (a), (c) through $C$ and $(n/L,1/s)$ in (d) are continuous,
including $n/L=0$. Bound the entropy divided by $L$ between
its values at grid corners, using integer dates rounded down,
and take a finite mesh at the desired accuracy. For (1) use
a union bound at those corners with fixed tolerances before
taking $L$ large. Beyond $\lfloor CL\rfloor$ monotonicity and
the zero limiting rate at that date suffice. This proves all
uniformities in (a), (c), and (d). In (a) the lower bound at
each anchor and the existence of placements satisfying (1)
give the infimum.

## 6. Empirical counts after contraction

Take $m=\lceil cL\rceil\le b$, $c>C$. With probability tending
to one all paths cross by $m$ by (6). At each pair $t,k$ of
crossing date and count, the expected number crossing there
is at most $2^{L-t(1-H(k/t))}$ by exact fair parity counting.
With probability tending to one all these bounds hold for the
actual numbers with a factor $2^{L^{2/3}}$ by Markov's
inequality. At each such group the representatives of the
distinct sites can be selected from $x\bmod2^t$ alone. Indeed
every lift by $2^t$ adds the same $3^k$ to all their sites.
Each selected representative then has fair remaining parities
conditional on that prefix, since the slope on the unread
integer is odd and $m\le b$. There are $O(L^3)$ representatives
over the dates by Section 1. A binomial tail bound and a union
bound give simultaneously
$$
               |J_m-J_t-(m-t)/2|\le L^{2/3}
$$
with probability tending to one.

For each occupied group put $p=k/t$. The crossing inequality
gives $t/L=(1+O(1/L))/(1-\theta p)$ and hence
$(J_m-m/2)/L=z(p)+o(1)$, using the rational formula for $z$
up to $p<1/\theta$. These $p$ stay in a fixed compact subset
of that range. At every limit point of occupied groups
$1-H(p)\le1-\theta p$ since the count is at least one, so
$p\le p_*$. Along any convergent subsequence of such frequencies
the logarithm of the group mass divided by $L$ has upper limit
at most $-I(z(p))$ at the limiting frequency. Taking the largest
contributing group and summing only polynomially many groups
gives the closed-set bound. A closed set disjoint from the
finite-rate interval receives no mass on these events for
large $L$ by the same compactness argument.

Fix $0<p<p_*$ and take $t$ as in (5). The supply (4) gives at
least one class of count $k=\lfloor pt\rfloor$ and size
$$
          2^{t f(k/t)-o(L)}=2^{L(1-I(z(p)))-o(L)}
$$
at date $t$, since $f(p)/(1-\theta p)=1-I(z(p))$.
Select a largest class at this count, breaking ties by least
starting offset. The choice uses only $x\bmod2^t$, so the
additional count through $m$ is again fair binomial. Its
coordinate at $m$ is $z(p)+o(1)$ in probability and its members
remain together. This proves the single-class bound. Continuity
and strict increase of $z$ allow any point in the finite-rate
interval to be approximated from interior frequencies, with
converging cost. This gives the open-set lower bound. A finite
interior net together with the closed-set exclusion outside
any neighborhood proves the asserted Hausdorff convergence.
