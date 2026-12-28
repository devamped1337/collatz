---
name: theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/paths
desc: |
  Dual edge charges define a function vanishing at every
  smaller start. Thin sets of changing edges and a strict
  arrival count control the scalar after correction.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/paths

***

This proves the lower bound in
[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_index|L15494 (3)]],
using [the centered integer data](_proof.md) and
[the corrections at depth $n$](corrections.md). We assume
the logarithm bound of the [occupation estimate](occupation.md).
As in the main proof, it suffices to take $n$ large.

## 1. Edge lengths

Write $D=Q/N$. With no path to a smaller start, use the
component indicator as in Section 4 of the main proof.
For $m\ge D$ take $t=1$, $z=\kappa/m$, and zero tables.
Here $1/m\le N/Q\le(1+r)3^{-r}$ for $r\le n$.

Suppose there is a path and $m<D$. We have
$$
 W=\max_{\delta_x\ge0,\ \sum_x\delta_x\le N^2/Q}
           \operatorname{dist}_{\ell}(m,[1,m-1]),
 \qquad \ell_x=x(N/Q+\delta_x).                                 \tag{15}
$$
Indeed the paths are finite in number. For a given
distribution on them the largest expected length is obtained
by spending the full budget at a maximizer of $xp_x$.
For given charges the smallest expected length is the
shortest path length. Apply finite linear minimax to these
two simplices, setting charges zero on unused edges.

Take maximizing charges and put
$$
        t=\min(1,W),\qquad
        f_*(v)=(t-\operatorname{dist}_{\ell}(m,v))_+ .
$$
Use zero off the component. This function vanishes below $m$
and has value $t$ at $m$. Each edge on a path of length less
than one has index $x<D$ and $Tx\le2D$. Thus the positive
set lies in $[1,2D]$. We have
$$
 |f_*(x)-f_*(Tx)|\le x(N/Q+\delta_x),\qquad
             f_*(x)=f_*(Tx)\quad(x>4D).                         \tag{16}
$$

We will take either $f=f_*$ or an extension from a subgraph
preserving (16). In (5) clip the signed $e(x)$ to
$[-N/Q,N/Q]$, obtaining $e^0(x)$. The discarded part has
total absolute sum at most $\sum_x\delta_x\le N^2/Q$.
Write $h(x\bmod Q)=Qe^0(x)$ on integers $x\le4D<Q$, zero
elsewhere. Thus $|h|\le N$ and $H(h\phi)=\sum e^0(x)\phi(x)$.
The two cases below apply (10) to secure (8) with a scalar
$z=\kappa b$ in $[0,\kappa]$. By (6) and (16) this enforces
all the zeros even as soon as each smaller site is visible.

## 2. Starts below $Q^{1/6}$

Choose a finite connected subgraph $G$ through $m$, $Tm$,
and every smaller start in the component. Include the edge
$m\to Tm$ and the entire cycle if present. This can be done
with $O(m)$ leaves by joining these sites by paths from $m$,
adding one path to the cycle and that cycle when necessary.
Each connected piece outside $G$ in the component has a
unique attachment edge, since two would make a cycle outside
the one allowed. The same argument excludes any missing edge
with both endpoints in $G$.

Use $f=f_*$ on $G$. On each exterior piece extend constantly
by the value at its attachment in $G$, using zero on other
components. Only edges in $G$ can carry changes, so (16)
still holds. A shortest path tree in $G$ from $m$ drops at
most one edge and has $O(m)$ leaves. Distances in $G$ agree
with those in the component because each exterior piece
attaches once. On each root path, the positive sites form
a prefix. Up to the last positive site the sum of the
distinct edge indices is below $D$ by (15). There are thus
$O(1+\sqrt D)$ positive sites per path. Each changing edge
meets one such site, and degrees are at most three. Hence
$$
               |\operatorname{supp}h|\ll m(1+\sqrt D)\le Q^{2/3}
$$
for large $n$, since $m<Q^{1/6}$ and $D=Q/N$.
The sparse correction in (10) removes the clipped sources
with $b=b_f$.

## 3. Starts at least $Q^{1/6}$

Use $f=f_*$, so $b_f=0$. Write $h=h_++h_-$ with
$h_+\ge0$ and $h_-\le0$ the positive and signed negative
parts. If $f_*(x)>f_*(Tx)$, a shortest path to $x$ from $m$
cannot end with the edge $x\to Tx$ traversed backwards.
Once a simple path goes backwards it must continue backwards
because the outgoing edge of the new vertex has just been
used. Thus every such $x$ lies on the initial simple forward
segment from $m$. The path to the last of these sites has
length below one. The sum of its distinct edge indices is
below $D$, giving $|\operatorname{supp}h_+|\ll1+\sqrt D$.
Use the sparse correction for $h_+$.

The positive set of $f_*$ is connected by shortest paths.
In the induced finite graph let there be $v$ vertices.
There are $v-1$ or $v$ internal edges, counting both
orientations if present. In the first case all vertices
flow to the sole vertex whose outgoing edge leaves the
set. In the second all flow to its unique cycle. Choose
a common target $y$ reached inside the set. All these visits
occur before going below $m$.

We use the strict upper bound and cut lemma
(`strict_uniform_upper` and `first_visit_minima`)
of [the first-visit estimates](../../../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex).
They imply uniformly in $y$ that the number of starts up to
$X$ visiting $y$ before going below $m$ is $O(Xm^{-\eta})$
for some absolute $\eta>0$. Indeed, each such start either
lies on the cycle containing $y$ or arrives strictly at the
cut site $z$ of the decomposition. That site occurs no later
than the visit to $y$, so $z\ge m$. The strict count is
$O(X/z)$ and the reciprocal tail over those cuts is
$O(m^{-\eta})$. The cycle sites at least $m$ have the same
reciprocal bound, and those up to $X$ count at most $X$
times that sum.

Taking $X=2D$, the positive set thus has size
$O(Dm^{-\eta})$. The support of $h_-$ consists of
predecessors of this set, at most two per site. By the
second moment in Section 2 of the correction proof,
$$
 0\le-\nu(h_-)\ll N\sqrt{NDm^{-\eta}/Q}
                    =N m^{-\eta/2}=o(1).
$$
Use (10) for $h_-$ with its scalar term. This gives
$b=-\nu(h_-)/\kappa\in[0,1]$ for large $n$, as required.

## 4. Keeping a positive scalar

If $t\le mQ^{-1/6}$, raise $b$ to $t/m$ when needed by the
second variant of (10). Otherwise $m<Q^{1/6}$, so we are
in Section 2, and $m$ must be odd. Indeed for even $m$ the
single edge to $m/2$ would give $t\le m(N+N^2)/Q$.
Now $y=Tm$ is prime to three and $y\le2m$.

Take $R=Q^{7/40}$. By (9) there are $\gg R$ units $z_0$ in
$(3Ry/8,Ry]$ with strict arrivals at $y$ in the time
window of (9). The sites on these paths are bounded by
$$
 (Ry+1)(3/2)^{H_0}
   \le m Q^{(7/40)(1+\log_2(3/2)/\gamma)+o(1)}
   < m Q^{3/4},
$$
since $Tx+1\le(3/2)(x+1)$ and $\log_2 3<8/5$.
The cost of each path together with $m\to y$ is
$O(mN^2 Q^{-1/4})=o(t)$ by (15), since there are
$O(N)$ edges, with multiplicity at most two. By (16),
$f(z_0)\ge t/2$.

At most $O(mN)$ of the indicated $z_0$ lie in $G$.
Their paths to first arrival must stay in $G$ by the
single attachment property. Remove the outgoing edge
of $y$ in $G$ if present. The vertices that flow to $y$
in this graph form a tree rooted at $y$. Every remaining
incoming neighbor of a vertex in the tree also flows
to $y$, and each nonroot vertex already has its outgoing
edge in the tree. Thus it has $O(m)$ leaves since deleting
one edge adds at most two leaves. Each depth contributes
$O(m)$ vertices and only $O(N)$ depths are used.

As $mN=o(R)$, there remain $\gg R$ such $z_0$ outside $G$.
Their pieces have the attachment directed into $G$,
so every visitor to $z_0$ stays in the same piece up to
that visit, with the same $f$ value. By (9) the strict
visitors to $z_0$ have lower density $\gg1/z_0$.
A start can be counted only a bounded number of times.
For two strict visits separated by $j$ steps, the earlier
site exceeds $2^{j/16}$ times the later site. Their ratio
is less than $8/3$, so $j<32$. The union therefore has
lower density $\gg R/(Ry)\gg1/m$. Throughout this union
$f\ge t/2$, giving $b_f\gg t/m$. This proves the scalar
floor and completes (3).
