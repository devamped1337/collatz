---
name: theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/_proof
desc: |
  Stop a fair walk before the orbit reaches a short
  interval. Recover the remaining duration from the height
  and identify the cycle site by a phase character.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/_proof

***

For [[theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/_index|L15630]]
we use the input class comparison of L13856 and the law
of the tilted minimum in L13778. All logs are binary.
Write $\theta=\log 3$, $\gamma=1-\theta/2$,
$c=\theta/(2\gamma)$, $B=\log X$, $N=\lfloor B/\gamma\rfloor$,
and $R=\sqrt N$. We prove the result for $p\ge N$ with
$(p-N)/R\to a\in[0,\infty]$ and then treat the earlier
dates in the statement.

## 1. Phases without a barrier

Fix a cycle of least period $q$. Number its sites in
$\mathbb Z/q\mathbb Z$ so that $T$ adds one. For a member
$y$ of its component $C$, subtract the date of any visit
to the cycle from the index of the site visited. This gives
a well-defined phase $g(y)$ with $g(Ty)=g(y)+1$.

Write $E_w$ for summation over $1\le y\le2^w$ with weight
$2^{-w}$. For a nontrivial $q$th root of unity $\zeta$ set
$f(w)=E_w([y\in C]\zeta^{g(y)})$, using zero outside $C$.
Splitting at the first step gives for every $A>0$
$$
 f(w)=\frac{\zeta^{-1}}2
       \big(f(w-1)+f(w+\theta-1)\big)+O_A(w^{-A}).             \tag{1}
$$
Indeed the even images run through $2^{w-1}$. The odd
images are the class two modulo three through
$2^{w+\theta-1}+1/2$, with the top half unit costing
$O(2^{-w})$. On removing that half unit,
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
allows replacement of three times the class indicator
by one. The test is determined by the site after
$\lfloor(w+\theta-1)/2\rfloor$ steps since one can
subtract this known date from the later phase.
The coefficient is $2^{\theta-1}/3=1/2$.

Take $n=\lfloor w/3\rfloor$ and $Y_n$ binomial with
parameters $n,1/2$. Iterating (1) gives
$$
 f(w)=\zeta^{-n}\mathbb E f(w-n+\theta Y_n)+o(1)
$$
and the same holds with $n+t$ for fixed $t>0$. Every
intermediate argument is at least $w/2$ for large $w$.
Choose fixed integers $t>0$, $l$ with $t\equiv1\bmod q$
and $|t-\theta l|$ arbitrarily small by irrationality.
The laws of $Y_n$ and $Y_{n+t}-l$ differ in first norm
by $O_{t,l}(n^{-1/2})$ by unimodality and the binomial
peak, conditioning on the last $t$ trials. The interval
definition gives $|f(u)-f(v)|\ll |u-v|+2^{-w/3}$ for
$u,v\ge w/3$ with $|u-v|\le1$. Comparing the two iterates,
$$
       |1-\zeta^{-1}|\,\limsup_{w\to\infty}|f(w)|
                \ll |t-\theta l|.
$$
The implied constant here is independent of $t,l$.
Thus the left side vanishes. Fourier inversion and
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
give density $d_C/q$ for each phase, also for $q=1$.

## 2. Stopping the comparison

Recall $D_i=2J_i-i$, $M_i=\max_{0\le j\le i}D_j$.
For a remaining duration $s\ge0$ and allowance $h\ge0$
let
$$
 G_{s,h}(y)=
 [M_s(y)\le h]\,F((1+h-D_s(y))/R)\,\delta_{T^s y},
$$
where $F$ is the test function of the statement. Read
the expression as zero when the indicator vanishes.
Since $1\le T^s y\le y2^{D_s(y)}$, the unscaled score
on survival is at most $1+h+\log y$, even for arbitrary $s$.

Let $h_i$ be a simple symmetric walk starting at zero,
$\tau$ its first visit to $-1$, and
$$
 L=N^{1/10},\quad w_i=B-\gamma i-\theta h_i/2,\qquad
 \sigma=\min\{i:w_i\le L\}.
$$
On $\sigma<\tau$,
$$
 B-L\le\sigma\le\lceil(B-L)/\gamma\rceil\le N,\qquad
 L-1<w_\sigma\le L,\qquad
 p-\sigma=c h_\sigma+p-N+O(L).                                \tag{2}
$$
Indeed the only decrement of $w_i$ is one, and while
alive $w_i\le B-\gamma i$. The walk stopped at the
earlier of $\sigma,\tau$ is always bounded in duration
by $\lceil(B-L)/\gamma\rceil$.

In first norm on site measures, for each $A>0$,
$$
 E_B G_{p,0}=
 \mathbb E\left[ [\sigma<\tau]\,
       E_{w_\sigma}G_{p-\sigma,h_\sigma}\right]+O_A(N^{-A}).
                                                                    \tag{3}
$$
Before the stop, at $(i,h,w)$, the even branch gives
half the expression at $(i+1,h+1,w-1)$. If $h=0$ the
odd branch gives zero. Otherwise use the odd image
calculation in (1) with $w'=w+\theta-1$. The remaining
test in this branch is $G_{p-i-1,h-1}$ and
$$
           p-i-1\ge w/\gamma-2\ge d=\lfloor w'/2\rfloor.
$$
The triple $(D_d,M_d,T^d y)$ determines it. Check the
barrier on the prefix, subtract its final excess from
the allowance, and continue from its site. The test has
first norm bounded by a fixed polynomial in $N$ since
$h\le N$ and all log sizes are $O(N)$. L13856 (1)
therefore gives half the expression at $(i+1,h-1,w')$
up to $O_H(\operatorname{poly}(N)(L^{-H}+2^{-L}))$
for each $H$. The branch weights sum to at most one.
Use at most $N$ steps and choose $H$ large to get (3).

## 3. The stopped height

With convergence on continuous functions of polynomial
growth,
$$
 R\Pr(\sigma<\tau,\ h_\sigma/R\in du)
        \ \Longrightarrow\ \sqrt{2/\pi}\,u e^{-u^2/2}\,du
             \qquad(u\ge0).                                    \tag{4}
$$
Take $n=N-\lceil N^{7/10}\rceil$. An earlier stop requires
a positive excursion of size $\gg N^{7/10}$. Except with
probability $O(\exp(-kN^{1/5}))$ for some $k>0$, no such
stop occurs and $|h_i-h_n|\le N^{9/20}$ for all $n\le i\le N$
by the symmetric walk maximal bound. Outside the exception,
survival to the stop lies between survival to $N$ and to $n$.

At $n$, reflection gives, for admissible heights,
$$
 \Pr(\tau>n,\ h_n=h)
   =2^{-n}\binom n{(n-h)/2}\frac{2(h+1)}{n+h+2}.
$$
Stirling with mesh $2/R$ gives the stated law there.
The binomial Gaussian bound times $2(h+1)/n$ gives
uniform integrability of all fixed powers. In particular
$R\Pr(\tau>n)$ and $R\Pr(\tau>N)$ both tend to
$\sqrt{2/\pi}$. Their difference tends to zero and on
the good paths normalized displacement is at most
$N^{-1/20}$. The exceptional paths have polynomially
bounded heights up to $N$. This proves (4).

## 4. The residual orbit

If $p\ge N$ and $D_p(x)\le0$ for $x\le X$, then $T^p x$
is periodic. Otherwise the departures are distinct and
avoid one. Multiplying step ratios and using
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889 for the product on such departures]]
would give
$$
     T^p x<\tfrac{29}{20}2^{B-\gamma p}3^{D_p(x)/2}
             <\tfrac{29}{10\sqrt3}<2,
$$
which is impossible since one is periodic. At the stop write
$w=w_\sigma$, $h=h_\sigma$, $s=p-\sigma$. The same estimate
applies to $T^s y$ if $M_s(y)\le h$, since
$$
        \log y-\gamma s+\theta D_s(y)/2
              \le w-\gamma s+\theta h/2=B-\gamma p.             \tag{5}
$$
In particular no escaping input contributes at the stop.

By (4) and $1+h-D_s(y)\le1+h+L$, restrict $h/R$ first
to a compact subinterval of $(0,\infty)$ with arbitrarily
small error after multiplying (3) by $R$.
For each residual input take the earliest minimum of
$2^{j/128}T^j y$. Its date is at most $128w$.
By L13778 (a) its site can be restricted to a fixed
finite list outside arbitrarily small mass, uniformly
for $L-1<w\le L$. On each periodic component $C$ thus
retained, entry occurs within $O(1+L)$ steps, with
constant depending only on the list. Write $r_C$ for
its odd fraction and $\delta_C=2r_C-1$.

On the cycle of one $\delta_C=0$. On any other cycle
the odd inputs are at least three. Multiplying step
ratios over one period gives
$1/\log(10/3)\le r_C<1/\theta$. Hence
$0<b_C=1-c\delta_C<1$ there. In particular every cycle
has nonnegative drift. Uniformly over all $s$ on the
retained list in a periodic component,
$$
          D_s(y)=\delta_C s+O(1+L),\qquad
          M_s(y)=\delta_C s+O(1+L).
$$
This follows by complete laps and the bounded entry
time. For finite $a$, the sign deciding survival agrees
with that of $b_C h/R-a\delta_C$ outside a shrinking
neighborhood of its zero. On survival the normalized
score differs from this expression by $o(1)$. For
$a=\infty$ only the cycle of one survives and the score
there is $h/R+o(1)$. All threshold boundaries have
measure zero in (4).

On the chosen height interval $s$ exceeds all retained
entry times by (2). Thus a requested cycle site has
phase $g(y)+s$. The phase law in Section 1 applies to
the whole interval through $2^w$, uniformly in the
finitely many relevant residues of $s$ and in the stop
width. Using it after discarding the finite-list restriction
costs only the mass omitted from the list. There is no
conditioning on a particular minimum site in the phase law.
Summing over the retained cycles, exhausting the lists,
and using (4) proves the claimed convergence in first norm.
For $F(v)=v$ use, with $t=a\delta_C/b_C$,
$$
 \int_t^\infty u e^{-u^2/2}(b_Cu-a\delta_C)\,du
          =b_C\int_t^\infty e^{-u^2/2}\,du .
$$
Every nonempty component has positive density. Indeed
from any start take at least one odd step and then
the tilted minimum of the remaining orbit. This gives
an odd head prime to three, of positive mass by L13778.
Thus the mean can tend to one only if every start reaches one.

## 5. Earlier dates

Let $p=N-k$, $0\le k=O(\log N)$. The comparisons up to
(3) still work since $w/\gamma-2-k\ge d$ before the stop
and $\sigma\le p$ on survival for large $N$. All periodic
terms in Section 4 have the same limit as at $a=0$.
For an escaping input $y$, (5) and L13889 now imply
$$
                  T^{p-\sigma}y\le C2^{\gamma k}
$$
on survival, for an absolute $C$. At a fixed stop date
$i$ there are at most two possible heights since
$L-1<w_i\le L$. The reflection bound at that date
gives $\Pr(\sigma=i<\tau)\ll N^{-1}$ since $i\asymp N$.
After imposing the displayed endpoint cutoff we can
upper bound the residual sum of its indicator by twice
$E_L$ of the same indicator restricted to escaping inputs.
For each such $y$, at most $O(2^{(1-\eta)\gamma k})$
dates qualify by the elementary bound in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150 on distinct orbit segments]].
Here $\eta=1-H_2(1/\theta)$ with $H_2$ binary entropy.
The test in (3) can include the escape indicator since
it is determined by any retained site. Thus the scaled
survivor mass on escape is $O(2^{(1-\eta)\gamma k}/R)$.
In the earlier window of the statement this is $o(1)$.
Truncating heights by (4) gives the same conclusion
with any allowed $F$. This proves the extension.
