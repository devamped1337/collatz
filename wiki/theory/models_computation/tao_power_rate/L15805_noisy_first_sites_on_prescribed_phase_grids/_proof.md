---
name: theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/_proof
desc: |
  Choose nested intervals for the moduli and read words
  from the reported height. Bound a weighted count at a
  specified final number of odd steps, then transfer the
  test to every class on one grid.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:28:47Z
---

# theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/_proof

***

Use the notation of the [statement](_index.md). Put
$\theta=\log 3$ and $\gamma=1-\theta/2$. For a start $x$
let $J_s(x)$ count the odd departures before date $s$.
Write
$$
               E_s(x)=T^s x-3^{J_s(x)}2^{-s}x.
$$
This nonnegative correction is half the sum, over odd
departures, of the multipliers of the suffixes **after**
those departures.

We use the word statistic from [[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_index|L15803]]. On ordinary starts
the test accepts rarely because its values on uniform
sites concentrate and the probability of a small set of
sites admits a quantitative bound. On a progression the
final number of odd steps must agree with the reported
height. We bound a lower tail of the statistic jointly
with this count. A column sum of the weighted count
transition involves the second moment of the statistic,
which is strictly larger than one.

## 1. The word statistic

A fair base of $h$ bits means a uniform residue modulo
$2^h$, with large positive lifts as needed. For any
integer affine function of the base with positive odd slope,
the first $h$ parity bits are independent and fair.
Indeed after exposing $i$ low bits the current site is
affine with odd integral slope in the remaining quotient.
The next parity is the next bit or its complement.

For even $L$ set
$$
 H=2\lfloor L/40\rfloor,\quad b_L=L-H,\quad
 i_0=\lceil L^{3/5}\rceil,\quad m=L/2+i_0.
$$
Write $p_n(i)=2^{-n}\binom ni$, zero off the integer
range from zero through $n$. Use
$$
 A_L(Z)=\sum_{|u|\le C\sqrt L}
       p_{b_L}\big(L/2-u-J_H(3^{i_0+u}Z)\big)                  \tag{2}
$$
with integral $u$. For large $L$ all the exponents are
nonnegative. Only the low $H$ bits of $Z$ matter.

For fair $Z$ there are absolute constants $C,B_0,\eta$,
with $\eta>0$, such that for all large even $L$
$$
   0\le A_L\le B_0,\qquad \mathbb E A_L\le1,\qquad
          \nu_L=\mathbb E A_L^2\ge1+8\eta.                     \tag{3}
$$
Indeed (2) and (3) in Section 1 of the proof of [[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_index|L15803]]
give a positive lower limit for the variance independent
of fixed $C\ge1$. By binomial convolution the mean is
$\sum_{|u|\le C\sqrt L}p_L(L/2-u)$. First fix $C$ large
enough that the loss of its square from one is below
half that variance bound. The binomial maximum gives
the pointwise bound at this fixed $C$. No rate of
convergence in the variance estimate is required.

## 2. One modulus for all prescribed grids

Set
$$
 \begin{aligned}
 t_0&=\lfloor N/\gamma\rfloor,\quad t_+=t_0+M,\quad
 J_-=\lfloor t_0/2\rfloor-M,\\
 \Delta&=Q3^{J_-}2^{-t_+},\qquad
 D_L=2^L\Delta/3^m .
 \end{aligned}
$$
We have $\log\Delta=-(1+\theta)M+O(1)$. Choose an
absolute integer $R\ge100$ sufficiently large as in
Section 8. Starting at the first multiple of eight
at least $M U^{1/4}$, multiply successively by $R$,
keeping the stages $l$ with $9l/4\le L_*$. Assign them
cyclically to the $P$ phases. Each phase receives
$$
              K=\frac{\ln U}{2P\ln R}+O(1)\to\infty             \tag{4}
$$
stages. Hereafter $K$ refers to the phase under study.
At each stage choose $L=l$ or $L=9l/4$, both even.
Consecutive selected lengths increase by a factor at
least $R_0=4R/9$, also on each phase separately.

For a stage assigned to $(\phi,B)=(\phi_j,B_j)$ require
a positive integer $k$ with
$$
 |D_L-2^H k|\le 2^{-10M},\qquad
 B\mid k,\qquad \|k\phi\|\le 2^{-H-10M}.                       \tag{5}
$$
First vary $Q/2^N$ continuously. The slope of $D_L/2^H$
has log $(\gamma-1/20)L+o(L)$ uniformly since
$M=o(l)$. Work in $[5/4,7/4]$ initially and in the
middle half of the preceding retained interval thereafter.
We will retain an interval of log width
$-\gamma L+o(L)$ at this stage, so the previous log
width is at least $-(9\gamma/(4R)+o(1))L$.

For either length the available interval of values of
$D_L/(2^H B)$ thus has length at least $2^{3L/20}$
and $D_L/2^H$ itself is at most $2^{4L/25}$. Indeed
$$
 3/20<\gamma-1/20-9\gamma/(4R)-1/1000
                   <\gamma-1/20<4/25 .
$$
These strict bounds follow for instance from
$2^{1054}<3^{665}$ and $3^{971}<2^{1539}$. Seek an
integer $n$ in that interval and set $k=Bn$.

By pigeonholing multiples of $B\phi$ and reducing the
fraction, take coprime $p,q$ with
$$
  1\le q\le W=\lfloor 2^{13l/100}\rfloor,\qquad
             \epsilon=|qB\phi-p|\le 1/W.
$$

* If $q\ge2^{3l/50}$ use $L=l$. For $q$ consecutive
  available integers $n$, the points $n B\phi$ are
  within $\epsilon$ termwise of a translated complete
  grid of denominator $q$. Compare the increments
  from the first point with multiples of $p/q$.
  Some point has distance at most $1/q+\epsilon$
  to an integer.
* If $q<2^{3l/50}$ and $\epsilon\le2^{-6l/25}$,
  use $L=l$ and any available multiple of $q$.
  The distance is at most $2^{4l/25}\epsilon
  \le2^{-2l/25}$.
* In the other case use $L=9l/4$. There are more than
  $2^{6l/25}+2$ consecutive multiples of $q$ available
  since $(3/20)(9/4)-3/50>6/25$. Their phases move by
  $\pm\epsilon$ and traverse a full circle. Some point
  has distance at most $\epsilon$ to an integer.

All three bounds suffice for (5), since $H+10M$ is
$(1/20+o(1))l$ or $(9/80+o(1))l$. Center the new
interval at $D_L=2^H k$. Its allowed radius has log
$-\gamma L+o(L)$, so it fits inside the preceding
interval. This proves the nesting. Use a fixed rule for
all ties, for example taking the least possible $q$,
then $p$, then $n$ within the chosen case, with phases
represented in $[0,1)$. All lengths are thus fixed by
the prescribed data and $N$ alone.

For every qualifying class with representative
$\psi=c/Q\bmod1$ in $[0,1)$,
$$
                  \|k\psi\|\le 2\cdot 2^{-H-10M}               \tag{6}
$$
at every stage for this phase. In fact $B\mid k$
removes the entire grid shift and
$k2^{-L_*}\le 2^{4L/25-L_*}\le2^{-H-10M}$.

## 3. Rotation estimates inside the last interval

Write $m_*$ for the largest $m$ over all selected lengths.
Impose the following restrictions for all even integers
$d$ with $M U^{7/8}\le d\le N/1000$, all even $r$ with
$d\le r\le N/\gamma+d$, and integers $0\le G\le N^{2/3}$.
For $1\le h\le2^{3d/2}$ integral require
$$
  \|h\omega\|>2^{-5d}\quad\text{for both}\quad
  \omega=Q3^{r/2-G}2^{-r-d},\quad \omega=3^{m_*}/\Delta .       \tag{7}
$$
The count in Section 3 of the proof of [[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_index|L15803]] applies
with this lower cutoff. In detail $M+m_*+N^{2/3}$
is $o(M U^{7/8})$. For fixed $d,r,G$ the excluded
fractions among odd integers in the full dyadic interval,
summed over $h$, are bounded as follows.

* For the first rotation and $r\le N/2$ the reduced
  binary denominator is between $2^{d/2}$ and
  $2^{N/2+d}$. The odd residues are sampled with bounded
  density relative to uniform. For each $h$ the bad
  fraction is $O(2^{-5d})$, zero if the denominator is
  smaller than $2^{5d}$.
* For $r>N/2$ write $h\omega=Qs$. Since
  $G=o(d)$, $Qs>2^{-5d}$, so count only neighborhoods
  of positive integers. There are $O(2^N s)$ such
  integers, each costing $O(1+2^{-5d}/s)$ candidates.
  Summation gives fraction
  $O(2^{-7d/2}+2^{2d-\gamma N/2})$.
* For the second rotation $h\omega\asymp V$ with
  $V=h3^{m_*}2^{t_+-N}3^{-J_-}\gg1$. Its derivative
  in $Q$ has size comparable to $V/2^N$. The fraction
  is $O(2^{-5d}+V/2^N)$ per $h$, hence
  $O(2^{-7d/2}+2^{3d+o(N)-N})$ in sum.

Thus the excluded fraction over all choices is
$2^{-\Omega(M U^{7/8})}$. The last interval has relative
width $2^{-O(L_*)}$, so at least $2^{N-O(L_*)}$ odd
integers survive. Take these as $\mathcal Q_N$ before
choosing $a,b,\delta$. The size from which the estimates
below hold may depend on these fixed parameters.

For fixed $\delta>0$ take even
$d\sim\min(1,\delta)N/2000$. For either rotation (7)
gives discrepancy on arcs over $D$ consecutive terms
$$
                    O(2^{-3d/2}+2^{5d}/D)                      \tag{8}
$$
uniformly in the translate. Indeed pigeonholing through
$2^{5d}$ and reducing gives denominator greater than
$2^{3d/2}$ by (7). A full block for this denominator
lies within $2^{-5d}$ of a translated grid termwise.
Leave at most one incomplete block.

On a class write $x=Q(n+\psi)$. The integer $n$ runs
over $\asymp_{a,b} X/Q\ge 2^{\delta N-o(N)}$ consecutive
positions. The low $d$ bits of
$$
             V_r=\lfloor 3^{r/2-G}2^{-r}x\rfloor               \tag{9}
$$
have exponentially small total variation error in $N$
from fair, by summing (8) over $2^d$ cells for the first
rotation. This also holds for the low $d$ bits of $x$
by odd stride. We use individual comparisons for these
bases, without requiring joint independence.

## 4. The test and the effect of delay

Fix one phase and use only its $K$ selected lengths.
For any real $z$ put
$$
       F_L(z)=D_L\lfloor z/\Delta\rfloor,\qquad
       Z_L(z)=\lfloor F_L(z)\rfloor\bmod 2^H.
$$
Call $z$ high when
$$
             \sum_L A_L(Z_L(z))>(1+2\eta)K .                  \tag{10}
$$
Absence always fails the test.

A nonimmediate first entry is by halving, so
$Y/2<y\le Y$. For $j'=0,\ldots,v$ enlarge both ends
of each interval
$$
                    3^{j'}2^{-v}(Y/2,Y]
$$
by $3^v+2^{a_N}$, including the resulting endpoints.
These intervals are disjoint for large $N$. The initial
gaps are at least $Y2^{-v-1}$ and $a_N=o(N)$. Reject
any report $z'$ outside their union. Otherwise take its
index $j'$ and accept exactly when
$z=2^v3^{-j'} z'$ is high. For an actual nonimmediate
entry we recover $j'=J_v(y)$ because
$E_v(y)\le(3/2)^v-1\le3^v$. Thus
$$
 \begin{aligned}
 |z-y|&\le 6^v+2^{v+a_N},\\
 \operatorname{dist}(F_L(z)-F_L(y),2^H\mathbb Z)
   &\le 2^{-10M}\big((6^v+2^{v+a_N})/\Delta+1\big)
     <2^{-6M}.                                                \tag{11}
 \end{aligned}
$$
The second line uses (5) on an **integer** difference
of the inner floors, and $\log\Delta=-(1+\theta)M+O(1)$.
The bounds hold for every allowed error at once.

## 5. Ordinary starts

First take $y$ uniform on $1,\ldots,Y$. The set $S$
of sites that are high or satisfy
$\|F_L(y)\|\le2^{-4M}$ at some chosen length has
$$
                         |S|/Y\ll e^{-cK}                      \tag{12}
$$
for an absolute $c>0$. To see this, replace $y\bmod
3^{m_*}$ by uniform trits at cost $O(3^{m_*}/Y)$.
Given these trits the fraction $\{y/\Delta\}$ advances
by the second rotation of (7) over $\asymp Y/3^{m_*}$
positions. Replace it by an independent uniform real
$w'\in[0,1)$. The expression for $F_L$ becomes
$$
                     2^L(y-\Delta w')/3^m.
$$
Modulo $2^H$ it uses only $w'$ and the first $m$ trits.
The words and all boundary indicators together have
$O(\sum_L(1+D_L))=2^{o(N)}$ breakpoints in $w'$.
Thus (8) gives exponentially small error in $N$ even
summing over intervals and their endpoints.

Fix $w'$ and expose the trits in order of increasing
$m$. Given the previous trits through $m'$ (initially
zero), the last display divided by $2^H$ runs modulo
one over a translated grid of size $3^{m-m'}$ by
coprimality. The new word is within $O(2^H/3^{m-m'})$
of fair in total variation. Here
$m-m'\ge (1-1/R_0)L/2$, so the errors sum to an
exponentially small quantity in $M$. Successively
coupling these words yields independent fair words
outside that error. Also the display itself modulo
one runs over a translated grid of size $3^m$ before
conditioning on earlier trits, so each boundary costs
$O(2^{-4M}+3^{-m})$. For independent fair words (3)
and Hoeffding's inequality bound the chance of (10)
by $\exp(-8\eta^2 K/B_0^2)$. This proves (12).

For the ordinary sampling law and any $S\subset[1,Y]$
of integer sites we claim that for every integer
$1\le f\le\lfloor\log Y\rfloor$
$$
 \Pr(y\in S)
 \ll_{a,b} 2^f |S|/Y+(1+f)e^{-c_1 f}
                     +(1+\log(X/Y))Y/X                       \tag{13}
$$
with $c_1>0$ absolute. Only finite entries are counted.
Compare the partition by strict records in Section 2 of
the proof of [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]]. We derive (13) directly from [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
to retain uniformity as the cutoff $f$ grows.

Paths with no odd site before entry contribute the last
term by counting starts $2^i y$. Either $i=0$ or
$y>Y/2$, so only $O_b(1+\log(X/Y))$ exponents occur.
Otherwise let $z$ be the site at the earliest minimum
of $2^{i/128}T^i x$ on odd sites strictly before entry.
Then $z>Y$ and the arrival at $z$ is strict in the
sense of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]. Every earlier even site has larger
tilted value than the following odd site. For positive
odd starts through $W\ge z$ the count of strict arrivals
is $O(W/z)$ by [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]](1) for large $W/z$ and by
its reciprocal sum (2) for bounded $W/z$. Indeed each
arrival adds at least $1/W$ to that sum. For $W<z$
there are no arrivals. Sum over initial halvings with
$W=bX/2^i$ and normalize to obtain $O_{a,b}(1/z)$
for each $z$. At distance $i\le f$ from entry there
are at most $2^i$ inverse words per site, each giving
at most one $z$. This gives the first term of (13).

For a longer distance, in $2^h\le z<2^{h+1}$ take
$l=\max(f,\lfloor h-\log Y\rfloor)\le h$. There are
at least $l$ steps to entry since one step decreases
by at most a factor two. Either all departure sites
from $\lfloor l/2\rfloor$ through $l-1$ are even or
at some odd departure $i$ in that range
$$
 2^{-i/128}z\le T^i z\le 3^{J_i(z)}2^{-i}(z+2^i),
 \qquad \theta J_i(z)\ge(127/128)i-1.
$$
The lower bound is minimality at $z$. The upper bound
follows by expanding the affine correction, and
$2^i\le z$. The full shell has fair
$l$-bit parity words, so a union bound and the
binomial upper tail cost $O(2^h e^{-c_2 l})$ sites
since $127/(128\theta)>1/2$. Weight each by
$O_{a,b}(2^{-h})$. There are $O(1+f)$ shells with
$l=f$ and at most one for each larger $l$. Summation
gives (13).

For the set (12) take $f=\lfloor c_3 K\rfloor$ with
$c_3>0$ sufficiently small. By (11) any nonimmediate
entry outside $S$ is rejected. Immediate starts have
probability $O_{a,b}(Y/X)$. This proves an ordinary
acceptance bound $O_{a,b,\delta}(e^{-c_4 K})$ with
absolute $c_4>0$. At delay zero, an integer report in
$[1,Y]$ is accepted only if it is itself high, so (12)
also gives the required cardinality.

## 6. The path in one class

Fix a class in the chosen grid neighborhood. Discard
$x<Xe^{-K}$ at cost $O_{a,b}(e^{-K}+Q/X)$. On the
remaining sample $\log x=\log X+O_b(1+K)$. We show
that, except on a further set of probability
$O_{a,b,\delta}(e^{-c_5 K})$, up to date $t_0+d$
$$
  \max_s |J_s(x)-s/2|\ll_\delta\sqrt{NK},\qquad
              E_s(x)\le2^{O_\delta(\sqrt{NK})} .               \tag{14}
$$
Here and below the positive constants in exponents
of $K$ can be absolute. We estimate failures under
the full sampling law before intersecting with the
lower cutoff.

On a fair $d$-bit base $V$ consider every start
$$
             3^i V+B,\qquad 0\le i\le u,\quad |B|\le2^u
$$
with integral parameters and $u=O_\delta(\sqrt{NK})$.
Choose $u\ge1$. At each date keep one copy of each
distinct affine expression relative to $V$. Equal
expressions have identical future increments. Section 2
of the proof of [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] gives a deterministic
$s_0=O(u+1)$ after which the expected number at
$s_0+s$ is $O(1+u/\sqrt s)$ for $s\ge1$ in range.
Its smallness requirement on $u/d$ holds as $u=o(d)$.

Charge the first $s_0+1$ steps deterministically. For
$s=1,2,4,\ldots$ from date $s_0+s$ through $s_0+2s$,
truncating at $d$, require all the representatives
present at block start to have maximal centered count
increment in absolute value at most
$$
                   D\sqrt{s(K+\log(2+d/s))}.
$$
Given the prefix each continuation separately has
fair parities. The maximal binomial tail gives failure
at most $2\exp(-cD^2(K+\log(2+d/s)))$ per representative,
for example by the exponential martingale inequality.
Multiply by the expected count and sum in $s$. Since
$u/\sqrt s\ll_\delta\sqrt{K d/s}$, a large absolute
$D$ gives total $O_\delta(e^{-c_5 K})$ after reducing
$c_5$. The thresholds sum to $O_\delta(\sqrt{NK})$
by the convergent series $\sum_{h\ge0}2^{-h/2}\sqrt{1+h}$.
Thus the entire family has the count bound for its
increments, even if a member is selected using later bits.

Apply this estimate over successive blocks of length
$d$ through $t_0+d$, truncating the last. The initial
block uses fair low bits of $x$ up to the odd-stride
error. At each later block start $r$ the count bound
through $r$ gives the correction bound there by summing
suffix multipliers. In fact a suffix of length $i$ has
log multiplier $-\gamma i+O_\delta(\sqrt{NK})$.
Choose a deterministic integer $G=O_\delta(\sqrt{NK})$
large enough, hence at most $N^{2/3}$. Then
$$
  T^r x=3^{J_r-r/2+G} V_r+B
$$
is in the family at (9) with suitably enlarged $u$.
The nonnegative exponent is $O_\delta(\sqrt{NK})$
and the integer $B$ is at most $E_r$ plus three
to that exponent. Transfer the event of any family
failure by (9). The constants increase only a bounded
number of times depending on $\delta$, and all block
starts are within the tested range. This proves (14).

The main term $3^{J_s}2^{-s}x$ has log
$\log X-\gamma s+O_{b,\delta}(\sqrt{NK})$, uniformly
through $t_0+d$. It is exponentially large in $N$ even
at the lower bound there, since $\log Y\ge\delta N$
and $a_N=o(d)$. The correction does not change this
estimate. In particular the log height at $t_0+d$
is $\log Y-\gamma d+o(d)$, so entry has occurred
by then. For its first date $t$, site $y$, and $J=J_t(x)$
we obtain
$$
 \begin{aligned}
 t&=\log(X/Y)/\gamma+O_{b,\delta}(\sqrt{NK}),\\
 J&=t/2+O_\delta(\sqrt{NK}),\qquad Y/2<y\le Y,\\
 \log(Q3^J2^{-t})&=-w+O_b(1+K),\qquad w=\log(X/(QY)).
 \end{aligned}                                                 \tag{15}
$$
Here $x>Y$ by the lower cutoff. The last line follows
from $y-E_t\asymp Y$ and the range of $x/X$. Thus at
each retained date there are $O_b(1+K)$ counts. Take
as options all integer pairs $(t,J)$ meeting the
numerical bounds in (15), with fixed sufficiently large
constants. Their number is $O_{b,\delta}((1+K)\sqrt{NK})$.
This bound is uniform in $w$ and does not sum over it.

## 7. The last fair base

Use even $r$ nearest $N/\gamma-3d/4$, $k_0=\lfloor d/4\rfloor$,
and fix $G$ as in Section 6 for the retained paths.
Put $A_*=r/2-G$ and $V=V_r$. At $r$ form the family
of Section 6 for this base. At $r+k_0$ its distinct
affine expressions have the form
$$
                3^{K_0-A_*}2^{-k_0}V+w_0.                      \tag{16}
$$
Here $K_0$ equals $A_*$ plus the incoming exponent
and the count in these $k_0$ steps. Keep only
$$
   |K_0-(r+k_0)/2|\ll_\delta\sqrt{NK},\qquad
              |w_0|\le2^{O_\delta(\sqrt{NK})}.
$$
The true expression has $K_0=J_{r+k_0}(x)$ and offset
$E_{r+k_0}$ plus $3^{K_0-A_*}2^{-k_0}$ times the
fraction dropped in (9). Thus fixed sufficiently large
constants retain it on (14). The list depends only
on the low $k_0$ bits. Its expected size on a fair
base is $O_\delta(1+\sqrt K)$ by the representative
estimate with $s=k_0-s_0\asymp d$.

For any option put $s=t-r-k_0\sim d/2$. Since
$|w|\le M/100$ and $\sqrt{NK}=o(M)$, (15) implies
$t\le t_+$ and $J\ge J_-$. Hence
$$
            A=3^{J-J_-}2^{t_+-t}
              =Q3^J2^{-t}/\Delta
$$
is a positive integer at most $2^{3M}$, by the last
line of (15). For each selected length put
$$
 \lambda=3^{J-m-A_*}2^{-(t-L-r)},\qquad
             Z_L^*=\lfloor\lambda V\rfloor\bmod2^H .
$$
Indeed $J-m-A_*=(t-L-r)/2+
O_\delta(\sqrt{NK}+L^{3/5})>0$, and
$\log\lambda=-\gamma(t-L-r)+o(N)$ is negative of
order $N$. Thus the numerator is odd and the fraction
of $\lambda V$ on a fair base is uniform on the grid
of denominator $2^{t-L-r}$. Exclude
$\|\lambda V\|\le2^{-4M}$ for any option and length.
The union costs $O(e^{-cM})$ since $t-L-r\asymp d$
and there are only polynomially many tests. These
conditions and the words use at most $t-L-r+H\le d$
bits.

To compare with an actual retained report, write
$\rho=3^{A_*}2^{-r}x-V\in[0,1)$. At its true option
$$
 \begin{aligned}
  \lfloor y/\Delta\rfloor
     &=An+h,\qquad h=\lfloor A\psi+E_t/\Delta\rfloor,\\
  D_L A(n+\psi)&=\lambda(V+\rho).
 \end{aligned}
$$
We have $0\le h\le2^{4M}$ by (14). The difference
$D_L(h-A\psi)$ between $F_L(y)$ and the second line
has distance to $2^H\mathbb Z$ at most
$$
           2^{-10M}(h+A)+2^H A\|k\psi\|\le 2^{-5M}
$$
by (5),(6). The extra $\lambda\rho$ is exponentially
small in $N$. Together with (11) these errors are
less than the boundary margin $2^{-4M}$. In particular
for the rescaled delayed report $z$ we have
$$
                              Z_L(z)=Z_L^*.                    \tag{17}
$$
No error probability depending on the size of a grid
or on the law of the perturbations has been introduced.

## 8. An exponential moment at a specified count

Work on the fair $d$-bit base, conditional on the first
$k_0$ bits. Fix one retained expression (16) and one
option. The continuation for $s$ steps is fair by
odd slope. The adjusted count $k'$ at any cut is $K_0$
plus the count since (16). Take the selected lengths
in decreasing order, and write $L'$ for the length
after $L$, using $L'=0$ at the end. Define the state
at date $t-L$ by
$$
                    D(L)=L/2-J+k' .
$$
The target is $D(0)=0$. Given a prefix with $D(L)=u$,
the unweighted probability of $D(L')=v'$ is
$$
       P_L(u,v')=p_{L-L'}((L-L')/2+v'-u).                      \tag{18}
$$
Only $v'=0$ is needed at the end.

### The observable in one transition

Stop counting a path in the exponential moment if
its correction accumulated **since** (16) exceeds
$N^6$ at a cut. The unconditional probability of any
such failure for this continuation is $O(N^{-4})$.
In fact at $i$ steps the expected new correction is
$i/4$, since the next fair parity multiplies it by
$1/2$ or $3/2$ and adds zero or $1/2$ respectively.
Sum the first-moment bounds over $O(N)$ dates.

At a surviving prefix through date $t-L$ with
$|u|\le C\sqrt L$ put $i=i_0+u=m-J+k'$. Write
$Z=\lfloor\lambda V\rfloor$ as a full integer. Given
the low $t-L-r$ bits of $V$, it is affine of odd slope
$3^{J-m-A_*}$ in the remaining quotient, so its low
$H$ bits are fresh and fair. Expanding (16) shows the
current site is exactly $3^i Z+B'$ with
$$
       B'=3^i\{\lambda V\}+
          3^{k'-K_0}2^{-(s-L)}w_0+E^{\rm new}_{s-L}.
$$
This intercept is fixed by the prefix and integral
as the difference of the two integer sites.
The multiplier of $w_0$ has log
$-\gamma(s-L)+O_\delta(\sqrt{NK}+\sqrt L)$, using
(15) and the retained $K_0$. Its contribution is
negligible. Thus $|B'|\le3^i+1+N^6$. Apply [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]](b1)
to the two equal-slope rows, starting with the lower
one. Its low $H$ bits are fair. The chance that their
counts over these $H$ steps differ is at most
$$
           O\left(\sqrt{(1+\log(2+3^i+N^6))/H}\right)=o(1)
$$
uniformly, since $i=O(L^{3/5})$ and $\log N=o(L)$.
For zero offset the counts already agree.

After these $H$ steps there remain $b_L-L'\gg L$
fresh steps in this transition. A specified count in
them has probability $O(1/\sqrt L)$. Therefore replacing
the actual $H$-step count by $J_H(3^{i_0+u} Z)$ gives
$$
 \mathbb E[A_L(Z_L^*)\mathbf1_{D(L')=v'}\mid\text{prefix}]
       \ge B_L(u,v')-\epsilon_N/\sqrt L,\quad
                   \epsilon_N\to0,                            \tag{19}
$$
where the following expectation is over a fresh fair
$H$-bit word $Z$,
$$
 B_L(u,v')=\mathbb E\left[
 A_L(Z)\,p_{b_L-L'}\big((L-L')/2+v'-u-J_H(3^{i_0+u}Z)\big)
                         \right].
$$
The error in (19) is uniform because $A_L$ is bounded
and the binomial maximum applies also on a mismatch.
Convolution gives $0\le B_L(u,v')\le B_0 P_L(u,v')$
on these central rows, by marginal fairness of the
row count. No future correction tests have been
applied in (19). Set $B_L(u,v')=0$ off the central
rows, where we need no auxiliary count.

For small fixed $\tau>0$ let $\tau'=\tau(1-B_0\tau/2)$.
On $[0,B_0]$, $e^{-\tau x}\le1-\tau'x$. An upper
bound for the transition weighted by
$\exp(-\tau A_L(Z_L^*))$, discarding failures at the
current cut, is therefore
$$
 Q_L(u,v')=P_L(u,v')-\tau'\mathbf1_{|u|\le C\sqrt L}
                  \big(B_L(u,v')-\epsilon_N/\sqrt L\big)_+ .   \tag{20}
$$
Use no subtraction off the indicated rows. This bound
is nonnegative since $\tau'B_0\le1$. Future discards
only decrease nonnegative contributions.

### Summing down a column

On summing over the central rows,
$$
 \sum_{|u|\le C\sqrt L} B_L(u,v')
       \ge \nu_L-C_1(|v'|+\sqrt{L'})/\sqrt L.                  \tag{21}
$$
At $L'=v'=0$ this is equality. For each fixed $Z$,
summing the binomial factor defining $B_L$ gives
exactly $A_L(Z)$ by (2). In general
replace the shift $v'-L'/2$ in the binomial argument
by $-W$ with $W$ a fresh binomial of length $L'$.
Averaging restores the terminal sum $\nu_L$ exactly
by convolution. The first differences of $p_{b_L-L'}$
are uniformly $O(1/L)$, for instance by bounding their
Fourier integral by a constant times
$\int_0^\pi t e^{-cLt^2}\,dt$. Since
$\mathbb E|W-L'/2|\le\sqrt{L'}/2$, summing over
$O_C(\sqrt L)$ rows proves (21). Here $C_1$ is absolute
once $C$ is fixed and works for every $R\ge100$.

Put $V_L(u)=1+\tau\eta u^2/L$, $V_0(0)=1$.
For all large $N$ we claim
$$
 \sum_{u\in\mathbb Z} V_L(u)Q_L(u,v')
              \le (1-\tau(1+4\eta))V_{L'}(v').                \tag{22}
$$
Indeed the column of (18) is a probability law in
$u$ of mean $v'$ and variance $(L-L')/4$. In the
subtraction use $V_L\ge1$ and (21). With
$z=|v'|/\sqrt{L'}$ for $L'>0$ and $z=0$ at the end,
the left side is bounded by
$$
 1+\tau\eta(1/4+z^2/R_0)
   -\tau'(1+8\eta-O_C(\epsilon_N))
   +C_1\tau(1+z)/\sqrt{R_0}.
$$
Choose $\tau$ so small that the subtracted term is
at least $\tau(1+6\eta)$ for large $N$, and
$1-\tau(1+4\eta)\ge1/2$. Take $R$ large enough that
$C_1(1+z)/\sqrt{R_0}\le\eta(1+z^2/4)$ for all $z\ge0$.
The constant term is then at most $1-\tau(1+4\eta)$
and the quadratic coefficient at most $\tau\eta/2$.
This proves (22), including the terminal column.

Before the longest block the probability of any state
$u$ is $O_\delta(1/\sqrt N)$ by the binomial maximum
in $s-L\asymp_\delta N$ steps. Bound this by the same
multiple of $V_L(u)$. At every cut, earlier weights
are known from the prefix since successive word blocks
are disjoint and ordered. Sum the incoming weights at
each state and apply (20) separately to each prefix.
Induction by (22) gives
$$
 \mathbb E\left[
   e^{-\tau\sum_L A_L(Z_L^*)}
   \mathbf1_{D(0)=0}\mathbf1_{\text{all cuts survive}}
            \right]\ll_\delta N^{-1/2}(1-\tau(1+4\eta))^K .
$$
Each column has finite support. No Markov assumption
about the reported words is needed. Markov's inequality
applied at $e^{-\tau(1+2\eta)K}$, followed by adding
the unweighted correction failure bound, gives
$$
 \Pr\left(D(0)=0,\ \sum_L A_L(Z_L^*)\le(1+2\eta)K\right)
       \ll_\delta N^{-1/2}e^{-2\tau\eta K}+N^{-4}.              \tag{23}
$$
This estimate never divides by the probability of a
specified total count.

## 9. Transfer and conclusion

Given the first $k_0$ bits, take the union of the
events in (23) over the list and all options. Integrate
over those bits. By the list size in expectation and
the number of options in (15) the cost is
$$
          O_{a,b,\delta}(K^2 e^{-2\tau\eta K}+K^2 N^{-3}).
$$
Transfer this single event and the boundary exclusions
of Section 7 to the actual base by (9). They depend
only on the first $d$ bits, since $t-r\le d$ for every
option. On the retained true paths there is a matching
expression, date, and count. By (17) failure to accept
therefore forces one of the events just bounded. The
transfer is made before selecting a path by first entry.

Adding the errors in Section 6 gives rejection
$O_{a,b,\delta}(e^{-c_6 K})$ with $c_6>0$ absolute,
since $K=O(\ln N)$. By (4) and Section 5 this proves
(1) for a sufficiently small absolute $\kappa>0$.
The good paths in a class pass the same test for every
permitted error. Conditioning on the class and averaging
thus proves the mixture bound, even if the error law
depends on the path. Total variation is at least the
difference of the acceptance probabilities.

For the union of tests, every qualifying class belongs
to at least one grid whose test suffices. Only ordinary
acceptance incurs the factor $P$. The overlap is also
at most one. If $P=o(\ln U/\ln\ln U)$ then
$\ln P=o(\ln U/P)$, giving $P E=O(\sqrt E)$. The choice
$P=\lfloor\ln U/\sqrt{\ln\ln U}\rfloor$ is admissible
and gives $P E\to\infty$ for every fixed $\kappa>0$.
This limits the union estimate alone.
