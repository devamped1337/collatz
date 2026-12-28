---
name: theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_proof
desc: |
  Group whole intervals by simultaneous approximation. Use
  complementary polynomial contacts at the contracting places,
  or the quadratic argument at equal weights. Apply the count
  to a lag difference, polynomial shifts and Fourier products.
tags: []
sources: []
created: 2026-12-26T07:55:53Z
updated: 2026-12-26T08:01:05Z
---

# theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|L15426]].
In the interpolation argument $q=1/\beta$, even when rational.
Only in the rational application will $q$ denote an integer denominator.

## 1. Heights

Work in $K=\mathbb Q(q)$. Use $\ell_v(z)=\ln|\sigma_v(z)|$
at each embedding, counting conjugate complex embeddings separately,
and $\ell_v(z)=-\operatorname{ord}_v(z)\ln\operatorname{Norm}(v)$
at prime ideals. Set $\ell_v(0)=-\infty$. The sum for nonzero $z$ is
zero by taking the norm of its principal fractional ideal. For lists,
including all coefficients of any polynomials specified jointly, put
$$
 h(A)=\sum_v\max(0,\max_{z\in A}\ell_v(z)),\qquad
 h_*(A)=\sum_v\max_{z\in A}\ell_v(z)
$$
with $h_*$ used on nonzero lists. The latter is invariant under
common scaling and equals $h$ when one entry is one.

We have $H=h(q)=h(\beta)=\ln M$. Indeed the positive finite logs
for $\beta$ sum to $\ln a$. To see this at a rational prime, factor
the primitive polynomial over an algebraic closure of the local
field. The coefficient maximum is one and is multiplicative
(scale to maximum one and reduce modulo the maximal ideal).
The factors thus give the inverse absolute value of $a$ as the
product of root maxima with one. The embeddings over each prime ideal
count its local degree, giving exactly the normalization above.
Inversion preserves height by the product formula. The contractions
$\ell_v(q)<0$ consequently have total weight $H$ when each is assigned
weight $-\ell_v(q)$. Write
$$
 \theta=\frac{\ln\beta}H,\qquad \rho=1-\theta .
$$
The original real place $v_0$ has weight $\theta H$ and the other
contractions have total weight $\rho H>0$.

We use three elementary estimates.

1. A matrix with $a_1\le(1-\epsilon)b_1$ rows, $b_1$ columns and
   joint entry height $B$ has a nonzero kernel vector of height
   $O_{K,\epsilon}(B+\ln(2b_1))$. The common denominator ideal has
   norm at most $e^B$. Its norm belongs to the ideal since it kills
   the additive quotient. After multiplying by this integer,
   multiplication by each cleared entry has integral matrix entries
   $O_K(e^{2B})$ in a fixed integral basis, by the inverse embedding
   matrix. Write $f=[K:\mathbb Q]$. Use $fb_1$ integer coordinates
   from $[0,U)$. There are at most
   $(C_K b_1 U e^{2B})^{fa_1}$ outputs. Choose $\ln U$ a sufficiently
   large multiple of $B+\ln(2b_1)$ and subtract two inputs with the
   same output. At finite places the differences are integral and at
   each embedding their magnitudes are $O_K(U)$.
2. A factor of a polynomial $F$ of $X$-degree $O(n)$ and bounded
   $Y$-degree can be scaled to have any one of its nonzero
   coefficients one and height $\le h(F)+O_K(n+1)$. At finite places
   use multiplicativity of the coefficient maximum. At infinity
   substitute $X=T$, $Y=T^{1+\deg_X F}$, preserving the coefficient
   lists in both factors and product. For a univariate polynomial
   of degree $l$, its Mahler measure lies between the maximum
   coefficient magnitude divided by $2^l$ and the sum of coefficient
   magnitudes. The first follows by expanding the factors. The second
   follows by averaging log modulus on the circle, since for each
   root $\alpha$ the average of $\ln|e^{it}-\alpha|$ is
   $\ln\max(1,|\alpha|)$ by the logarithm series and a radial limit
   at modulus one (the logarithmic singularity is integrable).
   Measure multiplies. Sum locally and use $h_*\ge0$ for the other
   factor.
3. A nonzero polynomial of degree $O(n)$ vanishing at $x=q^d$ has
   height $\ge dH-O_K(n+1)$ by the factor $X-x$.

In these estimates and below constants may also depend on fixed
degree bounds. A bounded number of additions, products and coefficient
selections on lists of polynomials of degrees polynomial in $s$ costs
at most a fixed multiple of the input heights plus $O(\ln s)$.
Indeed polynomial multiplication uses the local maxima directly at
finite places and only polynomially many summands at infinity.

## 2. A window of intervals

Extend the integer approximations beyond $N$ by nearest integers.
Put $b_j=\sum_iD_i a_{j-i}$ for $j\ge0$. These are bounded integers.
For $j\ge k$ the terms from $u\beta^j$ cancel. At each finite
contraction, $\sum b_j q^j=0$ by the generating function identity
and integrality. At archimedean contractions use the identity on the
open unit disk
$$
 \sum_{j\ge0} b_j X^j
 =u\frac{D(X)}{1-\beta X}
       +D(X)\sum_{j\ge0}(a_j-u\beta^j)X^j.
$$
The first quotient is a polynomial. This formula uses the original
real $u,\beta$ for every complex argument. At every contracting
embedding other than $v_0$ the sum vanishes. At $v_0$ its value
$\mathcal E$ satisfies $|\mathcal E|\asymp1$ by separability and
the compact amplitude range.

Fix a large integer $A$, then a large integer $J$. Take a window
$[s,(1+A)s)$, $s\ge k$, and put $U=s/(1+w)$. Work throughout at
sufficiently large $U$. Suppose $e$ intervals of length $w$ cover
the nonzero dates in the window, with
$$
                  e\le \frac{\ln U}{8\ln J}.                    \tag{1}
$$
Discard empty groups and assign each covered nonzero date to one
interval. In each nonempty group choose a representative $s+t_i$.
Put $m_0=\lceil U^{1/10}\rceil$. Pigeonhole the vectors with
coordinates $\{jm_0 t_i/s\}$ for $0\le j\le J^e$ in boxes of side
$1/J$. The difference gives a multiple $m$ of $m_0$ with
$$
 U^{1/10}\le m\le m_0J^e\le U^{1/4},\qquad
 |mt_i/s-l_i|\le1/J,\quad 0\le l_i\le Am .
$$
This also works with no groups. Set
$$
 d=\lfloor s/m\rfloor,\qquad s=dm+r,\quad 0\le r<m,\qquad n=Am.
$$
For every date $s+t$ assigned to group $i$,
$$
              |t-dl_i|\le w+(d+1)/J+Am\le 3d/J .
$$
Indeed $w/d=O(U^{-3/4})$ and $Am/d=O_A(U^{-1/2})$.
In particular $n\ln s=o(d)$, uniformly as $U$ grows.

Put $x=q^d$ and
$$
 S(X)=\sum_i X^{l_i}\sum_{t\text{ in group }i} b_{s+t}q^{t-dl_i},
 \qquad y=-q^{-s}\sum_{j<s} b_j q^j .
$$
Then $S$ has at most $e$ monomials, degree at most $n$ and height
$O(d/J+\ln s)$, since the powers of $q$ in its coefficients are
bounded in both directions and there are at most $As$ terms.
We have $h(y)=O(s)$. At every other contraction $v\ne v_0$,
$y$ is the tail starting at $s$, hence bounded, and
$$
            \ell_v(S(x)-y)\le As\,\ell_v(q)+O(1) .              \tag{2}
$$
At $v_0$, $|S(x)-y|\asymp|y|\asymp\beta^s$, by the partial sums
for $\mathcal E$ and the geometric tail. Constants in these bounds
can be taken independent of $A$ once $s$ is sufficiently large
depending on $A$.

## 3. Contact and vanishing

Suppose $F$ has bounded $Y$-degree, $X$-degree $\le D_1=O(n)$ and
$h(F)\le B$. Call $X^n\mid F(X,S(X))$ contact. It gives
$$
              F=(Y-S)K_0+X^n B_0                                \tag{3}
$$
by expanding powers of $Y$ about $S$. The two new polynomials have
joint height $O(B+d/J+\ln s)$. If $F(x,y)\ne0$, summing local logs
gives
$$
              0\le -dn\rho H+D_1dH+O(s+B+d/J+\ln s).           \tag{4}
$$
At contractions other than $v_0$ use (2), (3) and $As\ge dn$.
At all remaining places use direct evaluation, $h(y)=O(s)$ and
$h(x)=dH$. For a fixed bound on $Y$-degree the constant multiplying
$s$ is independent of $A$.

Conversely, if $F(x,y)=0$ and $(B+d/J+\ln s)/d$ is small enough,
then contact holds. At any one other contraction, substitution and
(2) give
$$
           \ell_v(F(x,S(x)))\le dn\ell_v(q)+O(B+d/J+\ln s).
$$
The first nonzero coefficient of $F(X,S(X))$ has local log at least
$-O(B+d/J+\ln s)$ by the product formula. Its term at $x$ dominates
all later terms, each smaller by an exponential factor in $d$,
even after summing $O(n)$ terms. An index below $n$ would contradict
the last bound.

## 4. Unequal weights

The only possible integral value of $1/\rho$ is two. In fact, for
an integer value $R\ge2$, list the roots $\beta_i$ starting with
$\beta$ and put $I=\{i:|\beta_i|>1\}$. Complex conjugation gives
$$
             (a\prod_{i\in I}\beta_i)^{2(R-1)}=\beta^{2R}.
$$
Apply splitting field automorphisms taking $\beta$ to each root in
turn. On $L_0=(\ln|\beta_i|)_i$ this gives
$C_0 L_0+(\ln a)\mathbf1=R L_0/(R-1)$, where the integer matrix
$C_0$ has rows the indicators of the images of $I$. The row sums
are equal. Modulo the primitive constant line this is an integer
endomorphism, so for nonconstant $L_0$ the rational eigenvalue
$R/(R-1)$ is integral. Constant $L_0$ in degree at least two gives
$M\ge\beta^2$. Both force $R=2$. For reduced $\beta=b/a$ the
identity requires $b=a^R$, impossible.

Suppose $M\ne\beta^2$. Put $R=\lfloor1/\rho\rfloor$. Choose
$$
 \frac1{R+1}<\alpha<\rho,\qquad \frac{R-1}R<\gamma<\theta .
$$
Take $A$ sufficiently large in terms of the strict margins and the
fixed data, then $J$ sufficiently large. In this paragraph small
height means $O_A(d/J)+o_A(d)$ with the implied coefficient
independent of $J$. All $X$-degrees are $O(n)$ and $Y$-degrees
bounded.

The $n$ contact equations on bidegrees $(\lfloor\alpha n\rfloor,R)$
have small joint height and a fixed proportional surplus of unknowns.
Section 1 gives a nonzero small solution. It vanishes at $(x,y)$
by (4), since $dn\sim As$. Take an irreducible factor $P_1$
vanishing there. Its normalized height is small and its $Y$-degree
$r_1$ lies in $[1,R]$ by Section 1. The converse in Section 3 gives
$$
 P_1=(Y-S)K_1+X^n B_1,\qquad \deg_Y K_1=r_1-1,\qquad K_1(0,Y)\ne0.
$$
Indeed $X$ does not divide $P_1$. At $v_0$,
$\ell_{v_0}(K_1(x,y))\le-dn\theta H+O_A(d/J)+o_A(d)$ by the size
of $S(x)-y$.

Choose a nonzero small $A_0(X)$ of degree below $n$ so that
$G=A_0K_1\bmod X^n$ has $X$-degree at most $\lfloor\gamma n\rfloor$.
There are at most $r_1(n-1-\lfloor\gamma n\rfloor)<R(1-\gamma)n<n$
conditions with a fixed margin. The first term of $A_0$ survives
because $K_1(0,Y)\ne0$. Thus $G\ne0$ and $\deg_Y G<r_1$.
The omitted multiple of $X^n$ has small coefficients. At $v_0$
the log of $|G(x,y)|$ is bounded by
$-dn\theta H+O(s)+O_A(d/J)+o_A(d)$. The sum elsewhere is at most
$dn\gamma H+O(s)+O_A(d/J)+o_A(d)$. The constants on $s$ depend
only on the fixed data and $R$. By our choices $G(x,y)=0$.
The resultant in $Y$ of $P_1,G$ is nonzero by irreducibility and
primitivity. Its determinant has bounded size, so this is a small
polynomial of degree $O(n)$ vanishing at $x$. Section 1 rules it
out. Thus (1) is impossible.

## 5. Counting the windows

When $M=\beta^2$ the [quadratic argument](critical_weight.md)
proves the following substitute. There is $C_0$ independent of
sufficiently large $A$ such that under (1) some $z\in K$ satisfies
$$
 h(z)\le C_0s,\qquad |z-\mathcal E|\le\exp(-As\ln\beta/2),
 \qquad (1+e)h(z)\gg_A s .                                     \tag{5}
$$

Write $T=N/(1+w)$. Take every power of two $s$ in
$[(1+w)\sqrt T,N/(1+A)]$, giving $\gg\ln T$ windows. In each,
count the intervals of a given cover meeting its nonzero dates.
Every interval meets only $O_A(1)$ windows, since $w<s$ throughout.
Where (1) fails, the window costs $\gg_A\ln T$ intervals. This
proves the recurrence claim for unequal weights.

At equality take $A\ln\beta/2>4C_0$. If consecutive $s,2s$
satisfy (1), their approximants in (5) coincide. A nonzero difference
has height $\le3C_0s+O(1)$ and absolute value at least
$\exp(-3C_0s-O(1))$, too large. On a run of $k_1$ consecutive such
windows (5) at the two ends implies $1+e_{\rm last}\gg_A2^{k_1-1}$.
But $e_{\rm last}\ll\ln T$. The run has length $O_A(\ln\ln T)$.
Hence $\gg_A\ln T/\ln\ln T$ windows fail (1), giving the asserted
bound at equality.

## 6. Distances and a rational lag

For nearest integers, each nonzero $b_j$ with $j\ge k$ needs some
$i\in[j-k,j]$ with $\|u\beta^i\|\ge1/L$, by integrality.
Enlarge each covering interval to the right by $k$ and apply the
recurrence bound. For the polynomial shift take $t+1$ forward
differences. The new amplitude is $u(\beta-1)^{t+1}$ and the
polynomial disappears. The triangle inequality for distance modulo
one costs the sum $2^{t+1}$ of absolute difference coefficients.
Enlarge the cover to the left by $t+1$ and use $N-t-1$ dates.
These fixed changes preserve the lower bounds up to constants.

Now write $\beta=p/q$ in lowest terms with integer $q\ge2$.
Here $M=p>\beta$ and $M\ne\beta^2$. Let $M_i$ be nearest integers
to $u\beta^i$ and $d_i=qM_{i+1}-pM_i$. Call dates with
$p\|u\beta^i\|\le h$ good. On any consecutive good interval the
sign bits $e_i=\mathbf1_{u\beta^i-M_i<0}$ satisfy
$d_i=e_{i+1}-e_i$ at internal transitions. They split into at most
$2b$ pieces of periods dividing $m$, by
[[theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_proof|L14404 proof, sections 1–3]].
The proof there uses only the error bound and the adjacent identity
on this interval, with precisely the two inequalities on $m$ here.
Its lower bound on the starting amplitude is used later to ensure
positivity of a chain. Alternatively one may omit the bounded initial
segment where $|u|\beta^i<1$ and reflect the remaining values.

Take $a_i=M_i-M_{i-m}$ at $i\ge m$, using nearest integers to
$u(1-\beta^{-m})\beta^i$ earlier. These are approximations of error
at most one with amplitude between $c/2$ and $C$ in absolute value.
For $i\ge m+1$,
$$
 q a_i-p a_{i-1}=d_{i-1}-d_{i-m-1}.
$$
This vanishes when $[i-m-1,i]$ lies in a single periodic piece.
Delete the union of the $K$ covering intervals. The remaining
integer dates form at most $K+1$ consecutive good intervals.
Thus every nonzero recurrence value is in the initial $m+1$ dates,
in a deleted interval enlarged to the right by $m+1$, or within
$m+1$ of a join on its right side. These sets admit
$O((1+b)(K+1))$ intervals of length $w+m+1$. The recurrence bound
proves the claim. In the shrinking example $m=O(1+(\ln N)^d)$
and $b=O(\ln\ln N)$ by minimality.

## 7. Fourier bounds

For independent digits each squared one-digit modulus at frequency
$v$ is at most $1-4\eta^2\sin^2(\pi r v)$, by retaining the two
ordered atom pairs in the loss from one. Reverse the first
$1+\lfloor\log_\beta(r|\xi|)\rfloor$ factors, so the scaled arguments
are $u\beta^j$ with $1\le u<\beta$. Apply the distance bound with
$w=0$. Every counted factor costs a fixed fraction since $L\ge2$.
Almost sure convergence gives the limit by bounded convergence.

For the stationary equation let $l=\max_i l_i$. Two maps must have
different fixed points, since with a common fixed point iteration
contracts every starting point to that point. Choose such $i,j$.
Their two compositions have the same slope and translation difference
$\Delta\ne0$. At frequency $v$ their terms in the two-step Fourier
equation combine with absolute weight
$2p_i p_j|\cos(\pi\Delta v)|$. If $\|\Delta v\|\ge1/L$ the total
absolute weight of all terms drops by at least
$\tau=2p_i p_j(1-\cos(\pi/L))>0$.

All integers $\ge B_0$ are sums of the $l_i$. Indeed their residues
generate the group modulo $l_1$, hence generate it with nonnegative
coefficients by finiteness, and one can pad a fixed representative
of each residue by $l_1$. For each length in $[B_0+1,B_0+l]$ fix
one word of that length, of probability at least some $\delta>0$.
Consider a date $n$ with $\|\Delta\xi\beta^{-n}\|\ge1/L$. From
any term whose accumulated length is $\le n-B_0-l$, expand one step
at a time to first reach or pass $n-B_0-l$. The remaining length
to $n$ is in $[B_0+1,B_0+l]$. Follow the chosen word to $n$, keeping
every branch at its first deviation as a terminal term. None of the
deviating branches passes $n+l$. Expand the designated term by two
steps and combine as above. The total absolute weight is now at most
$1-\delta\tau$ times its initial value, and all terminal lengths are
$\le n+2l$.

Apply the distance bound to $|\Delta\xi|$ as in the independent
case. Discard dates $<B_0+l$ and greedily retain dates separated by
at least $B_0+3l$. This keeps a fixed proportion at large frequency.
Each reduction can follow the preceding one on every terminal term.
Bounding remaining Fourier factors by one proves the estimate.
