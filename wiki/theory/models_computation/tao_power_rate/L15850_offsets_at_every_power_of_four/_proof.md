---
name: theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_proof
desc: |
  Project the two first-visit clocks onto the final odd count.
  Transfer agreement on fair bits to consecutive powers. Slow
  variation of invariant labels permits averaging the phase.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_index|the statement]].
We first derive (2) from L14158 and L15067. The first moment
of L15456 then gives both (1) and the regularity needed for (3).

## First visit without a deadline

Every positive cycle contains an odd step. The product of
the step ratios around it gives
$$
 1=2^{-P}3^R\prod_{z\in C,\ z\text{ odd}}(1+1/(3z)).
$$
Thus $\beta>0$. A multiple of three has only its double
as predecessor. Iterating backwards rules out any such
site on a cycle. A visit to $y$ is equivalent to membership
in the basin of $C$.

For a visitor put $r=J_t(s)$ and $D=s3^r/(2^t y)$.
L14158 at $y$ gives the density $d_C>0$ and the weak
limit of the law of $D$ among visitors. That law is atomless
in the limit, and even the set of possible $D$ is bounded
away from zero and lies in $(0,1]$. Hence $\nu$ exists,
has compact support in $[0,\infty)$, and has no atoms.
The jump of $q$ therefore gives no discontinuity of $G$,
by dominated convergence. Also $\int G=1$, $G$ vanishes
above a fixed bound, and $G(z)\ll 2^z$ on the left.
The series for $F$ converges uniformly on compact intervals.
It gives a bounded continuous function of period $\Delta$
and mean $1/\Delta$.

Let $c=\theta/(2\gamma^{3/2})$ and $z=t-\theta r-v$.
For all integer pairs $(t,r)$ before any deadline restriction,
the number of visitors through $S$ with these clocks divided
by $S$ is
$$
 d_C\frac{\theta}{c\sqrt v}
      \varphi\left(\frac{t-v/\gamma}{c\sqrt v}\right) G(z)
         +e(t,r),\qquad \sum_{t,r}|e(t,r)|=o(1).              \tag{5}
$$
Indeed apply L15067 to the singleton $\{y\}$, so its
conditional site mass is one and its correction variable
is $-\log_2 D$. Multiply by the visitor count divided by
$S$. Replacing that factor by $d_C$ costs $o(1)$ in first
norm since the conditional approximation has total mass
$1+o(1)$.

The variable $z=\log_2(s/S)-\log_2 D$ is tight among
visitors. Only $O(2^{-A}S)$ starts have $s/S<2^{-A}$.
Also $(t-u/\gamma)/\sqrt u$ is tight there by (5).
Indeed the sum of $G(t-\theta r-v)$ over $r$ is uniformly
bounded by its geometric tail, and $u-v=\log_2 y$ is fixed.
Both tail bounds remain valid with the full denominator $S$
after imposing any deadline.

## Change of clocks

Write $t=Pi+a$, $0\le a<P$. For $0\le t\le2j$,
count whole laps and the last fragment starting at $y$ to get
$$
 k=r+D_a-Ri=r+\rho(2j-t)+c_a,\qquad
 c_a=D_a+\rho a-2\rho j .
$$
In particular $|c_a|\le P$. At fixed $j$ the substitutions
$t=Pi+a$, $r=k-D_a+Ri$ biject the entire integer clock
grid with the triples $(a,i,k)$. They give
$$
 \begin{aligned}
 z&=\Delta i+a-\theta(k-D_a)-v,\\
 \beta(t-u/\gamma)&=\theta(k-m-c_a)+z-\log_2 y,\\
 t\le2j&\quad\Longleftrightarrow\quad
 k\le K+c_a+(\log_2 y-z)/\theta .
 \end{aligned}                                                \tag{6}
$$
In particular the last condition includes equality. It does
not give an exact cutoff at $K$ for each separate count.

First restrict to $|z|\le D_0$ and $|k-m|\le A\sqrt u$
with $D_0,A$ fixed. For each $a,k$ this retains only
$O_{C,D_0}(1)$ values of $i$. Here $t=u/\gamma+O_{C,A,D_0}(\sqrt u)$
and $r=t/2+O_{C,A,D_0}(\sqrt u)$, so $0\le r\le t$ for
large $u$. Since $\sigma=\beta c\sqrt u/\theta$, (6) gives
$$
 \frac{\theta}{c\sqrt v}
       \varphi\left(\frac{t-v/\gamma}{c\sqrt v}\right)
     =\beta w(k)+o_{C,A,D_0}(u^{-1/2})
$$
uniformly there. Summing the replacement errors costs $o(1)$.
Changing the cutoff in (6) to $k\le K$ costs $O_{C,D_0}(u^{-1/2})$
in the main term since only a bounded number of $k$ can
change. The errors in (5) still cost $o(1)$ in total.

The omitted actual mass is arbitrarily small by tightness
and the second identity in (6). In the proposed approximation
the mass outside $|k-m|\le A\sqrt u$ is bounded by Gaussian
tails times a constant, since $F$ is bounded. At each
phase the sum of the terms with $|z|>D_0$ in $F$ tends
uniformly to zero by the two tails of $G$. The sum of $w$
is bounded uniformly in its center, by comparison with
the Gaussian integral on either side of the mode. Thus
we can remove both restrictions. Summing over $i$, which
cannot increase the sum of absolute errors, proves (2).

## Agreement from low bits

For a positive integer $V$ consider the rows
$$
 V,\quad 3V,\quad 3^b V+c'\quad(0\le b\le L,\ c'\in C).
$$
Use the exponent of three in each row as initial count.
The event that both the sites and the adjusted counts
agree at date $B$ depends only on $V\bmod 2^B$. Indeed
adding $2^B$ to $V$ preserves the first $B$ parities
of each row and adds $3^{b+J_B}$ to its endpoint for
initial count $b$. This follows by induction, since a
difference divisible by two is multiplied by $3^e/2$
at a common parity $e$.

With uniform low bits the probability of any failure is
$O_C((L+1)/\sqrt B)=o(1)$. To see this, in L15456 (1)
take its size parameter $k'$ a sufficiently large constant
depending on $C$ times $L+1$. It bounds the exponents,
$2^{k'}$ bounds the number of rows, and $2^{2k'}$ bounds
the intercepts. Hence the limiting mean width there is
$O_C(L+1)$ and $B/k'\to\infty$. The expected number of
classes minus one bounds the failure probability.

Now take $V=3^k n$ for $k\ge0$. In any interval of
$O_A(\sqrt u)$ consecutive such exponents, each residue
occurs $O_A(1)$ times. In fact $2^B\asymp\sqrt u$, and
the order of three modulo $2^B$ for $B\ge3$ is $2^{B-2}$.
Odd powers are three modulo eight, and
$v_2(3^{2^l}-1)=l+2$ for $l\ge1$ by repeated squaring.
Multiplication by odd $n$ preserves the period and the
distinct residues within a period. Thus only $o_A(\sqrt u)$
exponents fail, with $C$ fixed. This estimate also shows
that $g_{k+1}\ne g_k$ at only $o_A(\sqrt u)$ positions,
using the first two rows and invariance.

Apply this to $|k-m|\le A\sqrt u$. The main term in (2)
summed over $a$ is $O_C(u^{-1/2})$ per exponent. Hence
the exceptional exponents cost $o(1)$ of the sample,
including the summed error. Outside the interval use the
Gaussian tail and then let $A$ increase. For $s\in W$ the
same parity induction gives
$$
 J_{2j}(4^j3^b n+s)=k,\qquad X_b=3^{k+b}n+T^{2j}s
$$
with $T^{2j}s\in C$. This proves (1).

## Averaging the phase

By (1) we can replace the label of every lifted row by
$g_k$ with error $o(1)$ after division by $S$. By (2)
it suffices to average $F$ against
$$
 h_k=\mathbf1_{\{|k-m|\le A\sqrt u,\ k\le K\}}\,w(k)g_k,
$$
then let $A$ grow. This sequence has total variation
$\sum_k|h_{k+1}-h_k|=o_A(1)$. Indeed the truncated Gaussian
alone has variation $O_C(1/\sqrt u)$ by unimodality, and
each change of $g_k$ costs at most $O_C(1/\sqrt u)$.
There is at most one additional change at zero.

For any phase $x$ and fixed integer $l$, shifting
$F(x-\theta k)$ to $F(x-\theta k-l\theta)$ in the sum
against $h_k$ costs at most
$|l|\sup|F|\sum_k|h_{k+1}-h_k|$. Average over
$l=1,\ldots,M$, first keeping $M$ fixed. Since $\theta$
is irrational by unique factorization, $\theta/\Delta$
is irrational as well. The averages of $F(x-l\theta)$
converge uniformly in $x$ to $1/\Delta$. This follows
for trigonometric polynomials by a geometric sum at each
nonzero frequency, then for $F$ by uniform approximation.
Since $\sum|h_k|$ is bounded, letting $M$ increase permits
the replacement for every phase in (2). The resulting
factor is $P\beta/\Delta=1$.

This gives the first formula of (3). For the second, sum
(2) with the constant test on all integer $k$ and use
the same variation argument without $g_k$. The Gaussian
sum up to $K$ differs from the integral by $O(1/\sigma)$
by unimodality, including the incomplete end cell.
Substituting $P=2,R=1$ gives (4).
