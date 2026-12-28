---
name: theory/g0_cycles/L14703_denominator_floor_quadratic_height/_proof
desc: |
  Bound p/k - log2 3 from below at the reduced pair by
  Corollary 6.2 of L13505 or by L14700, at either sign, and
  insert it in the exact height ceiling and the master floor of
  L13575.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g0_cycles/L14703_denominator_floor_quadratic_height/_proof

***

Use the notation of
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703]]
and of
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]],
with $\theta=\log_2 3$, $p=n/g$ and $t=2^{p/k}/3$. From L13575 and
its proof the following are used; none of them uses L328.

* The exact ceiling and the master floor of (1):
  $$
   H(w)\le2^{D_+(w)-1}\frac t{|t-1|}
   <2^{D_+(w)-1}\Bigl(1+\frac1{(\ln2)|p/k-\theta|}\Bigr),\qquad
   q(w)>\frac{2^{\ell_{\mathrm{sep}}(w)}}{H(w)}.
  $$
* For the words of (3b): $\ell_{\mathrm{rep}}(w)\ge\lceil n/(r+1)\rceil-2$,
  $D_+(w)<3$, and
  $\log_2q(w)>\lceil n/(r+1)\rceil-2-\log_2(4t/|t-1|)$.

Since $\Delta\ne0$, $p/k\ne\theta$, and $p/k$ may lie on either side
of $\theta$.

## 1. Two lower bounds at the reduced pair

*For $k\le2^{8192}$.* Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
holds for every integer numerator, at either sign. At $(p,k)$ it
gives $|p/k-\theta|>1/(8230k^2)$, so
$$
 1+\frac1{(\ln2)|p/k-\theta|}<1+\frac{8230}{\ln2}k^2
 \le\Bigl(1+\frac{8230}{\ln2}\Bigr)k^2 . \tag{1}
$$

*For every $k$.* By
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] (b) at
$(p,k)$, $|p/k-\theta|>2^{-53}k^{-31/6}/\ln2$, so
$$
 1+\frac1{(\ln2)|p/k-\theta|}<1+2^{53}k^{31/6}\le2^{54}k^{31/6}. \tag{2}
$$

## 2. Clauses (1) and (2)

By (1), $H(w)<2^{D_+(w)-1}(1+8230/\ln2)k^2$. Since
$(1+8230/\ln2)/2<5938$, $H(w)<5938\cdot2^{D_+(w)}k^2$. Then the
master floor gives
$$
 \log_2q(w)>\ell_{\mathrm{sep}}(w)-D_+(w)-2\log_2k-\log_25938,
$$
and $\log_25938<12.54$. This is (1).

By (2), $H(w)<2^{D_+(w)-1}2^{54}k^{31/6}=2^{D_+(w)+53}k^{31/6}$, and
the master floor gives (2).

## 3. Clause (3)

Here $n$ and $K$ are coprime, so $k=K$ and $p=n$, and
$t/|t-1|<1+1/((\ln2)|n/K-\theta|)$.

*For $K\le2^{8192}$.* By (1),
$\log_2(4t/|t-1|)<\log_2\bigl(4(1+8230/\ln2)\bigr)+2\log_2K$. So
$$
 \log_2q(w)>\frac n{r+1}-2-\log_2\Bigl(4\bigl(1+\frac{8230}{\ln2}\bigr)\Bigr)
 -2\log_2K=\frac n{r+1}-2\log_2K-\log_2\Bigl(16\bigl(1+\frac{8230}{\ln2}\bigr)\Bigr),
$$
and $16(1+8230/\ln2)<189992<2^{17.54}$. If
$r+1\le n/(2\log_2K+17.54)$, then $n/(r+1)-2\log_2K-17.54\ge0$, so
$\log_2q(w)>0$ and $q(w)>1$.

*For every $K$.* By (2) in its first form,
$4t/|t-1|<4(1+2^{53}K^{31/6})\le4(1+2^{-53})2^{53}K^{31/6}$, so
$$
 \log_2q(w)>\frac n{r+1}-\tfrac{31}6\log_2K-57-\log_2(1+2^{-53}),
$$
and $\log_2(1+2^{-53})<0.01$. The condition for $q(w)>1$ follows as
before. ∎

## 4. Remarks

The constants are checked in exact arithmetic by the
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence/_index|evidence]]:
$(1+8230/\ln2)/2<5938$, $5938^{50}<2^{627}$,
$16(1+8230/\ln2)<189992$ and $189992^{50}<2^{877}$, with rational
bounds for $\ln2$. The second inequality of (1) uses $k\ge1$, and
the second of (2) uses $2^{53}k^{31/6}\ge1$.
