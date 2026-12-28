---
name: theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_proof
desc: |
  Follow one binary class along its odd orbit. On escape
  cut the inverse tree at two light layers, then replace
  the root by an affine function of one integer chosen
  to make all the neighboring paths meet.
tags: []
sources: []
created: 2026-12-25T05:53:34Z
updated: 2026-12-25T05:53:34Z
---

# theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_index|L15312]].
The reciprocal sum in L6000 is used only on escape.
The simultaneous first visits in L13804 are used only
to choose the replacement for the root in Section 4.

## 1. A binary class at a finite height

The parent with gap $g$ of a positive odd $y$ exists exactly
when $2^g y\equiv1\bmod3$. Then $x=(2^g y-1)/3$ is positive
and odd, and
$$
 (3/2^g)^s w(y)=\rho(x)w(x),\qquad
 \rho(x)=(1+1/(3x))^{-s}.
$$
Consequently for any $|f|\le1$ on the positive odds,
$$
 W\int(Kf-f)\,d\mu_E
 =\sum_x w(x)f(x)
   \big[\rho(x)(1_E(Sx)-1_E(x))+(\rho(x)-1)1_E(x)\big].
$$
The series converge absolutely. Since $0\le1-\rho(x)\le s/(3x)$,
the absolute error after division by $W$ is at most
$e=B/W+s/(3m)$.

Take $f=1_{C_h(b)}$ with $h>g(b)$. All members have the same
gap $g(b)$, so at most one parent in the sum for $K$ contributes.
Its image must be in $C_{h-g(b)}(Sb)$. Hence
$$
  \mu_E(C_h(b))\le(3/2^{g(b)})^s\mu_E(C_{h-g(b)}(Sb))+e .
$$
Iterating while $h>H_t$ gives (1) of the statement.

On a cycle,
$$
  1=(3^p/2^D)\prod_{\rm lap}(1+1/(3x)),
$$
so $3^p<2^D$. The $a_i$ are summable since each subsequent
lap multiplies them by $2^{-c_bD}$. For $h$ beyond the initial
transient use the largest $t$ at the end of the transient plus
whole laps with $H_t<h$. Then $h-H_t\le D$ and
$a_t\ll_b2^{-c_bh}$. This gives (2), increasing the constant
for smaller $h$.

For any sequence in the tests, (2) on a periodic tail first
gives $\mu_{E_n}(C_n(b))\to0$. It also bounds the upper limit
at $b$ modulo $6^h$ by $O_b(2^{-c_b h})$ for fixed $h$, since
that class lies in $C_h(b)$. Either positive concentration
therefore implies escape. Indeed any repeated integer gives a
periodic tail, and a sequence of distinct positive integers
tends to infinity.

## 2. Fixed measures and the component weights

The branch domains of $K$ are open and closed in the stated
product. Each inverse map is continuous on its domain, and
the series is uniformly bounded on the unit ball by a geometric
series. In particular $K$ preserves continuity. Any weak limit
of $\mu_{E_n}$ with $e\to0$ is fixed by $K^*$ by Section 1.

For a probability $\lambda$ fixed by $K^*$, test a singleton at a
positive odd integer $x$ diagonally embedded in the product.
This is permitted by shrinking continuous class indicators to
the singleton and using bounded convergence. A contributing
target must equal $(3x+1)/2^g$ in both coordinates. Oddness
in the binary coordinate forces $g=g(x)$, leaving exactly $Sx$.
Thus
$$
      \lambda\{x\}=(3/2^{g(x)})^s\lambda\{Sx\}.                \tag{3}
$$
The lap calculation forces zero mass throughout each periodic
basin.

On escape all shortcut sites are distinct, since any repeat
would give a periodic odd tail. By
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 applied to each finite prefix with lower bound one]],
the sum of reciprocals of these sites is finite. Thus $Q$ is
finite, $Q(x)\ge x$, and
$$
 Q(Sx)=3Q(x)/2^{g(x)},\qquad
 q(x)=(3/2^{g(x)})^s q(Sx).
$$
Comparing (3) with the last identity shows that
$\lambda\{x\}/q(x)$ is constant on each escaping component.
Conversely $0<q(C)<\infty$ by
$q(x)\le w(x)$. All parents of a site of $C$ belong to $C$,
so summing the identity over parents shows that $q/q(C)$
is fixed. In particular
$$
   \sum_{y\in A}q(y)K1(y)=\sum_{x\in C:Sx\in A}q(x)
                  \quad(A\subseteq C).                        \tag{4}
$$

## 3. Two cuts in the tree

Suppose $b$ escapes. For a large integer $n$ put
$r=S^{4n}b$ and $L_i=\{x:S^i x=r\}$ on positive odds.
These layers are disjoint because $r$ cannot return to itself.
In each of the two lists of layers with indices $[n,2n]$
and $[5n+1,6n+1]$, at least half contain no integer at most
$n/2$. The total $q$-mass of those layers is bounded by
$\sum_{x>n/2}x^{-s}=O(n^{1-s})$. Averaging separately gives
integers $l\in[n,2n]$ and $u\in[5n,6n]$ such that
$$
                     q(L_l)+q(L_{u+1})=O(n^{-s}).
$$
Mark the set
$$
             A=\bigcup_{i=l}^u \{x\in L_i:x\le 2^n\}.
$$
Each fixed $x\in C$ eventually belongs to $A$. Indeed if
$S^d x=S^j b$, then $S^{4n+d-j}x=r$ for $4n\ge j$.
By summability $q(A)\to q(C)$, without needing nested sets.

An exit from $A$ starts in $L_l$ or at $x>2^{n-1}$ since
$Sx\le2x$. An arrival from outside starts in $L_{u+1}$ or
at $x>2^n$. Hence the sum of the two crossing masses for $q$
is $O(n^{-s}+2^{(1-s)n})=O(n^{-s})$. The cut at $u+1$
is needed even though only sites of depth at most $u$ are
marked.

## 4. One replacement for the root

For $x\in A$ write $i=i_x$ for its depth and $h=h_x$ for
the number of halvings to $r$, so $T^h x=r$ and $J_h(x)=i$.
The odd numerators are at most four times their inputs.
Multiplication gives $2^h r\le4^i x$, hence
$h\le n+2i\le13n$. Put $G=7n$. For a positive integer $v$ set
$$
 Y=r+2^n3^G v,\qquad
 z_x=x+\frac{2^h}{3^i}(Y-r)
     =x+2^{h+n}3^{G-i}v,\qquad E_n=\{z_x:x\in A\}.             \tag{5}
$$
Each $z_x$ agrees with $x$ modulo $6^n$. The residues modulo
$2^n$ already distinguish all the marked sites. For any integer
$w$ adding $2^t w$ to a start preserves the first $t$ parities
and adds $3^{J_t}w$ to the image at $t$, by induction on the
steps. This also holds on signed integers with the same two
formulas. Thus $T^h z_x=Y$ with count $i$, preserving the
$i$ odd gaps since $Y$ is odd. In particular $Sz_x=z_{Sx}$
when $Sx\in A$, by (5) with one fewer odd step.

For each integer $|d|\le2^n$, take $t=h+n$ steps from
$z_x+d$. With $j=J_t(x+d)$ the shift formula gives
$$
 J_t(z_x+d)=j,\qquad T^t(z_x+d)=3^a v+c,\qquad
 a=G-i+j,\quad c=T^t(x+d).                                  \tag{6}
$$
Here $0\le a\le21n$ and $|c|\le2^{15n+1}$ since $t\le14n$,
$|x+d|\le2^{n+1}$, and $|Tw|\le2|w|$ for integer $w$.

Use [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (3) with the simultaneous equality (1)]]
at target one, with no ternary digits prescribed. Take
$X=2^{Mn}$ and use parameters $Mn$ and $21n$ for the binary
logarithm and the exponent bound, respectively. Put
$p=\lfloor Mn/8192\rfloor$. Fix an absolute integer $M>100$
large enough that $21/M$ is below the admissible constant
in that result. The positive lower bound supplies one integer
$X/4+2^{21n}<v<X-2^{21n}$ for which all integers
$w=3^a v+c$ with $0\le a\le21n$ and $|c|\le2^{21n}$ have
a common pair
$$
                        (T^p w,\ a+J_p(w)).
$$
They first hit one together in $O(n)$ steps, using the bound
there for $v$ itself. They are all above $X/4$, so the merger
precedes that visit since $T^p w\ge w/2^p$. All starts in
(6) exceed $2^{h+n}v-2^n$, so none can visit one during its
initial $t$ steps. At date $t+p$ their odd counts are
$$
           j+J_p(w)=a+J_p(w)-G+i .
$$
For a given $x$ this is independent of $d$, and all sites
agree. This proves the interval assertion with both clocks.
The initial lengths $t$ can differ between centers.

## 5. The weight of the lifted set

By (5) all bit lengths are comparable to $n$. Also
$2^h/3^i=Q(x)/Q(r)$ by Section 2. The additive term $x$
in (5) is at most $1/v$ times the displacement. Thus uniformly
on $A$,
$$
   w(z_x)=\left(\frac{Q(r)}{Y-r}\right)^s q(x)(1+O(1/v)).
$$
Consequently for each fixed $x\in C$ the mass of $z_x$ tends
to $q(x)/q(C)$. The single lift of $b$ suffices for the binary
test. For any fixed $h$, the class masses modulo $6^h$ tend
to those of $q/q(C)$ by (5), the uniform relative estimate,
and $q(C\setminus A)\to0$. Shrinking the classes about $b$
then gives exactly $q(b)/q(C)$ in the iterated test.

With $W$ computed on $E_n$, let $U$ be the weight of exits
and $P$ the weight of all parents of $E_n$, including internal
ones. Preservation of internal arrows gives
$U/W=O_b(n^{-s})$ by Section 3. For $Sz=z_x$ we have
$z\ge z_x/2\ge m/2$. Hence the parent identity of Section 1
gives
$$
 \frac PW=\int K1\,d\mu_{E_n}+O(1/m)
          =\frac{\sum_{x\in A}q(x)K1(x)}{q(A)}+O(1/v+1/m).
$$
Here $K1$ is bounded and depends only on the class modulo three.
By (4) the numerator differs from $q(A)$ by the incoming
$q$-mass minus the outgoing $q$-mass. Thus $P/W=1+O_b(n^{-s})$.
The internal weight is $W-U$, so $B=P-W+2U$ as required.

## 6. Earlier visits from a missing neighbor

Fix $x\in A$ and abbreviate $z=z_x$. Suppose $y=z-d$ is odd
with $0<d\le2^n$ and reaches some $S^jz$ with $0\le j<n$.
Since $i\ge n$, this site occurs before the arrival at $Y$
and is greater than one. Both $y$ and $z$ first hit one at
the same date by Section 4. Their visits to this site must be
simultaneous, by subtracting its own first hitting time from
that common date. They therefore agree at date $h$ at $Y$.
Their counts there also agree since they agree at $t+p$ in
both site and count and share the segment from $h$ onward.

Subtract $2^{h+n}3^{G-i}v$ from $y$. The shift identity and
$J_h(y)=i$ show that $T^h(x-d)=r$ with exactly $i$ odd
departures. Thus $x-d$ is positive, as nonpositive integers
stay nonpositive. It is odd, at most $2^n$, and its image
at date $h$ is odd, so $x-d\in L_i\cap A$. Its lift in (5)
is precisely $y$. This proves the asserted avoidance for
all missing left neighbors.
