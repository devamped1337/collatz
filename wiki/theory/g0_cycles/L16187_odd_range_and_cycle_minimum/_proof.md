---
name: theory/g0_cycles/L16187_odd_range_and_cycle_minimum/_proof
desc: |
  A signed integral and a phase count bound the minimum and odd oscillation.
tags: []
sources: []
created: 2026-12-27T11:48:21Z
updated: 2026-12-27T11:48:21Z
---

# theory/g0_cycles/L16187_odd_range_and_cycle_minimum/_proof

***

For [[theory/g0_cycles/L16187_odd_range_and_cycle_minimum/_index|L16187]] we
first bound the minimum odd label in terms of the number of odd sites. We then
count parity strings compatible with a small range of odd labels.

On positive integers take $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd
$x$. Count primitive cycles once up to rotation. In all sums and in the set
$\mathcal P$ of periodic sites omit the cycle $1,2$. Include even sites in
$\mathcal P$. Write $S$ for a least period, $p$ for its odd count, $m,B$ for
the minimum and maximum odd labels, and put
$$
 \lg=\log_2,\qquad \theta=\lg3,\qquad \kappa=1/\theta,\qquad
 \eta_C=S-p\theta.
$$

Fix a nontrivial cycle. From
[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_proof|the proof of L16185]]
we use the odd identity (1), the parity bijection (2), and the descent and
logarithm bounds in Section 2. Thus $m>M=3^{13}2^{18}>2^{38}$, $p\ge190537$,
$3p/2<S<2p$ and $1.584<\theta<1.585$. We will show
$$
 m<p^{111/20},\qquad m<p^3\ \text{if }p<2^{4096},\qquad
                         \lg(B/m)>1.28.
$$

## 1. Minimum and odd oscillation

Write $t=\lg p>17$ and $\Lambda=S\ln2-p\ln3>0$. By (1),
$$
                         m<p/(3\Lambda),\qquad m<p/\eta_C.       \tag{3}
$$

### 1.1. Short approximants

For every integer $17\le i<4096$ the verifier finds coprime $u,v$ with
$$
       2^{i+2}\le v<2^{2i-1},\qquad |v\theta-u|<2^{-i-2}.
$$
Use $U=2^{10000}$. Lower integer bounds for $U\ln 3,U\ln 2$ are the sums of
$\lfloor 2U/(j q^j)\rfloor$ for $q=2,3$ respectively and odd $1\le j<10000$.
The 5000 individual roundings lose less than 5000 in total. Adding 5001 gives
upper bounds by the geometric remainder of Section 2 of L16185 with $b=10001$
and rounding. On the lower quotient for $\theta$ run Euclidean division.
Starting with columns $(1,0),(0,1)$, replace them by the quotient times the
first plus the second, and the old first. Take the first new denominator at
least $2^{i+2}$. For all 4079 indices the calculation checks the inequalities
at both endpoints and checks the gcd, so no approximation theorem is needed.

When $i=\lfloor t\rfloor<4096$, $v>p$ implies $Sv-pu\ne0$. Thus
$v\eta_C\ge1-p|v\theta-u|>1/2$. Equation (3) yields $m<2pv<p^3$ since
$2v<2^{2i}\le p^2$.

### 1.2. An elementary denominator bound

Put $A(b)=\operatorname{lcm}(1,\ldots,b)$ and $A(0)=1$. We need $A(b)\le3^b$.
Take $H=1806$ and $E=\{2,3,7,43,H\}$ with $\sum_{d\in E}1/d=1$. In the ratio
$$
                   V_b=b!/\prod_{d\in E}\lfloor b/d\rfloor!
$$
the contribution of a prime power $q$ to the valuation at its prime is
$z-\sum_d\lfloor z/d\rfloor$ where $z=\lfloor b/q\rfloor$. This follows by
counting multiples for each power in the factorial. The difference is a
nonnegative integer and positive for $1\le z<H$ by the fractional part at $H$.
Hence $A(b)$ divides $V_b A(\lfloor b/H\rfloor)$ by considering the powers in
$(b/H,b]$.

The denominator factorial arguments sum to $b-e$, with $0\le e\le4$. The
corresponding term in $(\sum 1/d)^{b-e}$ is at most one, so
$V_b\le b^4\prod d^{b/d}$ for $b\ge1$. Under induction $A(b)\le b^4 C^{b/H}$
with $C=3\prod d^{H/d}$. The verifier checks $C\,101^H<300^H$,
$10000^4<(101/100)^{10000}$ and $A(b)<3^b$ up to 10000 for positive $b$. The
function $x^4(100/101)^x$ decreases thereafter since
$\ln(101/100)\ge1/101>4/10000$. This proves the denominator bound.

### 1.3. A signed symmetric integral

Take
$$
 L_1=\ln(4/3),\qquad L_2=\ln(9/8),\qquad
         \Lambda=(2S-3p)L_1+(S-2p)L_2.
$$
Here $3p/2<S<2p$, so the coefficients are of opposite signs and their absolute
sum is at most $p$.

For a positive integer $r$ put $j=r\bmod2$, $e=1-j$, $y=(x-35)^2$,
$Z_0=x(70-x)=1225-y$, and define
$$
 f=\frac{y(y-25)(y-49)}{Z_0^2},\qquad
 R=(25-y)^e Z_0^{j-1} f^r.
$$
Let $J_1,J_2$ be the integrals of $R\,dx$ over $[35,40],[40,42]$. The first is
positive and the second negative because the factor $25-y$ changes sign for
even $r$, and $f^r$ changes sign for odd $r$.

Symmetry and subtraction of the principal parts at both poles give a
polynomial plus
$$
              \sum_{a=1}^{2r+1-j} A_a(x^{-a}+(70-x)^{-a}).
$$
The polynomial has integer coefficients by division by a polynomial with
leading coefficient a unit, and degree at most $2r+2$ by the degrees of
numerator and denominator. The simple pair integrates to $A_1 L_i$ on interval
$i$ by the primitive $\ln(x/(70-x))$.

We verify
$$
                    70\cdot2^r A_a/840^{a-1}\in\mathbb Z .
$$
Put $M'=2r+1-j$. The numerator with denominator $Z_0^{M'}$ has roots
$35,30,40,28,42$ with multiplicities $2r,r+e,r+e,r,r$ up to an overall sign in
the polynomial. At primes $l=2,3,5,7$ substitute $x=l^h u$ with respective
$h=3,1,1,1$. The numerator coefficients have respective valuation lower bounds
$V_l=7r,2r,4r,4r$ by adding the root valuations capped at $h$ for the linear
factors. After removal of $70^{-M'}$, the expansion of $(70-l^h u)^{-M'}$ has
integral coefficients at that prime by multiplying geometric series. Comparing
coefficients of $u^{M'-a}$ in $x^{M'} R$ gives
$$
 v_l(A_a)\ge V_l-(h+v_l(70))M'+ha
       \ge h(a-1)-v_l(70)-r\,1_{l=2}.
$$
No prime outside the list occurs in the denominators of the expansion. Every
endpoint distance from either pole divides 840. Integrating the higher powers
introduces denominators $a-1$ and the polynomial denominators are at most
$2r+3$. Consequently
$$
 D=70\cdot2^r A(2r+3),\qquad DA_1,\ D(J_i-A_1L_i)\in\mathbb Z,
 \qquad D<2^{11+4.17r},                                      \tag{4}
$$
using $70\cdot27<2^{11}$ and $\theta<1.585$.

For the sign and size of $A_1$ use the formal change of variable
$x/(70-x)=-v$. Then
$$
 y=1225(1+v)^2/(1-v)^2,\qquad Z_0=-4900v/(1-v)^2,\qquad
 dx/Z_0=dv/(70v).
$$
The coefficient of $dx/x$ at zero is invariant under this substitution. Indeed
every other monomial differential is a derivative with zero such coefficient
after substitution, while $dx/x$ becomes $dv/v$ plus a regular term. Thus
$A_1$ is the constant coefficient of $(25-y)^e Z_0^j f^r/70$. Each polynomial
$1225(1+v)^2-b(1-v)^2$ for $b=0,25,49$ has strictly positive coefficients.
Removing the sign $(-1)^{e+j}=-1$ and a positive constant leaves the monomial
$v^{j-2r}$ times a product of these polynomials divided by $(1-v)^{2(r+e+j)}$.
The coefficient at index $2r-j$ of the latter power series is positive, so
$A_1<0$. At $v=26/100$ the verifier checks $1225<y<3700$ and $|f|<2^{13}$. The
absolute constant coefficient is bounded by the sum of the absolute Laurent
terms evaluated there, giving $|A_1|<2^{6+13r}$ since $3700<70\cdot64$ and
$e+j=1$.

For $0\le y\le49$, $|f|<2^{-7.97}$. The code bisects from $[0,49]$, accepting
each cell $[a,b]$ when
$$
       \left(\frac{b\max(|a-25|,|b-25|)(49-a)}{(1225-b)^2}\right)^{100}
                           <2^{-797}.
$$
All 114 leaves pass. The remaining factor in $R$ has magnitude at most one
since $Z_0\ge1176$. Hence $|J_i|<2^{3-7.97r}$.

Set $r=\lceil(t+16)/3.8\rceil$ and $I=(2S-3p)J_1+(S-2p)J_2>0$. By (4),
$DI<2^{t+14-3.8r}\le1/4$. Since $D(I-A_1\Lambda)$ is a positive integer,
$$
  \Lambda>\frac{1}{2D|A_1|}>2^{-18-17.17r}>2^{-110}p^{-4.52}.
$$
The final comparison uses $17.17/3.8<4.52$ and $18+17.17(1+16/3.8)<110$. If
$t\ge4096$, (3) gives $\lg m<5.52t+110<5.55t$. Together with Section 1.1 this
proves both minimum bounds.

### 1.4. Counting phases of the actual labels

Suppose $\lg(B/m)\le1.28$. Index the odd labels cyclically by $x_i$ and let
$h_i=\lg(x_i/m)$. For the sum $G_{ij}$ of $j$ successive gaps starting at $i$,
(1) gives
$$
 h_{i+j}=h_i+j\theta-G_{ij}+e_{ij},\qquad
      0\le e_{ij}\le j/(2m).
$$
Set $l=\lceil(\lg m+4)/\theta\rceil$, $N=l+1$ and $\epsilon=1/10000$. Through
$j=\max(l,665)$ the error is $<\epsilon$, since $m>2^{38}$ and $(\lg m+5)/m$
decreases there. Also $G_{il}\ge l\theta-1.28>\lg m+1.28$. An $l$-gap string
supplies $G_{il}$ parity bits by concatenating a one and $g-1$ zeros for each
gap $g$. Equal strings would put two odd labels in a single residue class
modulo $2^{G_{il}}>B$ by (2). Thus the $p$ strings are distinct.

For $0\le j\le l$ put $a_{ij}=\lfloor h_i+j\theta+\epsilon\rfloor$,
$r_{ij}=\{h_i+j\theta+\epsilon\}$. The integer $a_{ij}-G_{ij}$ is 0 or 1 since
$0\le h_{i+j}+\epsilon-e_{ij}<2$. A one requires $r_{ij}\le0.28+\epsilon$. Use
$[0,0.28015)$ as the interval where a choice is allowed. All differences
$a_{i,j+1}-a_{ij}$ and the positions of the choices are fixed on at most $2N$
half-open arcs of $h_i\bmod1$. Cut at the endpoints of the translated
intervals, one of which is the floor discontinuity. The integer part of $h_i$
cancels from differences. Assigning the optional bits fixes the gaps by
subtraction.

For each fixed $j$, consider any 665 consecutive starting indices $i$. The
phases $r_{ij}$ are a translate of the grid with denominator 665 plus
displacements in $[0,0.00015)$. Indeed $1054<665\theta<1054.0001$ with coprime
numerator and denominator. Relative to the first index in the run the
additional displacement from the accumulated error is at most
$665/(2m)<0.00005$, using $m>2^{38}$. Thus all grid points giving optional
phases lie in one arc of length $0.2803$, with $665\cdot0.2803<187$. Hence at
most 187 phases can be optional. Write $F_i$ for the number of optional
positions at $i$. Each index occurs in 665 cyclic runs. Summing over runs and
$j$ gives $p^{-1}\sum_i F_i\le 187N/665$.

Give each arc mass $1/(2N)$ and split equally among its assignments. The
assignments used at the actual starting indices are distinct since the strings
are distinct. Their masses $2^{-F_i}/(2N)$ sum to at most one, so by the
arithmetic-geometric mean inequality
$$
                 t\le\lg(2N)+\frac{187N}{665}.
$$
Use $N\le N_h(t)=(ht+4)/1.584+2$, with $h=3$ below $4096$ and $h=111/20$ above
or at that threshold. The log term with $N_h$ is less than $25/4$ at 17 and
less than 15 at 4096 for the respective formulas. The right side is strictly
below $t$ at both left endpoints and stays so since its derivative is at most
$1/(t\ln2)+187h/(665\cdot1.584)<1$. For the logarithm comparisons one may
raise $2N_h(17)$ to the fourth power and compare to $2^{25}$ for the first
formula, and compare $2N_h(4096)$ directly to $2^{15}$ for the second. Thus
$\lg(B/m)>1.28$.
