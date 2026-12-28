---
name: theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_proof
desc: |
  Reading more digits at both places recovers more of the past,
  with summable error. The coding of two-sided bit sequences by a
  2-adic point and a pair of values is then invertible, and the
  pair carries every invariant event of the walk.
tags: []
sources: []
created: 2026-12-24T10:41:11Z
updated: 2026-12-24T10:41:11Z
---

# theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_proof

***

This proves
[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|L14688]].
Notation is that of the card. For a word $w=w_1\cdots w_n$ write
$g_w=g_{w_1}\circ\cdots\circ g_{w_n}$ and $|w|_1$ for its number of
ones. Its slope is $3^{|w|_1}2^{-n}$. "Almost surely" refers to fair
independent bits.

## 1. The value of a past and clause (a)

By induction on $n$,
$$
 g_{b_1}\circ\cdots\circ g_{b_n}(z)
   =\sum_{i=1}^n b_i\,3^{k_i-1}2^{-i}+3^{k_n}2^{-n}z .            \tag{1.1}
$$
Indeed replacing $z$ by $g_0(z)$ or $g_1(z)$ multiplies the last
term by $1/2$ or $3/2$ and in the second case adds
$3^{k_n}2^{-n-1}$.

By the law of large numbers $k_n/n\to1/2$ almost surely. Then
$\tfrac1n\log(3^{k_n}2^{-n})\to\tfrac12\log\tfrac34<0$, so the real
series converges absolutely. Also $k_n\to\infty$, so the term of the
$j$-th one is divisible by $3^{j-1}$ and the series converges in
$\mathbb Z_3$. So $\Phi(b)$ exists almost surely, the slope
$3^{k_n}2^{-n}$ tends to zero in both $\mathbb R$ and $\mathbb Q_3$,
and for every $z\in\mathbb R\times\mathbb Q_3$
$$
 g_{b_1}\circ\cdots\circ g_{b_n}(z)\longrightarrow\Phi(b).          \tag{1.2}
$$
Since each $g_e$ is continuous,
$$
 \Phi(e,b_1,b_2,\ldots)=g_e(\Phi(b_1,b_2,\ldots)).                 \tag{1.3}
$$
With $e$ a fair bit independent of $b$ this gives
$\nu=\tfrac12(g_0\nu+g_1\nu)$.

*Uniqueness.* Let $\rho$ be a probability on
$\mathbb R\times\mathbb Q_3$ with
$\rho=\tfrac12(g_0\rho+g_1\rho)$. Let $z$ have law $\rho$,
independently of $b$. Then $g_{b_1}\circ\cdots\circ g_{b_n}(z)$ has
law $\rho$ for each $n$, by iterating the equation. By (1.2) it
converges almost surely to $\Phi(b)$. Hence $\rho=\nu$.

*Invariance.* Let $x$ have law $m_2$ and $s$ have law $\nu$,
independently. Given the parity $e$ of $x$, the point $Tx$ has law
$m_2$, because $T$ maps each parity class bijectively to
$\mathbb Z_2$ and multiplies Haar measure by two there. So $e$, $Tx$
and $s$ are independent, $g_e(s)$ has law
$\tfrac12(g_0\nu+g_1\nu)=\nu$, and it is independent of $Tx$. This
is (a).

## 2. The past from its value: clause (b)

[[theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_index|L14097]]
uses the same bits and the same pair $(Y,V)$. Its last assertion,
with $N=Q=U$, gives an absolute constant $C$ such that, for each
sufficiently large $U$ and each $m\ge1$, some function of
$\lfloor2^UY\rfloor$ and $V\bmod3^U$ equals $(b_1,\ldots,b_m)$
except with probability at most $Cm/U$.

Take $U=2^r$ and $m=r$ for integers $r\ge r_0$. Let $D^{(r)}$ be
such a function, regarded as a Borel map from
$\mathbb R\times\mathbb Z_3$ to $\{0,1\}^r$. Then
$$
 \sum_{r\ge r_0}\Pr\bigl(D^{(r)}(\Phi(b))\ne(b_1,\ldots,b_r)\bigr)
   \le C\sum_{r\ge r_0}r2^{-r}<\infty .
$$
By the Borel-Cantelli lemma, almost surely
$D^{(r)}(\Phi(b))=(b_1,\ldots,b_r)$ for all large $r$. For a point
$s$ let $D(s)_i$ be the limit as $r\to\infty$ of the $i$-th letter
of $D^{(r)}(s)$ if this limit exists, and $0$ otherwise. The map $D$
is Borel, and $D(\Phi(b))=b$ almost surely.

Let $G_e=\{s:D(s)_1=e\}$. By (1.3) the law of $\Phi(b)$ given
$b_1=e$ is $g_e\nu$. So $g_e\nu(G_e)=1$, and $G_0,G_1$ are disjoint.
Hence $g_0\nu$ and $g_1\nu$ are mutually singular. This is (b).
The equation $\nu=\tfrac12(g_0\nu+g_1\nu)$ then gives
$$
 \frac{dg_e\nu}{d\nu}=2\cdot\mathbf 1_{G_e}\qquad
  \nu\text{-almost everywhere}.                                    \tag{2.1}
$$

## 3. The natural extension: clause (c)

Let $\Omega=\{0,1\}^{\mathbb Z}$ with the fair product probability
$\beta$ and the shift $(\sigma a)_i=a_{i+1}$. By
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] (ii)
the map $\mathcal Q(x)=(T^ix\bmod2)_{i\ge0}$ is a homeomorphism of
$\mathbb Z_2$ onto $\{0,1\}^{\mathbb N}$ which carries $m_2$ to the
fair law and $T$ to the one-sided shift. Define, for $\beta$-almost
every $a$,
$$
 \Psi(a)=\bigl(\mathcal Q^{-1}(a_0,a_1,a_2,\ldots),\;
               \Phi(a_{-1},a_{-2},a_{-3},\ldots)\bigr).            \tag{3.1}
$$
The two halves of $a$ are independent, so $\Psi$ carries $\beta$ to
$m_2\times\nu$. Write $\Psi(a)=(x,s)$. The parity of $x$ is $a_0$.
The first coordinate of $\Psi(\sigma a)$ is
$\mathcal Q^{-1}(a_1,a_2,\ldots)=Tx$. By (1.3) its second coordinate
is $\Phi(a_0,a_{-1},a_{-2},\ldots)=g_{a_0}(s)$. Hence
$$
 \Psi\circ\sigma=\widehat T\circ\Psi\qquad\beta\text{-almost surely}. \tag{3.2}
$$
By (b) the Borel map $(x,s)\mapsto a$ with
$(a_i)_{i\ge0}=\mathcal Q(x)$ and $(a_{-i})_{i\ge1}=D(s)$ is a left
inverse of $\Psi$ almost surely. So $\Psi$ is an isomorphism modulo
null sets from $(\Omega,\beta,\sigma)$ to
$(\mathbb Z_2\times(\mathbb R\times\mathbb Z_3),m_2\times\nu,\widehat T)$.
The shift is invertible, hence $\widehat T$ is invertible modulo
null sets. Its inverse corresponds to $\sigma^{-1}$. It reads
$e=D(s)_1$ and returns the parity $e$ to the front of the orbit, and
$g_e$ is injective, which gives formula (4) of the card.

A natural extension of $(\mathbb Z_2,m_2,T)$ is an invertible system
with a factor map $\pi$ to it, such that the $\sigma$-algebras
$\widehat T^n\pi^{-1}\mathcal B$, $n\ge0$, generate the whole
$\sigma$-algebra modulo null sets, where $\mathcal B$ is the Borel
$\sigma$-algebra of $\mathbb Z_2$. It is unique up to isomorphism.
Here $\pi(x,s)=x$ satisfies $\pi\widehat T=T\pi$ and carries
$m_2\times\nu$ to $m_2$. Through $\Psi$ the algebra
$\pi^{-1}\mathcal B$ is the one generated by $a_i$, $i\ge0$. Its
image under $\sigma^n$ consists of the sets $\sigma^nE$, and
$a\in\sigma^nE$ is a condition on $\sigma^{-n}a$, that is on $a_i$
with $i\ge-n$. These algebras generate that of $\Omega$. So
$\widehat T$ is the natural extension. The entropy of the two-sided
fair Bernoulli shift is $\log2$. This is (c).

## 4. The walk: clause (d)

*Freeness.* Distinct words give distinct elements of
$\mathrm{Aff}(\mathbb Q)$. The slope $3^{|w|_1}2^{-n}$ determines
the length $n$. Let $z=g_w^{-1}(0)$. Since
$$
 g_0^{-1}(y)=2y,\qquad g_1^{-1}(y)=(2y-1)/3 ,
$$
$g_e^{-1}$ maps $\mathbb Z_2$ into the 2-adic integers of parity
$e$, where $T$ undoes it. Now
$z=g_{w_n}^{-1}\cdots g_{w_1}^{-1}(0)$, so the first $n$ parities of
the $T$-orbit of $z$ are $w_n,\ldots,w_1$, and $g_w$ determines $w$.
In particular $x_n$ takes $2^n$ values with equal probability. Its
entropy is $n\log2$, and the entropy of the walk per step is
$\log2$.

*Invariant events.* Let $\mathcal G=\mathrm{Aff}(\mathbb Q)$, a
countable group. An event $E\subseteq\mathcal G^{\mathbb N}$ is
invariant if $(y_n)_{n\ge0}\in E$ exactly when $(y_{n+1})_{n\ge0}\in E$.
The Poisson boundary of the walk from the identity is the quotient
of its path space by the invariant events, modulo null sets.

Let $E$ be any Borel event of the path. The path is a Borel function
of $b$, so by (b) the event $\{(x_n)\in E\}$ agrees up to a null set
with the event $\{(x_n(D(\Phi(b))))_n\in E\}$, which is an event of
$\Phi(b)$. Conversely, define
$$
 \lambda\bigl((y_n)\bigr)=\lim_{n\to\infty}y_n(0)\in\mathbb R\times\mathbb Q_3
$$
on the paths for which the limit exists. The set of these paths and
the function $\lambda$ are unchanged by the shift. By (1.2),
$\lambda((x_n))=\Phi(b)$ almost surely. So for each Borel set $B$
the event $\{\Phi(b)\in B\}$ agrees up to a null set with the
invariant event $\{\lambda\in B\}$. The invariant events and the
events of $\Phi(b)$ therefore coincide modulo null sets, and the
quotient is $(\mathbb R\times\mathbb Q_3,\nu)$ with the map
$\lambda$.

*Harmonic functions.* Iterating $\nu=\tfrac12(g_0\nu+g_1\nu)$ gives
$g_w\nu\le2^n\nu$ for a word $w$ of length $n$. So
$\varphi(g_wz)$ is defined for $\nu$-almost every $z$ when
$\varphi\in L^\infty(\nu)$, and (3) of the card defines a bounded
function $h$. The same equation gives
$\tfrac12(h(wg_0)+h(wg_1))=\int\varphi(wz)\,d\nu(z)=h(w)$. By
(1.3), with $w$ the word $b_1\cdots b_n$,
$$
 h(x_n)=\mathbb E\bigl[\varphi(\Phi(b))\mid b_1,\ldots,b_n\bigr].    \tag{4.1}
$$
The right side tends to $\varphi(\Phi(b))$ almost surely, so $h$
determines $\varphi$. Conversely let $h$ be bounded on $S$ with
$h(w)=\tfrac12(h(wg_0)+h(wg_1))$. Then $h(x_n)$ is a bounded
martingale and converges almost surely to a bounded Borel function
of $b$. By (b) that limit is $\varphi(\Phi(b))$ for some
$\varphi\in L^\infty(\nu)$, and (4.1) holds. Every word $w$ occurs
as $b_1\cdots b_n$ with positive probability, and the right side of
(4.1) is then $\int\varphi(g_wz)\,d\nu(z)$. This is (3).

*Furstenberg entropy.* By (2.1) the density $dg_e\nu/d\nu$ equals
$2$ almost everywhere for $g_e\nu$. So
$\sum_e\tfrac12\int\log\frac{dg_e\nu}{d\nu}\,dg_e\nu=\log2$. This
proves (d). $\square$

## 5. Two pasts with one value

This section is not used above. It checks the example that the card
quotes from Lagarias (1990). For the past $1,0,0,0,1,0,0,\ldots$ the
series is $\tfrac12+\tfrac3{32}=\tfrac{19}{32}$. For the past
$0,0,1,1,1,0,0,\ldots$ it is
$\tfrac18+\tfrac3{16}+\tfrac9{32}=\tfrac{19}{32}$. Both sums are
finite, so the values in $\mathbb R$ and in $\mathbb Z_3$ are this
rational number.

## 6. Comparison with Brofferio's theorem

This section is not used above. The law $\mu$ giving mass $1/2$ to
each of $g_0,g_1$ has finite support, so the moment condition on the
card holds. The two maps do not commute, since
$$
 g_0g_1(x)=\frac{3x+1}4,\qquad g_1g_0(x)=\frac{3x+2}4 ,
$$
so $\mu$ is not supported on an abelian subgroup. The mean logarithms
of the slope are
$$
 \varphi_\infty=\tfrac12\ln\tfrac34<0,\qquad
 \varphi_3=-\tfrac12\ln3<0,\qquad
 \varphi_2=\ln2>0,
$$
and zero at every other prime. The theorem gives the boundary
$\mathbb R\times\mathbb Q_3$ with its unique stationary probability,
which is $\nu$ by (a). This is the conclusion of (d).

The theorem also gives a second route to (b). By freeness, $x_m$ for
large $m$ determines $m$ through its slope and then the letter
$b_i$ for $i\le m$. So $\{b_i=1\}$ is the invariant event that $y_m$
is, for all large $m$, a word in $g_0,g_1$ with $i$-th letter
$g_1$. If the boundary is $(\mathbb R\times\mathbb Q_3,\nu)$ then
each $b_i$ is almost surely a function of $\Phi(b)$.
