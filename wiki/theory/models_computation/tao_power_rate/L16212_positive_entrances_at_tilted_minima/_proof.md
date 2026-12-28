---
name: theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_proof
desc: |
  The finite balance formula gives norm convergence.
  A signed flux at an interval boundary identifies the
  limit against each bounded function of the landing site.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_proof

[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_index|..]]

***

For [[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_index|L16212]]
we use the periodic rows and the signed crossing sum in the
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|proof of L14170]].
We keep the starting weights of
[[../library/subbarao_2026_collatz_companion/proposition_16_1|Subbarao's Proposition 16.1]]
and change the observation sites.

## The locally finite subtraction

Write $R_i(x)=xu_i(x)$, $\Delta_0=R_0=1$, and
$\Delta_i=R_i-R_{i-1}$ for $i\ge1$. The inverse recursion gives
period $3^i$, mean one, and $0\le R_i\le 2^i$. Indeed each gap
$g$ admitting a parent at $y$ contributes
$3\cdot2^{-g}R_{i-1}((2^g y-1)/3)$, and the allowed gaps have
one parity. At $y=1$ the sum for $i=1$ is one. Since the index
used for $c$ is common to all parents,
$$
                    A_0 c=w,\qquad
       f_D(y)=\sum_{x\notin D:Sx=y}c(x)\ge0\quad(y\in D).
$$
All sums over parents converge absolutely. In particular
$w,c\ll x^{-1+\log_3 2}$ since $J(Sx)-1\le J(x)$.

Set $\beta_0(x)=1/x$ and $\beta_i(x)=[x>3^{i-1}]\Delta_i(x)/x$
for $i\ge1$. Then $w=\sum_i\beta_i$. The adjacent row estimate
in L14170 gives $\eta_i=\operatorname{av}|\Delta_i|
\ll_A(1+i)^{-A}$ for every $A>0$. We need logarithmic moments
of $w-c$ and of $w$ restricted to $\mathcal H_0$. Put
$$
 p_i(x)=[Sx\le3^i]\beta_i(x),\quad i\ge1,\qquad
                  w-c/b=\sum_{i\ge1}p_i .
$$
The last identity follows from the two row indices. In each
octave above $3^{i-1}$, $|\beta_i|$ has mass $O(\eta_i)$ by
periodicity. Beyond $2^{3i}3^i$, on $2^r3^i<x\le2^{r+1}3^i$,
the condition $Sx\le3^i$ forces $2^r\mid3x+1$. The retained
mass is $O(2^{i-r})$. Thus for all $A,B>0$,
$$
              \sum_x(1+\ln x)^B |p_i(x)|\ll_{A,B}(1+i)^{-A}.
$$
Also $c/b-c=O(x^{-2+\log_3 2})$. On the octave $[2^m,2^{m+1})$
the number of sites in $\mathcal H_0$ is $O(2^{(1-\delta)m})$
for some $\delta>0$ by
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_proof|L14130]].
Use the row at $l=\lfloor\epsilon m\rfloor$ for sufficiently
small $0<\epsilon<\delta$. Its contribution is
$O(2^{l-\delta m})$ and the higher differences cost
$O(\sum_{i>l}\eta_i)$. This proves both moment assertions.

## Transport to the first tilted minimum

Let $F$ restrict mass to $\mathcal H_0$, $P=I-F$, and
$\mathcal R_s=H_s A_s$ on these sites. By L14130 the first
tilted minimum is the first visit to $\mathcal H_0$, in at
most $16\log_2 x$ shortcut steps. At unselected odd sites one
step before routing does not change the result. Define
$$
 d_s=b^s Pw-c,\qquad q_s=A_s w-w=A_0(b^s w-c),\qquad
 e_s=Fw+H_s A_0d_s=H_s q_s+(I-\mathcal R_s)Fw .
$$
Both $d_s$ and $q_s$ have all logarithmic moments, uniformly
on compact $s$ ranges, since $1-b^s\le s/(3x)$ and $Sx\le2x$.

With sets acting by restriction, let $O_D=\{x\in D:Sx\notin D\}$.
Subtracting the internal parents from $Dw$ gives
$$
 H_s f_D=DFw+H_s A_0(Dd_s)+H_s A_0(O_D c).
$$
The plus sign restores exactly the parents that were subtracted
despite leaving $D$. By closure $O_D\subset\mathcal H_0$
and $x>Y/2$ on $O_D$. All errors are tails of the preceding
moment bounds, since the operators contract the first norm.
Such domains exist by taking all sites that stay in the finite
interval through the first minimum. This proves the norm
estimate and positivity of $e_s$.

## The natural mean of a discounted label

Take a bounded real $U$ on $\mathcal H_0$. Write
$f(x)=B(x)^s U(\Lambda(x))$ on all starts. We claim that $f$
has a natural mean, the same in every fixed progression of
odd sites with prescribed $g=\nu_2(3x+1)$ and prescribed class
modulo $3^i$.

To see this, stop at the first visit to
$\mathcal H_0\cap[1,Z]$, use zero if there is no visit, and
retain only the discounts at departures through $Z$. This
bounded function changes under $T$ only on a finite set. On
$\{\Lambda(x)\le Z\}$ the stopping site is correct, and the
omitted log loss is $O_s((1+\log Z)/Z)$. Indeed an omitted
departure $i$ shortcut steps before landing at $z$ contributes
at most $s\min(1/Z,2^{-i/16}/z)/3$. Split the sum at
$\lceil16\log_2 Z\rceil$. The exceptional set has upper
density tending to zero by the label law, also relatively on
each fixed progression by multiplying by its modulus.

For the approximating function, use the finite-defect mean
and odd residue comparison in the paper,
`landing_law`(d) and `odd_residue_classes` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
The first $g+1$ shortcut parities are $1,0^{g-1},1$. The
progression of stride $2^{g+1}3^i$ maps to a progression of
odd stride $3^{i+2}$. A fixed iterate has finite fibers, so
the mark agrees with its value at that image except at finitely
many starts. This proves the claim by approximation.

The pairing with $e_s$ is the absolutely convergent sum of
the differences
$$
       \sum_{x\ {\rm odd}} (w(x) f(x)-c(x)f(Sx)).
$$
Indeed $f=b^s f\circ S$ off $\mathcal H_0$, and on the
remaining sites the moment bounds apply. Truncate at $x\le X$
and use $A_0c=w$. The result is
$$
 \sum_x c(x) f(Sx)\bigl([Sx\le X]-[x\le X]\bigr).
$$
Every crossing has $x>X/2$. Replacing $c(x)f(Sx)$ by
$w(x)f(x)$ costs $o(1)$. Now expand $w=\sum_i\beta_i$.
The bound (3) of L14170 dominates the sum in $i\ge1$ uniformly.
For fixed $i$, gap $g$ contributes $O_i((1+g)2^{-g})$ in
absolute value, by summing reciprocals in its class between
$X$ and $(2^gX-1)/3$. For $g\ge2$ the first possible term
is at least $(2^g-1)/3$, so this bound includes the initial
term. Using the progression mean and partial summation, the
signed limit for that pair is
$$
  d(f)\operatorname{av}(\Delta_i)\,2^{-g-1}\ln(2^g/3).
$$
Only $i=0$ remains. Summing in $g$ gives $\kappa d(f)$.

At $s=0$ the label law identifies $e_0=\kappa\varpi$. At
positive $s$, the paper's `conditional_product_bound` in
`paper/parts/p04_backward_tree/conditional_starts.tex` applies
to the distinct odd departures before landing, all above one.
It gives $B\ge27/40$. For a landing at $z$, the site $i$ steps
before it exceeds $2^{i/16}z$ by the defining minimum. Hence
$-\ln B\le 1/(3z(2^{1/16}-1))$. This gives both comparisons.

## Uncorrected intervals

At $s=0$ on any invariant component union $E$, $H_0$ preserves
the total there and so does $\mathcal R_0$. Thus
$\sum_{x\in E}(w-c)(x)=e_0(E)=\kappa d(E)$.
For $I_X$ the incoming total is
$$
          \sum_{x\in I_X}(w-c)(x)+\sum_{x\le X<Sx}c(x).
$$
The first sum tends to $\kappa$. In the second replace $c$
by $w$ at cost $o(1)$. Only $g=1$ occurs, so the preceding
crossing calculation with the sign reversed gives
$\tfrac14\ln(3/2)$. Among $x\in I_X$, reaching one without
exit is equivalent to $Sx$ doing so, with a site outside the
box counted as failure. The incoming mass on this set is
therefore the sum of $w-c$ there. The sets increase to the
basin of one, so absolute summability gives the limit
$\kappa\rho$.
