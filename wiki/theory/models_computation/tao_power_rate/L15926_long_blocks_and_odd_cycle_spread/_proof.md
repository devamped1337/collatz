---
name: theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_proof
desc: |
  Encode nearby ranks of the lap by one word each.
  Bound a weighted fourth moment using both uniqueness
  of triple sums and a congruence modulo a power of two.
  A two-interval integral supplies the second height bound.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_index|statement]].
Write $\theta=\log_2 3$. We separate the two upper
bounds on height from the common lower bound.

## 1. The comparison

Suppose $P\to\infty$ along cycles of spread $R\le R_0$.
Let $D$ count shortcut steps in one lap. The product of
the odd return equations gives
$$
 0<D\ln2-P\ln3=\sum_x\ln(1+1/(3x))\le P/(3M).
$$
The $P$ distinct odd sites lie below $4M$, so
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496(a)]]
gives $P\le10(4M)^{19/20}$. In particular $D-P\theta=o(1)$.

Use the parameters in the following table. Here $U$ is
an upper bound for $\limsup\log_P M$.

| Case | $R_0$ | $W$ | $U$ | $s_*$ |
| --- | ---: | ---: | ---: | ---: |
| (a) | 3.15108 | .65585 | 5.1163151 | .290423 |
| (b) | 3.15160 | .65610 | 5.114701 | .290505 |

Indeed $D\le 2P$ eventually. In (a) use
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]]
with constant coefficient zero, other coefficients
$D,-P$ and slack $.00001$. In (b) use §7 with those
coefficients. Both give the stated $U$ by the product
inequality. In particular $\log M=O(\log P)$.

## 2. A block of neighboring ranks

Multiply each odd site $x$ by $A=2$ if $x<2M$, and by
$A=1$ otherwise. Order the results $Y_j=A_jx_j$ in
$[2M,4M)$, starting at $Y_0=2M$. Let $X=Y_{P-1}$.
The numerators $3Y_j+A_j$ increase strictly. To reach
the next normalized site divide by two below $8M$ and
four otherwise, since the required power of two is
unique in this range. The second group maps into
$[2M,3M)$ and the first into $[3M,4M)$. Thus this is
rotation by the number of divisions by four, which is
$D-P$ by cancellation of the factors $A$. Since there
is one orbit, $D-P$ is coprime to $P$.

Extend $Y_{j+P}=2Y_j$, $A_{j+P}=2A_j$. Then
$2Y_{j+D-P}=3Y_j+A_j$. Starting at zero and iterating
up to $P$ times gives
$$
 \log_2(Y_j/(2M))=j/P+o(1)
$$
uniformly, since the total logarithmic correction is
$o(1)$ and $(D-P)/P=\theta-1+o(1/P)$.
Consequently $A_j=1$ on the original ranks implies
$j/P\le\log_2 R_0-1+o(1)$.

Put $\beta=D/P-1$, $b=1-\beta$,
$J=\lfloor10^{-6}P\rfloor$, $\gamma=1.5849$ and
$$
 n=\left\lceil\frac{\log_2(64X)}{\theta-\gamma/16}\right\rceil .
$$
Advance a base rank $j_t$ by $D-P$ modulo $P$ using
representatives in $[1-J,P-J]$. For $0\le i<J$ use
$Y_{t,i}=Y_{j_t+i}$ and likewise $A_{t,i}$. Negative
ranks used here have factor one since the top $J$
original ranks have factor two. With $u_t=(j_t+J-1)/P$,
$f_t=1+1_{u_t\ge b}$ and $q_t=\sum_{r<t,\ r\ge0} f_r$,
$$
 2^{f_t}Y_{t+1,i}=3Y_{t,i}+A_{t,i},\qquad
 q_t=\theta t+O(1),\qquad q_t\ge\theta t-1.                 \tag{1}
$$
The two estimates for $0\le t\le n$ follow by counting
wraps, since $n=O(\log P)$. Call $u_t\ge W$ a gap.
There every factor is two by
$\log_2 R_0+10^{-6}<1+W$.

Record the bits $A_{t,i}-1$ outside gaps for $0\le t<n$.
Pair neighboring recorded dates when consecutive in time
with $f_t=1$. The actual odd duration is
$f_t+\log_2(A_{t+1,i}/A_{t,i})\ge1$, so the pair has
alphabet $00,01,11$. Pairs are disjoint since $b<1/2$.
Each single bit or pair becomes one coordinate, represented
by the corresponding unit vector. There are $J$ words.

The step on phases is $-b$ modulo one. Set
$l=2b$, $h=W+3b-1$. Direct iteration gives the first
returns between gaps.

| Return | Initial phase | Exponents from the starting gap |
| --- | --- | --- |
| A | $[W,l)$ | 21 |
| B | $[h,1)$ | 221 |
| C | $[l,h)$ | 22121 |

**Unordered sums of three words are unique, including
repetitions.** Let $c_i$ be the difference of two
multiplicity lists with equal word sums, and put
$U_t=\sum_i c_iY_{t,i}$ and $V_t=\sum_i c_i A_{t,i}$.
Then $V_t=0$ throughout the record, so $3^n\mid U_n$
by (1). As $|U_n|\le6X<3^n$, the sums $U_t$ vanish
back through the record.

At any gap $H=U_t/4$ is integral by oddness and
$\sum_i c_i=0$. With dates numbered from that gap,
the next gap has value $H'$ given respectively by
$$
 \begin{aligned}
 8H'&=9H+V_1,\\
 32H'&=27H+3V_1+4V_2,\\
 256H'&=243H+27V_1+36V_2+24V_3+32V_4 .
 \end{aligned}
$$
From $H=0$ the bound $|V_i|\le3$ forces $H'=0$.
In the last line $4\mid V_1$, then $2\mid V_2$, so
the numerator has magnitude at most $240$. Periodicity
now gives zero at every gap. At base rank $-i$ the two
preceding phases are $u_t+b,u_t+2b$, without wrap.
The latter is a gap and both steps have divisor four.
Thus $U_{t-1}=0$, then $4\mid V_{t-1}$ forces $U_t=0$,
and $2\mid V_t$. In $V_t=\sum_k c_k(A_{t,k}-1)$ the
factors for $k<i$ vanish and that at $i$ is one.
Descending in $i$ gives even coefficients. Divide by
two and repeat, proving uniqueness.

## 3. Longer returns and coordinate classes

Use limits of $b,\beta$ when calculating frequencies.
Every phase interval has limiting frequency its length,
uniformly over starting rank. Indeed for each fixed
nonzero harmonic the geometric average tends to zero
since the limiting rotation is irrational. Approximation
by continuous functions also permits moving endpoints.
The frequencies of A, B, C per date are respectively
$$
 a=2b-W,\qquad d=3\beta-1-W,\qquad e=W-\beta .
$$

Put $z=5-12b$. Each C at $u$ is followed by A, B, A
and then C or B. The successive phases are
$$
 u+2-5b,\quad u+3-7b,\quad u+4-10b,\quad u+z .
$$
A run of CABA blocks exits at $v\in[h,h+z)$.
The next BA leads to $w=v+2-5b$. If $w\ge l$ this
starts C. Otherwise $W+1-2b\le w<l$ and the extra
ABABA passes successively to
$$
 w+1-2b,\quad w+2-5b,\quad w+3-7b,\quad w+4-10b,\quad w+z
$$
in B, A, B, A, C. Both restarts lie in $[l,l+z)$.
These interval inclusions and $3z<e<4z$ follow by
substitution for $.41503749<b<.41503751$, using
$w<2b$ at the upper endpoint. Thus each complete
string contains three or four CABA blocks followed
by BA or BAABABA. Gaps between visits to C are
bounded uniformly by a finite cover using translates
of its limiting interior. End cuts cost $O(1)$ dates.

The final C in a string starts in $[h-z,h)$, so
string frequency is $z$. Fourth blocks have frequency
$e-3z$. The longer tails have frequency $a-d-e$ by
counting A in excess of the total B and C.

Read each return from the first date after the starting
gap through the next gap inclusive. Omit gaps from
the word. A contributes one single $A_2$, B contributes
$B_3,B_2$, and C contributes $C_5$, a pair $C_{4,3}$
and $C_2$. These are six classes in the order below.
Any incomplete returns at the ends have bounded size.
Use the first class for leftover singles and the last
for leftover pairs. Class sizes $N$ divided by $n$
therefore tend to $(a,d,d,e,e,e)$.

## 4. Two estimates of a fourth moment

Use $\log$ in bits, binary entropy $H_2$ and binary
relative entropy $D_2$. Set parameters separately for
each class. The last two columns are upper bounds
derived below.

| Class | $r$ | $s$ | $t$ | $B$ | $C$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $A_2$ | .147596 | .006280 | .177900 | .413449 | .507736 |
| $B_2$ | .129785 | .004898 | .156283 | .436461 | .503690 |
| $B_3$ | .121188 | .004289 | .145791 | .448233 | .501705 |
| $C_2$ | .096152 | .002735 | .115055 | .485323 | .495806 |
| $C_5$ | .120307 | .004229 | .144714 | .449466 | .501501 |
| $C_{4,3}$ | .115950 | .005024 | .159590 | .909191 | .857826 |

On an alphabet of size $m=2,3$ use displacements zero
or $e_i-e_j$ for distinct symbols. Form a set of size
$L$ by requiring exactly $\ell=\lceil rN\rceil$ nonzero
positions in each class. On the product torus with
one angle per symbol per coordinate let $\chi_v$ denote
its character of frequency $v$. With Haar probability put
$$
 \phi=L^{-1}\left|\sum_{\text{displacements }v}\chi_v\right|^2,
 \qquad T=\int\phi\left|\sum_{\text{words }x}\chi_x\right|^4 .
$$
The Fourier weights of $\phi$ are $L$ times the law
of the difference of two independent uniform displacements.

Average the word sum over independent symbol permutations
at each coordinate. By convexity and invariance of $\phi$
this gives a lower bound on $T$, replacing the sum by
$J$ times the product of uniform symbol averages. In
the fourth power of the modulus of one such average the
constant coefficient is $c=(2m-1)/m^3$. Relative to it
the coefficient at a simple direction $e_i-e_j$ is
$w=4(m-1)/(m(2m-1))$. At doubles $2(e_i-e_j)$ and
splits $\pm(2e_i-e_j-e_k)$ it is respectively one
and two divided by $m(2m-1)$, by counting ordered draws.
On a shared support position average this relative
coefficient over directions and divide by $w^2$.
The result is $Z=21/16,45/32$ for $m=2,3$.
Indeed the difference types zero, simple, double, split
have proportions $(1,0,1,0)/2$ or $(1,2,1,2)/6$.

For intersection size $I$ the expectation of $Z^I$
is at least the term
$(Z-1)^j\binom{\ell}{j}^2/\binom Nj$, $j=\lfloor sN\rfloor$,
by expanding and counting common subsets. Thus with
class sums and the binomial entropy estimate,
$$
 \begin{aligned}
 b_0&=H_2(r)+r\log(m(m-1)),\\
 d_0&=-\log c-2r\log w-s\log(Z-1)\\
    &\qquad -2rH_2(s/r)+H_2(s),\\
 \log L&=\sum N b_0+o(n),\\
 \log T&\ge4\log J+\log L-\sum N d_0-o(n).
 \end{aligned}                                               \tag{2}
$$

In the expansion let $v=x+y-z'-w'$ for the four
word roles. Terms sharing a word across signs cost
at most $4J\sqrt T$ by Cauchy-Schwarz and $\int\phi=1$.
Otherwise fixing $v$ and one word in a given role
leaves at most two ordered completions. For instance
fix $x$ and compare two solutions. Uniqueness of
triple sums equates the multisets consisting of the
second positive word from one solution and the two
negative words from the other. Disjointness forces
the second positive words to match.

For each local direction give the positive role
weight $m$ times the following symbol probability.
Negative roles reverse the direction. Use uniform
at zero, require $i$ on a double pointing to $i$
or $2e_i-e_j-e_k$, and choose equally between $j,k$
on the opposite split. On $e_i-e_j$ use $3/4,1/4$
for the binary alphabet, and $A,C',F$ on $i,j,$ other
for the ternary alphabet, where
$$
 C'=(5-\sqrt{13})/12,\qquad A=1/2+C',\qquad F=1-A-C'.
$$
Multiply these weights by a local factor $u$ so
that the four weights have product one. At zero,
double and split it is $1,1/m,\sqrt2/3$ respectively.
For simple directions use
$$
 u_{12}=1/(2(27/256)^{1/4}),\qquad
 u_{13}=1/(3(A^3 C')^{1/4}).
$$
Indeed the common cancelling symbol on a simple
direction gives the same product in each case since
$A^3C'=A^2F^2$. Some role therefore has weight
product over all its positions at least one.

Sample each displacement first with independent
positions, nonzero with probability $t$, orientation
uniform. Conditioning both draws to their required
sizes costs at most $2^{2\sum N D_2(r\Vert t)+o(n)}$.
Before conditioning multiply each position's difference
law by the indicated role weight for a fixed word.
By orientation symmetry the normalizer is
$$
 \begin{aligned}
 u_{22}&=3/4,\quad
 u_{23}=(1+2u_{13}+1/3+2\sqrt2/3)/6,\\
 Q&=(1-t)^2+2t(1-t)u_{1m}+t^2u_{2m},\\
 U&=-\log Q-2D_2(r\Vert t).
 \end{aligned}
$$
Let $\mathcal P$ denote the resulting normalized product
law. For any restriction on $v$ satisfied by all actual
solutions, charging one of four roles and counting at
most two completions gives
$$
 T\le4J\sqrt T+8JL\,2^{-\sum NU+o(n)}
                \max_{\text{word, role}}\mathcal P(\text{restriction}).
                                                               \tag{3}
$$

## 5. A restriction on actual frequencies

For the signed sum of four words use $U_i,V_i$ as in
§2 for the corresponding signed sums of sites and
factors. The frequency $v$ fixes every $V_i$ by the
bit vectors, with zero at gaps. By (1),
$$
 U_0\equiv-\sum_{i<n}2^{q_i}3^{-i-1}V_i\pmod {2^{q_n}},
 \qquad |U_0|\le4X .                                         \tag{4}
$$
Use modular inverses. Test (4) on arbitrary frequencies
by asking whether the residue has a representative of
magnitude at most $4X$. The test depends only on $v$.
Put $H=\lfloor2^{\gamma n/16}\rfloor$.
Then $4X/2^{q_n}\le 1/(8H)$. On this interval about zero
the Fejér kernel $H^{-1}|\sum_{j=0}^{H-1}\exp(2\pi i j y)|^2$
is $\gg H$ by the sine formula. Its Fourier coefficients
are bounded by one on $|k|<H$ and vanish elsewhere.

For each such $k$ take centered angles
$$
 \omega_i=(k3^{-i-1}\bmod 2^{q_n-q_i})/2^{q_n-q_i}
 \quad\text{in }[-1/2,1/2).
$$
Use the local characteristic function $\varphi$ of the
bit difference under $\mathcal P$, with exponential
$\exp(2\pi i y)$ and a separate angle per bit. Its modulus
is at least $.2$ since $(1-t)^2/Q>.6$ in all classes.
The probability of (4) is bounded by an absolute constant
times $H^{-1}$ times the sum over $k$ of the products
of these moduli.

Divide the dates into sixteen nearly equal parts. Retain
only whole strings from §3, each read from just after
the initial gap through the final gap. This loses $O(1)$
dates per part. Apply Hölder to the sum of products,
raising each retained part to power sixteen. We bound
each resulting sum over $k$.

On any one retained part $[i,j)$ the list of integers
$$
             2^{f_t}\omega_t-3\omega_{t+1},\quad i\le t<j       \tag{5}
$$
determines $k$ for sufficiently large $n$. Indeed suppose
distinct $k,k'$ have equal lists. Set
$x=k-k'$, $m_t=2^{q_n-q_t}(\omega_t-\omega'_t)$,
$y=3^{i+1}m_i$. Then $m_t=3m_{t+1}$ there, so
$$
 3^{j+1}\mid y,\qquad 2^{q_n-q_i}\mid x-y,\qquad
 |x|\le2H,\qquad |y|\ll3^n .
$$
The second divisibility excludes zero $y$ by (1)
and $j-i=n/16+O(1)$. Use coordinate forms at infinity
and three and $x,x-y$ at two. The product is at most
$$
 O(H3^n3^{-j}2^{-q_n+q_i})=O(2^{-(\theta-\gamma)n/16}).
$$
This saves a fixed power of the height by the size
bounds. The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place Subspace Theorem]]
confines such vectors to finitely many rational lines.
But $x\ne0$ and $|y/x|\ge3^{j+1}/(2H)\to\infty$.

Group terminal angles in intervals of length $n^{-2}$
and replace each by a fixed point of its interval,
solving (5) backward over the reals with the same
integers. The change at date $t$ is $3^{j-t}2^{q_t-q_j}$
times the terminal change, hence $O(n^{-2})$ by (1).
The log moduli are uniformly Lipschitz by their lower
bound and finite supports. The total factor is
$\exp(O(1/n))$. Project these paths modulo one. Given
a projected path and terminal interval, restoring the
common terminal displacement fixes every centered lift
by the same formula. Each lift's integer translation
changes at most once, so there are $O(n)$ lists (5)
and thus $O(n)$ possible original frequencies.

## 6. Summing the branches

For fixed terminal point sum over all projected paths
satisfying (5) modulo one. Compute the partial sum as
a function of the next angle, processing dates in forward
order. Its Fourier coefficients $c_j$ are nonnegative,
starting with $c_0=1$ alone. Indeed $|\varphi|^{16}$
has nonnegative coefficients. Use $p_v$ for the law
of eight independent differences of independent copies
of the local variable, summed together. For a single
use the bit difference. For a pair project the ordered
bit differences by $(3,2)$, giving symbol values
$0,2,5$ on $00,01,11$. The updates to a fresh array
retain only integral subscripts,
$$
 \begin{aligned}
 c'_{3(j+v)/2^f}&\mathrel{+}=2^f c_jp_v &&\text{single},\\
 c'_{3(3j+v)/8}&\mathrel{+}=8c_jp_v &&\text{pair},\\
 c'_{3j/4}&\mathrel{+}=4c_j &&\text{gap}.
 \end{aligned}                                               \tag{6}
$$
A single uses all solutions to $2^f y=3x$ modulo one
for given next angle $x$. For a pair the two angles are
$9(x+r)/8,3(x+r)/4$ modulo one for $0\le r<8$.
Summing the characters gives (6). A string starting
with unit mass at zero therefore has maximum sum at
terminal angle zero, equal to the sum of coefficients.
One can bound successive strings by multiplying these
maxima, since all path weights are nonnegative.

Use exponent one on $A_2,B_2,C_2$, two on $B_3,C_5$.
Binary symbols have equal moduli by reflection, and
negative roles conjugate the characteristic function.
Maximizing over the three choices on each pair gives
the following strict upper bounds.

| String | Sum | Log in bits |
| --- | ---: | ---: |
| $(CABA)^3BA$ | 196.441 | 7.618 |
| $(CABA)^4BA$ | 856.637 | 9.743 |
| $(CABA)^3BAABABA$ | 1443.372 | 10.496 |
| $(CABA)^4BAABABA$ | 6285.652 | 12.621 |

Thus by §3 the cost per date in bits is at most
$F+o(1)$, where
$$
 F=7.618z+2.125(e-3z)+2.878(a-d-e).
$$
Each part has $n/16+O(1)$ dates. The polynomial costs
of terminal intervals and lifts give only $o(n)$ bits.
Hölder and division by $H$ therefore give probability
at most $2^{-(\gamma-F)n/16+o(n)}$ in (3).

If $T\le64J^2$ use this bound on $T$ directly in (2).
Otherwise absorb $4J\sqrt T$ in (3) and compare with
(2). With $B=(d_0-b_0)/2$, $C=(d_0-U)/3$ we obtain
$$
 \log_2 J\le
 \max\left\{\sum NB,\ \sum NC-(\gamma-F)n/48\right\}+o(n).
$$
Substitution of the six ceilings and frequencies gives
$\log_2 J\le s_* n+o(n)$ for both rows of §1. Since
$J$ is proportional to $P$ and $X<4M$,
$$
 \liminf\log_P M\ge(\theta-\gamma/16)/s_* .
$$
This exceeds $5.11635$ and $5.11490$ respectively,
contradicting each $U$.

For reproducibility, the [[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/_index|integer checks]]
lower bound $10^8Q$ in table order by
$$
 95622194,\ 96155760,\ 96414570,\ 97172144,\ 96441131,\ 94311450.
$$
Keep weights zero and one exact. Upper bound the
remaining role weights in units of $10^{-8}$ by
$131607402,43869134$ on binary simple directions,
$151748992,28616899,65898297$ on ternary simple
directions and $141421357,70710679$ on the positive
and negative splits. For each symbol multiply the
unconditioned difference law by these upper weights
and divide by the lower normalizer. Round up to
multiples of $10^{-24}$ after each of sixteen
alternately reflected convolutions from unit mass
and after each update (6). This only increases the
bounds. All logarithms here and below can be enclosed
by powers of two and the first twenty terms for
$2\operatorname{atanh}((x-1)/(x+1))$ at $1\le x\le2$.
The remainder is at most $2/(41\cdot3^{41}(1-1/9))$.

## 7. An integral with both signs

Write $\Lambda=h_0+h_1\ln2+h_2\ln3$ and
$H=\max(|h_1|,|h_2|)$ for integers $h_i$. We prove
$|\Lambda|>H^{-4.114701}$ for all sufficiently large
$H$. Put $u=2h_1+3h_2$, $w=h_1+2h_2$. Then
$\Lambda=h_0+u\ln(4/3)+w\ln(9/8)$.

Take $t=(x-35)^2$, $v=1225-t=x(70-x)$. Use this table
of polynomials $Q_i$ with weights $q_i$.

| $Q_i(t)$ | $10^9 q_i$ |
| --- | ---: |
| $t-49$ | 498796126 |
| $t-25$ | 500000000 |
| $t$ | 496564271 |
| $29t-245$ | 1087528 |
| $201t^2-7938t+60025$ | 660110 |
| $113t-1225$ | 2115509 |
| $3601t^2-178850t+1500625$ | 58173 |

Take $m$ a positive multiple of $2\cdot10^9$.
The exponents $m_i=mq_i$ are even. When $uw<0$
transfer one unit from $m_3$ to $m_2$. Set
$$
 F_m=\frac{\prod Q_i(t)^{m_i}}{v^{m+1}},
 \quad \rho_m=\operatorname{Res}_{x=0}F_m,\quad
 I_1=\int_{35}^{40}F_m\,dx,\quad I_2=\int_{40}^{42}F_m\,dx .
$$
The transfer multiplies the unadjusted function by
$(t-25)/t$. Thus $|uI_1+wI_2|=|uI_1|+|wI_2|$.

### Rational parts

For $x=840z$ we have $t=1225-58800z(1-12z)$.
For $Q_i=at^2+bt+c$ take the minimum valuation among
$Q_i(1225),58800Q_i'(1225),58800^2a$. Summing with
weights $q_i$ gives $(3.514888617,1,2,2)$ at $2,3,5,7$.
These give lower bounds on the valuations of all
numerator coefficients after multiplication by $m$,
with correction $(4,1,0,-2)$ in the transfer case.

Use
$$
 J_m=70\cdot49\cdot2^{.485111383m}\operatorname{lcm}(1,\ldots,m).
$$
If $a_l$ multiplies $x^{-l}$ at zero, $a_l/840^{l-1}$
is the coefficient at $z^{m+1-l}$ in
$$
 \frac{\prod Q_i(1225-58800z(1-12z))^{m_i}}
 {70\cdot58800^m(1-12z)^{m+1}} .
$$
Since $58800=2^4\cdot3\cdot5^2\cdot7^2$, the factor
outside the least common multiple clears these numbers.
The same coefficients occur at the other pole in
powers of $(70-x)^{-1}$. The paired simple poles give
exactly the two logarithms times $\rho_m$. All pole
endpoints divide $840$, and integrating higher poles
introduces only $l-1\le m$ besides endpoint powers.
The weighted degree in $t$ is $3/2$, so polynomial
division gives an integral quotient of degree $m-2$
by the unit leading coefficient. Hence $J_m\rho_m$
and $J_m\rho_m\Lambda-J_m(uI_1+wI_2)$ are integers.
The prime number theorem gives
$\lim m^{-1}\ln J_m=1+.485111383\ln2<c_*=1.33625360$.

### Size bounds

Put $d_*=2.75891313$, $e_*=2.75891317$, $b_*=4.5175649$,
$$
 G(t)=\sum_i q_i\ln|Q_i(t)|-\ln|1225-t|.
$$
Between consecutive roots on $[0,49]$ this is strictly
concave since the negative second derivative contribution
of the first factor alone dominates $(1225-t)^{-2}$.
All nine roots are simple there. The quadratic roots
lie in the hundredth-wide intervals starting at
$10.19,29.30$ and $10.69,38.97$, respectively.
In each successive component use the interval
$[i,i+1]10^{-6}$ with $i$ in this order,
$$
 \begin{aligned}
 &8382010,\ 9960630,\ 10402809,\ 10696489,\\
 &11340236,\ 29294446,\ 38875687,\ 39049464 .
 \end{aligned}
$$
Substitution gives $G'>0$ at each left endpoint,
$G'<0$ at each right endpoint, and left tangent
value at the right endpoint below $-d_*$. At the
second and seventh left endpoints $G>-e_*$.
Thus eventually
$$
 \exp(-e_*m)<|I_i|<\exp(-d_*m).
$$
For the lower bound integrate on a fixed neighborhood
with strict slack and fixed sign. For the upper bound
split off the first permitted power with the adjustment
to leave a bounded factor times an unadjusted power.

On $|x|=r=\sqrt{3625.442}-35$ pair $m$ of the $3m$
numerator roots $y\in[28,42]$ with denominator
factors $70-x$. The derivative of
$|x-y|^2/|70-x|^2$ in $\cos\arg x$ has sign
$(y-70)(y-r^2/70)<0$. Unpaired numerator factors
also attain their maxima at $-r$. The extra denominator
factor is bounded away from zero. The circle integral
and $G(3625.442)<b_*$ therefore give
$|\rho_m|<\exp(b_*m)$ eventually.

Choose the least permitted $m>(\ln H+4)/(d_*-c_*)$.
Since $H/5\le\max(|u|,|w|)\le |u|+|w|\le8H$,
$$
 (H/5)J_m\exp(-e_*m)<|J_m(uI_1+wI_2)|<1/2 .
$$
If the integer difference above is nonzero this gives
$|\Lambda|>\exp(-(c_*+b_*)m)/2$. Otherwise $\rho_m\ne0$
and cancellation of $J_m$ gives
$|\Lambda|>(H/5)\exp(-(e_*+b_*)m)$. Since
$m=(\ln H)/(d_*-c_*)+O(1)$ and
$$
 \max\left(1+\frac{c_*+b_*}{d_*-c_*},
             \frac{e_*+b_*}{d_*-c_*}\right)<5.114701 ,
$$
both alternatives prove the asserted height bound.
