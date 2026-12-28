---
name: theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/corrections
desc: |
  A potential for the fair affine walk removes many small
  sources at once. A change on the last digit can keep the
  scalar fixed when the sources are sparse.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/corrections

***

Use $Q=3^n$, $N=n+1$, and $D=Q/N$ as in the
[proof](_proof.md). Write $H$ for Haar probability on
$\mathbb Z_3$. The operator $P$ takes a fair step to
$v/2$ or $(3v+1)/2$ independently of parity. Its stationary
law is $\nu$. Its adjoint $K$ sends tests of depth $r$ to
depth at most $r+1$. These are the operators of
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|L15442]].

## 1. The correction to be constructed

Let $h$ be real of depth $n$ with $|h|\le N$. Use
representatives $1,\ldots,Q$ and write $S$ for its support.
We consider two cases.

- **Small sum.** $\sum_{y\in S} y\le2Q$.
- **Short interval.** $S\subset[1,4D]$. This case uses the
  [occupation estimate](occupation.md) under Bugeaud–Laurent
  Theorem 3.

For all sufficiently large $n$ there is a linear functional
$D'$ of total zero on depth $n$ tests with
$$
 \begin{aligned}
 D'(\phi-K\phi)&=-H(h\phi)+\nu(h)H\phi
                 &&(\operatorname{depth}\phi<n),\\
 |D'_r(i)|&\ll (1+r)3^{-r}
                 &&(0\le r\le n).                              \tag{10}
 \end{aligned}
$$
The following variants have the same entry bound.

- If $|S|\le Q^{2/3}$ one can omit the term $\nu(h)H\phi$.
  This includes the small sum case, since $|S|\le2\sqrt Q$.
- One can add $-\kappa\tau H\phi$ to the identity for
  $|\tau|\le Q^{-1/6}$, also after omitting the term above.

To obtain the basic identity put
$$
 g=-\sum_{k\ge0}(P^k h-\nu(h)),\qquad D'(\phi)=H((g-Hg)\phi).
$$
Two initial states driven by the same fair choices agree at
depth $n$ after $n$ odd branches. Coupling to a stationary
start, the difference in expectations after $k$ steps is
at most $2N\Pr(\operatorname{Bin}(k,1/2)<n)$. At $k>4n$
this is $O(Ne^{-c k})$ by the binomial tail bound. The
series converges uniformly. Since $(I-P)g=-h+\nu(h)$ and
$P1=1$, adjunction gives the identity.

## 2. Adjusting the last digit

The density of $\nu$ relative to $H$ at depth $j$ is
$R_j$ of
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]].
Indeed the successive gaps between ones in the stationary
series have masses $2^{-a}$ at $a\ge1$. Let $\Delta=R_n-R_{n-1}$.
By conditional expectation and L13779 (a), (b),
$$
 \begin{aligned}
 H(\Delta^2)&=H(R_n^2)-H(R_{n-1}^2)\gg1,\qquad H(R_n^2)\ll N,\\
 H(|\Delta|^p)&\ll_p a_p^n,\qquad
            a_p=3^{p-1}/(2^p-1)\quad(p>2).
 \end{aligned}
$$
Interpolation gives $H|\Delta|\gg_p a_p^{-n/(p-2)}$.
As $p\downarrow2$ the ratio $\ln(a_p)/(p-2)$ tends to
$\ln3-\tfrac43\ln2<(\ln3)/6$, by $3^5<2^8$. Fix such
a $p>2$ giving a strict margin.

Subtract from $\operatorname{sgn}\Delta$ its Haar conditional
expectation at depth $n-1$, obtaining $u$ of norm at most
two. For every tested $\phi$, $H(u\phi)=0$. Also for some
absolute $\xi>0$,
$$
                  \nu(u)=H|\Delta|\gg Q^{-1/6+\xi}.
$$
When $|S|\le Q^{2/3}$, Cauchy–Schwarz gives
$|\nu(h)|\ll N\sqrt{N|S|/Q}\le N^{3/2}Q^{-1/6}$.
Add to $h$ a multiple of $u$ to change $\nu(h)$ by
$-\nu(h)$ in this case, or by $-\kappa\tau$ for the second
variant. The change to $h$ is exponentially small in
supremum norm. Its own centered potential is exponentially
small too, by direct summation through $4n$ and coupling
thereafter. Hence it suffices to prove the entry estimates
for the original $h$.

## 3. A bound by counting affine words

Assume $k\le n$. For an initial representative $v$, any word
with $j$ odd branches at dates $0\le i_1<\cdots<i_j<k$
ending at representative $y$ satisfies
$$
 3^j v+B=2^k y+aQ,\qquad
 B=\sum_{l=1}^j3^{j-l}2^{i_l},\qquad 0\le B\le3^k-2^k<Q.
$$
The maximum is obtained with every branch odd. At fixed $k,j$
even $B\bmod 2^k$ determines the word. Its valuation at two
gives the first position for $j>0$. Subtract that known term
and repeat. Thus at each $j$ each wrap integer $a$ admits
at most one word. The same holds for each $y$ since it
determines $B\bmod Q$.

For $y\le Q2^{-k/2}$ there are $O(1+2^{k/2})$ possible
values of $a$ at each $j$. In the small sum case at most
$2\cdot2^{k/2}$ larger $y$ belong to $S$. This proves
$$
                \|P^k|h|\|_\infty\ll N(k+1)2^{-k/2}.             \tag{11}
$$
For $n<k\le4n$ use (11) at $n$ and contraction. Also
$\nu(|h|)$ is at most the right side at $n$ by stationarity.
We get $\|g\|_\infty\ll N$.

In addition $H|g|\ll e^{-c n}$ for some $c>0$. Indeed for
$k\le n/4$, given the word the endpoint from Haar input is
uniform on one class modulo $3^j$. Its probability of landing
in $S$ is at most $3^k|S|/Q\le2\cdot3^{-n/4}$. For later
terms use (11), contraction, and coupling as above. At
$r\le c n/(2\ln3)$ the first norm controls the entries of
$D'$ by $O(3^{-r})$. At larger depths the supremum bound
gives $O(N3^{-r})=O((1+r)3^{-r})$, proving (10) for small
sum.

## 4. Coarse entries for the short interval

Suppose $S\subset I=[1,4D]$ in the representatives. The
[occupation estimate](occupation.md) gives
$\sup_v\sum_{k=0}^{4n}P^k{\bf1}_I(v)\ll1$.
Integrating against $\nu$ gives $\nu(I)\ll1/N$.
Thus $\|g\|_\infty\ll N$, sufficient for $r>c_0 n$ with
any fixed $c_0>0$.

For $M=3^r$ put $\psi=M{\bf1}_{i\bmod M}-1$.
Then $M D'_r(i)=H(\psi g)$. We bound
$\sum_{k\le4n}|H(\psi P^k h)|$ for $r\le c_0 n$.
When $k\le n/2$, replace $h$ by its Haar conditional
average at depth $r+k$. This leaves the pairing unchanged
because $K^k\psi$ has that depth. For $c_0<1/4$ the new
function is bounded in modulus by
$$
                  N(4/N+3^{r+k-n})\ll1 .
$$
Thus the dates $k<A(r+1)$ cost $O_A(1+r)$ in total for
fixed large $A$, choosing $c_0$ small and $n$ large enough
that these dates lie below $n/2$.

For $A(r+1)\le k\le 4n$ write $h'$ for the averaged function
up to $n/2$ and the original one later. Then
$$
                |H(\psi P^k h')|\ll k^{-4}\|h'\|_\infty .
$$
To see this, sample a positive integer $x$ on the full
period of length $2^k Q$. Its first $k$ shortcut parities
are fair and independent of its class modulo $Q$ by the
parity bijection and coprimality. Hence the pairing is the
average of $\psi(x)h'(T^k x)$. Divide into full blocks of
length $2^k$ and apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
at time $k$, step one, and exponent four. Taking $A$ large
puts $M$ below the permitted power of $2^k$ and absorbs
the $O(M2^{-k})$ class counting error. The sum up to
$n/2$ is bounded, and the later sum costs $O(Nn^{-3})$.
This proves (10) for a short interval.
