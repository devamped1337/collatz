---
name: theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_proof
desc: |
  Count the low words with a common list of sites and counts.
  A translation randomizes small residues. Sieve the shared
  quotient of several such words, then condition on the rare
  residues needed to read the prime valuations.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_proof

***

For [[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_index|L15404]]
we use the equal initial count case of L15405 (a) and an
elementary prime sum in L15401. Only the numerical application
of (3) uses L15324.

## 1. Low words and the quotient

Both ranges in (a) and (b) have $u\to\infty$,
$M=\ell^u\le X^{1-\epsilon}$ for some fixed $\epsilon>0$,
and $\log A_i=o(u)$. Write $x=My+w$ with $0\le w<M$.
Complete blocks have all $M$ words. On their union $y$ is
uniform on an interval of $Y\sim X/M$ consecutive integers,
independently of uniform $w$. At most two partial blocks
have total mass at most $2M/X$.

Extend the map to integer arguments for word calculations.
The first $t$ departures depend only on the argument modulo
$\ell^t$. In fact for every integer $v$,
$$
 T^t(z+\ell^t v)=T^tz+m^{J_t(z)}v,\qquad
 J_t(z+\ell^t v)=J_t(z).                                  \tag{4}
$$
These follow by iteration. After any fixed prefix the slope
on the unread quotient is a unit modulo $\ell$. Thus uniform
input modulo $\ell^t$ gives independent uniform departure
residues.

Each row has fixed first $s_i$ departures. With $j_i$ their
count, (4) gives
$$
 T^{s_i}z_i(x)=a_i x+b_i,\qquad
 a_i=m^{j_i}a_i^0,\qquad b_i=T^{s_i}I_i .
$$
Hence $\gcd(a_i,\ell)=1$ and $\log a_i=O(\log A_i)$.
Write $Z_t(v)=(T^tv,J_t(v))$ and partition the low words by
$$
        \mathcal C(w)=\big(Z_u(a_iw+b_i)\big)_{i=1}^r .
$$
Given $O=(y,\mathcal C)$, add $a_i m^J y$ to each site,
where $J$ is the count in that pair, and add $j_i$ to $J$.
This gives each true pair at $s_i+u$. If $R_0=\max_j|r_j|$,
every actual site through that date satisfies
$$
 T^tz_i(x)\ge\ell^{-t}z_i(x)-R_0/(\ell-1)
       \ge cX/M-R_0/(\ell-1)>K
$$
for large $X$, by iteration on positive inputs. From these
pairs one reads $G$, including first entries before $n$ or
a failure ever to enter. This uses only determinism.

## 2. Resampling a word

In this section $w$ is uniform on the $M$ words. Choose a
class with the law of $\mathcal C(w)$ and draw two words
$w,w'$ independently and uniformly inside that class. Each
marginal is uniform. We claim that for some $\rho>0$,
$$
 \Pr(w=w')=\frac{\#\{\text{classes}\}}{M}
                                 \ll \exp(-\rho u).         \tag{5}
$$
The equality follows by conditioning on the class.

In one row $J=J_u(v)$ for $v=a_i w+b_i$ is binomial with
parameters $u,p$. Write $T^tv=m^{J_t(v)}v/\ell^t+U_t$.
For $e=1_{j\ne0}$ at the next departure,
$U_{t+1}=(m^e U_t+r_j)/\ell$, $U_0=0$. Since
$\mathbb E\log(m^e/\ell)=-\gamma\log\ell<0$, some
$0<\theta\le1$ gives $\mathbb E(m^e/\ell)^\theta<1$
by differentiation at zero. The next residue is independent
of $U_t$ up to time $u$. Subadditivity and iteration now
bound $\mathbb E|U_u|^\theta$ uniformly.

Fix small $\delta>0$. Except on mass exponentially small
in $u$, all rows have $J\le(p+\delta)u$ and
$|U_u|\le\ell^{\delta u}$. Use Markov's inequality on
$|U_u|^\theta$ and on $\exp(\lambda(J-(p+\delta)u))$ for
small fixed $\lambda>0$, then a union bound. For any fixed
count vector, order the remaining words by $w$. The vector
of floors of the linear terms $m^J(a_i w+b_i)/M$ increases
coordinatewise. Every change raises their sum by at least
one. Thus at most $1+\sum_i(1+a_i m^{(p+\delta)u})$ vectors
occur, irrespective of the intercepts. For each, allowing
offsets costs $O(\ell^{r\delta u})$ possible lists of sites.
Including $(u+1)^r$ count vectors, the number of classes
containing such words is at most
$$
        \ell^{(1-\gamma+\delta(\log_\ell m+r)+o(1))u} .
$$
Choose $\delta$ so the exponent coefficient is below one.
The remaining classes cost at most the number of discarded
words. This proves (5).

For $1\le d\le M$, with $U_d^{\rm res}$ uniform modulo $d$,
put
$$
 \begin{aligned}
 \Delta(d)&=\mathbb E\,d_{\rm TV}\big(
     \mathcal L(w\bmod d\mid\mathcal C),U_d^{\rm res}\big)\\
 &\ll \frac dM+
      \sqrt{\frac{1+\log(2+d\max_i a_i)}u}.
 \end{aligned}                                              \tag{6}
$$
To prove the bound, take $h$ uniform on $0,\ldots,d-1$
independent of $w$, and $v=(w+h)\bmod M$. Couple
$$
  (\mathcal C(w),(w+h)\bmod d),\qquad(\mathcal C(v),v\bmod d).
$$
The first law is the product since the unreduced sum is
uniform modulo $d$ given $w$. The second is the actual joint
law since $v$ is uniform. Their distance is $\Delta(d)$.
Charge wraps at cost at most $d/M$. Without conditioning on
their absence, bound the probability of a change under the
unreduced shift. For fixed $h$ and any row the input runs
over all residues modulo $M$. Equality of the pairs for it
and its translate by $a_i h$ depends only on that residue
by (4). Apply
[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|L15405 (a)]]
with initial count difference zero and shift $a_i h$,
compatible since $D=1$. Summing these bounds proves (6).

For each prime $q$ let $P_q^*=\Pr(w-w'\equiv0\bmod q)$.
Conditional on the class, with residue probabilities $p_j$,
the probability of difference $b$ is
$\sum_jp_jp_{j-b}\le\sum_jp_j^2\le\max_jp_j$. Consequently
$$
 \Pr(w-w'\equiv b\bmod q)\le P_q^*,\qquad
 P_q^*\le1/q+\Delta(q)\quad(q\le M).                         \tag{7}
$$
The first inequality has no size restriction on $q$.

## 3. One sieve for both comparisons

We use the elementary estimate
$\sum_{q\le t}(\log q)/q=\log t+O(1)$ from
[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_proof|L15401, Section 1]].
It has no hypothesis on prime counts. Partial summation gives
$$
            \sum_{q\le t}\frac1q
            =\log\log t+C_0+O(1/\log t).                    \tag{8}
$$
Indeed the error contributes a convergent integral with
tail $O(\int_t^\infty dv/(v\log^2 v))$ and a boundary term
$O(1/\log t)$.

For each $q\le Z$ forbid a set of classes modulo $q^2$ of
proportion $f_q<1$, $f_q\le A/q$ with $A$ fixed. This
includes restrictions modulo $q$ by taking every lift.
Set $V_0=\prod_{q\le Z}(1-f_q)$. By (8),
$V_0\gg_A(\log(2Z))^{-A}$, expanding $\log(1-f_q)$ for
$q>2A$ and using $1-f_q\ge q^{-2}$ at smaller primes.
For a uniform integer in any interval of $Y'\ge X^\xi$
integers with $\xi>0$ fixed, the probability of avoiding
all exclusions is

- $O_A(V_0)$ for $2\le Z\le X^{\xi/50}$,
- $(1+o(1))V_0$ for $2\le Z=X^{o(1)}$.

The estimates are uniform in the interval and the sets.

To see this, group the primes by
$Z^{2^{-j-1}}<q\le Z^{2^{-j}}$, $j\ge0$, ignoring empty
groups. The sum of the $f_q$ in any group is at most some
$C_A$ by (8), and the group's survival product $v_j$ is
bounded below by a positive constant depending only on $A$.
Use an integer $s\ge1$. In group $j$ let $U_j,L_j$ be
inclusion-exclusion up through degree $k_j=2(s+j)$ and
$k_j-1$, respectively, in the indicators of forbidden
residues. If exactly $b>0$ primes hit, the truncation at
degree $h$ is $(-1)^h\binom{b-1}h$. With no hit it is one.
Thus $U_j$ bounds survival above and $L_j$ below. For the
full survival indicator $I$, telescoping against the true
group indicators, all between zero and $U_j$, gives
$$
 \prod_j U_j-\sum_j(U_j-L_j)\prod_{i\ne j}U_i
                   \le I\le\prod_j U_j .                   \tag{9}
$$

First use independent uniform residues. The expected group
gap is at most $\delta_j=C_A^{k_j}/k_j!$ by the elementary
symmetric sum of degree $k_j$. Relative to $V_0$, the
upper expectation is at most $\exp(\sum_j\delta_j/v_j)$.
The expected subtraction divided by the upper expectation
is at most $\sum_j\delta_j/v_j$. This sum is bounded for
$s=1$ and tends to zero as $s\to\infty$.

In each expanded product every term has period $d^2$ for
one squarefree product $d$ of selected primes, with
$$
 d\le Z^{\sum_{j\ge0} k_j2^{-j}}=Z^{4s+4}.
$$
Each $d$ occurs at most once per product. The Chinese
remainder theorem gives exactly the independent mean on
one period. The interval incurs error at most $d^2/Y'$
per term. There are $O(1+\log(2Z))$ products in (9),
so the total error is
$$
      O\big((1+\log(2Z)) Z^{12s+12}/Y'\big)=o(V_0)
$$
with $s=1$ in the first range, or $s\to\infty$ slowly
enough that $s\log(2Z)=o(\log X)$ in the second.
This proves both estimates.

## 4. Coincidences of translates

Use $k$ fixed words drawn independently within a common
random class. For the moment take the class law of
Section 2. We will also apply the following argument to
a refined class law. Write $P_q^*$ for the two-word
coincidence probability modulo $q$ under the law in use.
The first bound in (7) holds for either law.

At prime $q$ suppose two of the translated sets
$A_q-w_i\bmod q$ intersect, where $|A_q|\le B$. Call this
event $E_q$. For each pair there are at most $B^2$ possible
differences, each with probability at most $P_q^*$.
For any fixed $h>0$ and set of primes $\mathcal Q\subseteq[2,Z]$,
$$
 \mathbb E\prod_{q\in\mathcal Q}(1+h1_{E_q}/q)-1
 \ll_{h,k,B}\sum_{q\in\mathcal Q}
             \frac{(\log(2q))^h}q P_q^*.                    \tag{10}
$$
Telescope the product in increasing prime order. The product
preceding $q$ is at most $O_h((\log(2q))^h)$ by (8), so
no independence between different primes is needed.

For the upper part of this sum we use
$$
 \sum_{q\le Z}(\log q)P_q^*
        \le \log M+Z\log(2Z)\Pr(w=w').                       \tag{11}
$$
Off the diagonal the product of distinct prime divisors
of $w-w'$ is less than $M$. This argument works after
the comparison with **zero** difference in (7). The
differences that cause intersections can vary with $q$.
When (11) is $O(u)$, the terms in (10) from $q>u^2$ cost
$$
        O\left(u\sup_{q>u^2}
             \frac{(\log(2q))^h}{q\log q}\right)=o(1).
$$

## 5. Fixed moments

Use the range of (a). Choose $\xi=(1-\beta)/2$ and a
fixed $\zeta>0$ small enough that $Z=X^\zeta\le X^{\xi/50}$
and $Z\log(2Z)\exp(-\rho u)=o(1)$ in (5).
For a fixed tuple $w_1,\ldots,w_k$ average
$\prod_i S(My+w_i)$ over the complete quotients $y$.
Keep only $2kB<q\le Z$ with $q\nmid\ell$. The omitted
factors in $V$ cost a bounded ratio by (8) and the
positive lower bound $q^{-2}$ at each fixed prime.

Write $\alpha_q=|\Omega_q|/q^2$. The forbidden union
for $y\bmod q^2$ has proportion $f_q\le k\alpha_q<1/2$
since $M$ is invertible. Off $E_q$ of Section 4 for
$A_q$ the projection of $\Omega_q$, this is equality.
Thus $1-f_q\le(1-\alpha_q)^k$ off $E_q$. On $E_q$ use
$(1-\alpha_q)^{-k}\le(1-kB/q)^{-1}\le1+2kB/q$.
Section 3 applies since $Y\ge X^\xi$ for large $X$ and
gives
$$
 \mathbb E_y\prod_{i=1}^k S(My+w_i)
    \ll V^k\prod_{q\le Z}(1+2kB1_{E_q}/q).                 \tag{12}
$$

Now draw the tuple as in Section 4. The large primes
cost $o(1)$ in (10) by (5) and (11). For $q\le u^2$,
(6) and (7) give
$P_q^*\le1/q+O(u^{-\nu/2})$. The first term makes the
sum in (10) absolutely bounded. The second costs
$O(u^{-\nu/2}(\log(2u))^{2kB+1})=o(1)$ with $h=2kB$.
Therefore the expected product in (12) is bounded.

On complete blocks the expectation on the left, averaged
over the tuple, is exactly the moment of
$\mathbb E[S\mid O]$. Each draw uses the same $y$.
Partial blocks are distinguished by $y$ and contribute
at most $2M/X=o(V^k)$ to that moment over the full sample,
since $V\gg_B(\log(2X))^{-B}$. Conditional Jensen from $O$
to $G$ proves the first part of (1). Apply Hölder with
$1_E$ to get the second part, using just the first moment
when $k=1$.

## 6. The recorded congruence

Take the range of (b) with $\log Z=o(u)$. Throughout Sections
6 and 7 work on complete blocks, paying $O(M/X)$ in total
variation only once for restricting the sample.

Fix integers $H,B_0\ge1$. At each prime $q\le Z$ choose a
set $A_q$ of $b_q\le B_0$ classes modulo $q$. Record
$x\bmod q^H$ whenever $q\le\sqrt u$ or $x\bmod q\in A_q$.
At the remaining primes through $Z$ write a blank. We will
compare this list jointly with $O$ to the product of the
law of $O$ and the list obtained from independent uniform
residues modulo $q^H$.

Consider one possible list. Its recorded residues specify
an event $A=\{x\equiv a\bmod d\}$, with $d$ the product of
the corresponding $q^H$. The blanks require avoidance at
a set $\mathcal Q$ of primes, all exceeding $\sqrt u$.
The independent probability of the list is
$$
        V_*/d,\qquad V_*=\prod_{q\in\mathcal Q}(1-b_q/q).
$$
Under that law the expected $\log d$ is
$O_{H,B_0}(\sqrt u+\log(2Z))$. Indeed the prime sum of
Section 3 gives both $\sum_{q\le t}(\log q)/q=\log t+O(1)$
and $\sum_{q\le t}\log q=O(t)$, the latter by summing
over dyadic ranges. Above $\sqrt u$ use the probability
$b_q/q$ of recording. By Markov's inequality discard lists
with
$$
       \log d>\sqrt{u(\sqrt u+\log(2Z))}.
$$
Their independent mass is $o(1)$. All subsequent little-oh
bounds are uniform over the retained lists, where
$\log d=o(u)$. We seek an error $o(V_*/d)$ per list in
summed absolute mass over $O$.

Write $d=d_0 d_1$, with $d_0$ supported on the primes
dividing $\ell$ and $\gcd(d_1,\ell)=1$. Then $d_0=O_{\ell,H}(1)$
and $d_0\mid M$ for large $u$. We first have
$$
 \mathbb E|d\Pr(A\mid O)-1|
             \le 2d_0\Delta(d)+O(d d_1/Y)=o(1).             \tag{13}
$$
For fixed class $\mathcal C$ and quotient $y$, use the
conditional word probability of $w\equiv a-My\bmod d$.
Over one period of $d_1$ quotients, this visits each class
modulo $d$ congruent to $a$ modulo $d_0$ exactly once.
Average the absolute discrepancy over these residues,
bounding its sum by the sum over all residues. This gives
the first term of (13) after averaging over $\mathcal C$.
The incomplete period costs $O(d d_1/Y)$. Apply (6) and
$Y\gg X^\epsilon$.

Under $A$, each $w\equiv a\bmod d_0$ has $Y/d_1+O(1)$
admissible quotients, all in one progression modulo $d_1$.
Its probability is therefore the uniform restricted word
probability times $1+O(d_1/Y)$. Refine the partition by
$$
          \mathcal B=(\mathcal C,w\bmod d).
$$
Given $\mathcal B$ and $A$, the word is exactly uniform
in its refined class, independently of a uniform quotient
on that progression. Every word in the class has the same
progression. Given $O$ and $A$, the refined class is known.

## 7. The blank primes

Let $I$ indicate avoidance of the $A_q$ at all $q\in\mathcal Q$.
Under conditioning on $A$ put
$$
 W=\mathbb E[I\mid O,A]/V_* .
$$
This averages the word over $\mathcal B$ with $y$ held
fixed. Write $\mathbb E_A$ for the expectation under $A$.
For each eligible word the quotient progression has length at
least $X^{\epsilon/2}$ for large $X$. In the progression
index, the step of $x$ is $Md_1$, a unit at each blank
prime. Since $Z=X^{o(1)}$, Section 3 gives
$\mathbb E_A W=1+o(1)$.

For $\mathbb E_A W^2$ draw two independent words within
the same $\mathcal B$ and use the same quotient. For fixed
words, at each blank prime $q$ the forbidden proportion in
the progression index is
$$
     f_q=\frac{|(A_q-w)\cup(A_q-w')|}{q}
$$
with the union taken modulo $q$. As in Section 5,
$$
   \frac{1-f_q}{(1-b_q/q)^2}\le1+4B_0 1_{E_q}/q
$$
for large $u$, where $E_q$ indicates intersection. Apply
Section 3 to the simultaneous restrictions. This bounds
$\mathbb E_A W^2$ by $1+o(1)$ times the mean of
$\prod_{q\in\mathcal Q}(1+4B_0 1_{E_q}/q)$ over the pairs.
For this nonnegative product we may use the class weights
induced by a uniform word subject to $w\equiv a\bmod d_0$,
at relative cost $1+O(d_1/Y)$ by Section 6.

Under these weights, for $\sqrt u<q\le u^2$ in $\mathcal Q$,
$$
               P_q^*\le1/q+2d_0\Delta(dq)=o(1).             \tag{14}
$$
Indeed start with an unrestricted uniform word. The mean
conditional distance of its residue modulo $q$ from uniform
given $\mathcal B$ is at most $\Delta(dq)+\Delta(d)$.
To see this, condition on $\mathcal C$ and compare the joint
residues modulo $d,q$ first to independent uniform residues
and then to the product of the actual conditional residue
modulo $d$ and a uniform residue modulo $q$. Use the Chinese
remainder theorem and triangle inequality. Marginalization
gives $\Delta(d)\le\Delta(dq)$. Restricting to the indicated
residue modulo $d_0$ costs at most a factor $d_0$ in this
mean since the restriction is known from $\mathcal B$.
Now use the conditional argument of (7) and apply (6).

By (8), $\sum_{\sqrt u<q\le u^2}1/q=O(1)$. Hence the
product over these primes is bounded pointwise. Its mean
excess over one is $o(1)$ by telescoping with this bound
and $\Pr(E_q)\le B_0^2 P_q^*$ from (7) and (14).

For larger primes note that the number of refined classes
is at most $d$ times the original number. The restricted
sample has $M/d_0$ words. As in (5), we get
$$
       \Pr(w=w')\ll d_0 d\exp(-\rho u).
$$
Thus (11) is $O(u)$ since $\log(dZ)=o(u)$. Apply (10) to
$q>u^2$ alone to bound the remaining mean excess by $o(1)$.
Multiplication by the bounded product for the smaller primes
preserves this estimate. We conclude that
$\mathbb E_A W^2\le1+o(1)$, hence
$\mathbb E_A|W-1|=o(1)$ by Cauchy–Schwarz.

The summed absolute error over $O$, divided by $V_*/d$,
is
$$
 \begin{aligned}
 \mathbb E|d\Pr(A\mid O)W-1|
 &\le\mathbb E|d\Pr(A\mid O)-1|
               +d\Pr(A)\mathbb E_A|W-1|=o(1)
 \end{aligned}
$$
by (13), taking $W=0$ where the conditional event is null.
Sum over the retained lists. Their total actual probability
is $1-o(1)$ as well, so the two discarded masses cost
$o(1)$ combined. This proves the desired comparison for
the list. Restoring the original sample changes each side
by $O(M/X)$ in total variation.

## 8. Valuations and the converse

Factor the nonconstant polynomials over $\mathbb Q$ into
primitive irreducibles over $\mathbb Z$ and constant
multipliers. Include all roots modulo $q$ of these
irreducibles in $A_q$. The sum of the degrees bounds
$b_q$, by primitivity. The list of Section 6 now determines
each factor valuation truncated at $H$. A blank implies
all these valuations vanish. Use $O$ to obtain $G$ and
use the same residue for all polynomials at a given prime.

For an irreducible $f$ here, $f$ and $f'$ are coprime over
$\mathbb Q$. Clearing denominators in a Bézout identity
shows that outside finitely many primes all roots are
simple. Each then lifts uniquely through all powers, since
the possible lifts $z+tq^j$ of a root modulo $q^j$ have
values
$$
       f(z)+tq^jf'(z)\pmod{q^{j+1}} .
$$
For $H\ge2$, the probability of a factor valuation at
least $H$ at any nonexceptional prime through $Z$ is
$$
          O\left(\sum_q q^{-H}+Z/X\right)
$$
in the original sample, by counting each class modulo
$q^H$ with error at most one. The independent model has
the same bound without $Z/X$. At each fixed exceptional
prime the actual probability at fixed $H$ tends to its
local model value by counting residues. As $H\to\infty$
the local events decrease to a finite union of polynomial
zero sets in the $q$-adic integers. Each set is finite
since the $q$-adic numbers form a field, and individual
points have measure zero.

Take $X\to\infty$ first and then $H\to\infty$. The error
from truncating the factor valuations vanishes. Recombine
with multiplicities and the known constant valuations.
This proves sufficiency for all the stated polynomials,
in particular $x$ itself. Marginalization and triangle
inequality also give the comparison with the actual
valuation marginal.

Conversely take a subsequence with $Z\ge M^\alpha$ for
some fixed $\alpha>0$. Choose a fixed integer $k$ large
enough to allow
$$
       0<a<b<\alpha,\qquad 1<ka<kb<1/(1-\epsilon).
$$
Let $H_x$ count the $k$-element subsets of distinct prime
divisors of $x$ in $(M^a,M^b]$. Every such candidate product
$d$ is at most $M^{kb}=o(X)$, so
$\Pr(x\equiv0\bmod d)=(1+o(1))/d$ uniformly. By (8),
$$
            \mathbb E H_x\longrightarrow
                  \frac{(\log(b/a))^k}{k!}>0 .
$$
Repeated indices in the reciprocal power sum contribute
$o(1)$ since $\sum_{q>M^a}q^{-2}=o(1)$. Also
$\mathbb E H_x^2=O(1)$. For a pair of subsets group by
their union, of size at most $2k$, with boundedly many
choices per union. For its product $d$ we have
$\Pr(x\equiv0\bmod d)\le3/d$ by direct counting if $d\le2X$,
and the probability is zero otherwise.
Use the bounded reciprocal sum once again. Cauchy–Schwarz
gives $\Pr(H_x>0)\gg1$.

When possible, use the valuations to select the smallest
$k$ such prime divisors. Test whether the reported quotient
block contains a multiple of their product $d$ in $D_X$,
declaring failure if selection was impossible. The actual
law passes with probability bounded below. In either
product law condition on the valuations. Each quotient
has probability at most $M/X$, so the chance to pass is
at most
$$
          (X/d+1)M/X\le M^{1-ka}+M/X=o(1).
$$
This proves necessity in (2).

## 9. High minima among sifted starts

Fix $0<a<b$ as in (3) and choose $k>b/(b-a)$. On $D_X$
with $1\le L\le\sqrt X$ take the single row $x$, $c=1$,
$C=2$, $\beta=1/3$, $\nu=1/2$, $n=u$ and $K=\lfloor L\rfloor$.
These are admissible for large $X$. The event $F(x)>L$ is
exactly the no-entry symbol and has probability $O(L^{-b})$.
For each set in (3) we construct a sieve of (a) with
$1_{\mathcal A}\le S$ on $D_X$ and $V\asymp(\log X)^{-h}$.

For prime tuples exclude $-d_i$ modulo each $q\le X^{1/20}$,
omitting $q\le h$ and all prime divisors of nonzero shift
differences. Every shifted value exceeds the cutoff for
large $X$, and there are $h$ distinct forbidden classes at
each retained prime. For the primes with the restriction
on $x+2$ exclude $0,-2$ modulo odd primes through $X^{1/20}$.
These divisibility tests are allowed by taking all lifts
modulo $q^2$. The product estimates follow from (8).

For sums of two squares, at each $q\equiv3\bmod4$ through
$X$ exclude $q\mid x$ with $q^2\nmid x$. If $q\mid v^2+w^2$,
then $q$ divides both $v$ and $w$ since $-1$ is a nonsquare
modulo $q$ by Fermat's little theorem. There are $q-1$
excluded classes above one class modulo $q$.

Here we need $\sum_{q\le t,\ q\equiv3\bmod4}1/q
=\tfrac12\log\log t+O(1)$. Let $\chi$ be zero on even
integers and $1,-1$ on $1,3$ modulo four, respectively.
For $s=1+1/\log t$, $t\ge2$, the alternating series
$\sum_{j\ge1}\chi(j)/j^s$ is between $2/3$ and one.
By absolute convergence and multiplicativity, its Euler
product has logarithm $\sum_q\chi(q)/q^s+O(1)$, with the
higher powers absolutely bounded. Through $t$ replacing
$q^{-s}$ by $1/q$ costs at most
$\sum_{q\le t}(\log q)/(q\log t)=O(1)$. Beyond $t$ use
the ranges $t^{2^j}<q\le t^{2^{j+1}}$, $j\ge0$. Each
has bounded reciprocal sum by (8) and the extra factor
is at most $\exp(-2^j)$. Thus $\sum_{q\le t}\chi(q)/q=O(1)$,
which gives the needed estimate with (8). Applying it to
the local exclusions of proportion $1/q-1/q^2$ proves the
product bound for $h=1/2$.

Apply (1) to obtain $O(X L^{-a}(\log X)^{-h})$ in each
case. If $L>\sqrt X$, use the integer bound directly since
$L^{b-a}$ absorbs $(\log X)^h$. Bounded $X$ cost a fixed
constant because $F(x)\le x$. Sum over $X$ equal to powers
of two up to $Y$, counting a final partial interval by a
whole one. Terms below $\sqrt Y$ contribute $O(\sqrt Y L^{-a})$,
and above it the logarithms are comparable with $\log(2Y)$.
The start one never contributes. This proves (3).

For the shortcut use
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324 (a)]]
with offset one. Its strict bound $s<0.906311$ allows
$0.093689<b<1-s$. Its estimate with exponent $b$ and
barrier $\lfloor L\rfloor+1$ bounds the positive starts
here since their orbits stay positive. Thus the integer
hypothesis holds with this $b$ and the inputs specified
in the statement, giving $a=0.093689$.
