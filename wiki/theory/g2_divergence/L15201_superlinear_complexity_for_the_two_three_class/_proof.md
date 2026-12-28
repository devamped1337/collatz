---
name: theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_proof
desc: |
  Write the state at time t as a bounded sum of fixed
  generators, one per distinct arc of a compressed graph of words.
  The integral sum lemma of L13796 then gives a recent time with a
  small state, and a maximization handles signed states.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_proof

[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_index|..]]

***

This proves the six clauses of
[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_index|L15201]].
The only result used from elsewhere is the lemma on a recent term in
an integral sum on the
[[theory/g2_divergence/L13796_superlinear_parity_complexity/support|support page of L13796]],
quoted in section 2. Its proof uses the finite-place rational Subspace
Theorem. Everything else is derived here. All logarithms are binary.

## 0. Notation

Fix a system of the $(2,3)$-class with alphabet $\mathcal A$ and
letters $e=(\alpha_e,\ell_e,c_e)$, $\ell_e\ge1$, $0\le\alpha_e\le\ell_e$.
For a finite word $u=u_0\cdots u_{k-1}$ put
$$
 \ell(u)=\sum_j\ell_{u_j},\quad \alpha(u)=\sum_j\alpha_{u_j},\quad
 A_u=3^{\alpha(u)},\quad D_u=2^{\ell(u)},\quad \rho_u=D_u/A_u ,
$$
and define the integer $C_u$ by $C_\varnothing=0$ and
$C_{ue}=3^{\alpha_e}C_u+D_uc_e$. Put $F_u(x)=(A_ux+C_u)/D_u$. For a
history with word $w$ write $\rho_\tau=\rho_{w[0,\tau)}$ and
$S_\tau=\rho_\tau x_\tau$. Put
$$
 c^*=\max_e\frac{|c_e|}{3^{\alpha_e}},\qquad
 \kappa=\max_e\max(\ell_e,\alpha_e\log3),\qquad
 R=\max\Big(2,\max_e\frac{3^{\alpha_e}}{2^{\ell_e}}\Big),
$$
$K_0=1+Rc^*/(R-1)$ and $\lambda=\log R>0$. Write $p_N(j)$ for the
number of distinct words $w[\tau,\tau+j)$ with $0\le\tau<N$.

## 1. Four elementary facts

**(1.1) Affine form.** For $\tau\le\tau'$ and $u=w[\tau,\tau')$,
$x_{\tau'}=F_u(x_\tau)$. Indeed
$F_{ue}(x)=(3^{\alpha_e}F_u(x)+c_e)/2^{\ell_e}
=(3^{\alpha_e}A_ux+3^{\alpha_e}C_u+D_uc_e)/(D_u2^{\ell_e})$, which is
the recursion.

**(1.2) The weighted state.** From
$x_{\tau+1}=(3^{\alpha}/2^{\ell})(x_\tau+c/3^\alpha)$ for the
letter $(\alpha,\ell,c)=w_\tau$,
$$
 S_{\tau+1}-S_\tau=\rho_\tau\frac{c_{w_\tau}}{3^{\alpha_{w_\tau}}}. \tag{1}
$$
Over a piece $u=w[\tau,\tau')$, since $\rho_{\tau'}=\rho_\tau D_u/A_u$
and (1.1),
$$
 S_{\tau'}-S_\tau=\rho_\tau\frac{C_u}{A_u},\qquad
 \frac{C_u}{A_u}=\sum_{j<|u|}\rho_{u[0,j)}\frac{c_{u_j}}{3^{\alpha_{u_j}}}. \tag{2}
$$
The second identity holds for every finite word $u$ over $\mathcal A$,
whether or not it occurs in $w$. Both sides vanish for the empty word,
and dividing the recursion for $C_{ue}$ by $A_{ue}=3^{\alpha_e}A_u$
gives $C_{ue}/A_{ue}=C_u/A_u+\rho_uc_e/3^{\alpha_e}$.

**(1.3) Repeats.** If $w[\tau,\tau+k)=w[\tau',\tau'+k)=u$, then
subtracting the two forms (1.1) gives
$D_u(x_{\tau'+k}-x_{\tau+k})=A_u(x_{\tau'}-x_\tau)$. As $A_u$ is odd
and the states are integers, $2^{\ell(u)}\mid x_{\tau'}-x_\tau$. Next
let the states be distinct and $k=m$, so $\ell(u)\ge m$. Two times
with the same factor of length $m$ and both states of absolute value
below $2^{m-1}$ would have a nonzero difference below
$2^m\le2^{\ell(u)}$ divisible by $2^{\ell(u)}$. Hence
$$
 \#\{\tau\ge0:\ |x_\tau|<2^{m-1}\}\le p_w(m). \tag{3}
$$

**(1.4) Growth.** $|x_{\tau+1}|=(3^\alpha/2^\ell)|x_\tau+c/3^\alpha|
\le R(|x_\tau|+c^*)$, and $Rc^*+K_0\le RK_0$, since
$(R-1)K_0=R-1+Rc^*\ge Rc^*$. So
$|x_{\tau+1}|+K_0\le R(|x_\tau|+K_0)$, that is
$$
 \phi_{\tau+1}\le\phi_\tau+\lambda,\qquad \phi_\tau=\log(|x_\tau|+K_0). \tag{4}
$$
Here $\phi_\tau$ is defined at every state, also at $x_\tau=0$, since
$K_0\ge1$.

## 2. The lemma used

The lemma on the
[[theory/g2_divergence/L13796_superlinear_parity_complexity/support|support page of L13796]]
reads as follows. Let $m\to\infty$. In a binary word of length
$t=O(m)$ let $u_s$ count the ones in the first $s$ places and put
$B_s=2^s3^{-u_s}$. Use the places $v=\infty,2,3$ with $|p|_p=p^{-1}$.
Let $c_1,\ldots,c_d$ be a fixed number of rational sequences, such
that the part prime to six of their least common denominator is
$2^{o(m)}$ and, with $\log0=-\infty$,
$$
 \limsup\frac{\log|c_i|_v}{m}\le\mu_{iv},\qquad\mu_{iv}\ge0,\qquad
 \Lambda=\sum_{i,v}\mu_{iv},\qquad M=\max_i\mu_{i,\infty}.
$$
Suppose $x_t=\sum_{k=1}^Na_k(B_{s_k}/B_t)c_{i_k}\in\mathbb Z$ with $N$,
the indices $i_k$ and the rational $a_k$ fixed, while the word and the
times $0\le s_k\le t$ may vary with $m$. Then for every $\epsilon>0$,
eventually, whenever $x_t\ne0$ there is a term with $a_kc_{i_k}\ne0$
and $s=s_k$ such that
$$
 t-s\le(\Lambda+\epsilon)m,\qquad |x_t|\le2^{(M+\epsilon)m}\frac{B_s}{B_t}.
$$
The lemma is stated along a sequence of $m$, so it applies along any
subsequence. Section 4 checks each hypothesis where it is used.

## 3. The graph of words

Let $w$ be an infinite word over $\mathcal A$, let $N,l\ge1$ and
$0\le t\le N$, and put $E=p_N(l+1)-p_N(l)$. The vertices are the words
$v_\tau=w[\tau,\tau+l)$, $0\le\tau\le N$, equal words identified. The
edges are the distinct words $w[\tau,\tau+l+1)$, $0\le\tau<N$; each
goes from its prefix of length $l$ to its suffix of length $l$ and
emits its first letter. The walk $v_0\to v_1\to\cdots\to v_N$ uses
every edge.

**(a) Marked vertices.** $p_N$ is nondecreasing, since removing the
last letter maps the words of length $j+1$ starting before $N$ onto
those of length $j$. All edges start in $V_0=\{v_\tau:\tau<N\}$, of
size $p_N(l)$, where every out-degree is at least one, so the
out-degrees in excess of one sum to $E$. All edges end in
$V_1=\{v_\tau:1\le\tau\le N\}$, of size at least $p_N(l)-1$ since
$V_0\subseteq V_1\cup\{v_0\}$, where every in-degree is at least one,
so the in-degrees in excess of one sum to at most $E+1$. Mark the
vertices of out-degree or in-degree at least two and $v_0,v_t,v_N$:
at most $2E+4$ vertices. An unmarked vertex is not $v_0$, so it lies
in $V_1$ and has in-degree one; it is not $v_N$, so it lies in $V_0$
and has out-degree one.

**(b) Arcs.** An arc is a path that starts with an edge out of a
marked vertex and continues through unmarked vertices to the first
marked one. It cannot run forever: a path from a marked vertex that
returned to an unmarked vertex already passed would give that vertex
two incoming edges. Every edge lies on exactly one arc: following
the unique incoming edges back from an unmarked vertex must reach a
marked vertex, since a closed cycle of unmarked vertices could not be
entered by the walk from the marked $v_0$ without giving some vertex
in-degree two. So the arcs partition the edges, there are at most
$|\mathcal A|(2E+4)$ of them, and their lengths sum to $p_N(l+1)$.
Since $v_0$ and $v_t$ are marked, the walk from time $0$ to time $t$
is a concatenation of whole arc traversals, and a traversal from time
$\tau$ to $\tau'$ emits $w[\tau,\tau')$.

**(c) Emission.** A path of length $k\le l$ from a vertex $X$ emits
$X[0,k)$, since after $j<l$ steps the vertex is $X$ shifted by $j$.
The edges into a vertex $Y$ are words $eY$, so distinct edges into
one vertex emit distinct letters.

**(d) Short components.** Split the arcs into short and long ones and
suppose every closed walk of at most $2|\mathcal A|(2E+4)$ short arcs
has length less than $l$. Then every strongly connected component of
the graph of short arcs on the marked vertices that contains an arc
is one simple directed cycle. Otherwise some vertex $X$ of the
component has two distinct short arcs $\pi_1\ne\pi_2$ of the component
entering it, since a strongly connected digraph in which every vertex
has in-degree one is a cycle. Close each into a walk $\Gamma_i$ from
$X$ to $X$ ending with $\pi_i$, using a simple path inside the
component. Then $|\Gamma_1|+|\Gamma_2|<l$, and by (c) both
$\Gamma_1\Gamma_2$ and $\Gamma_2\Gamma_1$ emit
$X[0,|\Gamma_1|+|\Gamma_2|)$. Their last letters agree. They are the
letters emitted by the last edges of $\pi_2$ and of $\pi_1$, distinct
edges into $X$ since arcs partition the edges, and by (c) they differ.

## 4. Proof of clause 1

Let $(x_t)$ be an integer history with distinct states and word $w$,
and suppose $\liminf p_w(m)/m<\infty$. Fix $C$ and an infinite set
$\mathcal M$ with $p_w(m)\le Cm$ for $m\in\mathcal M$. Put
$$
 \epsilon=\tfrac18,\qquad \Lambda_0=\kappa C+\epsilon,\qquad
 D=C+2\lambda C(\kappa C+1)+1 .
$$

**Claim.** For all sufficiently large $m\in\mathcal M$ and every
integer $0\le t\le Dm$ there is $s\le t$ with $t-s\le\Lambda_0m$ and
$|x_s|\le2^{2\epsilon m}$.

**The claim gives a contradiction.** Take a large $m\in\mathcal M$ and
$T=\lfloor Dm\rfloor$. Call a time low if $|x_\tau|\le2^{2\epsilon m}$,
small if $|x_\tau|<2^{m-1}$ and high otherwise. For large $m$ every
low time is small, and a low time has
$\phi_\tau\le\log(2^{2\epsilon m}+K_0)\le2\epsilon m+1$. By the claim at
$t=0$, time $0$ is low. Let $0=s_0<\cdots<s_r\le T$ be the low times.
The claim at $t=s_{i+1}-1$ gives a low time in
$[s_{i+1}-1-\Lambda_0m,\,s_{i+1}-1]$, which is at most $s_i$, so
$s_{i+1}-s_i\le\Lambda_0m+1$. The claim at $t=T$ gives
$T-s_r\le\Lambda_0m$. So the pieces $[s_i,s_{i+1})$ and $[s_r,T]$
have at most $\Lambda_0m+1$ times each.

In a piece with a high time, all times from its start to its first
high time are small, and $\phi$ rises from at most $2\epsilon m+1$ to
at least $m-1$ there. By (4) there are at least
$((1-2\epsilon)m-2)/\lambda$ such small times. These sets are disjoint
for different pieces, so by (3) the number $q$ of pieces with a high
time satisfies $q((1-2\epsilon)m-2)\le\lambda Cm$. All high times lie
in those pieces. Counting small times by (3),
$$
 Dm-1<T+1\le Cm+q(\Lambda_0m+1).
$$
Divide by $m$ and let $m\to\infty$ in $\mathcal M$:
$D\le C+\lambda C\Lambda_0/(1-2\epsilon)
=C+\tfrac43\lambda C(\kappa C+\tfrac18)<D$, a contradiction.

**Proof of the claim.** If it fails, there are infinitely many
$m\in\mathcal M$ with a bad time $t=t_m\le Dm$, for which no $s$ as in
the claim exists. Work along these $m$, passing to subsequences when
needed. If $x_t=0$ then $s=t$ is not bad, so $x_t\ne0$.

*Step 1: the graph.* Put $N=\lfloor Dm\rfloor\ge t$. The increments
$p_N(l+1)-p_N(l)$ for $\lfloor m/2\rfloor\le l<m$ are nonnegative,
there are at least $m/2$ of them and they sum to at most
$p_N(m)\le p_w(m)\le Cm$. Choose such an $l$ with $E\le2C$. By
section 3 there are at most $4C+4$ marked vertices and at most
$|\mathcal A|(4C+4)$ arcs, of total length $p_N(l+1)\le Cm$. Pass to a
subsequence on which the graph on the marked vertices, with its arcs
labelled, is fixed up to isomorphism and each ratio $|\pi|/m$
converges to some $\lambda_\pi\in[0,C]$. Call an arc short if
$\lambda_\pi=0$ and long otherwise. A closed walk of boundedly many
short arcs has length $o(m)$, less than $l\ge m/2-1$ for large $m$, so
by 3(d) the components of short arcs that contain an arc are simple
cycles.

*Step 2: pieces.* Each long arc has length at least
$\lambda_\pi m/2$ for large $m$. If there are any long arcs,
the walk from $0$ to $t$ traverses them at most $2D/\min\lambda_\pi$
times, taking the minimum over the long arcs alone. Otherwise there
are no long traversals. In each intervening stretch the walk
moves in the graph of short arcs. A walk in a digraph visits each
strongly connected component in one consecutive stretch, since a
return would put two components in one. In a component that is a
simple cycle, the walk enters at a vertex $X$, makes $e\ge0$ full laps
around the cycle from $X$ and then fewer than one more. So the walk
from $0$ to $t$ splits into a bounded number of pieces, each a single
arc traversal or a power $L^e$ of a lap $L$, the word of one turn of a
short cycle from a fixed vertex, with $|L|=o(m)$. Pass to a
subsequence on which the sequence of piece types is fixed; the powers
$e$ and the times may vary.

*Step 3: generators.* Sum (2) over the pieces, starting from
$S_0=x_0$.

- For a traversal of an arc $\pi$ from time $\tau$, let $j^*$ maximize
  $\rho_{\pi[0,j)}$ over $0\le j\le|\pi|$ and put
  $c_\pi=C_\pi/(A_\pi\rho_{\pi[0,j^*)})$. Its contribution is
  $\rho_{\tau+j^*}c_\pi$, with the same $c_\pi$ for every traversal of
  $\pi$. By (2), $|c_\pi|\le\sum_j(\rho_{\pi[0,j)}/\rho_{\pi[0,j^*)})c^*
  \le c^*|\pi|\le c^*Cm$. Since
  $c_\pi=C_\pi/(2^{\ell(\pi[0,j^*))}3^{\alpha(\pi[j^*,|\pi|))})$ with
  $C_\pi$ an integer, $|c_\pi|_2\le2^{\ell(\pi[0,j^*))}$ and
  $|c_\pi|_3\le3^{\alpha(\pi[j^*,|\pi|))}$. Each letter of $\pi$
  contributes $\ell_e$ or $\alpha_e\log3$ to the sum of the two
  logarithms, at most $\kappa$, so after a subsequence one can take
  $\mu_\infty=0$ and $\mu_2+\mu_3\le\kappa\lambda_\pi$.
- For a power $L^e$ from time $a$ to time $b$ put
  $z_L=C_L/(D_L-A_L)$. The denominator $2^{\ell(L)}-3^{\alpha(L)}$ is
  odd, since $\ell(L)\ge1$, and nonzero. As $F_L(z_L)=z_L$ and
  $F_L(x)-z_L=(A_L/D_L)(x-z_L)$, (1.1) gives
  $\rho_b(x_b-z_L)=\rho_a(x_a-z_L)$, so the contribution is
  $(\rho_b-\rho_a)z_L$. By (2), $|C_L|\le|L|c^*3^{\alpha(L)}2^{\ell(L)}$,
  so $|z_L|=2^{o(m)}$. The denominator is odd, so $|z_L|_2\le1$, and
  $|z_L|_3\le|2^{\ell(L)}-3^{\alpha(L)}|\le2^{1+\kappa|L|}=2^{o(m)}$.
  So every cost of $z_L$ is zero, also when three divides the
  denominator.
- The term $S_0=x_0$ is a fixed integer, with every cost zero.

A generator may be zero, for example $c_\pi$ when every letter of $\pi$
has $c_e=0$. Its logarithms are then $-\infty$, and the bounds hold.

Encode the letter $e$ by the binary block $1^{\alpha_e}0^{\ell_e-\alpha_e}$,
which needs $\alpha_e\le\ell_e$. The binary word of $w[0,t)$ has length
$\sigma(t)=\ell(w[0,t))\le Dm\max_e\ell_e=O(m)$. At the binary position
$\sigma(\tau)=\ell(w[0,\tau))$ of a letter time $\tau$ the number of
ones is $\alpha(w[0,\tau))$, so $B_{\sigma(\tau)}=\rho_\tau$. Dividing
the sum by $\rho_t$,
$$
 x_t=\frac{S_t}{\rho_t}=\sum_k a_k\frac{B_{\sigma(\tau_k)}}{B_{\sigma(t)}}c_{i_k},
$$
with a bounded number of terms, $a_k=\pm1$, every source time
$\tau_k\le t$ a letter time, and an index pattern fixed on the
subsequence. The generators are one $c_\pi$ for each distinct arc that
is traversed singly, one $z_L$ for each pair of a short cycle and an
entry vertex, and $x_0$: a bounded number. The part prime to six of
their common denominator divides the product of the odd numbers
$2^{\ell(L)}-3^{\alpha(L)}$ over boundedly many laps, which is
$2^{o(m)}$. Each distinct arc contributes once, however often it is
traversed, so
$$
 \Lambda\le\kappa\sum_\pi\lambda_\pi\le\kappa\lim\frac{p_N(l+1)}m\le\kappa C,
 \qquad M=0 .
$$

*Step 4: the lemma and the maximization over $s'$.* The lemma of
section 2 applies to $x_t\ne0$. It gives a letter time $s\le t$ with
$t-s\le\sigma(t)-\sigma(s)\le(\kappa C+\epsilon)m$, since every
$\ell_e\ge1$, and
$|x_t|\le2^{\epsilon m}\rho_s/\rho_t$, that is $|S_t|\le2^{\epsilon m}\rho_s$.
Let $s'\in[s,t]$ maximize $\rho_\tau$ over $s\le\tau\le t$, so
$\rho_{s'}\ge\rho_s$. By (1),
$S_{s'}=S_t-\sum_{s'\le j<t}\rho_jc_{w_j}/3^{\alpha_{w_j}}$, and
$\rho_j\le\rho_{s'}$ on that range, so
$$
 |x_{s'}|\le\frac{|S_t|}{\rho_{s'}}+c^*(t-s')
 \le2^{\epsilon m}+c^*(\kappa C+1)m\le2^{2\epsilon m}
$$
for large $m$, with $t-s'\le\Lambda_0m$. So $t$ is not bad, a
contradiction. This proves the claim and clause 1.

For positive states $S_\tau$ is monotone when every $c_e\ge0$ and the
time $s$ itself has a small state. With signed states $S$ is not
monotone, and the maximization over $s'$ replaces that step.

## 5. Proof of clause 2

Let $q\ge1$ be odd with $qx_0\in\mathbb Z$, and put $n_t=qx_t$. Then
$n_{t+1}=(3^{\alpha_e}n_t+qc_e)/2^{\ell_e}$. This number has odd
denominator and lies in $\mathbb Z[1/2]$, so it is an integer. So
$(n_t)$ is an integer history with word $w$ of the twisted system with
offsets $qc_e$, which is again in the $(2,3)$-class. If $n_s=n_{s'}$
for some $s<s'$, then $x_s=x_{s'}$. For a rational $x$ with odd
denominator, $x_{t+1}$ has odd denominator exactly when $2^{\ell_e}$
divides the numerator of $3^{\alpha_e}x+c_e$, which depends only on the
residue of $x$ modulo $2^{\ell_e}$ in the ring of rationals with odd
denominator. If $x$ satisfied this for two letters $e\ne e'$, an
integer congruent to $x$ modulo $2^{\max(\ell_e,\ell_{e'})}$ would lie
in the classes of both, against disjointness. So the state determines
the letter. Induction from $x_s=x_{s'}$ gives
$w[s,\infty)=w[s',\infty)$, so $w$ is eventually periodic.
Otherwise the $n_t$ are distinct and clause 1 applies.

## 6. Proof of clauses 3 to 6

**Clause 3.** $T_k$ is the system with letters $(0,1,0)$ and
$(1,1,k)$. Their classes are the even and the odd integers, disjoint
and covering, and with odd denominators the branch of the parity of
the numerator keeps the denominator odd. So every rational with odd
denominator has an infinite history of rationals with odd denominators
whose word is its parity word. If that word is $UV^\infty$, put
$z=C_V/(D_V-A_V)$, the fixed point of $F_V$, and $y_j$ the state at time
$|U|+j|V|$. By (1.1), $y_0-z=(D_V/A_V)^j(y_j-z)$, and $y_j-z$ has odd
denominator, so $2^{j\ell(V)}$ divides the numerator of $y_0-z$ for
every $j$ and $y_0=z$. Then the orbit is eventually periodic. So an
orbit that is not eventually periodic has a word that is not
eventually periodic, and clause 2 applies.

**Clause 4.** $\lceil3x/2\rceil$ is $3x/2$ for even $x$ and
$(3x+1)/2$ for odd $x$: the system with letters $(1,1,0)$ and
$(1,1,1)$, whose word is the parity word. For $x\ge1$,
$\lceil3x/2\rceil\ge3x/2>x$. For $x\le-2$,
$\lceil3x/2\rceil\le(3x+1)/2<x$. So an orbit from $x_0\ge1$ increases
strictly and one from $x_0\le-2$ decreases strictly. In both cases its
states are distinct and clause 1 applies.

**Clause 5.** Give each block $B\in K$ the letter
$(\alpha_B,\ell_B,C_B)$: the number of ones in $B$, the length of $B$,
and the constant $C_B$ of section 0 for the letters $(0,1,0)$ and
$(1,1,1)$ of $T$. As $\alpha_B\le\ell_B$ this is a system of the
$(2,3)$-class. Its classes may overlap. Let the orbit start at $x_0$
with odd denominator $q$, and let $y_i$ be its state at the block
boundary, the time $|c_0c_1\cdots c_{i-1}|$. By (1.1) for $T$,
$y_{i+1}=(3^{\alpha_B}y_i+C_B)/2^{\ell_B}$ for the block $B=c_i$. So
$(qy_i)$ is an integer history with word $c$ of the system with offsets
$qC_B$, again in the class, as in section 5. The
$T$-orbit is not eventually periodic, so its states are distinct, as a
repeated state would make it periodic from there on. The $y_i$ are its
states at increasing times, so the $qy_i$ are distinct and clause 1
gives $p_c(k)/k\to\infty$.

**Clause 6.** A Sturmian word has $p(m)/m\to1$. Let a $b$-automatic
word have its letter at $n$ computed by a finite automaton with $r$
states reading the standard base-$b$ expansion of $n$ from the most
significant digit. Add a new initial state that stays put on the digit
$0$, moves as the old initial state on other digits, and outputs the
letter at $0$. The new automaton, with $r+1$ states, gives the letter
at $n$ from any expansion of $n$ with leading zeros. For the least $k$
with $b^k\ge m$, the letters on $[jb^k,(j+1)b^k)$ are determined by the
state reached after reading $j$, since the remaining $k$ digits run
through all strings in order. A factor of length $m$ starting at $n$
lies in the blocks $j$ and $j+1$ with $j=\lfloor n/b^k\rfloor$, so it is
determined by two states and by $n\bmod b^k$. Hence
$p(m)\le(r+1)^2b^k<(r+1)^2bm$. In both cases $\liminf p(m)/m<\infty$,
which clause 1 excludes.
