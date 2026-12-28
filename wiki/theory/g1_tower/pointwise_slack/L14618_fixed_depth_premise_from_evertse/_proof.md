---
name: theory/g1_tower/pointwise_slack/L14618_fixed_depth_premise_from_evertse/_proof
desc: |
  Telescope an r-edge path into r+1 positive integers whose
  sum is 2^N m_r. Their S-parts multiply to M times the tolls,
  the largest dyadic norm is one and the sum has dyadic norm
  2^(-N). Display (14) gives the premise of L8846.
tags: []
sources: []
created: 2026-12-24T10:50:12Z
updated: 2026-12-24T10:50:12Z
---

# theory/g1_tower/pointwise_slack/L14618_fixed_depth_premise_from_evertse/_proof

***

This is the proof of [L14618](_index.md). The external input is
Evertse (1984), Theorem 2, display (14), over $\mathbb Q$. There the
norms are the ordinary absolute value at $\infty$ and $|p|_p=1/p$, and
$\|y\|$ is the largest absolute value of a coordinate.

## 1. The telescoped sum

Fix $r\ge1$ and an $r$-edge path. Put $E_j=\sum_{i<j}D_i$ and
$$
  y_0=3^{E_r}M,\qquad y_{i+1}=2^{B_i}3^{E_r-E_{i+1}}C_i\quad(i<r).
$$
By induction, $\sum_{k\le j}y^{(j)}_k=2^{B_j}m_j$, where $y^{(j)}$ is the
same list with $E_r$ replaced by $E_j$ and $i<j$. For $j=0$ it reads
$M=m_0$. If it holds at $j$, multiply by $3^{D_j}$ and add $2^{B_j}C_j$.
The left side becomes the list at $j+1$, and the right side becomes
$2^{B_j}(3^{D_j}m_j+C_j)=2^{B_{j+1}}m_{j+1}$. At $j=r$,
$$
          y_0+y_1+\cdots+y_r=2^Nm_r=X.
$$

## 2. The local norms

All $y_k$ are positive integers, so every nonempty subsum is positive
and condition (13) holds. For a positive integer $y=2^\alpha3^\beta u$
with $u$ prime to six,
$|y|_\infty|y|_2|y|_3=y\,2^{-\alpha}3^{-\beta}=u$. Since $M$ and every
$C_i$ are prime to six,
$$
   \prod_{k=0}^{r}\prod_{v\in S}|y_k|_v=M\prod_{i<r}C_i .
$$
The term $y_0$ is odd, so $\max_k|y_k|_2=1$. The bank $m_r$ is odd, so
$|X|_2=2^{-N}$. Finally $\|y\|=\max_ky_k\le X$.

## 3. Display (14)

Display (14) with $n=r$, $\epsilon=.01$ and $T=\{2\}$ gives a constant
$C=C(.01,r)>0$, depending only on $.01$, $S$, $\mathbb Q$ and $r$, with
$$
  M\prod_{i<r}C_i\cdot2^{-N}\ \ge\ C\,\|y\|^{-.01}\ \ge\ C\,X^{-.01}.
$$
Taking base two logarithms,
$$
  N\le\log_2M+\sum_{i<r}\log_2C_i+.01\log_2X+c_r,\qquad c_r=-\log_2C .
$$
This is clause 1. It used only that the path has positive integer terms
and that $M$, the banks and the tolls are prime to six.

## 4. Clause 2

Every path of the class of L8846 at the fixed $h$ is a path of clause 1,
and $c_r$ does not depend on $M$, $c$ or the path. So the premise of
[[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]]
holds, and its conclusion gives clause 2.
