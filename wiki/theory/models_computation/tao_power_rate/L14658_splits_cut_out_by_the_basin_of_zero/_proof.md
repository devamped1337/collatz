---
name: theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_proof
desc: |
  Iterating the map to zero gives the elements of the basin and
  the largest one of each denominator. Two remaining maps are
  separated by an extremal point. Along the bits of a separating
  point the counts of one side stop and the others grow
  linearly, which leaves weight for the wanted split.
tags: []
sources: []
created: 2026-12-24T11:11:23Z
updated: 2026-12-24T11:11:23Z
---

# theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|L14658]].
The proof uses the weights and distances of
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]],
the definitions of
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
and one bound from the proof of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]].
Here $T0=0$, and $T$ on $\mathbb Z[1/3]$ is the restriction of the
same map on the 2-adic integers. A nonzero integer never reaches
$0$: a nonzero even integer has a nonzero half, and $3x+1\ne0$ for
an integer $x$. Write $J_m(x)$ for the number of odd sites before
date $m$.

## 1. The elements that reach zero

Let $x\in\mathbb Z[1/3]$ have its odd sites before date $t$ at the
dates $t_1<\cdots<t_J$. By induction on $t$,
$$
 T^tx=2^{-t}\Bigl(3^Jx+\sum_{r=1}^J3^{J-r}2^{t_r}\Bigr).          \tag{1}
$$

Let $x\in B$ be nonzero and let $t\ge1$ be the first date with
$T^tx=0$. By (1), $x=-\sum_r2^{t_r}/3^r$, and $J\ge1$ since
$x\ne0$. The site $y=T^{t-1}x$ is nonzero and $Ty=0$, so $y$ is
odd and $y=-1/3$. Hence $t_J=t-1$. All later sites are $0$, so the
$t_r$ are all the odd dates. The term $2^{t_J}/3^J$ is the only one
with denominator $3^J$, so $3^J$ is the reduced denominator of $x$.

Conversely let $x=-\sum_{r=1}^J2^{t_r}/3^r$ with $J\ge1$ and
$0\le t_1<\cdots<t_J$. The reduced numerator is
$-\sum_r3^{J-r}2^{t_r}$. If $t_1>0$ it is even, and $Tx$ is the same
expression with every $t_r$ lowered by one. If $t_1=0$ it is odd, and
$$
 Tx=\frac{3x+1}2=-\sum_{r=1}^{J-1}\frac{2^{t_{r+1}-1}}{3^r},
$$
an expression of the same form with $J-1$ terms, which is $0$ if
$J=1$. In both cases the largest exponent has dropped by one, or
the value is $0$ and the largest exponent was $0$. After $t_J+1$
steps the value is $0$. This proves (a).

Since $t_r\ge r-1$ in (a), an element of $B$ with reduced
denominator $3^b$, $b\ge1$, is at most
$$
 -\sum_{r=1}^b\frac{2^{r-1}}{3^r}=-\rho_b,\qquad
 \rho_b=1-(2/3)^b,                                               \tag{2}
$$
and $-\rho_b$ is itself in $B$. This is the largest preimage of
zero of L14562.

## 2. From a prefix to a point

Let the prefix $r$ of length $N$ have exactly the classes $A$ and
$A^c$, with remaining maps $\beta(v)=3^pv+C$ on $A$ and
$\beta'(v)=3^qv+K$ on $A^c$. They are distinct maps in $G$. For
every $x\in\mathbb Z[1/3]$ and $u=r+2^Nx$, the formula for the
remaining maps in L14561, which holds for every 2-adic tail, gives
$T^N\alpha_i(u)=\beta(x)$ for $i\in A$ and
$T^N\alpha_i(u)=\beta'(x)$ for $i\in A^c$. Since $T0=0$,
$\alpha_i(u)\in B$ if and only if $T^N\alpha_i(u)\in B$.

It remains to find $x$ for which exactly one of $\beta(x)$,
$\beta'(x)$ is in $B$. Take an integer $D>\max(0,p,q)$ so large
that $3^{D-p-1}C$ and $3^{D-q-1}K$ are integers, and put
$$
 h=\frac{C+\rho_{D-p}}{3^p}=\frac{C+1}{3^p}-\frac{(2/3)^D}{2^p},
 \qquad
 k=\frac{K+\rho_{D-q}}{3^q}=\frac{K+1}{3^q}-\frac{(2/3)^D}{2^q}.
$$
As functions of $(2/3)^D$ these are two affine functions. They are
distinct, since the slope determines the exponent and the constant
term then determines the intercept. So $h\ne k$ for all large $D$.
Suppose $h<k$; the other case is the same with the two maps
exchanged. Put $x=-h$. The reduced denominator of $\rho_{D-p}$ is
$3^{D-p}$, larger than that of $C$, so the reduced denominator of
$x$ is $3^D$. Now $\beta(x)=-\rho_{D-p}\in B$. The reduced
denominator of $\beta'(x)=3^qx+K$ is $3^{D-q}$, and
$$
 \beta'(x)=-3^qh+K>-3^qk+K=-\rho_{D-q}.
$$
By (2), $\beta'(x)\notin B$. So $u=r-2^N\min(h,k)$ has the property
in (b). This proves (c). A split of positive weight is attainable by
L14563, so one implication of (b) follows.

## 3. From a point to a prefix

Let $u\in\mathbb Z[1/3]$, and suppose that $\{i:\alpha_i(u)\in B\}$
is $A$ or $A^c$. Exchange the names if needed, so that it is $A$.
For each $m$ let $0\le r<2^m$ be the residue of $u$ modulo $2^m$,
and let
$$
 \beta_i(v)=T^m\alpha_i(r)+3^{H_i(m)}v,\qquad
 H_i(m)=a_i+J_m(\alpha_i(r))=a_i+J_m(\alpha_i(u)),
$$
be the remaining maps. Constants below depend on the list and on
$u$, but not on $m$.

**Counts.** If $i\in A$, the path of $\alpha_i(u)$ reaches $0$ and
has no odd site after that. So $H_i(m)$ is constant for large $m$.
If $i\in A^c$, the path never reaches $0$. Each odd site removes a
factor three from a denominator larger than one, and a nonzero
numerator cannot be halved forever. So the path reaches an integer
$z$ at some date, and $z\ne0$. On nonzero integers an even step
halves the absolute value and an odd step at most doubles it. If the
next $n$ steps contain $w$ odd ones, then
$$
 1\le|T^nz|\le|z|\,2^{2w-n},
$$
so $w\ge n/2-O(1)$. Therefore
$$
 H_i(m)=O(1)\quad(i\in A),\qquad
 H_i(m)\ge m/2-O(1)\quad(i\in A^c).                              \tag{3}
$$
For large $m$ no index of $A$ is in one class with an index of
$A^c$, since coalesced indices have equal adjusted counts.

**Distances.** Write $d_{ij}^{(m)}$ for the distance of $\beta_i$
and $\beta_j$. The next step is
$$
 0\le d_{ij}^{(m)}-|H_i(m)-H_j(m)|=O(\sqrt m).                    \tag{4}
$$
The proof of L14563 shows that a distance is at least the absolute
difference of the exponents. This is the lower bound.

For the upper bound let $3^D$ be the reduced denominator of $u$. The
number $R=3^D(r-u)/2^m$ is an integer, and since $\alpha_i(r)$ and
$\alpha_i(u)$ have the same first $m$ parities,
$$
 T^m\alpha_i(r)=T^m\alpha_i(u)+3^{H_i(m)-D}R .
$$
For large $m$ the site $T^m\alpha_i(u)$ is an integer, and
$H_i(m)\ge a_i$. So there is an integer $E\ge0$, independent of $m$,
for which $3^E\beta_i$ has integral coefficients for every $i$ and
all large $m$. The exponents are $O(m)$ and the intercepts are
$2^{O(m)}$ in absolute value.

Read further fair bits after the prefix. Let $S$ be the number of
further bits until all the maps have integral coefficients. By the
proof of L14563 each map needs at most $E$ further odd sites, and
its next parity is fair given the bits already read. So
$\Pr(S>l)=O((1+l)^E2^{-l})$, uniformly in $m$, and by the same proof
$d_{ij}^{(m)}$ is the mean of the distance of the two maps at the
time $S$. At $S=l$ the exponents are $O(m+l)$, the intercepts are
$2^{O(m+l)}$ in absolute value, and the difference of the exponents
is at most $|H_i(m)-H_j(m)|+l$ in absolute value. Write the map of
larger exponent as an affine function of the other. Its intercept is
again $2^{O(m+l)}$ in absolute value. Section 1 of the proof of
L14401 bounds the excess of the distance over the difference of the
exponents by $O(\sqrt{\ln(2+|I|)})$ for the intercept $I$ of the
pair. So the distance at $S=l$ is at most
$$
 |H_i(m)-H_j(m)|+l+O(\sqrt{1+m+l}) .
$$
Taking the mean gives (4).

**Weights.** Fix a large $m$. Choose $k\in A$ with $H_k(m)$ largest
and $j\in A^c$ with $H_j(m)$ least. By (3) and (4),
$d_{kj}^{(m)}\ge m/2-O(1)$. Apply the distance formula of L14563 to
the distinct maps among the $\beta_i$, each taken with all the
indices that share it. The splits of these classes that separate $k$
from $j$ have total weight $d_{kj}^{(m)}$. By (3), $\{A,A^c\}$ is one
of them.

Any other such split puts some $i\in A$ on the side of $j$ or some
$i\in A^c$ on the side of $k$. For $i\in A$ the splits with $k$ on
one side and $i,j$ on the other have total weight
$$
 \tfrac12\bigl(d_{ki}^{(m)}+d_{kj}^{(m)}-d_{ij}^{(m)}\bigr).
$$
For large $m$, $H_i\le H_k\le H_j$ at date $m$, so the same
expression in the absolute differences of the counts is zero. By (4)
the weight is $O(\sqrt m)$. For $i\in A^c$ the splits with $j$ on one
side and $i,k$ on the other have weight
$\tfrac12(d_{ij}^{(m)}+d_{kj}^{(m)}-d_{ik}^{(m)})$, and
$H_k\le H_j\le H_i$, so this is also $O(\sqrt m)$. There are fewer
than $s$ choices of $i$. For large $m$ the split $\{A,A^c\}$ of the
remaining maps therefore has weight at least
$m/2-O(\sqrt m)>0$.

By L14563 it is attainable for the remaining maps: some further
string of bits leaves exactly these two classes. Append this string
to the bits of $r$. The result is a prefix at which the classes of
the original list are exactly $A$ and $A^c$. So the split is
attainable, and $w_A>0$ by L14563. This proves (b).
