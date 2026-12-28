---
name: theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_proof
desc: |
  Subtract the residue in the renewal equation. Bound the
  boundary derivatives before summing over the minimum
  labels and detect resonances after smoothing.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_index|statement]].
Write $d=\ln 2$, $\gamma=1-\theta/2$ and $c=\gamma d$.

## 1. The strict arrival transform

Put
$$
 Q(w)=\tfrac12(2^{-w}+(3/2)^w),\qquad
 F_z(w)=\sum_{x\in\mathcal A_z}(z/x)^{1+w}
 \quad(\Re w>0).
$$
At time $t$ with $h$ odd departures put $\lambda=3^h2^{-t}$.
Let $D_t(h)$ place mass $\lambda$ at $U=z-\lambda x$
for each strict start with these data. Set
$$
 E_t(h)=D_t(h)-\tfrac12(D_{t-1}(h)+D_{t-1}(h-1)),
 \qquad d_z(U)=1-U/z,
$$
with invalid rows zero. These are the rows of
[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_proof|L15591 §1]].
On the signed supports $0\le U\le8$ and
$d_z(U)\ge\exp(-8/z)$. Extend $d_z$ constantly beyond
$\min(8,z(1-\exp(-8/z)))$ up to $8$. Also
$t-\theta h\ge t/16-\theta$. Indeed a strict start
satisfies $x/z\ge 2^{t/16}$ and $\lambda x/z\le1$.
Shifting a preceding row costs at most $\theta$.

Define
$$
 A_z(w)=\sum_{t,h}\lambda^w
                 \int d_z(U)^{-1-w}\,dE_t(h)(U).
$$
The series and all its derivatives converge locally
uniformly up to $\Re w=0$, uniformly in $z$. More precisely
for $w=\sigma+iv$, $0\le\sigma\le1/2$,
$$
             |A_z^{(j)}(w)|\ll_j 1+|v|.                  \tag{3}
$$
In fact $\ln d_z$ is monotone with values in $[-8,0]$.
Differentiating in that variable gives a bound
$O_a(1+|v|)$ for the supremum plus variation of
$d_z^{-1-w}(-\ln d_z)^a$. Derivatives of $\lambda^w$
cost at most a power of $1+t$. Now apply the summed
variation estimate (2) of L15591, with decay power greater
than $j+1$. Larger compact ranges of $\sigma$ only change
the constant. No decay of the total variation of the signed
measures is needed.

For $\Re w>0$ substitution gives
$$
                   (1-Q(w))F_z(w)=A_z(w).               \tag{4}
$$
Indeed $\lambda/d_z(U)=z/x$ on the original atoms.
All three sums before subtraction converge absolutely
for fixed $z$ since distinct arrival times have disjoint
sets of starts. The shifts in the two subtracted terms
multiply $\lambda$ by $1/2$ and $3/2$ respectively.
The identity is undivided at any interior zero of $1-Q$.
There the quotient has its removable value from $F_z$.

At $w=0$ summing over $h$ makes the signed rows telescope,
so $A_z(0)=\gamma b_z$. Since $1-Q(w)=cw+O(w^2)$, set
$\beta_z=b_z/d$ and $R_z(w)=F_z(w)-\beta_z/w$.
In a small closed right half disk put
$H_z(w)=wA_z(w)/(1-Q(w))$, with $H_z(0)=\beta_z$.
Then
$$
 R_z^{(j)}(w)=\int_0^1 a^j H_z^{(j+1)}(aw)\,da .
$$
This controls every derivative uniformly, including at zero.

## 2. Large frequencies

Write $v'=vd/(2\pi)$. On $0\le\sigma\le1/2$,
$$
 \Re(1-Q(w))=1-Q(\sigma)+2^{-\sigma}\sin^2(\pi v')
                  +(3/2)^\sigma\sin^2(\pi(\theta-1)v').
$$
The first term is nonnegative by strict convexity and
$Q(0)=Q(1)=1$. The two sines can both vanish only at
$v=0$ since $\theta$ is irrational. For large $|v|$ take
$k$ nearest $v'$. Then $|k|\asymp|v|$ and
$$
 \|k\theta\|\le\|(\theta-1)v'\|+(\theta-1)\|v'\|.
$$
Under the stated lower bound on $\|k\theta\|$ this gives
$|1-Q(w)|\gg (1+|v|)^{-2\tau}$ for $|v|\ge1$, using
compactness in the remaining bounded range. The derivatives
of $Q$ are bounded. The $j$th derivative of its reciprocal
factor $(1-Q)^{-1}$ uses at most $j+1$ powers of that factor.
Consequently
$$
           |R_z^{(j)}(\sigma+iv)|\ll_j
                   (1+|v|)^{1+2\tau(j+1)}.                \tag{5}
$$
For the numerical range take $k\ge1$ and $p$ nearest
$k\theta$. Then $1\le p\le2k$. The accompanying paper's
bound $|k-p\log_3 2|\gg p^{-103/25}$ gives $\tau=103/25$
by multiplication by $\theta$. Smoothness on compact
parts of the boundary used only irrationality.

## 3. All minimum labels together

Let $\mathcal Z=\{z:\Lambda(z)=z\}$. The minimum exists
since $T^t x\ge1$. A minimizing site cannot be even since
the next step would decrease the tilted value. For $z$ in
$\mathcal Z$, the starts with label $z$ are exactly
$\mathcal A_z$. Strictness on the prefix makes the
minimum the earliest one, and the tail cannot improve it.
Conversely any minimizing site belongs to $\mathcal Z$.

Write
$$
 Z_z(s)=\sum_{\Lambda(x)=z}x^{-s}.
$$
For $z\in\mathcal Z$ we have
$Z_z(1+w)=z^{-1-w}F_z(w)$. Partial summation of the natural
density in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives $\lim_{w\downarrow0}w Z_z(1+w)=\varpi(z)$.
Hence $\beta_z=z\varpi(z)$ on $\mathcal Z$.
When $3\mid z$ only halvings can reach $z$ from earlier
sites. Its series still counts all $2^i z$ if $z\in
\mathcal Z$, although its residue is zero.

There is $\nu>0$ such that
$\#(\mathcal Z\cap[2^n,2^{n+1}))\ll2^{(1-\nu)n}$.
Indeed if $h$ departures at dates $t_1<\cdots<t_h<n$
are odd, then
$$
 2^{-n/16}z\le T^n z=
    3^h2^{-n}\left(z+\sum_{i=1}^h 2^{t_i}3^{-i}\right)
               \le3^{h+1}.
$$
Thus $h\ge15n/(16\theta)-1$, a fixed fraction above
$n/2$ for large $n$. Each length-$n$ word occurs once on
this octave. This follows by induction since adding $2^j$
preserves the first $j$ parities and changes the site at
date $j$ by $3^{J_j}$ where $J_j$ counts odd departures
before that date. This flips the parity. The binomial tail proves the count. In
particular $\sum_{z\in\mathcal Z}z^{-1}(1+\ln z)^j<\infty$
for every $j$.

Subtract the pole in each coordinate. On $\mathcal Z$,
$$
 Z_z(1+w)-\frac{\varpi(z)}w
 =z^{-1-w}R_z(w)-\varpi(z)\int_0^{\ln z}e^{-wu}\,du .
                                                               \tag{6}
$$
Off $\mathcal Z$ both terms on the left are zero.
By (5), the count and $\varpi(z)\ll1/z$, these differences
and their derivatives satisfy (5) in the sum of absolute
values. They are continuous up to the line in this same
norm by domination. In particular one may sum on an
arbitrary set of labels.

## 4. Smooth sampling

Take first the measure on $u=\ln(x/z)$ with weights $z/x$
over $\mathcal A_z$, less $\beta_z\,du$ on $[0,\infty)$.
Its Laplace transform is $R_z$. Alternatively take the
vector of measures on $u=\ln x$ with weights $1/x$ at
their actual labels, less $\varpi\,du$ on that half-line.
Its transform is (6). Write $R$ for either transform.

With $\widehat g(v)=\int e^{-ivt}g(t)\,dt$ and $a>0$,
the integral of $\delta^{-1}g((u-L')/\delta)e^{-au}$
against either signed measure is
$$
 \frac1{2\pi}\int_{\mathbb R}e^{ivL'}
                 \widehat g(-\delta v) R(a+iv)\,dv .
$$
This is Fourier inversion for a finite damped measure.
Let $a\downarrow0$, using the compact support on the left
and (5) with rapid decay on the right. The Lebesgue
contribution is the residue times $\int g$ for $L'>1$.
If $L\le L'\le L+d$, integrate by parts $j$ times.
There are no boundary terms. In either norm the error is
$$
 \ll_{g,j} L^{-j}\delta^{-2-2\tau(j+1)}.                \tag{7}
$$
Indeed every derivative on $\widehat g$ gives a factor
$\delta\le1$, and integrating the largest power in (5)
against a rapidly decreasing function of $\delta v$ costs
the displayed power of $\delta^{-1}$. For $\delta=L^{-\alpha}$
with $2\tau\alpha<1$, increasing $j$ gives every inverse
power. This estimate is uniform over families supported
in $[0,1/2]$ with each derivative uniformly bounded.
Applying it to $e^{\delta t}g(t)$ proves the count version
with the indicated normalization.

## 5. Necessity after smoothing

We prove the equivalence for the strict law with
$\alpha>0$ and $\int g=1$. Write $R=L/d$, $h=\delta/d$.
In binary logarithms the test centered at $L'=L+ud$ is
$$
 \frac1d\int h^{-1}g((y-R-u)/h)\,d\nu_z(y),
 \quad
 \nu_z=\sum_{x\in\mathcal A_z}\frac z x\,
                         \delta_{\log_2(x/z)} .
$$
If $k^{1/(2\alpha)}\|k\theta\|\to\infty$, apply
[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_index|L15591]]
to any fixed subdivision of $[0,1/2]$ into equal parts.
Each corresponding interval has width a fixed positive
multiple of $R^{-\alpha}$. The criterion there allows
any fixed factor, by varying its frequency cutoff. For
starts beyond $R+1$ use base $R+1$. In particular the
normalized total mass is bounded. Step approximation now
gives convergence uniformly in $u,z$.

If the condition fails and $\alpha\le1/2$, take infinitely
many $k\to\infty$ with $k^{1/(2\alpha)}\|k\theta\|$ bounded.
Choose $L=(k/\eta)^{1/\alpha}$ for a fixed small $\eta>0$.
Then $k\le2\sqrt R$, $\sqrt R\|k\theta\|$ stays bounded,
and $kh=\eta/d$. Choose $\eta$ small enough that
$|\widehat g(2\pi kh)|\ge1/2$. For $\alpha>1/2$ use
$L=k^2$ and infinitely many $k$ with $k\|k\theta\|\le1$
by pigeonholing. Now $kh\to0$ and the same bounds hold.

For these sequences use the period-one positive measure
$\xi$ in
[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_proof|L15591 §§3 and 5]]
at scale $R$. It has bounded mass per period and
$|\int_{[0,1)} e^{-2\pi iky}\,d\xi(y)|\gg1$ for every
$3\nmid z$ with $z\ge Ck$, for sufficiently large $C$.
For intervals $I\subset [R,R+2]$ of length at most one,
equation (5) there gives
$$
 |(\nu_z-\xi)(I)|\ll_P R^{-1/5}\xi(I)+R^{-P}.
$$
To apply this even to a signed $g$, write
$g(t)=-\int_0^{1/2}g'(s)\mathbf1_{[0,s)}(t)\,ds$.
The average of $\xi([R+u,R+u+sh))$ over $0\le u\le1$
is $sh$ times the mass per period. Thus replacing $\nu_z$
by $\xi$ in the test costs $O_{g,P}(R^{-1/5}+h^{-1}R^{-P})$
in integral absolute error over $u$. This tends to zero
on taking $P>\alpha$. The modulus of the $k$th Fourier
coefficient in $u$ after replacement is
$$
 \frac1d\left|\int_{[0,1)}e^{-2\pi iky}\,d\xi(y)\right|
               |\widehat g(-2\pi kh)|\gg1.
$$
The test is real, so the sign of the frequency in the last
factor is immaterial. A constant has zero coefficient there.
This proves failure even in mean absolute error along the
selected sequence. In the count version the tests change to
$e^{\delta t}g(t)$, with a bounded derivative and the same
limiting Fourier factor. Its centering is again independent
of $u$.

## 6. Relative bounds for invariant sets

An absolute estimate for the full vector need not give a
relative estimate for sets of small density. Here we group
the minimum labels divisible by three with individual
heads. This regrouping is used only for invariant sets.

A head is a $z$ in $\mathcal Z$ prime to three. For such
$z$ and real $0<w\le1$, (4) and the bounds on $\beta_z$
give
$$
 \frac{z^{-1-w}F_z(w)}{\zeta(1+w)}
  =\varpi(z)^{1+w}(1+O(w))\asymp\varpi(z)^{1+w}.          \tag{8}
$$
For small $w$ use $F_z(w)=\beta_z/w+O(1)$,
$\zeta(1+w)=1/w+O(1)$ and $\beta_z^w=1+O(w)$.
From a fixed small $w_0$ to $1$, use
$1\le F_z(w)\le F_z(w_0)$ since $x=z$ occurs and $x\ge z$.

For $v\in\mathcal Z$ with $3\mid v$ put $y=Tv$ and assign
$v$ to $z=\Lambda(y)$. Here $v$ is odd, so $y$ is prime
to three, as are its subsequent sites. Let $t$ be the
earliest minimizing time from $y$. Then
$$
              2^{t/16}z\le y\le2v\le2^{1+(t+1)/16}z .   \tag{9}
$$
The last inequality uses minimality at $v$. We claim
$$
     \sum_{v\ {\rm assigned\ at}\ z,t}1/v
                         \ll_P z^{-1}(1+t)^{-P}
          \qquad(P>0).                                    \tag{10}
$$
The mapping $v\mapsto y$ is injective and $1/v\le2/y$.
Since $y$ is strict, $\lambda y/z=d_z(U)\ge e^{-8}$.
By (9) its departure count obeys
$h\ge 15t/(16\theta)-O(1)$. Enlarge to all strict starts
at that count threshold, with positive weights $z/y$.
The full measure at count $h$ is
$$
 D_t(h)=\sum_{j=0}^t\sum_i
                  2^{j-t}\binom{t-j}{h-i}E_j(i)
$$
by iteration of the signed recurrence, with out-of-range
coefficients zero. Test with $1/d_z$. For $j\le\epsilon t$
and $i\le j$, reaching the threshold costs a fixed positive
linear deviation above $(t-j)/2$ since $15/(16\theta)>1/2$
and $\epsilon$ can be chosen small. The binomial tail then
gives exponential decay times the summable tested errors
from §1. For $j>\epsilon t$ discard the binomial probability
and sum the tested errors with decay power greater than
$P+1$. This proves (10).

Each such $v$ accounts exactly for the starts $2^i v$,
$i\ge0$. Thus its group's addition inside the factor
$z^{-1-w}$ in (8) is
$$
 \frac{1}{1-2^{-1-w}}\sum_{v\ {\rm assigned\ to}\ z}
                              (z/v)^{1+w}.
$$
It is bounded uniformly on $0\le w\le1$ by (9) and (10).
After division by $\zeta(1+w)$ this changes (8) by a
relative $O(w)$. The lower bound persists by positivity.
All assignments preserve the invariant set. Summing (8)
gives the asserted comparison.

For the derivative use (6) summed over the invariant labels
and smoothness of $w\zeta(1+w)$ near zero, which also
follows by taking the whole set. Subtract the value at
zero in the comparison and divide by $w$. The derivative
of the main term may be taken under the sum by §3. The
remaining error after division is bounded by a constant
times $\sum_{z\in E}\varpi(z)=d(E)$. Finally invariance
gives $\sum_{x\in E,\ x\ {\rm odd}}x^{-2}=3 Z_E(2)/4$.
Use the two-sided bounds for $f$ from
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
and $\sup_{z\in E}\varpi(z)\ll1/\min E$ to get the last
comparisons.
