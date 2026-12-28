---
name: theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/logarithms
desc: |
  Group equal sites and counts. Sum the oscillating pairs in
  each progression, then propagate over higher octaves. Apply
  the bound to logarithmic laws and their support sums.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/logarithms

***

For the logarithmic part of [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|L15460]] we use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
for modulus three. The two parity multipliers may depend on
the frequency, and either may vanish. Here $\log=\log_2$.

## A sparse set of exceptions

Take $t\ge2$, $|g(n)|\le1$, $|\alpha|,|\beta|\le1$ and assume
$$
 g(n)=
 \begin{cases}
  \alpha g(Tn)&n\text{ even},\\
  \beta g(Tn)&n\text{ odd}
 \end{cases}
 \qquad(n\notin E),\qquad
 \#(E\cap[1,Y])\le C t^b Y^{1-\epsilon}\quad(Y\ge1)
$$
with $0<\epsilon\le1$, $b\le\epsilon/10$. We prove
$$
 \sup_{I\subset[X,2X]}\frac1X
       \left|\sum_{n\in I}g(n)n^{it}\right|
          \ll_{A,\epsilon,C}(\ln t)^{-A}
                     \quad(X\ge t^{51/50})                     \tag{7}
$$
for intervals $I$ and all $A>0$.

Let $c=\epsilon/10$, $\delta=c/20$, $d=\lfloor c\log t\rfloor$.
First take $t^{1+\delta}/2\le X\le t^{1+\delta}$ and $t$
large. Replace $g(n)$ by
$\alpha^{d-J_d(n)}\beta^{J_d(n)}g(T^dn)$ on the whole interval,
with zeroth powers one. The error after division by $X$ is
$$
 \ll_C X^{-1}2^d t^b(2^{d+1}X)^{1-\epsilon}
                   \ll_C t^{2c+b-\epsilon}.
$$
Indeed each site has at most two parents, and $Tn\le2n$.
Keep all the exceptional starts in the replacement sum to
preserve the congruence conditions below. Above
$J_d=0.54d$ the normalized contribution is exponentially small
in $d$ by covering $[X,2X]$ with full parity periods of length
$2^d$ and applying the binomial bound.

Group the remaining terms by $(j,T^dn)$, $j=J_d(n)$. On each
parity word the expression for the endpoint is
$$
               3^j2^{-d}n+U,\qquad 0\le U\le(3/2)^j-1 ,
$$
by moving all odd steps to the end for the largest offset.
Since $X\ge2^d$ and $0.54\theta<0.86$, there are
$O((1+d)X2^{-0.14d})$ possible groups.

The sum over groups of the squared moduli of the sums of
$n^{it}$ is
$$
                     O(X+X^2(1+d)/t).                          \tag{8}
$$
Diagonal terms cost $O(X)$. For a pair $n,n+l$ in a group,
$l>0$ satisfies $l<2^{d-j}\le2^d$ by the offset bound. At
fixed $l$ the equal endpoint, equal count, and count cutoff
depend only on $n\bmod 2^d$ since the equal slopes give equal
increment under translation by $2^d$. In each residue class
the remaining range $I\cap(I-l)$ is an interval. The phase
$t\ln((n+l)/n)/(2\pi)$ has monotone derivative in progression
index of absolute size $\asymp tl2^d/X^2$ through one extra
step. Its upper bound is $O(t2^{2d}/X^2)=o(1)$.

For clarity, if successive phase differences have one sign
and monotone moduli in $[\omega,1/2]$, write each exponential
as its difference from the next one divided by
$1-\exp(2\pi i\,\Delta)$ for phase increment $\Delta$.
The reciprocal factor has supremum and variation
$O(1/\omega)$ by the cotangent formula. Summation by parts
thus bounds the class sum by $O(X^2/(tl2^d))$. Summing both
orientations, at most $2^d$ classes and $l<2^d$ gives (8).
Cauchy–Schwarz with the group count bounds the normalized
replacement sum by $O((1+d)2^{-0.07d}(1+X/t)^{1/2})$.
This saves a power since $\delta<0.14c$.

## Propagation

Denote the supremum in (7) at $X=2^h$ by $M(h)$.
For $h>(1+\delta)\log t$ set
$s=h-\log t\ge\delta h/(1+\delta)$. The first step exceptions
cost $O_C(t^b X^{-\epsilon})$. The even branch contributes
at most $M(h-1)/2$. The odd image $y=(3n+1)/2$ is in the class
$2\bmod 3$ on $3I/2+1/2$. Replacing the phase by $(2y/3)^{it}$
costs $O(t/X)$ after normalization. Removing the endpoint
shift costs $O(1/X)$.

Use $m=\lfloor\epsilon s/10\rfloor$ further steps in $g(y)$.
As before, replacement on any subset costs
$O_C(2^{2m}t^b X^{-\epsilon})\ll_C 2^{-\epsilon h/2}$.
The replaced function is constant on fibers of the site and
odd count at date $m$. Partition the image into $O(t)$ pieces
of length at most $2^s$. On any initial segment with $D$ terms
the discrepancy from one third of the unrestricted replaced
sum before the oscillation is $O_B(Dm^{-B}+2^m)$ for any
$B>0$. For $D\ge2^m$ use L13897, since $m$ is at least a
fixed positive fraction of $\log D$, and $\log D\ge m$.
Include the bounded rounding of the class count. For shorter
prefixes use the trivial bound. The oscillatory factor varies
by $O(1)$ per piece. Partial summation therefore costs
$O_B(m^{-B}+2^{m-s})$ after summing and normalizing. Restore
the unrestricted weight, with factor $(3/2)/3=1/2$. We get
$$
         M(h)\le\tfrac12(M(h-1)+M(h-1+\theta))
                               +O_{B,\epsilon,C}(s^{-B}).
$$
As after (4) in the [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof|smooth estimate]], iterate
the negative-drift walk to first entry at or below
$(1+\delta)\log t$. It enters in the base range. Bounded
expected visits per unit interval give an accumulated cost
$O_{B,\epsilon,C}((\ln t)^{1-B})$ for $B>1$. Take $B=A+2$.
This proves (7), including bounded frequencies by changing
the constant.

## First visits and strict arrivals

Use the kernel $\exp(it\ln D)$ here. Conjugation covers negative
$t$. At first visit date $l$ to $y$ put
$g(n)=(3^{J_l(n)}2^{-l}/y)^{it}$, zero on misses. The two
twists are $2^{-it},(3/2)^{it}$ with sole possible defect $y$.
Subdivide starts through $X$ dyadically. The initial part missed
by (7) costs $O(t^{51/50}/X)$. Let $X\to\infty$ at fixed $t$.
The same argument applies to a first visit to a finite list
of size at most $t^{1/10}$ with arbitrary weights of modulus
at most one on the labels. Use $\epsilon=1$, $b=1/10$ and
choose weights aligning the limiting coefficients, which
exist by the finite-list construction in L15452. For the
stop in $\mathcal H\cup F$, use the head count of L15452,
$\epsilon=\eta$ and $b=0$ with a constant depending on $F$.
For an escaping mark times an invariant weight use
$g(n)=(D_\infty(n)/n)^{it}$ times the weight on escaping
starts, zero otherwise. There is no defect. This proves
every inverse log power in all these cases.

For a strict arrival at $z$ require $T^ln=z$ with
$T^i n>2^{(l-i)/16}z$ for $0\le i<l$. Such a visit must
be first. The limiting law has mass $O(1/z)$ and any mark
interval of width $r\le1$ has mass $O(r\ln(2/r))$ by
`strict_bands_measure` and `strict_size_law` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Indeed the offset $U=z(1-D)$ ranges over width $zr$, with
weight $O(1/z)$ against a bounded measure of interval mass
$O(q\ln(2/q))$ for width $q\le1$. Use total mass when $zr>1$.
The log image obeys the same estimate by bounded distortion.

Restrict $g$ to strict arrivals. Besides $n=z$, a possible
defect requires a strict suffix from $Tn$ of duration $l-1$
but $n\le2^{l/16}z$. At $X\le n<2X$ with $X\ge z^2$ large
this forces $l\ge8\log X$. Set $d=\lfloor\log X\rfloor$.
Then
$$
       2^{-d/16}n\le2^{(l-d)/16}z<T^dn
               \le 2\cdot3^{J_d(n)}2^{-d}n
$$
by the affine bound. Thus $J_d\ge(15/(16\theta))d-O(1)$,
with the coefficient above $1/2$. Parity periods give
$O(X^{1-\epsilon})$ such defects for some absolute
$0<\epsilon<1$. Including smaller octaves yields
$O(z^{2\epsilon}Y^{1-\epsilon})$ defects through $Y$.
For $z\le t^{1/20}$ apply (7), and for larger $z$ use
the mass. This proves the log bound uniformly in $z$.

## Three logarithmic supports

For a target $y$ prime to three choose one positive-mass
strict piece in its measure. This is possible by positivity
in L14158 and the disjoint partition in `first_visit_minima`
and `first_visit_series` in the same first-arrival file.
For periodic $y$ the cut first uses the last off-cycle site.
Starts already on the cycle have zero limiting mass.
Each selected piece in log coordinates is a translate of
a strict law, by concatenation.

For such a law $\nu$ the interval bound gives
$\int_{-K}^K|\widehat\nu(t)|^2\,dt\ll1+\ln K$ for $K\ge2$.
Use the triangular majorant in the
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/sums|proof of (6)]], now bounding each mesh cell mass
by $O((1+\ln K)/K)$ and using bounded total mass. For three
pieces with fixed nonzero multipliers, on
$\exp(j)\le|t|\le\exp(j+1)$ the integral of the product of
the absolute transforms costs $O_A((1+j)^{1-A})$. Apply
Cauchy–Schwarz to two and the log decay to the third.
Thus the product is integrable. Fourier inversion gives the
convolution a continuous nonnegative density of positive mass,
hence an open interval in the sum of the three scaled compact
log supports. Exponentiating proves the product assertion.
