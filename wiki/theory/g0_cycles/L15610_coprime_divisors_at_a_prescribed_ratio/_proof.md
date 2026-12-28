---
name: theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_proof
desc: |
  Bound typical small prime support, then produce many signed sums in
  a logarithmic random set and transfer the count to prime divisors.
tags: []
sources: []
created: 2026-12-26T19:32:53Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_proof

***

We prove
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]].
We use
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_10|Dusart’s Theorem 6.10 on prime reciprocals]]
for the upper bound and
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
for the lower bound. Choose $m$ uniformly from the positive integers
at most $X$. Use natural logarithms. Set $\xi=\log3-1$ and let the
positive parameters $H,W_0$ satisfy
$$
\frac{\log H}{\log\log\log X}\longrightarrow\infty,\quad
H\le\frac{\log X}{4\log\log\log X},\quad
W_0\to\infty,\quad \log W_0=o(\log H).
$$
An exponent with $o(1)$ in a probability statement means that each
estimate with fixed positive exponent slack holds with probability
tending to one.

For fixed $z\in\mathbb R$ and $s>0$, let $N_m$ count coprime ordered
positive pairs with $uv\mid m$, both $\log u,\log v$ in $[H/W_0,H]$
and $|\log(u/v)-z|\le H^{-s}$.

## The upper bound for factor pairs

Let
$$
y=\exp\!\left(\frac{H}{W_0(\log H)^4}\right),
\qquad \omega_y(a)=\#\{p\le y:p\text{ prime},\ p\mid a\},
\qquad \rho=\tfrac13.
$$
For any fixed $\varepsilon>0$, with probability tending to one
$\omega_y(m)\le(1+\varepsilon)\log H$. In fact
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_10|Dusart’s Theorem 6.10 on prime reciprocals]]
gives $\sum_{p\le y}1/p=\log H+o(\log H)$, and expansion of the
second moment gives variance $O(\log H)$, since $y^2=X^{o(1)}$.

We need the elementary bound
$$
\sum_{a\in I}\rho^{\#\{p\le y:p\mid a,\ p\nmid Q\}}
\ \le\ |I| H^{\rho-1+o(1)}   \tag{1}
$$
for intervals I of positive integers of cardinality
$\ge\exp(H/(2W_0))$ and $1\le Q\le\exp(2H)$. Expand
$\prod_{p\le y,p\nmid Q}(1-(1-\rho){\mathbf{1}}_{p\mid a})$ by the
upper Bonferroni bound to even order $J=2\lceil 50\log H\rceil$.
This bound follows, for instance, by independently retaining each
dividing prime with probability $1-\rho$ and testing that none is
retained. Replace divisibility counts by interval length divided by
the product of the primes. The total error is at most $(J+1)y^J$,
negligible even after multiplying the relative error by any fixed
power of H. The discarded tail in the product of expected factors is
bounded by $\sum_{j>J}(2\log H)^j/j!=O(H^{-10})$. The full product
is $H^{\rho-1+o(1)}$, since the reciprocal sum of primes dividing Q
is $O(1+\log\log H)$ by splitting at H. This proves (1).

Summing over $m=uvr$ gives
$$
\mathbb E\bigl[\rho^{\omega_y(m)} N_m\bigr]
\le H^{\rho-1+o(1)}
\sum_{u,v}\frac{\rho^{\omega_y(u)}\rho^{\omega_y(v)}}{uv},
$$
where we used coprimality and (1) on r with $Q=uv$ and
$X/(uv)\ge X^{1-o(1)}$. In the remaining sum we can drop
coprimality. For fixed u the v interval prescribed by the ratio,
before truncation, has length $\asymp_z uH^{-s}$ and $v\asymp_z u$.
Its weighted reciprocal sum is at most $H^{\rho-1-s+o(1)}$ by (1)
with $Q=1$. Cover the u range by $O(H)$ dyadic intervals starting at
$\exp(H/W_0)$. The same estimate bounds its weighted reciprocal sum
by $H^{\rho+o(1)}$. Hence on restricting to the typical event for
$\omega_y(m)$ we obtain
$$
\mathbb E\left[N_m{\mathbf{1}}_{\omega_y(m)\le(1+\varepsilon)\log H}\right]
\le H^{3\rho-2-s+(1+\varepsilon)\log(1/\rho)+o(1)}
= H^{\xi-s+\varepsilon\log3+o(1)} .
$$
Markov's inequality with arbitrarily small fixed $\varepsilon$
proves both upper assertions.

## Signed sums with many representations

Let $\mathcal A$ be a random set of positive integers in which i
occurs independently with probability $1/i$. For powers of two $Y<T$
let $A=\mathcal A\cap[Y,T)$. For an integer j put
$$
p_A(j)=3^{-|A|}
\#\Big\{(c_a)_{a\in A}\in\{-1,0,1\}^{A}:
\sum_{a\in A}c_a a=j\Big\}.
$$

**Lemma 1.** Suppose $Y\to\infty$ and
$\log Y/\log T\le c_0<1-1/\log3$. For every $\delta>0$ there are
constants $C>1$, $\eta>0$ such that with probability at least
$1-\delta$ for large Y,
$$
\sum_{a\in A}a\le CT,\qquad
\#\{j\in[-CT,CT]:p_A(j)\ge\eta/T\}\ge\eta T .
$$
The constants are uniform in the stated range of T.

**Proof.** The first bound follows by Markov's inequality, with
failure probability as small as desired. Write $m_i$ for the count
in $[2^i,2^{i+1})$ for bins from Y to T. Choose $\alpha<1$ such that
$\alpha(1-c_0)\log3>1$. Outside an event of arbitrarily small
probability one has, simultaneously,
$$
m_i\le 2^{i-1},\qquad
|A\cap[U,T)|\ge \alpha\log(T/U)-K_0
\quad(Y\le U\le T,\ U\text{ a power of two})   \tag{2}
$$
for a sufficiently large fixed $K_0$. Indeed the first failure
probability is $O(1/Y)$ by summing the expectations divided by the
thresholds. For the second use the exponential lower tail bound for
sums of independent indicators, whose mean is at least $\log(T/U)$.
For $\log(T/U)\le K_0$ the condition is automatic, and the sum of
the remaining upper bounds is the tail of a geometric series.

Condition on counts satisfying (2). Label the elements within each
bin in uniformly random order. Given all labels except one in bin i,
its value has probability $O(2^{-i})$ at any integer. Indeed the
conditional weights on unused integers a are proportional to
$1/(a-1)$, and at least half the bin is unused. Take two independent
uniform vectors of ternary coefficients on these labels,
independently of the values on the labels. If their highest bin of
disagreement is i, choose the first differing label there. Equality
of the sums determines its value after the others are exposed.
Averaging over the labels and the two vectors yields
$$
\begin{aligned}
\mathbb E\left[\sum_j p_A(j)^2\,\middle|\,(m_i)\right]
&\le 3^{-|A|}+O\left(\sum_i
2^{-i}\,3^{-|A\cap[2^{i+1},T)|}\right)\\
&\ll_{K_0,\alpha} 1/T .
\end{aligned}
$$
Indeed the first term is $O_{K_0}((Y/T)^{\alpha\log3})$, and the sum
after extracting $1/T$ is bounded by a geometric series since
$\alpha\log3>1$.

By Markov's inequality $\sum_j p_A(j)^2\le C'/T$ with all but an
arbitrarily small additional probability. On the event of the first
bound the distribution has support in $[-CT,CT]$. Thus values below
$\eta/T$ carry less than half the mass for sufficiently small
$\eta$. Cauchy's inequality gives at least $T/(4C')$ other values,
proving the assertion by reducing $\eta$ if necessary.

**Lemma 2.** For all sufficiently large T, on the event in Lemma 1,
for any integer h with $|h|\le T$, with conditional probability at
least $\eta'>0$ the set $\mathcal A\cap[2CT,12CT]$ supplies distinct
a and b such that
$$
p_A(h-a+b)\ge\eta/T .
$$
Here $\eta'$ depends only on $C,\eta$.

**Proof.** For each qualifying value j choose all integers b in
$[5CT,8CT]$ and put $a=b+h-j$. Both are in the new interval. Discard
$j=h$ so they are distinct. This gives $\gg T^2$ ordered pairs and
at least half as many unordered pairs. Each has probability
$\gg T^{-2}$ of being exactly the two selected elements of the new
interval, since the probability of no other selections is bounded
below by an absolute constant by telescoping. These events are
disjoint.

## Transferring the count to integers

**Proof.** Fix $0<s<\xi$. Take
$$
K=\lceil H^s(\log H)^3\rceil,\qquad
h_*=\lfloor Kz+1/2\rfloor .
$$
Let Y be the least power of two above $2K(\log\log X)^3$. For a
uniform m form the index set
$$
\begin{aligned}
\mathcal I(m)&=\{i_1\le i\le i_2:\ p\mid m\text{ for some prime }
e^{i/K}<p\le e^{(i+1)/K}\},\\
i_1&=\lfloor K(\log\log X)^3\rfloor,\qquad
i_2=\left\lfloor\frac{K\log X}{2\log\log\log X}\right\rfloor .
\end{aligned}
$$
By
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
its law differs by $O(1/\log\log X)$ in total variation from that of
$\mathcal A\cap[i_1,i_2]$. Here $1\le K\le(\log X)^{1/2}$
eventually. We first work with $\mathcal A$ and use just the
indicated range.

Fix a small failure allowance $\delta>0$ and a small exponent loss
$\varepsilon>0$. Use powers of two T in the range
$$
KH/W_0\le T\le KH/(100C).
$$
Here C comes from Lemma 1 with a fixed $c_0$ strictly between
$s/(1+s)$ and $1-1/\log3$, possible because $s<\xi$. There is no
dependence problem with this choice since uniformly in the range,
for any fixed C,
$$
\log T=(1+s+o(1))\log H,\quad
\log Y=(s+o(1))\log H,\quad \log(T/Y)\sim\log H .
$$
Also $|h_*|\le T$ and $12CT\le i_2$ for large X. Choose a sequence
of these powers with a fixed successive ratio greater than $12C$.
Its length J can tend to infinity as $W_0\to\infty$.

At each T expose the set below T, and call the trial good if the
lemma's bounds hold and
$$
(1-\varepsilon)\log H\le|\mathcal A\cap[Y,T)|
\le 2\log H .
$$
Each trial is bad with probability at most $2\delta$ for large X, by
concentration of this count around its mean $\log(T/Y)+O(1)$. Thus
the probability that fewer than half are good is at most $4\delta$.
On a good trial expose the fresh interval in Lemma 2. The
conditional probability of success is at least $\eta'$. The
probability of at least $\lfloor J/2\rfloor$ good trials and no
success is at most $(1-\eta')^{\lfloor J/2\rfloor}$ by conditioning
at each successive good trial. This uses no independence of the
good-trial events.

Each success supplies at least
$$
\eta\,3^{|\mathcal A\cap[Y,T)|}/T
\ \ge\ H^{\xi-s-\varepsilon\log3-o(1)}
$$
distinct signed choices on the old set, extended by coefficient one
at a and minus one at b, with total sum $h_*$. The event just proved
transfers by total variation. Choose one dividing prime per occupied
index in $\mathcal I(m)$, and multiply the primes with positive and
negative coefficients to obtain u and v respectively. All primes
used are odd since their indices are at least $Y$. The two factors
are squarefree, coprime and multiply to a divisor of m. Distinct
choices give distinct ordered pairs by unique factorization. Both
logarithms are at least $2CT/K\ge H/W_0$ and at most
$(13CT+2\log H+2)/K\le H$, using the sum bound on A. Also
$$
|\log(u/v)-z|\le(2\log H+3)/K\le H^{-s}.
$$
Since the failure allowance and exponent loss can be arbitrarily
small, this proves the claim.
