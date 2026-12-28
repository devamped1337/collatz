---
name: theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/progressions
desc: |
  A prime comparison for bounded trigonometric polynomials
  of the quotient in a prescribed dyadic class. Count rational
  centers separately in each dyadic numerator class and use
  Parseval on the part of the conductor over two.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/progressions

***

We derive the arithmetic estimate used in
[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|L15490]]
under (P). The distinction from an estimate summed over all
residues is the normalization inside each individual class
$Wx+c$.

## 1. The test functions

Use $B,Q,\Delta,Z,W,c$ from the card. On each of at most
$X^{0.001}$ intervals partitioning $(X,2X]$ take a polynomial
$F_I(x)=\sum_\xi c_\xi e(\xi x)$ with $\sum|c_\xi|\le X^{0.001}$
and $|F_I(n)|\le1$ for every integer $n$, even outside $I$.
For some fixed $m$ its frequencies modulo one have the form
$$
        \xi=\sum_{i=1}^m b_i 3^{v_i}2^{-t_i-u_i}.
$$
Here $b_i$ are integers with $|b_i|\le 2^{u_i} X^{\epsilon_i}$.
Use a single parameter list per interval independent of
$\xi$. The exponents $v_i,t_i,u_i$ are nonnegative integers,
$\epsilon_i\ge0$, and
$$
 \begin{aligned}
 t_i&\le5B,\quad v_i=t_i/2+J_i+O(B^{2/3}),
                  \quad 0\le J_i\le B/10000,\\
 \sum_i(u_i/B+\epsilon_i)&\le1/10000 .
 \end{aligned}
$$
All implicit constants in these conditions are fixed. Write
$F$ for the piecewise polynomial. We prove for each fixed $D>0$
$$
 \sum_{X<x\le2X}\big(\Lambda(Wx+c)/2-1\big)F(x)
                        \ll_D X B^{-D}.                       \tag{7}
$$
The choices can vary with $X$ subject to the fixed bounds.
Taking $F=1$ gives $(2+o(1))X/\ln Z$ primes in the class.
Indeed higher powers contribute $O(\sqrt Z\ln^2 Z)$, and
each prime contributes $\ln Z+O(1)$ to the sum. Thus (7)
implies $o(1)$ difference of expectations for the two laws
of (5) on these tests.

## 2. Counting centers with a common dyadic numerator

For each reduced center $a/q$ modulo one with $q\le Q$ call
it active on $I$ if its distance modulo one from an allowed
frequency is at most $2\Delta$. Write $q=2^e d$, $d$ odd.
For $d>1$, **in each class of $a$ modulo $2^e$** there are
$$
                 O(d/H)\quad\text{active numerators},\qquad
 H=\lfloor X^\delta\rfloor,\qquad
 \delta=\frac{1}{100000(m+1)} .                              \tag{8}
$$

Use the real frequency representatives in Section 1. Consider
signed sums of at most $10H$ such numbers plus an integer of
modulus at most $X^{0.001}H$ and one dyadic rational of modulus
at most $H$ and denominator at most $Q$. Combine coefficients
of equal index, putting the integer and dyadic term over one
denominator at index zero. Set
$$
 \begin{aligned}
   s_i&=(t_i-\theta v_i)/(\gamma B),&
   w_i&=u_i/B+\epsilon_i+3\delta\quad(i>0),\\
   s_0&=0,& w_0&=0.012.
 \end{aligned}
$$
Here $s_i$ can be negative. The total weight is below $0.013$.
Each nonzero resulting term $z_i$ has integer coefficient of
modulus at most $X^{w_i}$ and
$$
           X^{-\gamma s_i-w_i}\le |z_i|\le X^{-\gamma s_i+w_i}.
$$
For a sum with no nonempty vanishing subsum and index set
$A$, the assumed
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse bound (14)]]
gives, for every fixed $\eta>0$ and all large $X$,
$$
    \left|\sum_{i\in A}z_i\right|
       \ge X^{-\eta-\sum_{i\in A}w_i}\max_{i\in A}|z_i|.        \tag{9}
$$
Clear all denominators by a common power of two. The heights
are below $X^{12}$, since $t_i+u_i\le5.001B$ and
$v_i\le2.501B$ for large $X$. Each term's product over the
real, two-adic, and three-adic absolute values is bounded by
its coefficient magnitude. Use the real target place and
loss $\eta/24$, cancel the common factor, and absorb the
positive constant. There are finitely many numbers of terms
to consider. A singleton needs no theorem.

In each minimal nonempty vanishing subsum of nonzero terms
move the smallest term in modulus to the other side. By (9)
the largest-to-smallest ratio is bounded by
$X^{\eta+\sum_{i\in A}w_i}$. Comparing the terms at the
earliest and latest real dates $s_i$ gives
$$
    \gamma\big(\max_A s_i-\min_A s_i\big)
                        \le\eta+2\sum_{i\in A}w_i.
$$
With $\eta=\delta/10$ the span is at most $11\sum_A w_i$
since $\gamma>1/5$ and every weight is at least $3\delta$.
Collect the spans possible over all coefficient choices.
There are finitely many distinct spans. Select disjoint
closed ones greedily from longest to shortest. Their concentric
triples cover the union. Selected spans use disjoint indices,
so the total covered length is at most $33\sum_i w_i<1$.

Choose one cut in $[1,2]$ avoiding every span and date.
If a signed sum as above has modulus at most $X^{-0.95}$,
its part before the cut sums to zero exactly. Indeed delete
minimal zero subsums until none remains. No deletion crosses
the cut. A remaining term of date at most two would force
the total modulus by (9) to be at least
$X^{-2\gamma-2\sum_i w_i-\delta/10}>X^{-0.95}$.
Truncating an individual representative at the cut leaves
a dyadic number and costs at most $X^{-0.18}$, since each
discarded term has date at least one.

For each active $a$ choose a representative $\xi_a$ within
$2\Delta$ of $a/q+n_a$ for an integer $n_a$. Denote the
truncation by $v_a'$. For $d\le H$ apply the cut to
$d\xi_a-dn_a-a/2^e$. This gives $d(v_a'-n_a)=a/2^e$,
impossible as $d>1$ is odd and $(a,d)=1$.

For $d>H$ fix the class modulo $2^e$, and let $A$ now be
the corresponding set of active fractions modulo one.
Differences lie in the group of denominator $d$. Associate
to $a/q$ the dyadic $v_a'$ modulo one. Every relation
summing at most $3H$ differences to zero transfers exactly
to the associates by the cut. Indeed the error is at most
$12H\Delta$ and the integer correction fits the allowed
budget since $|\xi_a|\le mX^{0.0001(1+\theta)+o(1)}$.
A nonzero sum cannot become zero since its distance from
zero is at least $1/d$ and $6H(X^{-0.18}+2\Delta)=o(1/d)$.

Suppose $|A|>2d/H$. In the subgroup generated by $A-A$,
every element is reached in at most $H$ additions of
differences. In fact along a shortest path from zero,
the translates of $A$ by every second vertex are disjoint.
An intersection would shorten the path, and all those
translates lie in one coset of size $d$. Thus a path of
length greater than $H$ is impossible. Represent every
element by such a path. The transfer of relations of at
most $3H$ differences now gives a well-defined injective
homomorphism into dyadic rationals modulo one. The subgroup
is nontrivial and of odd order, a contradiction. This proves
(8).

## 3. Arc projections and the minor contribution

On the circle choose a smooth bump $\phi(s/\Delta)$, equal
to one for $|s|\le\Delta$, zero for $|s|\ge2\Delta$, and
between zero and one. Use short signed differences $s$.
Project each mode onto the translates of this bump about
the reduced centers $\alpha=a/q$, $q\le Q$. Supports are
disjoint by separation $Q^{-2}$. For real $t$ put
$$
 P_\alpha(t)=\sum_\xi c_\xi
    \phi((\xi-\alpha)/\Delta)e((\xi-\alpha)t).
$$
Uniformly in $t$ and in the interval,
$$
                  \sum_{\alpha}|P_\alpha(t)|^2\ll1.           \tag{10}
$$
Indeed let $k_n$ be the Fourier coefficients of
$K(s)=\phi(s/\Delta)e(st)$, with $s$ the signed
representative. Put $w_n=1+\Delta^2(n-t)^2$. The sequences
$\big(\sqrt{w_n}k_n e(-\alpha n)\big)_n$ are orthogonal
with squared norms $O(\Delta)$. Apply Parseval to translates
of $K$ and of $\Delta(K'/(2\pi\mathrm i)-tK)$, both bounded
with the same support. Since
$P_\alpha(t)=\sum_n k_n e(-\alpha n) F_I(n)$, Bessel's
inequality gives (10) from
$\sum_n |F_I(n)|^2/w_n\ll1/\Delta$.

A mode left with a nonzero multiplier outside these
projections stays at distance at least $\Delta$ from
every center of denominator at most $Q$. Set $y=Wx+c$,
and expand the progression indicator additively. The
$W$ frequencies $(\xi+j)/W$, $0\le j<W$, have coefficients
of modulus $1/(2W)$ before the test coefficient. Dirichlet
approximation with bound $M=\lceil2W/\Delta\rceil$ gives
a reduced denominator $r\le M$ and error at most $1/(Mr)$.
Necessarily $r>Q$, since otherwise multiplying by $W$
contradicts the original separation. Thus (P) bounds
the weighted sum per mode by $X^{0.9951+o(1)}$. The
unweighted sum costs $O(1/\Delta)$ by geometric summation.
Even paying $X^{0.002}$ for intervals and coefficient sums
leaves a power saving.

## 4. Character coefficients on a progression

For the projection at $\alpha=a/q$, use characters on the
units modulo $Wq$ for the function
$$
   \tfrac12\mathbf1_{y\equiv c\bmod W}\,e(a(y-c)/(Wq)).
$$
Write the coefficient of the character induced by primitive
$\chi$ as $b_{\alpha,\chi}/W$, setting it to zero if
$r_\chi\nmid Wq$. For $q=2^e d$ as before, factor $\chi$
into its two-part and odd part $\chi_2,\chi_o$, with
odd conductor $r_o\mid d$. Parameterize $y=c+Wv$ modulo
$Wq$. The normalized coefficient factors as
$$
 \begin{aligned}
 B_e(a)&=2^{-e}\sum_{v\bmod 2^e}
     e(a\bar d v/2^e)\overline{\chi_2(c+Wv)},\\
 C_d(a)&=\frac1{\varphi(d)}
    \sum_{\substack{v\bmod d\\(c+Wv,d)=1}}
       e(a\overline{2^e}v/d)\overline{\chi_o(c+Wv)},\\
 b_{\alpha,\chi}&=B_e(a) C_d(a).
 \end{aligned}
$$
The bars on integers denote inverses at the displayed
moduli, and a modulus-one exponential is one. Indeed the
normalizing factor is $W/(2\varphi(Wq))=2^{-e}/\varphi(d)$.
By finite Parseval,
$\sum_{a\bmod2^e}|B_e(a)|^2=1$,
since the arguments of $\chi_2$ are odd. This also holds
when $2^e<W$. For principal $\chi$ this factor vanishes
at reduced centers with $e>0$.

We have $|C_d(a)|\le\sqrt{r_o}/\varphi(d)$ at reduced
centers. Change variable to $c+Wv$ to get a Gauss sum at
a unit frequency up to a unit phase. Expand the coprimality
condition by inclusion and exclusion. A divisor $h\mid d$
with $(h,r_o)>1$ contributes zero. For $(h,r_o)=1$ the
remaining variable runs modulo $d/h$, a multiple of $r_o$,
and summing in blocks of $r_o$ cancels unless $d/h=r_o$.
The primitive Gauss sum has modulus $\sqrt{r_o}$. Indeed
all unit frequencies have equal modulus, while a nonunit
frequency is fixed by a unit on which the character is
nontrivial, by primitivity. Parseval gives the value,
including $r_o=1$.

Fix $\chi$ and sum only at active centers. At fixed $e,d$
with $d>1$, (8) applied before the dyadic Parseval sum
costs $O(d r_o/(H\varphi(d)^2))$ in squared coefficients.
Summing over $e$ and multiples of $r_o$ gives
$$
 \sum_{\alpha:\,d>1}|b_{\alpha,\chi}|^2\ll X^{-\delta+o(1)},
 \qquad \sum_{\alpha:\,d=1}|b_{\alpha,\chi}|^2\ll B.
$$
Indeed $\sum_{r_o\mid d,\ d\le Q}r_o/d\ll1+\ln Q$ and
$d/\varphi(d)\ll\ln(2d)$ by expanding the product of
$1+1/p$ over its prime divisors and using convergence of
the product of $(1-1/p^2)^{-1}$. The purely dyadic bound
uses Parseval alone. By (10) and Cauchy–Schwarz these
estimates bound the corresponding sums of
$b_{\alpha,\chi}P_\alpha(t)$ by $O(X^{-\delta/3})$ and
$O(\sqrt B)$ pointwise.

## 5. The principal and zero integrals

Inserting the primitive characters costs $O(q\ln^2 Z)$
per mode, including terms discarded on nonunits. Indeed
only powers of primes dividing $Wq$ contribute there,
there are at most $Wq$ characters, and $|b_{\alpha,\chi}|\le1$.
Use (6) with the remaining twist
$e((\xi-\alpha)(y-c)/W)$ by partial summation. This costs
a factor $O(1+X\Delta)$ on the error. On all intervals
and modes the resulting error is at most
$$
 X^{0.002} Q \, Z X^{-1/20} B^C (1+X\Delta)
                            \ll X^{0.9721+o(1)} .
$$
Changing variable back to $t=(y-c)/W$ cancels the coefficient
factor $1/W$. For the principal main term the only dyadic
center surviving is zero, with normalized coefficient one.
Its integral cancels the unweighted sum to
$O(1+X\Delta)$ per mode by integration on unit intervals.
At nonzero centers the unweighted sum costs $O(Q)$ per mode.
All principal integrals left on odd-part denominators $d>1$
are controlled by the $O(X^{-\delta/3})$ bound in Section 4.

For each zero the integrated factor is $(Wt+c)^{\rho-1}$,
of modulus at most $Z^{\Re\rho-1}$. Conductors having odd
part greater than one occur only for $d>1$. The power
saving there absorbs the polynomial bound in (P). For
purely dyadic conductors use the second zero bound in (P)
to absorb $O(\sqrt B)$. These bounds hold before integration,
so one sums only the total interval length $X$. This gives
(7).
