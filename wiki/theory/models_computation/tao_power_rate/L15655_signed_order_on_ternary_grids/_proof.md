---
name: theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_proof
desc: |
  Estimate the last cost in a budget of inverse gaps. A
  character sum controls long lists, and a two-gap count
  gives a local estimate for short lists. Apply the atom
  signs to the recursion for the cumulative sums.
tags: []
sources: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_proof

***

For [[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_index|L15655]]
we first express the mass at each atom by inverse lists.
We prove the exact-cost estimate (2) before applying it to
the signed order (1). All logarithms are natural. Constants
in bounds can change from line to line.

## 1. Inverse gaps and the two kinds of start

Write $T(2u)=u$ and $T(2u+1)=3u+2$. Let $J_p(x)$ count
odd departures in $p$ steps. Every
$r_p(x)=T^p(x)/3^{J_p(x)}$ with $1\le x\le2^p$ lies in
$(0,1]$. Indeed, $x$ and $x-2^p$ have identical parities
through their first $p$ departures. After $k\le p$ steps
the difference is $2^{p-k}3^{J_k(x)}$, by induction.
The map preserves nonpositive integers. Also $r_p(x)\ge
x/2^p$ by the two branches. After any odd departure the
output is $2\bmod 3$, and subsequent halvings preserve
coprimality to three. Thus the displayed fraction is reduced.
The only atom with $J_p=0$ is $1$, from $x=2^p$.

Call an integer prime to three a unit. Undoing an odd
departure and the following halvings at a positive target
$n$ uses a positive gap $a$ and gives the odd site
$$
                        n'=(2^a n-1)/3 .
$$
Require integrality, and require a unit output if more
gaps remain. Then $n'$ is positive. At an arbitrary positive
unit $n$, let $B_{p,j}(n)$ count admissible lists of $j$
gaps with sum at most $p$, and $c_{p,j}(n)$ those of sum
exactly $p$. For $1\le n<3^j$ the lists counted by $B$
give precisely the starts at $r=n/3^j$. Double the last
site $p-\sum_i a_i$ times to supply the initial halvings.
The bound $r_p(x)\ge x/2^p$ places the start in range.
Conversely the parity record recovers the list uniquely.

The starts of odd parity are exactly those with no initial
halvings. Writing $s_p$ for the count of odd starts minus
the count of even starts at each atom gives
$$
 s_p(n/3^j)=2c_{p,j}(n)-B_{p,j}(n),\qquad s_p(1)=-1.
                                                               \tag{3}
$$
For any unit target and $j\ge1$,
$$
 B_{p,j}(n)\ge\binom{\lfloor p/4\rfloor}{j},\qquad
 c_{p,j}(n)\le\binom{p-1}{j-1}.                                \tag{4}
$$
The second bound counts all compositions. For the first,
list the allowed gaps in increasing order. Before the last
gap two classes of the same parity modulo six are allowed,
since $2^a n$ must be $4$ or $7\bmod9$. At the last gap
one parity is allowed. The gap of rank $v$ starting at
rank one is at most $4v$. Use all positive rank vectors
of sum at most $\lfloor p/4\rfloor$.

## 2. Weighted inverse lists

For $z=s+it$, $s>0$, write $x=e^{-z}$ and put
$$
 L_z f(n)=\sum_{a\ge1\,:\,n'\ {\rm integral\ unit}}x^a f(n'),
 \qquad \lambda(z)=\frac{1}{3(e^z-1)},\qquad
 T_z=L_z/\lambda(z).
$$
The operator $T_z$ acts on functions of unit residues.
A function of depth $d$ depends only on the residue modulo
$3^d$. Use the uniform mean $\langle f\rangle$ on units
and the supremum norm. For the unrestricted last gap set
$$
 g_0(z,n)=\frac{\sum_{a\ge1\,:\,n'\ {\rm integral}}x^a}
                    {(3/2)\lambda(z)},\qquad g_i=T_z^i g_0 .
$$
The two values of $g_0$ are $2/(1+x)$ and $2x/(1+x)$,
so it has mean one. With $G_0=1$,
$$
 G_j(n,z)=\sum_{p\ge0}c_{p,j}(n)x^p
             =\tfrac32\lambda(z)^j g_{j-1}(z,n)
                   \qquad(j\ge1).                             \tag{5}
$$

For $d\ge1$, $T_z$ takes depth $d$ to depth at most
$d+1$ and preserves the mean. For fixed $a$, each unit
output modulo $3^d$ specifies one input unit modulo
$3^{d+1}$, giving the factor $1/3$ before normalization.
Also
$$
 \|T_z f-\langle f\rangle\|_\infty
      \le C3^d |z|\,\|f\|_\infty
                \qquad(3^d|z|\le c).                          \tag{6}
$$
Indeed two generates the units modulo $3^{d+1}$. Its
order is even, and $v_3(4^{3^i}-1)=i+1$ by cubing.
In a period $M=2\cdot3^d$ each unit output occurs once.
The period weights $3(e^z-1)e^{-az}/(1-e^{-Mz})$,
$1\le a\le M$, are $3/M+O(|z|)$ and analytic at zero.
This gives (6). For every fixed $i\ge0$,
$$
                   g_{i+1}-g_i=O_i(|z|^{i+1}).                \tag{7}
$$
In fact $g_0=1+O(|z|)$ and $g_1=1+O(|z|)$ by (6).
Each subsequent difference is the image of a mean-zero
difference under $T_z$, gaining one power by (6).

## 3. A real estimate at growing depth

Here $z=s$ is real and small. Write $R=\ln(1/s)$. For
an absolute $C_1$ define
$$
            E(s)=\exp\left(-\frac{(R-\ln R)^2}{\ln3}
                                   +C_1 R\right).
$$
We prove uniformly for $h\ge1$ and all unit inputs that
$$
 e^{-C(1+hE(s))}\lambda(s)^h
      \le L_s^h1(n),\ G_h(n,s)
      \le e^{C(1+hE(s))}\lambda(s)^h .                        \tag{8}
$$

Extend $G_d$ by zero on nonunits for $d\ge1$ and take
$G_0=1$ everywhere. Put
$$
 \Delta_d=G_d/\lambda(s)^d-G_{d-1}/\lambda(s)^{d-1}.
$$
Its sum on the three lifts of any residue modulo $3^{d-1}$
vanishes. For $d=1$ each gap is allowed at one residue.
For the induction apply the normalized transfer requiring
only integrality. At each admissible gap the three lifts
of $n$ give the three lifts of $n'$. This transfer takes
$\Delta_d$ to $\Delta_{d+1}$, since it also takes each
normalized $G_i$ to the next one. For $d\ge2$ the difference
vanishes on nonunits, so on units $\Delta_{d+1}=T_s\Delta_d$.

Write $\|f\|_{\mathcal A}$ for the sum of the absolute
values of the Fourier coefficients on the unit group with
uniform probability. It dominates $\|f\|_\infty$. For
$d\ge2$ only primitive characters occur in $\Delta_d$,
since the sums over lifts vanish. These are the characters
that do not factor through the preceding depth.

Let $\chi,\psi$ be primitive characters at depths $d,d+1$
respectively, $d\ge2$. Substituting $n=2^{-a}(1+3u)$ at
gap $a$ gives
$$
 \widehat{T_s f}(\psi)
     =\frac{e^s-1}{e^s/\psi(2)-1}
        \mathbb E_{u} f(u)\overline{\psi(1+3u)},
$$
where $u$ is uniform on units modulo $3^d$. We have
$$
 \left|\mathbb E_u\chi(u)\overline{\psi(1+3u)}\right|^2
                        =\frac{3}{2\varphi(3^d)}.             \tag{9}
$$
Expand the square at $tu,u$ with $t,u$ independent and
uniform. For fixed $t$ the inner average, after extracting
$\chi(t)$, is $\mathbb E_v\overline{\psi(1+3(t-1)v)}$.
Here $v=u/(1+3u)$ permutes the units modulo $3^d$. At
$t=1$ this average is one. For $v_3(t-1)=d-1$ the argument
runs uniformly over the two nonidentity elements of the
last order-three subgroup, giving $-1/2$. Otherwise it
runs uniformly over the difference of the subgroups
$1+3^b\mathbb Z$ and $1+3^{b+1}\mathbb Z$ modulo $3^{d+1}$,
$b=1+v_3(t-1)<d$. Both character sums vanish. The two
values of $\chi(t)$ in the middle case sum to $-1$.
This proves (9).

The values $\psi(2)$ are among the nonidentity $M$-th
roots of unity, $M=2\cdot3^d$, without repetition.
At circular distance $2\pi k/M$ from one the absolute
multiplier in the Fourier formula is $O(s M/k)$.
Summing and using (9) gives
$$
 \|\Delta_{d+1}\|_{\mathcal A}\le
       C s d\,3^{d/2}\|\Delta_d\|_{\mathcal A}.               \tag{10}
$$
Choose
$q=\lfloor 2(R-\ln R)/\ln3\rfloor-C_0$
with $C_0$ a sufficiently large fixed integer. Every
factor on the right for $2\le d<q$ is at most $1/2$.
The initial norm is $O(s)$ by (5), (7), and fixed
dimension. The log of the product is at most
$$
          (q-2)(-R+\ln R)+q(q-1)\ln3/4+O(q).
$$
Thus $\|\Delta_q\|_\infty\le E(s)$ with $C_1$ large enough.
Summing the successive bounds for $\Delta_d$ gives
$g_{q-2}=1+O(s)$ by (5). Also
$T_sg_{q-2}-g_{q-2}=(2/3)\Delta_q$. Hence $T_sg_{q-2}$
lies between $(1\pm2E(s))g_{q-2}$ pointwise. Positivity
allows this comparison to be iterated. Both $1$ and $g_0$
are bounded above and below by fixed positive multiples of
$g_{q-2}$, proving (8).

## 4. A local estimate at polynomial length

Fix an integer $A\ge1$ and set $D=4A+8$. Put $r=p/j$.
We first prove (2) for large $r$ and $2\le j\le r^D$.
Take a fixed even integer $K\ge4A+6D+20$.

We use a count for two gaps $a,b$ with sum $u$. For a
prescribed unit output $v$ modulo $3^d$, $d\ge1$, the
necessary and sufficient condition is
$$
                    2^b\equiv 2^u n-3-9v\pmod{3^{d+2}}.      \tag{11}
$$
Reduction modulo three gives $2^a n\equiv1$. Dividing
the resulting equation by three gives $2^b n'\equiv
1+3v\bmod 3^{d+1}$, so the first output is a unit and the
second is as prescribed. The right side of (11) is a unit.
There is exactly one class for $b$ modulo $M=2\cdot3^{d+1}$,
giving $(u-1)/M+O(1)$ choices in $1\le b<u$.

For $2\le j\le K$ use ranks starting at zero. Before
the final gap the gap at rank $v$ is $3v+O(1)$, and at
the final gap it is $2v+O(1)$. Thus
$$
 B_{p,j}(n)=\frac{p^j}{2\cdot3^{j-1}j!}(1+O_K(1/p)).
$$
For $c$ fix the first $j-2$ ranks and let $u$ be the
remaining cost. With the current target in place of $n$,
the last pair needs just $2^b\equiv 2^u n-3\bmod9$,
as the final output is unrestricted. One class modulo six
works. Its rank $v$ has $b=6v+O(1)$, and we need $b<u$.
Consequently
$$
 c_{p,j}(n)=\frac{p^{j-1}}{6\cdot3^{j-2}(j-1)!}(1+O_K(1/p)).
$$
For each formula put a box of side lengths the indicated
rank coefficients at each vector of ranks multiplied
coordinatewise by those coefficients. The disjoint
half-open boxes for feasible vectors lie between the
positive simplices of radii $p-O(K)$ and $p+O(K)$.
The inner simplex ensures $u\ge2$ in the second formula.
Taking volumes proves both estimates, hence (2) here.

Now let $K+1\le j\le r^D$, $s=-\ln(1-1/r)$,
$z=s+it$, $|t|\le\pi$. Put
$$
 P_z=L_z/\lambda(s),\qquad \rho=\lambda(z)/\lambda(s),\qquad
 H_j=G_j(n,z)/((3/2)\lambda(s)^j).
$$
The norms of $P_z^i$ for $i\le j$ are bounded by an
absolute constant. Indeed their absolute values on functions
of norm at most one are bounded by $T_s^i1$, and
$jE(s)=o(1)$ in (8). For depth $d\ge1$, (11) gives
$$
       P_z^2 f=\rho^2\langle f\rangle+
                   O(3^d s\|f\|_\infty).                      \tag{12}
$$
There are $M/9$ possible outputs. Sum the count in (11)
against $e^{-uz}f(v)$ and divide by $\lambda(s)^2$.
Use $\sum_{u\ge2}(u-1)e^{-uz}=(e^z-1)^{-2}$ and
$\lambda(s)^{-2}\sum_{u\ge2}e^{-us}\ll s$.

Let $Q(y,n)=\sum_{\ell=0}^A\beta_\ell(n)y^\ell$ be the
Taylor polynomial of $g_K$ in $y=1-e^{-z}$ at zero.
It exists by the finite period formula, $\beta_0=1$,
and all coefficients are uniformly bounded with constants
depending only on $A$ and the chosen $K$. We claim
$$
 \int_{-\pi}^{\pi}|H_j-\rho^j Q(1-e^{-z},n)|\,dt
                               \ll_A s^{A+2}/\sqrt j .         \tag{13}
$$
For $|t|\le\sqrt{s}$ begin with $H_{K+1}=\rho^{K+1}g_K$
and apply $P_z$ another $j-K-1$ times. Since
$(P_z-\rho)g_K=\rho(g_{K+1}-g_K)$, telescoping and (7)
give $H_j=\rho^j g_K+O_K(j s^{(K+1)/2})$. This error
suffices in (13) even without a saving from the interval
length, by the choices of $K,D$. The Taylor error integrates
to the required bound since
$$
 |\rho|\le(1+c(t/s)^2)^{-1/2},\qquad
 \int_{-\pi}^{\pi}|\rho|^j |z|^{A+1}\,dt
                             \ll_A s^{A+2}/\sqrt j .
$$
The first inequality follows by squaring $|e^{s+it}-1|$.
For the second scale $t$ by $s$, use Gaussian decay on
$|t|/s\le1$, and bound half the power by exponential decay
in $j$ on the complement, leaving an integrable tail.

For $\sqrt{s}<|t|\le\pi$ we have $|\rho|\ll\sqrt s$.
The function $H_1$ is bounded by its real counterpart
in absolute value. Apply (12) in $K/2$ pairs, each time
at depth at most $K+1$, gaining $O_K(s)$ in norm per
pair. Bound all remaining powers by (8). This gives
$H_j=O_K(s^{K/2})$ here, and the model term has the same
bound since $j\ge K+1$. This completes (13).

Extract coefficients at $p$ from $G_j$ and $G_j/(1-x)$,
using the model $(3/2)3^{-j}x^j(1-x)^{-j}Q(1-x,n)$ for
$G_j$. With falling factorials $(b)_\ell$ this gives
$$
 \begin{aligned}
 \frac{c_{p,j}(n)}{(3/2)3^{-j}\binom{p-1}{j-1}}
   &=\sum_{\ell=0}^A\beta_\ell(n)
       \frac{(j-1)_\ell}{(p-1)_\ell}+O_A(r^{-A-1}),\\
 \frac{B_{p,j}(n)}{(3/2)3^{-j}\binom{p}{j}}
   &=\sum_{\ell=0}^A\beta_\ell(n)
       \frac{(j)_\ell}{(p)_\ell}+O_A(r^{-A-1}).
 \end{aligned}                                                \tag{14}
$$
Indeed multiplying the second prefactor by
$e^{-sp}/((3/2)\lambda(s)^j)$ gives the probability of
$j$ successes in $p$ trials of probability $j/p$.
This is comparable to $1/\sqrt j$ by Stirling's formula.
The first scaled prefactor is $j/p$ times the second,
and $|1-x|^{-1}\le r$ on the circle. Thus (13) gives
both stated errors. Each sum is $1+O_A(1/r)$, and their
difference is $O_A(1/p)$ by comparing factors in each
ratio. Division proves (2) for $j\le r^D$.

## 5. Reduction to a short suffix

Suppose $j>r^D$ and $r\ge C_A f(j)$ as in the statement.
Write
$$
 V=\ln r,\qquad H=\frac{(V-\ln V)^2}{2\ln3},\qquad
 w=\exp(-H+C_2 V).
$$
First choose $C_2$ large enough in terms of (8), then
increase $C_A$. This gives
$$
       \sup_{0<s\le20/r} E(s)=o(w^2),\qquad
       (1+\ln j)w\le r^{-A-2}.                                \tag{15}
$$
For the first bound $R\ge V-\ln20$. For the second let
$W=\ln\ln(e^e j)$. We have
$V\ge V_0=\sqrt{2\ln3\,W}+\tfrac12\ln W+\ln C_A$.
At $V_0$ the difference $V-\ln V-\sqrt{2\ln3\,W}$ is at
least $\ln C_A-\ln(C+\ln C_A)$ since $W\ge1$.
The difference increases thereafter. Since $V-\ln V\ge
V/2$, increasing $C_A$ gives $H-W\ge(C_2+A+2)V$.
Use $1+\ln j\le e^W$.

Consider $h\le j$ gaps at a unit target with integer
budget $P$ and mean $a=P/h$. For $a\in[r/3,3r]$ put
$$
 s_a=-\ln(1-1/a),\quad
 \Phi(a)=a s_a+\ln\lambda(s_a).
$$
We have $(\ln\lambda)'(s_a)=-a$, $\Phi'(a)=s_a$, and
$\Phi''(a)=-1/(a(a-1))$. For $h\ge2$ let
$l=\lceil h/2\rceil$ and $k=h-l$. In the weighted sum
$L_s^l1$ at $s=s_a$ write $U$ for the cost of the first
$l$ gaps. This sum requires a unit at the cut. For
$0<\eta<1/4$ the mass with $|U-la|>\eta la$ is at most
$$
          2\lambda(s)^l\exp(C+o(l w^2)-c l\eta^2).            \tag{16}
$$
For the upper tail multiply the sum at $s-b$ by
$e^{-b(1+\eta)la}$, and for the lower tail multiply
the sum at $s+b$ by $e^{b(1-\eta)la}$. Use (8), (15)
and $b=c_0s\eta$ with $c_0$ small. The linear terms
from $\ln\lambda$ leave $-b\eta la$, with $sa\ge1$.
The Taylor error is $O(lb^2/s^2)$ since the second
derivative is $O(s^{-2})$ on this interval.

### A lower bound with a changing mean

For $a\in[r/2,2r]$ we claim
$$
         B_{P,h}(n)\ge
          \exp(h\Phi(a)-C(1+h w^2+\sqrt h)).                  \tag{17}
$$
Set $\eta_h=w+h^{-1/4}$. Starting at this node, whenever
$h>h_0$ keep the prefixes with $|U-la|\le\eta_h la$
and a unit after $l$ gaps. Continue at their targets with
$k$ gaps, budget $P-U$, and new mean $a'=(P-U)/k$.
Here $h_0$ is a sufficiently large absolute constant.
The relative change in mean is at most $2\eta_h$.
The sum of these bounds along a path is
$O((1+\ln j)w+h_0^{-1/4})$ by halving. Thus the means
stay in $[r/3,3r]$ by (15), for $h_0$ and $r$ large.
In particular all the retained prefixes leave positive
budget. At each split (8) and (16) give retained weight
at least
$$
                  \lambda(s)^l\exp(-C(1+l w^2)).
$$
Indeed $l\eta_h^2\gg\sqrt h+h w^2$, so the discarded
weight is at most half of the lower bound in (8) by
(15) and large $h_0$.

Taylor's formula at that split gives
$$
        k\Phi(a')\ge k\Phi(a)+s(la-U)-C h\eta_h^2 .
$$
If each suffix count is bounded below by
$\exp(k\Phi(a')-\mathrm{error})$, summing over prefixes
now gives at least $\exp(h\Phi(a)-C(h w^2+\sqrt h)
-\max\mathrm{error})$. In fact the sum of $e^{-sU}$
is precisely the retained weight. At a terminal node
$h\le h_0$, (4) gives $B_{P,h}\ge(a/8)^h$ for large
$r$, while $\Phi(a)=\ln a+O(1)$. The loss there is
bounded in the exponent. Summing the errors over a path
of halving lengths proves (17).

### Exact cost under the uniform law

At a node with $a\in[r/2,2r]$ and $h>r^D/2$, sample
uniformly from the lists counted by $B_{P,h}(n)$. There
is an absolute constant $M$ such that
$$
      \Pr(|U-la|>M\eta_h la)
                \le\exp(-c(h w^2+\sqrt h)).                   \tag{18}
$$
Use (16) with $\eta=M\eta_h$, which is below $1/4$
for sufficiently large $r$. The remaining weighted mass
at any unit is $G_k$ and is at most
$\lambda(s)^k\exp(C(1+k w^2))$ by (8), (15).
For lists of cost at most $P$, removing the weight costs
at most $e^{sP}$. Divide by (17). A sufficiently large
fixed $M$ absorbs the losses into the term $-c l\eta^2$
of (16).

Conditionally on the prefix, the suffix is uniform among
the lists for its new target and budget. Exact cost for
the whole list is equivalent to exact remaining cost.
Starting at $j$, continue until $h\le r^D/2$, declaring
failure at the first exception in (18). Up to failure
the cumulative relative change in mean is bounded by
$$
         O((1+\ln j)w+r^{-D/4})=O_A(r^{-A-2}).
$$
Thus all uses of (18) are in its range. The total failure
probability is bounded by $\sum_{h>r^D/2}e^{-c\sqrt h}$,
smaller than $r^{-A-2}$ for large $r$. On success the
terminal length satisfies $r^D/4-1\le h\le r^D/2$.
Its mean $a=r(1+O_A(r^{-A-2}))$ satisfies $h\le a^D$.
Section 4 therefore gives conditional probability
$r^{-1}(1+O_A(r^{-A}))$ of exact remaining cost.
Averaging, with the failure probability as an absolute
error, completes (2).

## 6. From atom signs to the whole grid

By (2) with $A=1$ and the elementary parity count at
$j=1$, there is an absolute $C_3$ such that
$$
 c_{q,j}(n)\le\tfrac14 B_{q,j}(n)
                  \qquad(q\ge C_3 j f(j),\ j\ge1).            \tag{19}
$$
For $j=1$ there are at least $\lfloor q/2\rfloor$
allowed gaps and at most one of cost $q$.

To compute the cumulative sum at the next date, lift each
start $x$ to $x+b2^q$ for $b=0,1$. Both have the same
initial parity when $q\ge1$. At the atom $r=u/N$ in
lowest terms, the site at date $q$ for the lift is
$u+bN$. Its next normalized position is $(r+b)/2$ if
the site is even and $(r+b+1/(3N))/2$ if it is odd.
For $r<1$ the two lifts lie in their respective open
halves. For $r=1$ they are $2/3$ and $1$, of weight
$-1$ each. Thus for $0\le y<1$,
$$
 S_{q+1}((y+b)/2)=S_q(y)+b\,\mathbf1_{y<1/3}
    -\sum_{\substack{r=u/N<1,\ u+bN\ {\rm odd}\\
                     r\le y<r+1/(3N)}}s_q(r).                \tag{20}
$$
For $b=1$ the nonroot left children have total mass one,
offset by the left child of the root when $y\ge1/3$.
Also $s_1=\delta_{2/3}-\delta_1$ in measure notation,
so $S_1\ge0$.

Reduce $t=n/3^m\in(0,1)$ to lowest terms, decreasing
$m$ if needed. Iterate (20) backwards from $p$ to one.
At the step from $q+1$ to $q$ put $h=p-q$. Then
$y=\{2^h t\}$ and $b=\lfloor2^h t\rfloor\bmod 2$.
At each depth $j\ge1$ there is at most one correction
from the sum. It requires
$$
     U=\lfloor3^j2^h t\rfloor\ \text{odd and prime to three},
             \qquad \{3^j2^h t\}<1/3 .
$$
These conditions also suffice, taking the atom with
numerator $U\bmod3^j$ and giving it weight zero if absent.
For $j\ge m$ the integer is even. For $j=m-1$ the
fractional part is at least $1/3$. Hence if $m\le2$
we already have $S_p(t)\ge0$.

For $m\ge3$ set $J=m-2$. At $j=J$ the conditions hold
exactly when
$$
                    2^h n\bmod27\in\{10,19\}.                \tag{21}
$$
Indeed the remainder modulo nine must be below three
and odd, hence one. The quotient must be prime to three.
Both residues occur in every 18 consecutive $h$ by the
order of two modulo 27.

Take $C\ge100 C_3$ in (1), also large enough that
$p\ge1000m$. For $q\ge p/100$ all corrections are
nonnegative by (3), (19) and monotonicity of $f$.
Some $1\le h\le18$ gives a contribution at depth $J$
of at least $\tfrac12\binom{\lfloor(p-19)/4\rfloor}{J}$
by (4), (19), (21). The possible negative contributions
over $q<p/100$ have total absolute value at most
$$
 \sum_{j=1}^J\sum_{1\le q<p/100}\binom{q-1}{j-1}
 \le\sum_{j=1}^J\binom{\lfloor p/100\rfloor}{j}
 \le2\binom{\lfloor p/100\rfloor}{J}.
$$
Here $s_q\le c_{q,j}$ at depth $j$, and the terms
decrease by at least a factor two going backwards in
the last sum. Since $\lfloor(p-19)/4\rfloor\ge
20\lfloor p/100\rfloor$, the single positive term
dominates. This proves the ordinary sign.

Finally (19) excludes positive atoms of depth at most
$m$. At any finer depth $j$ a reduced atom at or below
$t$ lies strictly below it, so moving it right by
$3^{-j}$ still leaves it at or below $t$. Thus the
shift of positive mass after cancellation leaves the
sum unchanged. At zero and one both sums vanish because
every shifted atom stays in $(0,1]$ and the total mass
is zero. This proves (1).
