---
name: theory/models_computation/L16220_displaced_relations_on_two_block_paths/_proof
desc: |
  Separate multipliers by their powers of two. Independent
  of the count, the displaced equality forces a large root.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16220_displaced_relations_on_two_block_paths/_proof

[[theory/models_computation/L16220_displaced_relations_on_two_block_paths/_index|..]]

***

Use [[theory/models_computation/L16220_displaced_relations_on_two_block_paths/_index|the notation of L16220]]
and put $\rho=9/8$. We have $\rho^{35}<64<\rho^{36}$.

## How large a root

On all integer heights $R(h)+1\le\rho(h+1)$. Under the
relaxed selection we therefore have
$$
 r+1\ge \frac{9^s q}{2d\rho^{s+t}}
 \ge\frac{64^m}{2d8^D}
              \left(\frac{64^{1/35}}{\rho}\right)^t
 \ge\frac{64^m}{2d8^D}.
$$
This tends to infinity uniformly. Each fixed root is hence
eventually retained, as needed by
[[theory/models_computation/L16218_longest_chains_of_two_blocks/_proof|L16218]].
Also $r+1\le64^m$, so $t=O(1+\log d+D)=o(m)$. This
applies to the original selection at $H=m$ for all large $m$
since $2^j=O(m^{1/32})$ and $s\ge2m-2^j$.

Return to the common horizon $H$ and the original selection.
Put $U=2^j$, $N=U^4$, $Q=U^7$, and let $a$ be the first
positive row with $r<64^a$. If $9^s\ge2N$, the displayed
inequality applies. Thus $t=O(U)$, and $r+1\le64^a$
gives $m-a=O(U)$. Otherwise $s=O(j)$ gives $m=O(U)$
and the same conclusions since $t\le3m$.

## The two ends of a path

Choose one witness per pair. Up to any fixed constant times
$U$ rows the record $(u,D,d,c,q)$ gives $O(U^2N^2Q)=O(U^{17})$
possibilities. Indeed it determines $s,y$. Strict increase of
$R$ recovers $z=R^t r$. Every allowed backward step is forced
modulo nine and decreases the height, so the root $r$, age
$t$, and row $m$ follow.

Write $K=\lceil\log_9(2N^2)\rceil$. Outside those initial
rows, taking the constant large enough, we have
$$
              K\le s,\qquad s+t\le3m-2
$$
by $s=2m+2\lceil t/35\rceil-D$ and $t=O(U)$.
If there is a visit, the root admits at least $3m-2$ steps
and all steps up to $y$ are allowed. In this case put $A=2$.
For the bound on all pairs use $A=8$. Indeed $8R(h)-9h$
ranges from $-6$ through $1$ in general, and from $0$ to
$1$ on allowed steps. For $k\le s$ the last $k$ of these
digits determine $y\bmod9^k$, by inverting eight. Thus
at most $A^k$ residues occur.

Let $b=\nu_3(d)$. Since $2s\ge b$, we have $3^b\mid c$.
Write $\gcd(d,c)=3^b w$, so $3\nmid w$ and $w\mid q$.
After division
$$
 d'y+c'=3^{2s-b} q',\qquad
 1\le d'\le N/3^b,\quad |c'|\le N/3^b,\quad 1\le q'=q/w\le Q,
 \quad\gcd(d',c')=1 .
$$
Here $k=K-b\ge1$. Then $2s-b\ge2k$ and
$9^k>2(N/3^b)^2$ since $2N^2$ is a power of two greater
than one. The residue of $y$ modulo $9^k$ determines
$(d',c')$ uniquely: the determinant of any two choices
is divisible by $9^k$ and smaller in magnitude. A vanishing
determinant forces equality by reduction. Summing over $b$
gives $O(A^K)=O(N^{2\log_9 A})$ possibilities for $(b,d',c')$.

## How many records

Let $v=\nu_2(q')$ and
$$
 l_v=\left\lceil\frac{\log_2(32H)+v}{3}\right\rceil\le13j+2.
$$
Record $(D,b,d',c',q',y\bmod8^{l_v})$. Matching records
give $8^{l_v}\mid q'(81^{|u-u'|}-1)$ by taking the difference
of the reduced equations and removing a power of three. If
$u\ne u'$, put $l=|u'-u|$. Then $\nu_2(81^l-1)=4+\nu_2(l)$,
since an odd power preserves the valuation and squaring adds
one at each step. This forces
$$
         16l\ge2^{3l_v-v}\ge32H ,
$$
contrary to $1\le u,u'\le2H$. Equal $u$ fixes $s,y$, hence
the original pair as above.

There are at most $2^{l_v}$ allowed forward residues, one
per binary word by reduction modulo $8^{l_v}$ and inversion
of nine. At most $Q2^{-v}$ multipliers have valuation $v$.
The number of records is therefore
$$
 \ll U N^{2\log_9 A}Q\sum_{v=0}^{7j}2^{l_v-v}
 \ll U N^{2\log_9 A}Q H^{1/3}\ll H^{E(A)}
$$
since $U\le2H^{1/32}$. This absorbs the initial $O(U^{17})$.
For the decimal inequalities use $9^{631}>2^{2000}$.

## Visits and weights

Each root has $r\ge64^{a-1}$, so it has at most
$36(m-a+1)=O(U)$ allowed sites below $64^m$. To check the
weight from §11.4, for $h\ge a$ let $M=h+1-a$ and
$$
 x_h=\left(\#\{0\le i<39M:r\text{ admits }3a-2+i
               \text{ steps}\}-3M\right)_+ ,
$$
with $x_h=0$ before $a$. Let $e$ count the successful
depths $3m-2,3m-1,3m$ at $r$. The weight is
$$
          111e+78x_{m-1}+111\mathbf1_{m=H}x_H .
$$
The cap gives $x_h\le36M$ so this is $O(U)$. Any positive
term requires $3m-2$ steps from $r$, including $x_{m-1}$
whose first excess test has precisely this depth. Thus
only pairs with a visit contribute. Multiplying their
bound by $O(U)$ proves the stated estimate.
