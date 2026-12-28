---
name: theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof
desc: |
  Sift strict arrivals using the endpoint and count after
  a short block. Translate a close group to a common path.
  For primes test unions of arrival pairs in bins of
  comparable starting size.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_index|L15466]].
Only Sections 5–7 use (P), through the
[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights|weighted comparison]].
Put $\theta=\log_2 3$, $\gamma=1-\theta/2$. For a fixed
word of $t$ departures write
$$
             T^t x=3^{J_t(x)}2^{-t}x+U_t .
$$
Each one contributes $2^{-j}$ times three to the power
of the number of later ones, where $j$ counts steps
remaining including itself. Thus $0\le U_t\le 3^{J_t(x)}$.
Changing $x$ by $2^t n$ preserves all these bits and changes
$T^t x$ by $3^{J_t(x)}n$. This also proves that the words
of length $t$ correspond bijectively to residues modulo
$2^t$, since at each new step the next bit toggles.

## 1. An interval of variable width

Without any congruences the number of strict arrivals is
$$
                     \gg_{A,c}\zeta L/\sqrt R .                \tag{1}
$$
Use the construction in the
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_proof|proof of L14147]].
It counts strict arrivals with offset less than $1/16$,
uniformly in the target prime to three. Choose
$g=\lceil\log_2(1/\zeta)\rceil+O(1)$ with $g\ge4$,
$2^{-g}\le\zeta/2$ and $2^g y\equiv4\bmod9$.
This is possible since two has order six modulo nine.

Take $z=(2^g y-1)/3$, an odd integer congruent to one modulo
three and greater than $2^{g/16}y$. Apply that construction
at $z$ with counts $(R-1,H-g)$. These counts remain central
with a constant depending only on $A,c$. The last $g$ steps
from $z$ take one odd step and $g-1$ halvings to $y$, so
all earlier height inequalities hold. The original start is
$$
             x=\big(y-2^{-g}(1+3U_{H-g})\big)L.
$$
This gives the interval. The factor $3\cdot2^{-g}$ in the
count is comparable to $\zeta$, proving (1).

## 2. Sifting an interval test

Here are the estimates used in both sifts. Elementary summation gives
$$
 \sum_{p\le t}\frac{\ln p}{p}=\ln t+O(1),\qquad
 \sum_{p\le t}\frac1p=\ln\ln t+O(1),\qquad
 \prod_{p\le t}(1-1/p)\asymp1/\ln t                            \tag{2}
$$
for $t\ge2$, with $p$ prime. Indeed the product of the prime
powers in $(m,2m]$, each contributing its underlying prime
once per power, divides $\binom{2m}m$ by the factorial
valuation formula. Summing on dyadic intervals gives
$\sum_{d\le t}\Lambda(d)=O(t)$. Summing
$\sum_{d\mid n}\Lambda(d)=\ln n$ for $n\le t$ and replacing
$\lfloor t/d\rfloor$ by $t/d$ costs $O(t)$. Higher powers in
$\sum\Lambda(d)/d$ contribute $O(1)$ by comparison with
$\sum_{j\ge2}(\ln j)/(j(j-1))$. Integration, partial
summation, and expansion of the logarithm give (2).

Fix a positive integer $k$. At each of a selection of primes
$2k<p\le P$ suppose the forbidden event occupies $k$ residue
classes. Split the primes into bands
$P^{2^{-j-1}}<p\le P^{2^{-j}}$ for $j\ge0$.
In each nonempty band let $U_j$ be inclusion-exclusion
for avoiding these events through degree $2(M+j)$, and
$E_j$ the first omitted elementary symmetric sum of event
indicators. The avoidance indicator is between $U_j-E_j$
and $U_j$ by the alternating binomial sum. Since $U_j$
is nonnegative, telescoping shows that joint avoidance
is at least
$$
              \prod_j U_j-\sum_j E_j\prod_{i\ne j}U_i .          \tag{3}
$$
Distinct degree patterns ensure that the coefficients have
absolute value at most one on squarefree products $d$.
Every $d$ is at most $P^{C_k}$, where $C_k=4M+6$ suffices
by summing $(2M+2j+1)2^{-j}$.

In the independent model with probabilities $k/p$ the band
sums are bounded in terms of $k$ and each avoidance probability
is bounded below by (2) and $k/p<1/2$. The mean of $E_j$ is
at most $D_k^{2(M+j)+1}/(2(M+j)+1)!$ for a constant $D_k$.
Choose $M$ depending only on $k$ so the sum of the ratios
of these means to the respective means of $U_j$ is at most
$1/2$. Independence of the bands shows that the mean of
(3) is at least half the true avoidance probability in
this model, hence $\gg_k(\ln P)^{-k}$ by (2).

Suppose the basic test on $N$ consecutive integers has mean
$\mu\gg R^{-1/2}$, with $\log_2 N=(2-\theta)R+O(\sqrt R)$.
Suppose its value depends only on the site and count after
$t=\lfloor R/100\rfloor$ steps. On a fixed class modulo
an odd $Q$ coprime to the sieving primes, suppose each product
$d$ of forbidden events specifies $k^{\omega(d)}$ classes
modulo $Qd$, where $\omega$ counts distinct prime factors.
Take $P=2^{\kappa_k R}$ and $Q\le O_k(P)$, also allowing
a fixed constant depending on the fixed target in this bound.

Apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with unit step, exponent $2k+5$, and $t\ge(\log_2 N)/100$.
For sufficiently small $\kappa_k>0$ depending only on $k$,
all $Qd$ are allowed, and we can require
$QP^{C_k}\le N^{1/2}$. On each class the count passing
the basic test is
$$
                \frac{N}{Qd}(\mu+O_k(R^{-2k-5}))+O(1).
$$
The sum of $k^{\omega(d)}/d$ over these squarefree products
is $O_k(R^k)$ by (2) and the Euler product.
The total error in (3) is therefore
$$
 O_k\left(\frac NQ R^{-k-5}+P^{C_k}R^k\right)
                   =o\left(\frac{N\mu}{QR^k}\right).
$$
The independent main term gives $\gg_k N\mu/(QR^k)$ passing
integers in the class avoiding all the forbidden events.

## 3. The first sift and a close set of bases

For a start $x\equiv1\bmod6$ let $u=Tx$. Then
$u\equiv2\bmod9$ and $x=(2u-1)/3$. Take as basic
test strict arrival from $u$ with counts $(R-1,H-1)$
and width $\zeta/2$, on its prescribed interval. The width
is allowed in (1) after increasing $c$ by a fixed amount.
The interval contains $N\asymp\zeta L$ integers. Its lower
endpoint is $(y-\zeta/2)3L/2$. Thus the height inequalities
are automatic up to $t=\lfloor R/100\rfloor$ by
$T^j u\ge 2^{-j}u$, since $2-\theta>2/5$ and
$H/16=R/8+O_A(\sqrt R)$. The remaining test is a function
of the site and count at $t$. Its mean is $\gg_{A,c}R^{-1/2}$
by (1).

A prescribed reduced class of $x\bmod q$ with $(q,6)=1$
and $u\equiv2\bmod9$ impose one class modulo $9q$ on $u$.
For every $5\le p\le P$ not dividing $q$, the forbidden
test $p\mid x$ is $2u\equiv1\bmod p$. Apply Section 2 with
$k=1$, $Q=9q$, and $\kappa=\kappa_1$. Each selected $x$
has the required counts. It satisfies
$(y-\zeta/2)L-1/3<x<yL$, which gives the required interval
and initial height inequality for large $R$. This proves
the single-start assertion.

In particular take $r=\lceil C\ln(2K)\rceil$,
$R=r$, $H=2r$, $\zeta=1/4$, $q=1$, and any positive target
$b$ prime to three. Take $C$ large, so $2^{\kappa r}>K^{16}$
and $(4/3)^r\ge K^3$. Split the interval into pieces of
length $D K(\ln(2K))^{3/2}$ and possibly one shorter piece.
For sufficiently large absolute $D$ and then all sufficiently
large $K$, averaging supplies $2K$ starts $v_j$ in one piece.
Their diameter is less than both $K^{16}$ and $2^{2r}$.
Any common prime divisor of two would divide their nonzero
difference, so they are pairwise coprime.

These short groups also exist at exact counts $(R,2R)$
for every $R\ge r$, with the same diameter bound and prime
factors above $K^{16}$. For $r\le R\le2r$ use the same
partition. For $R>2r$ first choose a strict arrival $b'$ at
$b$ with counts $(R-r,2(R-r))$ and width $1/8$ by the
single-start assertion. Use a group at $b'$ with counts
$(r,2r)$ and width $1/4$. The height inequalities compose
by multiplication. The new offset is at most
$1/8+(3/4)^{R-r}/4<1/4$.

## 4. Translated groups at every central pair

Fix $y$ and $k$. Use $b=y$ and $K$ the larger of $k$ and
a sufficiently large absolute constant. Choose $k$ of the
bases in Section 3. For $n\ge0$ the starts
$$
             x_j=v_j+2^{2r}n,\qquad z=y+3^r n                 \tag{4}
$$
all reach $z$ in $2r$ steps with $r$ odd steps. At distance
$a$ before that visit the site is an affine function of $z$
with nonpositive constant term, by the word identity.
At $z=y$ it exceeds $2^{a/16}y$. Thus at every $z\ge y$
it exceeds $2^{a/16}z$.

On the interval for $z$ require strict arrival at $y$ with
counts $(R-r,H-2r)$ and width $\zeta/2$. Use all integers
there for the basic test. Its interval length is comparable
to $\zeta L$ with constants depending on $k$. As before the
early height inequalities hold automatically and (1) gives
mean $\gg_{A,c,k}R^{-1/2}$. The strict heights compose.
Moreover
$$
       yL-x_j=(4/3)^r\big(yL(3/4)^r-z\big)
                           +\big((4/3)^r y-v_j\big).
$$
The first term is in $(0,\zeta L/2)$ and the second is
positive and bounded for fixed $k$. Thus $x_j$ is in
the required interval.

Impose $n\equiv0$ at every odd prime through $K^{16}$,
including three. This is one fixed class on $z$ modulo
$3^r$ times the product of those primes. It preserves
$x_j\equiv1\bmod6$ and avoids all those prime divisors.
Larger primes divide $\prod_j x_j$ on exactly $k$ classes,
by the diameter and (4). Section 2 now gives the claimed
group count. For large $R$ pairwise coprimality follows
from the diameter, and different translates are disjoint
since their step exceeds the diameter.

## 5. A common continuation for the prime groups

Fix $b,y,\zeta$ as in Part 2, and take all $2K$ bases
of Section 3 over $b$. We may increase $h$ to $\max(h,r+1)$,
since a site of the required form at the longer length
has that form at the shorter length too. We still have
$h=o(Z)$. Set $j_*=J_h(b)$ and
$$
             x=b+2^h3^{h+2}n,\qquad T^h x=T^h b+3^{h+2+j_*}n .
$$
Append $s=|2j_*-h|$ steps to the copied word. Use all zeros
if $2j_*\ge h$ and all ones otherwise. This makes the length
$2l$ with $l=\max(j_*,h-j_*)$ odd departures. The parity
bijection and odd slope at $T^h x$ select one class
$n=\rho+2^s u$, $0\le\rho<2^s$. Now the forms
$$
        L_j^*(u)=v_j+2^{2r+h}3^{h+2-r}(\rho+2^s u)             \tag{5}
$$
reach $x$ at time $2r$
with $r$ odd steps. From there they reach
$$
                  z=g u+b',\qquad g=3^{h+2+l}
$$
after the next $2l$ steps, by the word identity. Here $b'$
is the site for $u=0$. The common counts used are
$(R_0,H_0)=(r+l,2r+2l)$. All coefficients and intercepts
in (5) and in $z$ are $\exp(o(Z))$ by their formulas and
$T^a x\le2^a x$. The intercepts in (5) are odd and prime
to three because $h\ge r+1$.

Put $R'=R-R_0$, $H'=H-H_0$ and $w=H'-\theta R'$.
We have $R'\sim Z$ and $|H'-2R'|\le(A+1)\sqrt{R'}$.
Divide the pairs by the half-unit intervals
$w_0\le w<w_0+1/2$ with $2w_0$ integral. There are at most
$B_A\sqrt Z$ such bins, for a fixed $B_A\ge1$, and each
contains $O(\sqrt Z)$ pairs since each $R$ determines at
most one $H$ in a bin. In one bin use
$$
        D=(3/4)y\,2^{w_0},\qquad X=\lfloor D/g\rfloor,\qquad
        X<u\le2X,\qquad N=\log_2 X .
$$
The interval for each residual strict test of width $\zeta/2$
is contained in $(D,2D]$ with distance $\gg_y D$ from the
ends. Indeed $y-\zeta/2\ge7y/8$ and $\sqrt2<3/2$.
It is therefore inside the real range of $z$ as well.
Uniformly in all bins,
$$
         N=(2-\theta)Z+o(Z),\qquad
         X=L^{1+o(1)},\qquad H'=N/\gamma+o(N).                \tag{6}
$$
In the last relation the cost of $g$ need only be $o(N)$.

For any set $\mathcal E$ of at least
$\eta\sqrt Z/(2B_A)$ pairs in this bin, impose on $z$
strict arrival at $y$ for one of the residual pairs, with
width $\zeta/2$. Their events are disjoint by first entrance
and the exact odd count. For each pair, (1) supplies
$\gg_{A,y,\zeta} D/\sqrt Z$ starts. Take the class
$z\equiv b'\bmod g$ in the interval for that pair. The test
there is again a function of the site and count at
$\lfloor R'/100\rfloor$. As $g=X^{o(1)}$, L13897 with
exponent five gives $\gg_{A,y,\zeta}X/\sqrt Z$ starts
in this class. The ordinary mean in $u$ of the union
is therefore at least
$$
                  d_0=c_2(A,y,\zeta)\eta>0                   \tag{7}
$$
with $c_2$ small, uniformly in the bin and the set.

## 6. The early height condition

For applying the weighted comparison we only test the height
condition from a late date $n_*$ on. Here we bound the loss
at earlier dates. Put $N_D=\log_2 D$. For fixed
$0<\lambda<1/2$ and all sufficiently small fixed $\tau>0$,
at most $O(D^{1-c_3})$ integers $D<z\le2D$ satisfy
$$
 \min_{0\le u\le(1-\lambda)N_D/\gamma}
                   (J_u(z)-u/2)\le-\tau N_D                    \tag{8}
$$
for some $c_3=c_3(\lambda,\tau)>0$.

Indeed stop at the first crossing. There are at least
$2\tau N_D$ strict record decreases in the centered count,
each by $1/2$. Divide the time into blocks of length
$\lfloor\lambda N_D/4\rfloor$. One of these boundedly many
blocks contains two record dates $s<t$ between which the
centered count falls by $\gg_{\lambda,\tau}N_D$. At $s$
every suffix of the first $s$ bits has at most half ones,
so $U_s$ is bounded by $\sum_{a\ge1}(\sqrt3/2)^a$. With
$\nu=3^{J_s}2^{-s}$ this gives
$$
 T^s z=\lfloor\nu z\rfloor+O(1),\qquad
    \nu\le1,\qquad \nu D\ge2^{(\lambda-\theta\tau)N_D-O(1)} .
$$
Fix $s,t,J_s$ and one of the bounded integer shifts in
the expression for $T^s z$. Without conditioning on any
record, the indicated floor plus shift takes each value
at most $1+1/\nu$ times on an interval of length
$\nu D+O(1)$. For small $\tau$ this length exceeds
$2^{t-s}$. In a complete period modulo $2^{t-s}$, the next $t-s$ bits are fair by the
parity bijection. The probability of such a large deficit
is exponentially small in $N_D$, by the binomial tail
bound $\Pr(B_a-a/2\le-u)\le e^{-2u^2/a}$ for $a$ fair
trials, obtained by exponential Markov and
$\cosh x\le e^{x^2/2}$. One incomplete period costs at
most one more complete period. Sum over the polynomially
many choices to prove (8).

Outside this exception the logarithm in base two of
$T^u z/(2^{(H'-u)/16}y)$ is at least
$$
 (1-1/(16\gamma))\lambda N_D-\theta\tau N_D-O_{A,y}(\sqrt{N_D})
$$
through the indicated times, since $H'=N_D/\gamma+
O_{A,y}(\sqrt{N_D})$ by the bin definition. Choose $\tau$
to make this positive for large $Z$.

## 7. Testing a union of many pairs

Apply the [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights|weighted comparison]]
with $\beta=c_*d_0^2$ from (7). Use its late date
$n_*=\lceil(1-\beta/2)N/\gamma\rceil$, which is less than
every $H'$ for large $Z$ by (6). Take one row $z$ and the
cutoff $y$. Test whether the first entrance into $[1,y]$ is
at $y$ with the exact time and count of a residual pair from
$\mathcal E$, whether $z$ is in the interval for that pair,
and whether the height condition holds from $n_*$ through
$H'-1$. This is a function of the specified record and a
partition with $O(\sqrt Z)$ interval boundaries. The record
at $n_*$ determines all later sites. By (7) this indicator
$F$ has ordinary mean at least $d_0$.

Sieve all $k=2K$ forms (5), with $k\le(\ln X)^{1/5}$.
Their coefficients are $X^{o(1)}$. Use for $W$ all odd
primes through $(\ln X)^{3/5}$ except the possible $p_0$
in (P). It has size $X^{o(1)}$ and every relevant prime
above this cutoff exceeds the diameter of the bases. Hence
the roots are distinct outside $2Wp_0$. The forms are already
units at three. At other primes of $W$ through $K^{16}$
take $\rho+2^s u\equiv0$, preserving the bases. At the
remaining primes avoid at most $k$ roots. The Chinese
remainder theorem gives a permissible class.

The comparison yields $X^{1-o(1)}$ inputs passing $F$ with
at least $c_4 d_0^2\ln k$ primes, for an absolute $c_4>0$.
Since $N\le N_D$, Section 6 with $\lambda=\beta/3$ removes
at most $X^{1-c_3+o(1)}$ inputs to enforce the earlier
heights on $z$. Here $z$ is injective and $D=X^{1+o(1)}$.
For every preceding site of any form, the lower bound
$2^{-H_0}X$ exceeds $2^{H/16}y$ for large $Z$ by (6) and
$H_0=o(Z)$. At $p=L_j^*(u)$ the word identity gives
$$
             \frac pL=2^{-w}(z-U_{H_0}),\qquad
                0\le U_{H_0}\le3^{R_0}=2^{o(Z)}.
$$
The residual width $\zeta/2$ therefore gives the required
width $\zeta$. Different $u$ give disjoint groups since
the common slope exceeds the diameter.

Choose $c_1\le c_4 c_2^2$. If $\mathcal E$ consisted only
of pairs failing the conclusion, the total number of disjoint
groups obtained in this bin would be at most
$O(\sqrt Z)X^{1-\epsilon+o(1)}$ by (6), a contradiction.
All estimates are uniform over the bins. Thus each bin has
fewer than $\eta\sqrt Z/(2B_A)$ failures. Summation proves
Part 2.
