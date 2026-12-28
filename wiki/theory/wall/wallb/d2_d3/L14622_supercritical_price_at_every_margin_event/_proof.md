---
name: theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/_proof
desc: |
  Restate the bit-length ledger, both carry identities and the
  defect identity for heads of either parity. At an event the
  sign of zeta_j + m_j is positive on both arms, and the
  event-center identity turns it into the price.
tags: []
sources: []
created: 2026-12-24T11:04:08Z
updated: 2026-12-24T11:04:08Z
---

# theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/_proof

***

This is the proof of [L14622](_index.md), in the notation of the card.
The head $h$ may be even. Every fact used is proved below for both
parities, so the restriction of
[[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|L645]] to odd
heads does not enter. Write $y_i$ for the companion states,
$a'_i$ for their gaps, $S'_j=\sum_{i<j}a'_i$, $A'_j=j+S'_j$,
$c'_0=0$, $c'_{i+1}=2^{a'_i+1}c'_i+3^i$, $\zeta'_j=c'_j/3^j$ and
$$
 e_j=\operatorname{bitlen}(y_j)-\beta_j,\qquad
 \eta_j=y_j2^{-e_j}-x_j .
$$

## 1. The states are integers prime to three with nonzero margins

The residues $2^a\bmod9$, $a=0,\ldots,5$, run through all six units
modulo $9$, so for $x$ prime to $3$ the gap $a$ exists. Then
$2^{a+1}x\equiv4$ or $7\pmod9$, so $(2^{a+1}x-1)/3$ is an integer
congruent to $1$ or $2$ modulo $3$. By induction every $x_i$ and every
$y_i$ is a positive integer prime to $3$.

For $\beta\ge2$ the number $3\cdot2^{\beta-2}$ is a multiple of $3$, and
for $\beta=1$ it is $3/2$. Neither equals a state, so every margin is
nonzero and a state is deep exactly when its margin is negative.

## 2. The bit-length drop

Let $x$ have bit length $\beta$ and gap $a$, and put
$x'=(2^{a+1}x-1)/3$.

If $x$ is deep, then $2^{\beta-1}\le x\le3\cdot2^{\beta-2}$. The upper
bound gives $2^{a+1}x-1<3\cdot2^{a+\beta-1}$, so $x'<2^{a+\beta-1}$. The
lower bound gives $x'\ge(2^{a+\beta}-1)/3\ge2^{a+\beta-2}$, which needs
$a+\beta\ge2$. That holds since $\beta=1$ means $x=1$, whose gap is $1$.
So $\operatorname{bitlen}(x')=\beta+a-1$.

If $x$ is shallow, then $\beta\ge2$, since $x=1$ is deep, and
$3\cdot2^{\beta-2}+1\le x\le2^\beta-1$. Then
$2^{a+1}x-1>3\cdot2^{a+\beta-1}$ gives $x'>2^{a+\beta-1}$, and
$x'<2^{a+\beta+1}/3<2^{a+\beta}$. So $\operatorname{bitlen}(x')=\beta+a$.

The bit length therefore drops by the deep indicator, and summing,
$$
 \beta_j=b+S_j-D_j,\qquad d_j=A_j-\beta_j+2=j+D_j-b+2 .
$$
The same holds for the companion, with
$\operatorname{bitlen}(y_0)=b+2\ell$ and $D'_j$ the number of deep
companion states before $j$.

## 3. Carry identities and the defect identity

Multiply $3x_{i+1}=2^{a_i+1}x_i-1$ by $3^i$. Induction from
$x_0=h$, $c_0=0$ gives
$$
 3^jx_j=2^{A_j}h-c_j,\qquad 3^jy_j=2^{A'_j}4^\ell h-c'_j .
$$
Let $j\ge1$ and suppose $x_i$ and $y_i$ have the same deepness for
every $i<j$. Then $D'_j=D_j$, and §2 gives
$e_j=2\ell+S'_j-S_j$, that is $A'_j+2\ell=A_j+e_j$. Dividing the
companion identity by $3^j2^{e_j}$,
$$
 y_j2^{-e_j}=\frac{2^{A_j}h-c'_j2^{-e_j}}{3^j},
 \qquad\text{so}\qquad
 \eta_j=\zeta_j-\zeta'_j2^{-e_j}.
$$
This is L644(I) in closed form. Since $c'_1=1$ and the carries do not
decrease, $\zeta'_j>0$, hence $\eta_j<\zeta_j$. Likewise $\zeta_j>0$.

## 4. The event

The companion margin is
$$
 y_j-3\cdot2^{\beta_j+e_j-2}
   =2^{e_j}\bigl(y_j2^{-e_j}-x_j+x_j-3\cdot2^{\beta_j-2}\bigr)
   =2^{e_j}(\eta_j+m_j).
$$
At $j=0$ the companion is $4^\ell h$, of bit length $b+2\ell$ and
margin $4^\ell m_0$, so the deepness agrees and the first event has
$j\ge1$. By §1 a margin event at $j$ means that $m_j$ and $m_j+\eta_j$
are nonzero of opposite signs.

If $m_j<0$, then $m_j+\eta_j>0$, and §3 gives
$m_j>-\eta_j>-\zeta_j$. If $m_j>0$, then $m_j+\zeta_j>0$ since
$\zeta_j>0$. On both arms $\zeta_j+m_j>0$. This is $\delta>0$ in
[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644 (L)]],
derived here for heads of either parity.

## 5. The price and the corridor

By §3, $3^jm_j=3^jx_j-3^{j+1}2^{\beta_j-2}=2^{A_j}h-c_j-3^{j+1}2^{\beta_j-2}$,
so
$$
 2^{A_j}h=3^{j+1}2^{\beta_j-2}+3^j(m_j+\zeta_j)>3^{j+1}2^{\beta_j-2}.
$$
Dividing by $2^{\beta_j-2}$ gives $2^{d_j}h>3^{j+1}$. Since $h<2^b$ and
$d_j+b=j+D_j+2$ by §2,
$$
 3^{j+1}<2^{d_j+b}=2^{j+D_j+2}.
$$
This is H2. Taking logarithms gives $d_j>(j+1)\log_23-b$, and with
$d_j+b=j+D_j+2$ also $D_j>(j+1)\log_23-j-2$. The count $D_j$ is at most
$j$, and $D_j=b+d_j-j-2$, so $2j\ge b+d_j-2$. If $d_j\le2$, the first
inequality gives $(j+1)\log_23<b+2$, so $j<(b+2)/\log_23-1$, and the
second gives $j\ge(b+d_j-2)/2$. These are the displays of L644(K), and
its derivation from H2 is the one above.
