---
name: theory/g0_cycles/L14700_two_sided_log_bound/_proof
desc: |
  Split n/K at 19/12 and at 2. In between, the integrals of
  L13505 give a positive quantity at either sign of Lambda,
  and the case of a vanishing integer puts the residue on the
  side of Lambda. Sharper size bounds give the exponent 79/19.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g0_cycles/L14700_two_sided_log_bound/_proof

***

Use the notation of
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] and of
sections 3 to 6 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]:
for a positive odd integer $m$, $v=x(70-x)$, $s=(x-35)^2$,
$f=s(s-25)(s-49)/v^2$, $R_m=f^m/v$, the integrals $J_1$ of $R_m$ over
$[35,40]$ and $J_2$ over $[40,42]$, the residue $r$ of $R_m$ at $0$,
$d_h=\operatorname{lcm}(1,\dots,h)$ and $C=70\cdot2^m d_{2m}$. Put
$\theta_1=\ln(4/3)$, $\theta_2=\ln(9/8)$ and
$A=f(-25)=73122192/9025$.

From that proof the following are used as proved there.

* Lemma 3.1: $J_1>0>J_2$.
* Lemma 3.2: $Cr$, $C(J_1-r\theta_1)$ and $C(J_2-r\theta_2)$ are
  integers.
* Lemma 4.1 and its proof: $d_h\le(15/2)^{h/2}$ for even $h\ge4000$;
  the certificate that $d_h$ has at most $93h/64$ binary digits for
  even $4000\le h\le2^{18}$; and, for $h\ge2^{18}$, by Schoenfeld's
  bound $\vartheta(y)<1.000081\,y$,
  $\ln d_h/h<1.000081(1+1/512+18/4096)$.
* Lemma 4.2 and its proof: $|r|\le A^m/45<8192^m/45$.
* Lemma 4.3: $|J_1|+|J_2|\le(7/1176)\,251^{-m}$ and
  $J_1>253^{-m}/12250$.
* Corollary 6.2: for all integers $n$ and $1\le K\le2^{8192}$,
  $|\alpha-n/K|>1/(8230K^2)$. It rests on Khinchin's Theorems 13
  and 19 and is two-sided.

## 1. The split

Let $n$ be an integer and $K\ge1$.

*If $n/K\le19/12$.* From $3^{12000}>2^{19013}$,
$\alpha-19/12>19013/12000-19/12=13/12000$. So
$$
 -\Lambda=K\ln2\,(\alpha-n/K)>\frac{13\ln2}{12000}K>\frac K{1500}
 \ge\frac1{1500}.
$$

*If $n/K\ge2$.* Then $\Lambda\ge K\ln(4/3)>1/4$.

*If $19/12<n/K<2$ and $K\le2^{8192}$.* By Corollary 6.2,
$|\Lambda|=K\ln2\,|n/K-\alpha|>\ln2/(8230K)>2^{-53}K^{-1}$.

In these three cases $|\Lambda|>2^{-53}K^{-1}\ge2^{-53}K^{-79/19}$.
There remains the case $19/12<n/K<2$ with $K>2^{8192}$, where
$\Lambda$ may have either sign.

## 2. The integer and its sign

Let $19/12<n/K<2$ and $K>2^{8192}$. Put $a=2n-3K$ and $b=2K-n$.
Then $n=2a+3b$ and $K=a+2b$, and since
$\theta_1=2\ln2-\ln3$ and $\theta_2=2\ln3-3\ln2$,
$$
 \Lambda=a\theta_1-b\theta_2 .
$$
From $n<2K$, $b>0$. From $n>K$, $b<K$; from $n<2K$, $a<K$. From
$n/K>19/12$, $a>(2\cdot19/12-3)K=K/6$. For a positive odd $m$ to be
chosen put
$$
 \delta=C(aJ_1-bJ_2),\qquad I=Cr\Lambda-\delta .
$$
By Lemma 3.1 and $a,b>0$, $\delta>0$; this holds at either sign of
$\Lambda$. And
$$
 I=-C\bigl(a(J_1-r\theta_1)-b(J_2-r\theta_2)\bigr)
$$
is an integer by Lemma 3.2. Also $\delta<CK(|J_1|+|J_2|)$, since
$a,b<K$.

*If $I\ne0$.* If $\delta\le5/12$, then
$|Cr\Lambda|=|I+\delta|\ge1-5/12=7/12$, so
$$
 |\Lambda|\ge\frac7{12\,C|r|}>\frac1{2C|r|}. \tag{1}
$$

*If $I=0$.* Then $Cr\Lambda=\delta>0$. So $r\ne0$ and $r$ has the
sign of $\Lambda$, and $r\Lambda=|r||\Lambda|$. Since $-bJ_2>0$,
$$
 |r||\Lambda|=aJ_1-bJ_2>aJ_1>\frac K6J_1,
 \qquad |\Lambda|>\frac{KJ_1}{6|r|}. \tag{2}
$$

## 3. Clause (b) at the exponent 25/6

Take $\lambda=251/15$ and $m$ the least positive odd integer with
$\lambda^m\ge K$. As in Proposition 5.1 of L13505, $m>2000$ since
$251^{2000}<2^{8192}15^{2000}$, and $\lambda^{m-2}<K$. By Lemma 4.1,
$C\le70\cdot15^m$. By Lemma 4.3,
$\delta<70\cdot15^mK(7/1176)251^{-m}=(5/12)K\lambda^{-m}\le5/12$.
From (1) with Lemma 4.2,
$$
 |\Lambda|>\frac{45}{140}(15\cdot8192)^{-m}>2^{-36}K^{-25/6},
$$
using $(15\cdot8192)^2<2^{34}$ and $(15\cdot8192)^6<\lambda^{25}$.
From (2) with Lemmas 4.2 and 4.3,
$$
 |\Lambda|>\frac K6\cdot\frac{253^{-m}}{12250}\cdot\frac{45}{8192^m}
 >2^{-11}K(8192\cdot253)^{-m}>2^{-53}K^{-25/6},
$$
using $(8192\cdot253)^2<2^{42}$ and $(8192\cdot253)^6<\lambda^{31}$.
These are the computations of Proposition 5.1 of L13505, valid
at either sign of $\Lambda$. With section 1 this proves the first
bound of (b) directly. It also follows from (a), proved next.

## 4. The exponent 79/19

**Least common multiples.** For every even $h\ge4000$,
$d_h<2^{93h/64}$. For $h\le2^{18}$ this is the certificate of
Lemma 4.1 of L13505, which the
[[theory/g0_cycles/L14700_two_sided_log_bound/evidence/_index|evidence]]
recomputes. For $h\ge2^{18}$,
$$
 \frac{\ln d_h}h<1.000081\Bigl(1+\frac1{512}+\frac{18}{4096}\Bigr)
 <1.00643<\frac{93}{64}\ln2 ,
$$
since $(93/64)\ln2>1.0072$. So for $m\ge2000$,
$$
 C=70\cdot2^md_{2m}<70\cdot2^{m+93m/32}=70\cdot2^{125m/32}.
$$

**The choice of $m$.** Put $\lambda'=251/2^{125/32}$ and let $m$ be
the least positive odd integer with $\lambda'^m\ge K$. Since
$251^{64000}<2^{8192\cdot32+125\cdot2000}$, that is
$\lambda'^{2000}<2^{8192}<K$, it follows that $m>2000$; and $\lambda'^{m-2}<K$.
By Lemma 4.3,
$$
 \delta<70\cdot2^{125m/32}K\cdot\frac7{1176}251^{-m}
 =\frac5{12}K\lambda'^{-m}\le\frac5{12}.
$$

*If $I\ne0$.* By (1) and $|r|\le A^m/45$,
$$
 |\Lambda|>\frac{45}{140}\bigl(2^{125/32}A\bigr)^{-m}.
$$
The comparison $2^{12250}A^{608}\le251^{2528}$ is the 32nd power of
$(2^{125/32}A)^{19}\le\lambda'^{79}$. Hence
$(2^{125/32}A)^{m-2}\le\lambda'^{79(m-2)/19}<K^{79/19}$ and
$$
 |\Lambda|>\frac{45}{140}\bigl(2^{125/32}A\bigr)^{-2}K^{-79/19} .
$$
The constant is about $2^{-35.42}$, above $2^{-53}$.

*If $I=0$.* By (2), Lemma 4.3 and $|r|\le A^m/45$,
$$
 |\Lambda|>\frac K6\cdot\frac{253^{-m}}{12250}\cdot\frac{45}{A^m}
 =\frac{45}{73500}K(253A)^{-m}.
$$
The comparison $(253A)^{608}2^{12250}\le251^{3136}$ is the 32nd power
of $(253A)^{19}\le\lambda'^{98}$. Hence $(253A)^{m-2}<K^{98/19}$ and
$$
 |\Lambda|>\frac{45}{73500}(253A)^{-2}K^{1-98/19}
 =\frac{45}{73500}(253A)^{-2}K^{-79/19}.
$$
The constant is about $2^{-52.61}$, above $2^{-53}$.

With section 1, $|\Lambda|>2^{-53}K^{-79/19}$ for all integers $n$
and $K\ge1$. This is (a).

## 5. Clause (b)

Since $79/19<25/6$ and $K\ge1$, (a) gives
$|\Lambda|>2^{-53}K^{-25/6}$. Dividing by $K\ln2$ gives
$|\alpha-n/K|>2^{-53}K^{-31/6}/\ln2$.

**Comparison with L328.** The inequality
$2^{-53}K^{-31/6}/\ln2>1/(360K^{143/10})$ is
$360K^{137/15}>2^{53}\ln2$, that is
$360^{15}K^{137}>2^{795}(\ln2)^{15}$. Its left side increases with
$K$. The evidence checks it at $K=29$ and its failure at $K=28$ with
rational bounds for $\ln2$. ∎

## 6. Remarks

The positivity of $\delta$ needs only $a,b>0$, so it holds for
$3/2<n/K<2$. The split at $19/12$ instead of $\alpha$ keeps
$a>K/6$, which the case $I=0$ needs for the factor $K$. Below
$19/12$ the gap to $\alpha$ is at least $13/12000$, which makes that
case elementary at every $K$.
