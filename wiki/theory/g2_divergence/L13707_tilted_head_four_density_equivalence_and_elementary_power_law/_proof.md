---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof
desc: |
  Complete proof of L13707: log-free four-density equivalence via Vandehey-free
  entropy-route s02/s04/s08/s14.1-14.3 and elementary two-parent routing,
  self-contained Selberg elementary PNT, odd-prime Pade good-cut elimination at
  K = 37/8 with exact 4-D cell certificate, binary/ternary cubic
  pair-correlation energy H_3(f) yielding D(B) <<_d B^(-0.056032), and
  k_*-fold Eisenstein multiset uniqueness plus occupied-sum binomial entropy
  for permanent-root escape.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-27T08:48:49Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|..]]

***

## Setup

Let $T(x) = x/2$ ($x$ even) and $T(x) = (m x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $F(x) := \min_{j \ge 0} T^j(x)$,
$E_B := \{x \ge 1 : F(x) > B\}$, $I_h := [2^{h-1}, 2^h) \cap \mathbb{N}$, and
$D(B) := \sup_{X \ge 1} X^{-1}\#(E_B \cap [1, X])$. Put
$\alpha := \log_2 3$, $p := 1/\alpha$, and $p_m := \log_m 2$. For
$0 < c \le 1/16$, let $\mathcal{R}_c := \{z \ge 1 \text{ odd} : T^j(z) \ge 2^{-c j} z \text{ for all } j \ge 0\}$,
$S_c(B; Y) := \sum_{z \le Y,\, z \in \mathcal{R}_c,\, 3 \nmid z,\, F(z) > B} 1/z$,
and $S_c(B) := S_c(B; \infty)$.

---

## Proof of (a): log-free four-density equivalence

Fix $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and $0 < c \le 1/16$. For any odd
$n \ge 1$, let $j_0 = j_0(n) \ge 0$ be the **first** index minimizing
$2^{c j} T^j(n)$ over $j \ge 0$ (a finite search since $2^{c j} > n$ forces
$2^{c j} T^j(n) > n$), and assign $n \mapsto z := T^{j_0}(n)$. Because a
halving multiplies $2^{c j} T^j(n)$ by $2^{c - 1} < 1$, $z$ is always odd, and
minimization gives

$$
T^{j_0 - t}(n) > 2^{c t} z \quad (1 \le t \le j_0),
\qquad T^j(z) \ge 2^{-c j} z \quad (j \ge 0), \tag{1a}
$$

so $z \in \mathcal{R}_c$ and $F(n) = F(z)$ identically. Moreover, $T$ preserves
fertility ($3 \nmid x \implies 3 \nmid T(x)$ since $3 \nmid d$).

### Upper bound per fertile head

Suppose $z \in \mathcal{R}_c$ with $3 \nmid z$. Read an incoming odd trajectory
ending at $z$ backwards on odd vertices with positive halving gaps
$g_1, \dots, g_N \ge 1$, and put $A_l := \sum_{r=1}^l g_r \ge l$,
$w_l := 3^l 2^{-A_l}$, $Y_l := \frac{1}{3}\sum_{r=1}^l w_r$, and
$x_l := (z - d Y_l)/w_l$ ($x_0 = z$, $x_{r-1} = (3 x_r + d)/2^{g_r}$).
By (1a), $x_l > 2^{c A_l} z \ge 2^{c l} z$, and the exact product identity gives
$\frac{z}{w_l x_l} = \prod_{r=1}^l (1 + \frac{d}{3 x_r})$. For $d \in \{1, 5\}$
this product is $> 1$; for $d = -1$, using $-\ln(1 - u) \le \frac{3}{2} u$ on
$[0, 1/3]$ (valid since $x_r \ge 1$) gives
$\prod_{r=1}^l (1 - \frac{1}{3 x_r})^{-1} \le \exp(\sum_{r \ge 1} \frac{1}{2 \cdot 2^{c r}}) = \exp(\frac{1}{2(2^c - 1)}) =: K_c$.
Thus for all $d \in \{1, -1, 5\}$,

$$
w_l \le K_c 2^{-c l}, \qquad 0 \le Y_l \le M_c := \frac{K_c}{3(2^c - 1)}, \tag{1b}
$$

independent of $z$. If $z \le 2 |d| M_c$, the trivial shell bound
$|I_H| \le 2^H \le (2 |d| M_c)(2^H/z)$ already gives $O_{d, c}(2^H/z)$.
Assume $z > 2 |d| M_c$. Then $x_N \in I_H$ forces
$w_N \in [z/2^{H+1}, 3 z/2^H]$ and
$A_N \in J_N := [\alpha N + H - \log_2 z - 2,\, \alpha N + H - \log_2 z + 1]$
(width $3$), so it suffices to bound the total weight $\sum w_N$ of valid
incoming words ending in $I_H$ by $O_{d, c}(1)$.

Two elementary bounds drive the telescoping:

1. *Fixed-prefix packing:* At fixed prefix length $S$ and total valuation $a$
   (common weight $w = 3^S 2^{-a}$), distinct valid prefixes yield distinct odd
   sources $x_S = (z - d Y_S)/w$ inside an interval of length $\le |d| M_c / w$,
   so for every $f \ge 0$ modulo $3^v$,
   $\sum w f(x_S) \le (3^v w + |d| M_c)\operatorname{av}(f)$.
2. *Positive-drift renewal:* For i.i.d. geometric gaps $\Pr(g = e) = 2^{-e}$
   ($e \ge 1$), write $L_m = \sum_{r=1}^m g_r$ and $W_m = L_m - \alpha m$.
   Stopping at the first hit $\tau$ of $[c_0, c_0 + 3]$ and applying strong
   Markov gives $\sum_{m \ge 0} \Pr(W_m \in [c_0, c_0 + 3]) \le \sum_{k \ge 0} \Pr(L_k \le \alpha k + 3)$.
   By Markov's inequality with $\lambda = 3/4$,
   $\mathbb{E}[\lambda^{g_1}] = \lambda/(2 - \lambda) = 3/5$, and
   $\rho := (4/3)^\alpha (3/5) = 0.946617\dots < 19/20$, so the renewal sum is
   at most $U := (4/3)^3 / (1 - \rho) < 45$ uniformly in $c_0 \in \mathbb{R}$.

From the Vandehey-free entropy-route sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
and
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Sections 14.1–14.2 (equations (74)–(76); using
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] and
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), the joint
density $R_v^{t, s}(x) := 3^v \Pr(d Y_t \equiv x \bmod 3^v,\, L_t = s)$
($v \le t$) satisfies
$\sum_s \|R_v^{v, s} - \operatorname{Lift} R_k^{v, s}\|_1 = O_D(k^{-D})$ for
every $D > 0$ uniformly in $v \ge k \ge 1$, and convolves with $\pi_{t - v}$
for $t > v$ (multiplication by $d \in (\mathbb{Z}/3^v\mathbb{Z})^\times$
permutes residues bijectively and preserves all $L^1$ norms identically for
$d \in \{1, -1, 5\}$). Choose $S_0 = S_0(c)$ large (independent of $z$), set
$b_i := \lfloor c S_i / (8\alpha) \rfloor$, $S_{i+1} := S_i + b_i$, and
$Q_i := b_i + b_{i+1}$ so $b_i \ge 1$, $Q_i \le S_i$, and
$3^{Q_i} K_c 2^{-c S_i} \le 1$. At checkpoint $S_i$, advancing $b_i$ gaps and
dropping past restrictions bounds the telescope increment by the transfer of
$|R_v^{t, s - a} - \operatorname{Lift} R_{b_i}^{t, s - a}|$ ($t = N - S_i$,
$v = \min(Q_i, t)$). For $a \le 16 S_i$, packing (1) and renewal (2) bound
$t \ge Q_i$ by $O_D(U S_i b_i^{-D})$ and $b_i \le t < Q_i$ by
$O_D(S_i Q_i b_i^{-D})$. For $a > 16 S_i$, $R_v^{t, s} \le 3^v \pi_t(s)$,
renewal (2), and exponential Markov ($\mathbb{E}[(4/3)^g] = 2$) cost at most
$2 U \cdot 3^{S_i + Q_i} \Pr(L_{S_i} > 16 S_i) \le 2 U [18 (3/4)^{16}]^{S_i}$.
Taking $D = 4$ makes the sum over $i \ge 0$ converge to $O_{d, c}(1)$, and
words with $N < S_0$ plus the base level cost $O(U 3^{S_0 + b_0})$ (the word
sum at fixed $H$ is finite since $A_N \le H/c$). Dividing by
$w_N \ge z / 2^{H+1}$ proves that every fertile head $z \in \mathcal{R}_c$
receives $O_{d, c}(2^H / z)$ odd starts in $I_H$.

### Lower bound per fertile head via Vandehey-free two-parent routing

Fix $z \in \mathcal{R}_c$ with $3 \nmid z$ and $F(z) > B$. By the Vandehey-free
sections
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]
and
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Section 14.3 (equation (83) only — Section 14.4 / Theorem 9.1 / Vandehey are
not used), there exists a single fixed unit cylinder $y \bmod 3^{q_0}$
($q_0 = 3{,}561{,}250$) on every lift $r \bmod 3^n$ of which, for all
sufficiently large $n$ and $|s - 2 n| \le 2\sqrt{n}$, the selected valid
$n$-gap words of total valuation $s$ have normalized weight
$\gg \pi_n(s) \gg n^{-1/2}$. In `s08`, every complete checkpoint
$S_j \ge p_0 := 3{,}176{,}250$ satisfies $A_{S_j} \ge \frac{49}{25} S_j$
($\max_j V_j / S_j < 1/25$), and every later prefix $i$ lies within $0.26 S_j$
of its preceding checkpoint ($\max_j (\delta_j + \delta_{j+1})/S_j < 0.26$);
since each gap is $\ge 1$, every prefix $i \ge p_0$ obeys
$A_i / i \ge (1.96 + 0.26)/1.26 > 1.76$, whence $(1 - c) A_i - \alpha i > 0$
(as $15/16 \cdot 1.76 = 1.65 > \alpha$), while $(1 - c) A_i - \alpha i > -p_0$
for $i < p_0$. Hence all real prefix offsets $Y_i$ of selected words are
bounded by one absolute constant $M > 0$.

Route backwards from $z$ into the cylinder $d y \bmod 3^{q_0}$ by two
elementary steps:

1. Among six consecutive sufficiently large exponents $e_1$ (with
   $(2^{e_1} z - d)/3 > 2^{c e_1} z$), $\operatorname{ord}_9(2) = 6$ and
   $3 \nmid z d$ yield exactly two fertile odd parents
   $u = (2^{e_1} z - d)/3$ ($3 \nmid u$). At most one lies on a pure cycle
   through $z$; pick a nonperiodic $u$.
2. Because $2$ generates $(\mathbb{Z}/3^{q_0+1}\mathbb{Z})^\times$ and
   $3 \nmid u d$, choose $e_2 \ge 1$ solving
   $2^{e_2} u \equiv d(1 + 3 y) \pmod{3^{q_0+1}}$, so
   $t_0 := (2^{e_2} u - d)/3$ is odd, nonperiodic, and obeys
   $t_0 \equiv d y \pmod{3^{q_0}}$. Adding a fixed multiple of
   $\phi(3^{q_0+1}) = 2 \cdot 3^{q_0}$ ensures
   $t_0 > 8 |d| M$, $t_0 - |d| M > 2^{p_0 + 1} z\, 2^{c(e_1 + e_2)}$, and
   $t_0 \ll_{d, c} z$ uniformly in $z$.

For any `s08`/`s14`(83) selected $n$-gap word valid at the lift
$r_n := d^{-1} t_0 \pmod{3^n}$ of $y \bmod 3^{q_0}$, every odd inverse prefix
$x_i = (t_0 - d Y_i) 2^{A_i} / 3^i$ ($0 \le i \le n$) is a positive odd integer
satisfying $x_i > (t_0 - |d| M) 2^{c A_i - p_0} > 2 z\, 2^{c(e_1 + e_2 + A_i)}$
(and every intermediate halving $2^r x_{i-1}$ increases the ratio to
$2^{c(e_1 + e_2 + A_{i-1} + r)} z$ by $2^{(1-c)r} \ge 1$). Combined with
$z \in \mathcal{R}_c$, this guarantees that every step before $z$ stays
strictly above $z \ge F(z) > B$, so $F(x_n) = F(z) > B$ and $z$ is the exact
first $c$-tilted minimizer of $x_n$.

Set $V := H - \log_2 t_0$, $n_* := V/(2 - \alpha)$, and
$s := \lfloor V + \alpha n \rfloor$ for $n \in [n_*, n_* + \sqrt{n_*}]$. For
$2^H / z \ge K'_{d, c}$, $|s - 2 n| \le 2\sqrt{n}$. Because the maximum
circular gap of $\{k\alpha \bmod 1 : 0 \le k \le 6\}$ is
$2\alpha - 3 = 0.169925\dots < 1/4$, at least one in every seven consecutive
integers $n$ satisfies $\{V + \alpha n\} \in [1/4, 1/2]$, placing
$x_n = (t_0 - d Y_n) 2^s / 3^n \in ((7/8) 2^{-1/2}, (9/8) 2^{-1/4}) \cdot 2^H \subset I_H$.
Distinct depths $n$ produce distinct starts $x_n$ because $t_0$ is nonperiodic.
Summing $\gg \sqrt{n_*}$ depths each contributing
$\gg 2^s 3^{-n} / \sqrt{n_*} \gg 2^H / (t_0 \sqrt{n_*})$ starts yields
$\gg_{d, c} 2^H / z$ distinct odd starts in $I_H \cap E_B$ assigned to $z$.

### Assembly of the two-sided inequality and four-density equivalence

Summing the lower bound over distinct fertile heads $z \in \mathcal{R}_c$ with
$F(z) > B$ and $z \le X / K$ (using $H = \lfloor \log_2 X \rfloor$ and
$K = 4 K'_{d, c}$) yields $\#(E_B \cap [1, X])/X \ge C_1 S_c(B; X/K)$.
For the upper bound, strip initial powers of $2$ from each $x \in E_B \cap [1, X]$
to obtain an odd $m = x / 2^r \in E_B \cap [1, X / 2^r]$. If $3 \nmid m$, its
assigned head $z$ is fertile with $F(z) = F(m) > B$ and $z \le m \le X$. If
$3 \mid m$, its first odd successor $w = (3 m + d)/2^e$ ($e \ge 1$) is fertile
with $F(w) \ge F(m) > B$. Since $m\ge1$,

$$
 w\le (3+|d|)m/2^e\le 4X/2^{r+e-1}.
$$

For fixed $r,e$ the map from $x$ to $w$ is injective, and the head
assigned to $w$ satisfies $F(z)=F(w)>B$ and $z\le w\le4X$. Summing
$O_{d,c}(2^H/z)$ over shells meeting $[1,Y]$ costs $O_{d,c}(Y/z)$.
Use $Y=X/2^r$ in the first case and $Y=4X/2^{r+e-1}$ in the second.
The sums of $2^{-r}$ over $r\ge0$ and $2^{1-e}$ over $e\ge1$ are both
two. Thus $\#(E_B \cap [1, X])/X \le C_2 S_c(B; 4 X)$ for all
$B, X \ge 1$.

Letting $X \to \infty$ gives
$C_1 S_c(B) \le \underline{d}(B) \le \overline{d}(B) \le D(B) \le C_2 S_c(B)$,
and partial summation gives
$\underline{d}(B) \le \underline{e}_{\log}(B) \le \overline{e}_{\log}(B) \le \overline{d}(B)$,
establishing all five $\asymp_{d, c}$ comparisons uniformly in $B \ge 1$.
Finally, because every $z$ in $S_c(B)$ satisfies $z \ge F(z) > B$, dyadic
summation over $I_h$ ($2^h > B$) turns
$\#\{z \in I_h : z \in \mathcal{R}_c,\; 3 \nmid z\} \ll_d 2^{(1 - \eta) h}$
into $S_c(B) \ll_d B^{-\eta}$, hence $D(B) \ll_d B^{-\eta}$.

---

## Proof of (b): elementary power law from an effective zero-external-paper shell count

Use $m=3$, $d\in\{1,-1,5\}$, $c=2^{-50}$ and write $\log=\log_2$.
It suffices to impose the tilt through time $q$, where

$$
 K=37/8,\qquad t=\lfloor h/K\rfloor,\qquad q=h+t .
$$

The first $h$ departures determine a start in $I_h$ uniquely. We count
triples of these starts that agree on the next $t$ departures. Step 2
finds a cut for each start at which the congruence for agreement has
few possible differences in either direction. Step 3 uses this to count
the triples by two cubic energies and then to count the starts.

**Words and counts.** For a parity word $W$ of length $b$ let $J(W)$ count
its ones, at positions $0\le j_1<\cdots<j_{J(W)}<b$ in time order. Put

$$
 C(W)=\sum_{\nu=1}^{J(W)}2^{j_\nu}3^{J(W)-\nu}.
$$

Iteration gives $2^b T^b x=3^{J(W)}x+dC(W)$ on the word, and
$C(W W')=3^{J(W')}C(W)+2^b C(W')$. There is one residue modulo $2^b$
for each word. Indeed the two lifts of a residue to the next precision
change the image by an odd number $3^{J(W)}$, so give the two next
parities. Include the zero representative by $T(0)=0$.

Write $a_j$ for the number of odd departures in the first $j$ steps.
For a tilted $x\in I_h$ and $0\le j\le q$,
the ratio $T^j x/x$ is $3^{a_j}2^{-j}$ times the product of
$1+d/(3T^l x)$ over odd departures $l<j$. For $h\ge64$ the sites are
at least $2^{h-1-cq}\ge 2^{h/2}$. The log of the product is at most
$5q2^{-h/2}/(3\ln 2)<1$. Thus

$$
 \alpha a_j\ge(1-c)j-1. \tag{B}
$$

Keep only

$$
 a_{2t}\le 2pt+0.18t,\qquad a_h\le ph+0.041t .
$$

To bound the discarded starts, let $H(p)=-p\log p-(1-p)\log(1-p)$.
Under independent bits with one-probability $p$, each first word of
length $h$ has mass $2^{-hH(p)}(p/(1-p))^{a_h-ph}$. The second cap
fails on at most $2^{hH(p)-0.030t}$ words since
$0.041\log(p/(1-p))>0.030$. For the first cap set $r=p+0.09$. On its
failure the ratio of the Bernoulli-$r$ to Bernoulli-$p$ masses on the
first $2t$ bits is at least $\exp(2tD(r))$, where
$D(r)=r\ln(r/p)+(1-r)\ln((1-r)/(1-p))$. As $D(p)=D'(p)=0$ and
$D''(r)\ge4$, their Bernoulli-$p$ probability is at most
$\exp(-4t\cdot0.09^2)<2^{-0.030t}$. By (B) their count among tilted
starts is at most $2^{hH(p)-0.030t+2ch+2}$. We compare both bounds to
the target at the end of Step 3.

### Step 1: effective elementary prime estimate

Write $x=e^v$, $v\ge0$, and $\ell(n)=\ln n$ within this step.
Let $\Lambda(p^j)=\ln p$ for primes $p$ and $j\ge1$, and $\Lambda(n)=0$ elsewhere.
Put

$$
 \psi(x)=\sum_{n\le x}\Lambda(n),\qquad
 V(v)=\sum_{n\le x}\frac{\Lambda(n)}n,\qquad
 \rho(v)=\psi(x)/x-1.
$$

Each prime power in $(m,2m]$ contributes its prime's logarithm to
$\ln\binom{2m}m$, since the corresponding floor difference is one
and all others are nonnegative. Hence $\psi(2m)-\psi(m)\le2m\ln2$.
Summing at powers of two and rounding up gives $\psi(x)\le4x$.
Now $\sum_{n\le x}\ell(n)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor$
lies between $x\ln x-2x$ and $x\ln x$ by integral comparison. Thus

$$
 |V(v)-v|\le4,\qquad
 \left|\int_0^v\rho(s)\,ds\right|
 =|V(v)-v-\psi(x)/x|\le8.                                    \tag{S1}
$$

Use divisor convolution $*$ and let $\mu$ vanish off squarefree integers,
with value $(-1)^k$ on a product of $k$ distinct primes. Its divisor sum
is $1_{n=1}$ by expansion. Since $\mathbf{1}*\Lambda=\ell$, multiplying
this equality pointwise by $\ell$ and splitting $\ln(ab)$ gives

$$
 \Omega:=\Lambda\ell+\Lambda*\Lambda=\mu*(\ell^2).
$$

We claim $|A(x)-2x\ln x|\le80x$ for $A(x)=\sum_{n\le x}\Omega(n)$.
For $g(y)=(\ln y-1)/y$ put $c_0=\sum_{n\ge1}(g(n)-\int_n^{n+1}g)$.
Then $|c_0|\le\int_1^\infty |g'|\le3$ and

$$
 \left|\sum_{n\le y}g(n)-\int_1^y g-c_0\right|
 \le \int_y^\infty |g'|+\frac{1+\ln y}{y}
 \le \frac{4+2\ln y}{y}\qquad(y\ge1).
$$

Here the extra term bounds the partial end cell.
The sum of $\ell(n)^2$ through $y$ differs from its integral from $1$
by at most $\ln^2 y$ by monotonicity. Evaluating both integrals gives

$$
 \left|\sum_{n\le y}\ell(n)^2-2y\sum_{n\le y}g(n)-(2-2c_0)y\right|
 \le 10(1+\ln y)^2.
$$

Sum with weights $\mu(d)$ at $y=x/d$. The first sum yields $A(x)$
and the second yields $2x(V(v)-1)$ since $\mu*\ell=\Lambda$.
Also $|\sum_{d\le x}\mu(d)/d|\le2$ by
$\sum_{d\le x}\mu(d)\lfloor x/d\rfloor=1$, and
$\sum_{d\le x}(1+\ln(x/d))^2\le\int_0^x(1+\ln(x/s))^2ds=5x$.
This proves the claim with error at most $(10+16+50)x$.

Partial summation of $\Lambda\ell$ costs $\int_1^x\psi(y)\,dy/y\le4x$
beyond $\psi(x)\ln x$. The $\Lambda*\Lambda$ term of $A(x)/x$ is
$\int_0^v(1+\rho(v-u))\,dV(u)$. By (S1),

$$
 E(v):=v\rho(v)+\int_0^v\rho(v-u)\,dV(u),\qquad |E(v)|\le90.
$$

Multiply by $v$, split $v=(v-u)+u$ inside the integral and substitute
the same identity at $v-u$. Taking absolute values gives, for $v\ge1$,

$$
 v^2|\rho(v)|\le540v+\int_0^v|\rho(v-u)|\,dW(u),\qquad
 dW=\sum_{n\ge1}\frac{\Omega(n)}n\,\delta_{\ln n}.
$$

Indeed the errors total at most $90(v+V(v))$, and the positive measures
are $u\,dV(u)$ and the distribution of sums of two arguments of $dV$
with product weights. Partial summation of $A$ gives for any interval
$I$ with endpoints $0\le a<a+b$ and either end convention,

$$
 |W(I)-(2ab+b^2)|\le160+82b.
$$

The endpoint terms $A(y)/y$ contribute $2b$ with error at most $160$,
and integrating $A(y)/y^2$ contributes $2ab+b^2$ with error at most
$80b$. The bound on $A$ also holds at left limits for $y\ge1$.

Set $\epsilon=10^{-5}$, $L=13\,000\,000$, $w=\epsilon/64$,
$\delta=w\epsilon/(384L)$. Every interval of length $3L$ in $[0,\infty)$
contains a closed interval of length $w$ with $|\rho|\le\epsilon/2$.
Indeed (S1) bounds the absolute value of the integral on any interval by $16$.
Choose $s$ in the first third with $\rho(s)\ge-\epsilon/4$ and $r$
in the last third with $\rho(r)\le\epsilon/4$. Monotonicity of $\psi$
gives $\rho(z+h)\ge\rho(z)-4h$ for $h\ge0$.
If $\rho$ reaches $-\epsilon/2$ or lower between $s$ and $r$,
its first such time $b$ has value $-\epsilon/2$ by right continuity
and absence of downward jumps. Then $b-s\ge\epsilon/16$, and $[b-w,b]$
works by the slope bound. Otherwise $[r-w,r]$ works.

Suppose $|\rho|\le M$ on $[T,\infty)$, where $T\ge1$ and
$\epsilon\le M\le4$. Take $v\ge3000T/\delta$, so $v\ge\max(24L,4T,484/w)$.
In $[v/4,v/2]$ fit $\lfloor v/(12L)\rfloor\ge v/(24L)$ consecutive
blocks of length $3L$. Their good intervals reflected by $z\mapsto v-z$
lie in $[v/2,3v/4]$. Taking them half open to avoid double counting,
each has $W$-mass at least $vw-242\ge vw/2$. On them the integrand
saves at least $\epsilon/2$ over $M$. On $v-u<T$ charge an extra $4$.
Thus

$$
 \begin{aligned}
 v^2|\rho(v)|
 &\le540v+M(v^2+160+82v)+4(2vT+160+82T)
       -\frac{w\epsilon}{96L}v^2\\
 &\le (M-4\delta)v^2+2500Tv\le (M-\delta)v^2 .
 \end{aligned}
$$

Starting at $T=1,M=4$ and iterating gives $|\rho(v)|<\epsilon$ for

$$
 v\ge v_*=(3000/\delta)^{\,1+\lfloor(4-\epsilon)/\delta\rfloor}.
$$

Higher powers cost at most $\sqrt{x}\ln x$, since each prime at most
$\sqrt x$ contributes at most $\ln x$. This is below $10^{-7}x$ for
$v\ge64$. Integrating the geometric series for $2/(1-z^2)$ to $1/3$
gives $0.6931471<\ln2<0.6931472$ using terms $z^{2j}$ for $0\le j\le6$
and remainder at most $9/(4\cdot15\cdot3^{15})$ after integration.
Since $1.44268\cdot0.6931472<0.9999899$ and
$1.44271\cdot0.6931471>1.00001$, for every $x\ge\exp(v_*)$ we have

$$
 1.44268\,x<\sum_{p\le x,\ p\ {\rm prime}}\log_2 p<1.44271\,x. \tag{1}
$$

### Step 2: elementary Padé good cut at $K=37/8$ with odd-prime divisor

For all sufficiently large $t$ there is a **good cut**, an integer $i\in[t,h-t]$
with **no** integer solution of

$$
 3^{a_{i+t}}u_i\equiv w_i\pmod{2^{q-i}},\qquad
 0<|w_i|\le 2^{t-4},\qquad |u_i|\le 2^{h-i+1}.       \tag{A}
$$

Take $t\ge\max(4\cdot10^8,100X_0)$, where $X_0\ge3$ is an effective cutoff in Step 1 for

$$
 1.44268\,x < \vartheta_2(x) < 1.44271\,x,\qquad
 \vartheta_2(x)=\sum_{r\le x,\ r\ \mathrm{prime}}\log r
 \quad(x\ge X_0).
$$

Suppose every cut has a witness to (A). Necessarily $u_i\ne0$ since $q-i\ge2t$.
For consecutive cuts set $e=a_{i+t+1}-a_{i+t}\in\{0,1\}$. Then

$$
 2^{q-i-1}\mid 3^e w_i u_{i+1}-w_{i+1}u_i,\qquad
 |3^e w_i u_{i+1}-w_{i+1}u_i|
 \le 5\cdot 2^{q-i-4}<2^{q-i-1}.
$$

Thus all fractions $w_i/(3^{a_{i+t}}u_i)$ coincide. Reduce to $N/D$ with $D>0$,
$\gcd(N,D)=1$, and write

$$
 w_i=R_iN,\qquad 3^{a_{i+t}}u_i=R_iD,\qquad
 D=3^V L,\quad V=v_3(D),\quad 3\nmid L,\quad L\ge1 ,
$$

where $R_i$ are nonzero signed integers. Put $Y=(\log|N|)/t$, so $0\le Y\le1-4/t$ and
$\log|R_i|\le(1-Y)t-4$. At the terminal cut $i=h-t$ we have $L\mid u_{h-t}$, so
$L\le 2^{t+1}$. Also

$$
 \alpha V\ge\alpha a_h-\log|R_{h-t}|
 \ge (K-1+Y-Kc)t+3 .                                 \tag{C}
$$

Here we used $3^{v_3(R_i)}\le |R_i|$. In particular $D>|N|$.

At $i=t$ the integer $R_t(D-N)$ is divisible by $2^h$. Consequently the finite
integer $\nu=v_2(D-N)$ satisfies

$$
 \nu\ge h-\log|R_t|\ge(K-1+Y)t+4 .
$$

Use $k=\min(\nu,\lfloor Kt\rfloor)$, $\kappa=k/t$ and $B=\min(1,\log L/t)$. Then

$$
 0\le Y,B\le1,\qquad K-1+Y\le\kappa\le K,\qquad
 0\le\log L-tB\le1,\qquad D\equiv N\bmod 2^k .
$$

The cap on $k$ leaves the lower bound since $(1-Y)t\ge4$. We also have
$\log|R_t|\ge h-k-5$. This follows from the early congruence if $k=\nu$ and from
$0\le h-\lfloor Kt\rfloor\le5$ otherwise. Hence the early and terminal cuts
respectively give

$$
 \begin{aligned}
 \log D&\le\alpha a_{2t}+h-t+1-\log|R_t|
          \le k+(1+0.18\alpha)t+6,\\
 \log D&\le\alpha a_h+t+1\le (K+1+0.041\alpha)t+6.
 \end{aligned}
$$

Write $V=2\ell+j$, $0\le j\le1$, and $E=\ell/t$. The inequalities
$3^{6309}<2^{10000}$ and $3^{79}>2^{125}$ give $0.6309<p<0.632$. Thus
$1+0.18\alpha<1.286$ and $1+0.041\alpha<1.066$. Using (C), $3>\alpha$,
$0.6309(K-1+Y-Kc)>0.630(K-1+Y)$ and $\log L\ge tB$ shows

$$
 0.315(K-1+Y)\le E\le
 0.316\min(\kappa+1.32-B,\ K+1.07-B),\qquad
 3^j L\,9^\ell\equiv N\pmod{2^k}.                              \tag{D}
$$

In particular the four parameters $(Y,\kappa,B,E)$ fit a fixed region without an
unquantified enlargement.

#### Padé pair and its two orders

For $0<u<\ell$ and $n>0$ integers set $d_0=\ell-u$. Define

$$
 P_n(x)=\sum_{i=0}^u(-1)^i\binom{\ell+n}{i}\binom{u+n-i}{n}x^i,
 \quad
 Q_n(x)=\sum_{i=0}^n(-1)^i\binom{-d_0}{i}\binom{u+n-i}{u}x^i .
$$

All coefficients are integers. The binomial theorem gives

$$
 P_n(x)=[z^u]\frac{(1+(1-x)z)^{\ell+n}}{(1+z)^{d_0}},
 \qquad
 Q_n(x)=[z^n]\frac{(1+z)^{\ell+n}}{(1+(1-x)z)^{d_0}} .           \tag{E}
$$

For example expand $1+(1-x)z=(1+z)(1-xz/(1+z))$ in each expression.

For $y=1-x$ these satisfy the exact identity

$$
 P_n(x)-y^\ell Q_n(x)
 =(-1)^u[z^{d_0-1}]\frac{(x+z)^{\ell+n}}{(1+z)^{n+1}} .         \tag{F}
$$

Indeed on replacing $x+z$ by $(1+z)-y$, the coefficient of $y^a$ on the right is
$(-1)^{u+a}\binom{\ell+n}{a}\binom{\ell-1-a}{d_0-1}$. For $a\le u$ it is the
coefficient in $P_n$ by (E), and for $u<a<\ell$ it vanishes. For $a\ge\ell$ use
$\binom{\ell-1-a}{d_0-1}=(-1)^{d_0-1}\binom{a-u-1}{d_0-1}$
to obtain the coefficient in $-y^\ell Q_n$.

The lowest power of $x$ on the right of (F) is $x^{u+n+1}$ with coefficient
$(-1)^u\binom{\ell+n}{d_0-1}$. The determinant has degree at most $u+n+1$, and
(F) applied at $n,n+1$ therefore gives

$$
 P_nQ_{n+1}-P_{n+1}Q_n
 =(-1)^u\binom{\ell+n}{d_0-1}\binom{u+n+1}{u}\,x^{u+n+1}.        \tag{G}
$$

In particular at $x=-8$ the determinant is nonzero, while
$2^{3(u+n+1)}\mid P_n(-8)-9^\ell Q_n(-8)$ over the integers.

To bound size use (E) at $x=-8$. For a power series absolutely convergent on
$|z|=r$, the modulus of its degree-$m$ coefficient is at most $r^{-m}$ times the
maximum modulus there, by averaging against $e^{-im\theta}$ on the circle. Set
$a=\ell+n$, $z=r e^{i\theta}$, $v=\cos\theta$. For the first quotient in (E) the
log modulus has derivative in $v$ with sign

$$
 9a(1+r^2+2rv)-d_0(1+81r^2+18rv).
$$

This is positive at $r=1/20$ since $a>d_0$ and $8-72r^2>0$. For the second
quotient the corresponding sign is that of
$a(1+81r^2+18rv)-9d_0(1+r^2+2rv)$, an increasing affine function of $v$. Its
maximum modulus occurs at an endpoint at $r=1/16$. At the positive endpoint we
can drop the denominator, which is at least one. Thus

$$
 \begin{aligned}
 |P_n(-8)|&\le 20^u(29/20)^{\ell+n}(20/21)^{\ell-u},\\
 |Q_n(-8)|&\le 16^n\max\big((17/16)^{\ell+n},
                    (15/16)^{\ell+n}(16/7)^{\ell-u}\big).
 \end{aligned}                                                  \tag{H}
$$

#### Odd divisors

Let $r$ be an odd prime. Write

$$
 u=ir+a,\quad n=j'r+b,\quad u+n=sr+c',\quad\ell+n=dr+e,
 \qquad 0\le a,b,c',e<r .
$$

In this step the index $d$ in a band is unrelated to the map offset. Suppose
$s=i+j'+1$, $d>s$ and $\ell-u\le(d-s)r$. Then $c'=a+b-r<\min(a,b)$, $e\le c'$ and
$-(\ell-u)\equiv c'-e\bmod r$. For any integral $H=Ar+B$ with $0\le B<r$, the
formal series identity

$$
 (1+z)^H\equiv(1+z^r)^A(1+z)^B\bmod r
$$

holds even for negative $A$ by taking inverses of units. Thus $\binom Hm$ is zero
modulo $r$ if $m\bmod r>B$.
For the coefficient indexed by $m$ in $P_n$, a nonvanishing first binomial would
require $m\bmod r\le e\le c'$. For $Q_n$ it would require
$m\bmod r\le c'-e\le c'$. In both cases the low digit of $u+n-m$ is
$c'-(m\bmod r)<\min(a,b)$, so the second binomial vanishes modulo $r$. This
proves simultaneous coefficient divisibility for each such prime.

The following certificate chooses degrees large enough to exploit many such
primes. All real quantities in its inequalities are **per $t$**, except the raw
integer labels described below. For positive $U,H$ with $U<E$ put $T=U+H$. These
are continuous target degrees for $u,n,u+n$. Use the log cost

$$
 C=\max\begin{cases}
 B+U\log20+(E+H)\log(29/20)+(E-U)\log(20/21),\\
 Y+4H+(E+H)\log(17/16),\\
 Y+4H+(E+H)\log(15/16)+(E-U)\log(16/7).
 \end{cases}                                                     \tag{I}
$$

Use the 594 bands $\beta=(i,j',s,d)$ with $0\le i\le10$, $i\le j'\le i+3$,
$s=i+j'+1$, $s+1\le d\le2s+1$. Define, omitting quotients with zero divisor,

$$
 \begin{aligned}
 A_\beta&=\max\left(\frac{U}{i+1},\frac{H}{j'+1},\frac T{s+1},
                 \frac{E+H}{d+1},\frac{E-U}{d-s}\right),\\
 Z_\beta&=\min\left(\frac U i,\frac H{j'},\frac Ts,\frac{E+H}{d}\right),\\
 g_\beta&=1.44268 Z_\beta-1.44271 A_\beta.
 \end{aligned}                                                   \tag{J}
$$

For actual integer degrees evaluate these formulas at $U=u/t$, $H=n/t$,
$E=\ell/t$. Every prime in $(tA_\beta,tZ_\beta]$ has the four indicated floors
and the required inequality for $\ell-u$. Different bands have disjoint prime
sets since the floors determine the band. Empty bands contribute no primes and
have $g_\beta\le0$. With both endpoints beyond $X_0$ the binary log of the
product in any chosen set of bands is therefore at least $t\sum g_\beta$, by (1).
All these primes are odd.

#### From the integer certificate to the continuous domain

Use $G=1024$, $D_*=1000G^2$, $P_*=10^5$. Take real grid coordinates

$$
 y=GY,\qquad r=G(\kappa-K+1-Y),\qquad b=GB,
 \qquad y,r\ge0,\quad y+r\le G,\quad b\in[0,G].
$$

Here $r$ is a coordinate, independent of the preceding prime notation. Set

$$
 l_-=315(3712+y),\qquad
 l_+=316(5064+\min(y+r,768)-b).
$$

As $f$ runs from $0$ to $G$, $((G-f)l_-+fl_+)/D_*$ runs from the lower bound on
$E$ in (D) to at least its upper bound. Indeed $3712=(K-1)G$ and
$5064=\lfloor(K+0.32)G\rfloor+1$ with $0.75G=768$. Choose $f$ to give $E$
exactly. The break in slope is at $y+r=768$.

At every mesh vertex assign the following integer labels, writing
$\lfloor\cdot\rfloor$ for downward rounding.

$$
 \begin{aligned}
 k_*&=3625G^2+(y+r)1000G,& Y_*&=1000Gy,& B_*&=1000Gb,\\
 E_*&=(G-f)l_-+fl_+,& T_*&=\left\lfloor\frac{k_*-\lfloor D_*/10000\rfloor}{3}\right\rfloor,\\
 U_*&=\left\lfloor\frac{376385T_*+70777E_*+111659(Y_*-B_*)}{10^6}\right\rfloor,
 &H_*&=T_*-U_* .
 \end{aligned}                                                   \tag{K}
$$

The scaled values of $\kappa,Y,B,E,T,U,H$ at a vertex are those labels divided by
$D_*$. In particular $3T\le\kappa-\lfloor D_*/10000\rfloor/D_*$. The formulas
give $1.14<E<1.81$, $1.20<T<1.55$, $.42<U<.83$, $H>.37$ and $E-U>.31$ at the
vertices.

Compute $C_*$ by taking (I) on the integer labels, replacing each log by the
corresponding entry of

$$
 (432193,53606,-7038,8747,-9310,119265)
$$

in the order $20,29/20,20/21,17/16,15/16,16/7$, and multiplying the remaining
coefficients by $P_*$. Each entry $a$ satisfies $2^{a-1}\le x^{P_*}<2^a$ by
integer comparison after clearing denominators. All log multipliers are
nonnegative, so $C_*\ge P_*D_* C$, even for the negative logs. Let

$$
 g_{\beta,*}=144268\lfloor D_*Z_\beta\rfloor
               -144271\lceil D_* A_\beta\rceil
             \le P_*D_*g_\beta .
$$

Use the three triangles with vertices $(O,A,B_0)$, $(A,C_0,D_0)$ and $(A,D_0,B_0)$, where

$$
 O=(0,0),\quad A=(768,0),\quad B_0=(0,768),\quad
 C_0=(1024,0),\quad D_0=(0,1024).
$$

Take products with $[0,G]$ in each of $b,f$. At the twelve vertices of each cell
**use one common set** $\mathcal S$ of those bands for which the sum of
$g_{\beta,*}$ over the twelve vertices is positive. Accept precisely when

$$
 \min_{\text{vertices}}\left(3P_*T_*-C_*+
                   \sum_{\beta\in\mathcal S}g_{\beta,*}\right)>D_* .   \tag{L}
$$

Otherwise subdivide the triangle by joining its three edge midpoints and bisect
both other intervals, giving sixteen cells. Through depth eight these midpoints
are integral since $768$ and $1024$ are multiples of $2^8$.

The integer evaluation in `evidence/main.py` on 1,874 distinct vertices found 873
accepted cells, with counts

$$
 (0,42,92,55,134,148,181,173,48)
$$

at depths zero through eight. The minimum left side of (L) divided by $D_*$ has
integer part five.

For a point of an accepted cell take the product of its triangular barycentric
weights and its two linear interval interpolation weights. These give twelve
nonnegative weights summing to one. They reproduce $\kappa,Y,B,E$ exactly, since
$E$ is affine in the triangle on each side of the kink and affine separately in
each interval variable. **Define** $T,U,H$ at the point by the same weighted
combination of the vertex values in (K). There is no interpolation of a floor
function and no requirement to reapply (K) at an interior point. All the
displayed degree bounds and the slack in $3T$ persist. The function $C$ is convex
in the resulting tuple, each $A_\beta$ convex and each $Z_\beta$ concave. Taking
this same average of (L) therefore proves

$$
 3T-C+\sum_{\beta\in\mathcal S} g_\beta>10^{-5}.                \tag{M}
$$

A negative band estimate still bounds the corresponding prime sum from below.

#### Rounding and the two linear forms

Choose $u=\lfloor tU\rfloor$, $n=\lfloor tH\rfloor$. Work separately with $n'=n$
and $n'=n+1$. We have $0<u<\ell$ and $n'>0$. Since $|u-tU|\le1$ and
$|n'-tH|\le1$,

$$
 3(u+n'+1)\le3tT+6\le k
$$

by the slack in (K). In fact $u\le tU$, $n'\le tH+1$. Let $\Omega_{n'}$ be the
product of primes for the selected bands in (J) at the **actual** degrees $u,n'$.
There is no need for the same product at the two orders.

Each endpoint $tA_\beta,tZ_\beta$ changes by at most two when moving from the
interpolated to the actual degrees, since the numerators change by at most two
and the denominators are positive integers. The actual endpoints exceed $t/100$
by the bounds in (K) and $i\le10$, $j'\le13$, $s\le24$, $d\le49$. Hence the prime
estimate applies and

$$
 \log\Omega_{n'}\ge t\sum_{\beta\in\mathcal S}g_\beta-6|\mathcal S|,
$$

since $2(1.44268+1.44271)<6$. The coefficient divisibilities proved above hold
for this product. By (H), (I), $\log L\le tB+1$, $j\le1$ and the same rounding
errors,

$$
 |3^j L P_{n'}(-8)|+|NQ_{n'}(-8)|\le 2^{tC+12}.
$$

For instance the first log bound increases by at most
$1+\log 3+\log20+\log(29/20)+|\log(20/21)|<10$. The second increases by at most
$4+\max(\log(17/16),|\log(15/16)|+\log(16/7))<7$. Adding the terms costs at most
one further bit.

Now form the signed integer

$$
 Z_{n'}=\frac{3^j L P_{n'}(-8)-NQ_{n'}(-8)}{\Omega_{n'}} .
$$

By (M),

$$
 |Z_{n'}|\le 2^{t(C-\sum_{\beta\in\mathcal S}g_\beta)+12+6|\mathcal S|}
 <2^{3(u+n')}.
$$

Indeed $|\mathcal S|\le594$, $3(u+n')\ge3tT-6$ and $10^{-5}t>12+6\cdot594+6$. On
the other hand the numerator equals

$$
 3^j L\big(P_{n'}(-8)-9^\ell Q_{n'}(-8)\big)
                 +(D-N)Q_{n'}(-8).
$$

Both terms are divisible by $2^{3(u+n'+1)}$ by (F), (D) and the slack in $k$. The
denominator is odd, so the same divisibility holds for $Z_{n'}$. Consequently
both $Z_n$ and $Z_{n+1}$ vanish. Their two numerator equations contradict (G) at
$-8$ since $3^j L\ne0$. This proves that a good cut exists.

### Step 3: binary and ternary cubic energies and the count of starts

Assign each word $W$ mass $f(W)=z^{J(W)}/(1+z)^{|W|}$, where $z=1697/1000$.
The total at each length is one. Always add masses at coincident values,
and restrict families without renormalizing them. Put $y=37/100$ and
$\Lambda=48372880/10^8$. Use the constants

$$
 v=\log\left(\frac{zy}{1-y}\right)+\tfrac12\log\Lambda,\qquad
 C_0=-\log(y(1+z))+pv,\qquad E_0=\log(1+z)-p\log z .
$$

We will use $v+\alpha/3<0$ and $C_0>-1.994/6$. The scalar checks appear
at the end of the proof of (b).

#### Energies on fibers

Use counting measure on the integers and on finite cyclic groups. For
nonnegative finitely supported masses $g,h$ set

$$
 R_{g,h}(s)=\sum_x g(x)h(x+s),\quad
 P_g(s,t')=\sum_x g(x)g(x+s)g(x+t'),\quad
 \tau(g)=H_3(g)^{1/6}=\left(\sum_s R_{g,g}(s)^3\right)^{1/6}.
$$

Expanding the cube and grouping triples by their two differences from the
first entry gives

$$
 \sum_s R_{g,h}(s)^3=\langle P_g,P_h\rangle,\qquad
 \|P_g\|_2=\tau(g)^3,\qquad
 \|R_{g,h}\|_3\le\tau(g)\tau(h)
$$

by Cauchy–Schwarz. Translation and multiplication by a unit preserve
$\tau$. Pushing mass onto a quotient can only increase it, since the
correlation on each projected difference sums all the original correlations
there before cubing.

We also need a bound that retains the structure of each fiber. For a
subgroup $H$ choose a representative $\sigma(r)$ of each coset $r$ and
write $g_r(u)=g(\sigma(r)+u)$ on $H$, $b(r)=\tau(g_r)$. Then

$$
 \tau(g)\le\tau(b). \tag{F1}
$$

Indeed, for fixed quotient difference $s$ and $w\in H$,

$$
 R_{g,g}(\sigma(s)+w)=
 \sum_r R_{g_r,g_{r+s}}(w+\sigma(r)+\sigma(s)-\sigma(r+s)).
$$

The $\ell^3$ triangle inequality in $w$ and the mixed bound give at most
$R_{b,b}(s)$ for the norm. Cube and sum over $s$. Thus the carries from
the choice of representatives cost no factor.

#### Binary blocks

Let $g_b$ assign to each input residue modulo $2^b$ its word mass for
$d=1$. Over a residue $r$ at length $b$, the input $r+2^b u$ gives
$T^b r+3^{J(W)}u$ after $b$ steps. This is an affine permutation of the
remaining $l$ bits modulo $2^l$. Thus the fiber of $g_{b+l}$ is $g_b(r)$
times a copy of $g_l$ with the same energy, giving
$\tau(g_{b+l})\le\tau(g_b)\tau(g_l)$ by (F1).

At length 12 form the integer array $F=2697^{12}g_{12}$ and put
$H=H_3(F)$ using cyclic differences. The exact convolution in
`evidence/main.py` gives $H\bmod 2^{64}=\texttt{7901d800145eaa01}$ and

$$
 2^{18}\le
 \left\lfloor\frac{2697^{72000}}{2^{23928}H^{1000}}\right\rfloor<2^{19}.
$$

The driver multiplies the packed array by its reversal. Each coefficient
is at most $4096\max(F)^2$, strictly below the packing base. Folding
indices modulo 4096 gives the cyclic correlations up to a shift of their
index. In particular $H_3(g_{12})^{1000}\le 2^{-23928}$.
Splitting into blocks of twelve with a remainder of mass one gives

$$
 \tau(g_b)\ll 2^{-1.994 b/6}\le 2^{C_0 b}. \tag{F2}
$$

At a **fixed** count $a$, the residue of $C(W)$ modulo $2^b$ equals
$-3^a$ times the corresponding input for $d=1$. Hence the binary
projection of any such family is bounded by a unit permutation of $g_b$.
This concerns the words themselves, so applies for every map here.
The fixed count matters. For example the words $10,11$ have offsets
$1,5$ which agree modulo four.

#### The ternary difference law

Put $y=37/100$, $\pi(g)=(1-y)y^{g-1}$ for $g\ge1$. For independent such gaps let

$$
 X_a=\sum_{j=1}^a 3^{j-1}2^{-(g_1+\cdots+g_j)}
       \pmod {3^a},\qquad p_a(x)=\Pr(X_a=x).
$$

At $a=0$ the group is trivial and its mass is one. For an integer $\Delta$ define

$$
 \Gamma_{a,\Delta}(x)=\sum_{r\bmod 3^a}p_a(r)p_a(2^\Delta r+x).
$$

This is the distribution of $X'_a-2^\Delta X_a$ for independent copies. In
particular $\|\Gamma_{a,\Delta}\|_3\le1$. All negative powers of two use modular
inverses.

The outer gap $g$ gives $X_a=2^{-g}(1+3X_{a-1})$
with the inner variable from the remaining gaps. Use $g'$ for the other copy. The
condition $X'_a=2^\Delta X_a+x$ becomes

$$
 3(X'_{a-1}-2^{\Delta'}X_{a-1})
   =N\pmod {3^a},\qquad
 \Delta'=\Delta-g+g',\qquad N=2^{\Delta'}-1+2^{g'}x .
$$

It contributes zero unless $3\mid N$. Otherwise divide by three at one lower
precision. Thus

$$
 \Gamma_{a,\Delta}(x)=\sum_{g,g'\ge1}\pi(g)\pi(g')\,\mathbf{1}_{3\mid N}
                   \Gamma_{a-1,\Delta'}(N/3).
 \tag{T1}
$$

In this calculation only, let $d$ denote the certificate depth. Put $Q=3^d$,
$P=2Q$. The powers of two run over all units modulo $3Q$ with exact period $P$.
Indeed $v_3(4^{3^j}-1)=1+j$ by cubing, and $2$ has order two modulo three. For
$a\ge d+1$ put

$$
 W_a(r,w)=\max_{\Delta\equiv r\bmod P}
 \left(\sum_{\substack{x\bmod 3^a\\x\equiv w\bmod Q}}
                  \Gamma_{a,\Delta}(x)^3\right)^{1/3}.
$$

The maximum has finitely many distinct candidates. For a nonnegative $P$ by $Q$
array $V$ put

$$
 Z_V(r,x)=
  \sum_{g,g'\ge1} \pi(g)\pi(g')\,\mathbf{1}_{3\mid N}
       V\big((r-g+g')\bmod P,(N/3)\bmod Q\big),\quad
 N=2^{r-g+g'}-1+2^{g'}x\bmod 3Q ,
$$

where $N/3$ is used only on the allowed branch. Define

$$
 \mathcal T V(r,w)=
   \left(\sum_{c=0}^2 Z_V(r,w+cQ)^3\right)^{1/3}.
 \tag{T2}
$$

The sums can equally use $g,g'=1,\ldots,P$ with weights
$(1-y)y^{g-1}/(1-y^P)$, including $g=P$ for residue zero.

For $a\ge d+2$ fix $\Delta\equiv r$ and restrict (T1) to one class
$x\equiv w+cQ\bmod 3Q$. For each gap pair the divisibility test is constant
there. When allowed, moving $x$ by $3Qj$ moves $N/3$ by $2^{g'}Qj$ modulo
$3^{a-1}$. This is a bijection onto one full class modulo $Q$ at the lower
precision. Minkowski's inequality on this class bounds its norm by
$Z_{W_{a-1}}(r,w+cQ)$. Cube, sum over the three disjoint classes, take the cube
root, then maximize over $\Delta$. This gives

$$
 W_a\le\mathcal T W_{a-1}.
 \tag{T3}
$$

In particular the geometric averaging occurs **inside** each of the three cubes.

The certificate needs one positive array $1\le V\le M=10^8$ with
$\mathcal T V\le\Lambda V$. By monotonicity and positive homogeneity in (T2),
$W_{d+1}\le1\le V$ gives $W_a\le\Lambda^{a-d-1}V$ for every $a\ge d+1$.
Consequently for every $a\ge0$ and $\Delta$,

$$
 \|\Gamma_{a,\Delta}\|_3
     \le C_\Gamma\Lambda^a,\qquad
 C_\Gamma=M Q^{1/3}\Lambda^{-(d+1)}
 \tag{T4}
$$

using the trivial bound at smaller $a$. At $d=8$ the initial level is $a=9$ and
the first induction step $a=10$.

#### Checking the finite comparison

The full run of `evidence/util/base3_cubic_cert.c` checks (T2) at $d=8$
by the following upper bounds.

For $u\bmod 3Q$ put $B(s,u)=V(s,(u-1)/3)$ if $u\equiv1\bmod3$, and zero
otherwise. Array indices wrap modulo $P,Q$. Define

$$
 E(s,u)=\sum_{j\ge1} \pi(j) B(s+j,2^j u).
$$

It vanishes on nonunits. Since $2^{r-g+g'}+2^{g'}x=2^{g'}(2^{r-g}+x)$, direct
substitution gives

$$
 \begin{aligned}
 E(s,u)&=(1-y)B(s+1,2u)+y E(s+1,2u),\\
 Z_V(r,x)&=\sum_{g\ge1}\pi(g)E(r-g,2^{r-g}+x)\\
         &=(1-y)E(r-1,2^{r-1}+x)+y Z_V(r-1,x).
 \end{aligned} \tag{T5}
$$

Both arrays lie in $[0,M]$. The backward pass stores $E(s,2^i)$ in column $i$.
The first term reads the next row and the column $(2^{i+1}-1)/3$ exactly when
$i+1$ is even, with powers reduced modulo $3Q$. The forward pass looks up
$2^{r-1}+x$ through the inverse table of powers, giving zero for every nonunit.
These are the two updates in `b3_worker`.

For a tile of rows $[A,B)$ write $h_0=27$. The backward pass starts with the
constant $M$ at $B-1+h_0$ and computes down to $A-h_0-1$. It stores the needed
values at $A-h_0-1,\ldots,B-2$, exactly $B-A+h_0$ rows. The forward pass starts
at $A-h_0-1$ with $M$, computes rows $A-h_0,\ldots,B-1$ and records $[A,B)$. The
periods apply to lookups even at negative row indices. Each pass replaces
$(63u+37v)/100$ by its ceiling. Induction in the respective directions gives
upper bounds by (T5). Initializing both far boundaries with $M$ accounts for the
entire infinite tail. No numerical tail estimate or rounding allowance needs to
be added.

For the three upper entries $x_i$ at $w,w+Q,w+2Q$ write $m=\max x_i$, $D=262144$.
When $m>0$ the code uses

$$
 i_j=\lceil Dx_j/m\rceil,\quad J(i)=\lceil i^3/D^2\rceil,\quad
 s=\sum_j J(i_j),\quad K(s)=\lceil(sD^2)^{1/3}\rceil.
$$

Then $s/D\ge\sum_j(x_j/m)^3$ and the output $\lceil mK(s)/D\rceil$ majorizes
their cubic norm. The zero case is exact. The trial sweeps may freely round down
and rescale the array, as they only propose a positive test vector. The final
sweep uses the resulting $V$ without further rescaling and requires all workers
to finish successfully. Its integer output $T$ satisfies $T\ge\mathcal T V$, so
the printed integer

$$
 R=\max_{r,w}\left\lceil 10^8T(r,w)/V(r,w)\right\rceil
$$

certifies $\Lambda=R/10^8$. The full run gives $R=48372880$.

At depth eight $Q=6561$, $P=13122$, $3Q=19683$, $PQ=86093442$. Every candidate
entry is in $[1,M]$. Both averaging passes preserve the upper bound $M$ and the
forward ceiling remains positive. The numerator before division is at most
$100M+99$. The normalization numerator is at most $(D+1)M$, $s\le3D$, $K(s)<2D$,
and the norm output is at most $2M$. The cube products are at most $8D^3$, and
the final ratio numerator is at most $2M^2+M$. Both fit the wide integer types
used. The buffer indices above respect the allocated width, including a shorter
final tile.

#### Ternary blocks

Return to $d$ as the map offset. Fix length $b$ and count $a$. The
reversed gaps of $W$ are $b-j_a,j_a-j_{a-1},\ldots,j_2-j_1$ for $a>0$.
Their sum is $b-j_1\le b$, and they recover the word including its leading
zeros. Use the empty vector if $a=0$. Then $2^{-b}C(W)$ modulo $3^a$ is
exactly the value of $X_a$ on this vector. Its gap probability
$(1-y)^a y^{\sum g_j-a}$ is at least $(1-y)^a y^{b-a}$.
Consequently the mass at each such residue $s$ is at most

$$
 [y(1+z)]^{-b}\left(\frac{zy}{1-y}\right)^a p_a(s).
$$

Since $H_3(p_a)=\|\Gamma_{a,0}\|_3^3$, (T4) and projection give for the
mass $\mu$ on the **integers** $C(W)$, and also for its reduction $\bar\mu$
modulo $3^a$,

$$
 \tau(\mu)\le\tau(\bar\mu)
 \le\sqrt{C_\Gamma}\,2^{C_0 b+v(a-pb)}. \tag{F3}
$$

#### Fixing the cut and the counts

Assign each retained start one good cut $i$, for instance the least.
Write its length-$q$ word as

$$
 \underbrace{A}_{t}\ \underbrace{B}_{i-t}\quad
 \underbrace{Y}_{t}\ \underbrace{D}_{h-i-t}\ \underbrace{Z}_{t}.
$$

Fix $i$ and the five counts, writing $a_W=J(W)$ for a named block
$W$. Include empty blocks with mass one. Split $Y=Y_1Y_2$ just before
the suffix attaining the maximum

$$
 \delta_2=\max_{S\ \mathrm{suffix\ of}\ Y}(\alpha J(S)-|S|),
 \qquad \delta_1=\max(0,\alpha a_A-t).
$$

The empty suffix is allowed, so $\delta_2\ge0$. The maximizer is unique
since $3^j=2^l$ for integers $j,l$ requires $j=l=0$. Fix also the split
position and both counts $a_{Y_1},a_{Y_2}$. All these choices together
have at most $(h+1)^9$ possibilities. For now fix the **words** $B,D$.
We will sum their masses, so their number costs no exponential factor.

Let $\mu_Y$ be the integer mass of $C(Y)$ from words in this class,
each distinct word taken once with weight $f(Y)$. Each term in $C(Y)$
is at most $2^{t+\delta_2}$ by using the suffix after that odd departure.
Thus $0\le C(Y)\le t2^{t+\delta_2}$. In computing the energy we may
enlarge the class to all products of the two fixed-count families, since
the masses are nonnegative. Write $l=|Y_1|$. In

$$
 C(Y)=3^{a_{Y_2}}C(Y_1)+2^l C(Y_2)
$$

the residue modulo $2^l$ identifies $Y_1$ by the fixed counts. The
mass in that fiber, in units of $2^l$, is the translated suffix mass
times $f(Y_1)$. Apply (F1), (F2) to the prefix and (F3) to the suffix.
Since $a_{Y_2}-p|Y_2|=\delta_2/\alpha$,

$$
 \tau(\mu_Y)\ll 2^{C_0t+v\delta_2/\alpha}. \tag{F4}
$$

For a word $A$ let $r\in[0,2^i)$ be the input residue of $AB$ and put
$x_0=T^i r$. We have

$$
 2^i x_0=3^{a_A+a_B}r+d\big(3^{a_B}C(A)+2^t C(B)\big).
$$

Therefore $x_0=x_*+3^{a_B}V$ with the same
$0\le x_*<3^{a_B}$ for all $A$. This defines an integer $V=V(A)$.
The elementary bound $C(AB)\le i2^i3^{a_A+a_B}$ gives
$|V|\le(2+5h)3^{a_A}$. After subtracting $2^ix_*$ and dividing by
$3^{a_B}$, we obtain

$$
 2^i V\equiv dC(A)+(d2^t C(B)-2^i x_*)/3^{a_B}\pmod{3^{a_A}} .
$$

Both $2$ and $d$ are units modulo powers of three. Let $\mu_V$ place
weight $f(A)$ at $V(A)$ for each distinct word $A$ in the class. By this
affine relation, projection and (F3) give

$$
 \tau(\mu_V)\ll 2^{C_0t+v(a_A-pt)}
       \le 2^{C_0t+v\delta_1/\alpha+ct+1}. \tag{F5}
$$

Indeed (B) gives $\alpha a_A-t\ge-ct-1$ and $-1<v<0$.

#### Agreement on the final block

For fixed $B,D$, the pair $(A,Y)$ determines the length-$h$ word
$ABYD$, hence at most one start in the shell and one resulting $Z$.
Write that start as $x=r+2^i U$ with $0\le U<2^n$, $n=h-i$.
For each final word $Z$ put

$$
 M(Z)=\sum_{(A,Y)\ \mathrm{giving}\ Z} f(A)f(Y)
$$

over retained starts in the fixed class. We will bound $\sum_Z M(Z)^3$.
For two starts giving the same $Z$, the sites at time $i+t$ agree
modulo $2^n$ because they have the same next word $DZ$ of length $n$.
Take each difference as the second value minus the first. At time $i$
the site is $x_*+3^{a_B}(V+3^{a_A}U)$. Applying the word $Y$ and
multiplying the agreement by $2^t$ gives

$$
 3^{a_Y+a_B}(\Delta V+3^{a_A}\Delta U)+d\,\Delta C
       \equiv0\pmod{2^{n+t}},\qquad \Delta C=\Delta C(Y). \tag{G1}
$$

Consider the simple bipartite graph of possible integer differences
$\Delta V,\Delta C$ in these agreements. An edge requires only one
witness $\Delta U$, irrespective of the number of witnesses.

- Fix $\Delta C$. Dividing (G1) by the odd factor fixes
  $\Delta V+3^{a_A}\Delta U$ modulo $2^{n+t}$. Its absolute value is
  at most $(4+10h+2^n)3^{a_A}$. Hence there are
  $O((1+h)2^{\delta_1})$ lifts. Each fixes $\Delta V$ modulo $3^{a_A}$
  and allows $O(1+h)$ choices in its range. The degree on this side
  is $D_C\ll (1+h)^2 2^{\delta_1}$.
- Fix $\Delta V$. For two distinct values of $\Delta C$, subtract
  (G1). The difference of the witnesses has absolute value at most
  $2^{n+1}$, and $a_A+a_B+a_Y=a_{i+t}$ is fixed across the class.
  Goodness in (A) forces the **scaled** differences $d\,\Delta C$ to
  be spaced by more than $2^{t-4}$. Their interval has length at most
  $2|d|t2^{t+\delta_2}$. The degree on this side is
  $D_V\ll (1+h)2^{\delta_2}$.

A triple in the cube of $M(Z)$ gives two edges by comparison with
its first start. For vectors $\mathbf u,\mathbf w$ of the two
differences in $V,C(Y)$ respectively, write $\mathbf u\sim\mathbf w$
when both coordinate pairs are edges. Dropping restrictions on the
two triples of words separately gives

$$
 \begin{aligned}
 \sum_Z M(Z)^3
 &\le \sum_{\mathbf u\sim\mathbf w}P_{\mu_V}(\mathbf u)P_{\mu_Y}(\mathbf w)\\
 &\le D_V D_C\,\|P_{\mu_V}\|_2\|P_{\mu_Y}\|_2 .
 \end{aligned} \tag{G2}
$$

Indeed the product in the first line sums the weights of all ordered
triples of $A$ words and all ordered triples of $Y$ words with those
differences, keeping multiplicities even at coincident integer values.
Each actual triple occurs at most once on the left because the three
pairs determine the starts and hence their common $Z$. No summation
over lifts or over $Z$ remains on the right. Cauchy–Schwarz on edges
gives the second line since the two degrees for vectors are at most
$D_V^2,D_C^2$. Taking cube roots, (F4) and (F5) give

$$
 \begin{aligned}
 \|M\|_3
 &\le (D_V D_C)^{1/3}\tau(\mu_V)\tau(\mu_Y)\\
 &\ll (1+h)2^{2C_0t+ct+1+(1/3+v/\alpha)(\delta_1+\delta_2)}
 \le (1+h)2^{2C_0t+ct+1}.
 \end{aligned} \tag{G3}
$$

#### Summing over the final words and the fixed data

The final count $a_Z$ is fixed. Write $f_Z=z^{a_Z}/(1+z)^t$ for
the common mass of these words. Hölder **on the final words** gives

$$
 \sum_Z f(Z)M(Z)
   \le\left(\sum_Z f(Z)^{3/2}\right)^{2/3}\|M\|_3
   \le f_Z^{1/3}\|M\|_3
$$

since their total mass is at most one. Multiply by $f(B)f(D)$ and sum
over the words $B,D$ of the fixed counts. Their product masses sum to
at most one, and (G3) is uniform in both words. This bounds the total
weight of starts for the fixed integer parameters. Every such start has
weight $z^{a_q}/(1+z)^q$. To return to the number of starts use
$a_Z=a_q-a_h$ and (B) at **both** times. We obtain

$$
 \begin{aligned}
 \log\left(f_Z^{1/3}(1+z)^q z^{-a_q}\right)
 &=(q-t/3)\log(1+z)-\tfrac{2a_q+a_h}{3}\log z\\
 &\le (h+2t/3)E_0+2ch+1 .
 \end{aligned}
$$

Summing the polynomial number of parameter choices now gives

$$
 \#\{\text{retained starts}\}
 \ll (1+h)^{10}\,2^{hE_0+(2C_0+2E_0/3)t+3ch+2}.
$$

Since $h<K(t+1)$ and $c=2^{-50}$, we can absorb
$(1+h)^{10}2^{3ch+2}$ in a constant times $2^{10^{-5}t}$. This is
effective, for example by maximizing a polynomial times a decreasing
exponential on the positive real axis.

#### Scalar checks and conclusion

For clarity, the finite log comparisons use $x=2^e r$ with $1\le r<2$.
Compute $\ln r$ by the first 32 terms of
$2\sum_{j\ge0} w^{2j+1}/(2j+1)$, $w=(r-1)/(r+1)$, and similarly
$\ln 2$. The tail is at most $2(1/3)^{65}/(65(1-1/9))<10^{-30}$.
Both denominators for the ratio exceed $0.69$, so each approximate
binary log errs by less than $10^{-28}$. In `evidence/main.py` the
rational comparisons use padding $10^{-14}$ and

$$
 p_L=0.63092975<p<0.63092976=p_U .
$$

Use $p_L$ for the upper bounds on $C_0,E_0$ because $v<0<\log z$.
Use $p_U$ with a lower bound on $v$ for the lower bound on $C_0$.
This gives $-1<v<-\alpha/3$, $C_0>-1.994/6$, and the upper bounds
on $v,C_0,E_0$ have floors after scaling by $10^{12}$ equal to
$-528704823041,-330528299253,949964598940$ respectively.
The unrounded rational upper bounds give

$$
 1-E_0+\frac{-2C_0-2E_0/3-10^{-5}}{K}
 \ge \frac{56032561249}{10^{12}}>0.056032 .
$$

Also $H(p)\le E_0$ by concavity of $\log$ applied to
$z/p,1/(1-p)$ with weights $p,1-p$. The discarded starts therefore
give a saving at least $1-E_0+0.030/K-2c>0.056032$ up to a constant
factor. Using $t=h/K+O(1)$ and absorbing the finitely many shells
below the effective cutoffs gives

$$
 \#\{x\in I_h:x\text{ is a }c\text{-tilted head}\}
 \ll_d 2^{(1-0.056032)h}.
$$

The shell bound uses only the preceding elementary estimates and finite
certificates. Applying (a) relative to the sections named there gives
$D(B)\ll_d B^{-0.056032}$.

---

## Proof of (c): all-shell permanent-root escape

Put $p_m := \log_m 2$. By monotonicity in $C$, it suffices to treat $C$ close
to each claimed threshold from below (in particular $C > m$), so
$\delta := \log_m(C / m) \in (0, \min(p_m, 1 - p_m))$. Confined starts over
$b_1 := \lceil \log_2(C z) \rceil + 1$ steps have isolated two-count layers,
bounding confined states and any confined cycle period by $l = O(\sqrt{z})$
with reduced odd density $b_0 = A / Q$ ($|b_0 - p_m| \ll 1/z$, $Q \to \infty$).
Select one vertex per rank $r_0 + n$ ($0 \le n \le N = \lfloor \varepsilon Q \rfloor$).
Any equal $k_*$-fold sum of selected vertices obeys the terminating carry rule
$2^s \mid v + U_j$, $v_{\mathrm{next}} = m^e(v + U_j)/2^s$ ($|U_j| \le k_*$)
across ambiguity layers in an arc of width $W = \delta + \varepsilon + o(1)$.

- *Part (c1) ($m = 3$, $k_* = 4$, $C < 9/2$):* Here $W < 1 - b_0 < 2 D$
  ($D = 2 b_0 - 1$), so gap $1$ cannot occur and gap $2$ cannot repeat.
  From $v = 0$, only gap $2$ launches a nonzero carry
  ($U = \pm 4 \implies v_{\mathrm{next}} = \pm 3$), which the next gap
  ($s \ge 3$) must cancel ($3 + 4 < 8$). Every nonzero transfer is a pair
  $(4 a, -3 a)$, yielding Laurent divisor $4 X^{2 A - Q} - 3$ (irreducible
  by Eisenstein at $3$); evaluating at $t = (3/4)^{1/(2 A - Q)} \in (0, 1)$
  forces $4$-fold multiset uniqueness for $N < 2 A - Q$.
- *Part (c2) ($m = 5$, $k_* = 14$, $C < 5^{31}/2^{69}$):* Put
  $D := 1 - 2 b_0$ and $L := 7 b_0 - 3$. Since $2^{137} > 5^{59}$ and
  $2^{65} < 5^{28}$, $9 L < D < 19 L / 2$ for large $z$, and the threshold on
  $C$ is $\delta < 3 D - 9 L = 2 D + (D - 9 L)$. By monotonicity, enlarge the
  ambiguity arc width to $W = 2 D + S$ with $0 < S < D - 9 L < L/2$. On
  $[0, W]$, the exact first-return partition is
  $[0, D + S] \to (2, 1, +D)$, $[D + L, W] \to (5, 2, -(D + L))$,
  $(D + S, D + L) \to (7, 3, -L)$. Every gap-2 launch either cancels
  immediately at gap $5$ or $7$ or launches two consecutive gap-2 steps from
  $x \in [0, S]$ into gap $5$ with $|v| = 25$, cycling `(gap-2, gap-5)` until
  landing at $(x + D) \bmod L \in (S, L)$, where gap $2$ followed by gap $7$
  kills $|v' + U'| \le 45 + 14 = 59 < 128$. Telescoping at
  $t^{Q - 2 A} = 4/5$ (Eisenstein at $5$) forces $14$-fold multiset uniqueness.

Drawing $k_*$ vertices independently gives
$H(Z) \ge k_* \log_2(N + 1) - \log_2(k_*!)$. For the sum $Z \le k_* C z$,
set the sum modulus $b := \lceil \log_2((m - 1) k_* C z) \rceil + 1$ so that
$(m - 1) Z \bmod 2^b$ determines $Z$ uniquely. Telescoping
$(m - 1)\mathbf{1}_{w_i = 1} m^{-a_{i+1}} = m^{-a_i} - m^{-a_{i+1}}$ determines
$(m - 1) Z \bmod 2^b$ from at most $(W + o(1)) b$ ambiguous layers, each
distributed as $\mathrm{Bin}(k_*, t_j)$ with $H(\mathrm{Bin}(4, t)) \le 33/16$
and $H(\mathrm{Bin}(14, t)) < 3$ (via $U[-1/2, 1/2]$ smoothing and the
Gaussian bound $\frac{1}{2}\log_2(2\pi e \cdot 43/12) < 3$). Subadditivity
forces $k_* \log_2 Q \le (W + o(1))\log_2 z \cdot \{33/16,\, 3\}$,
contradicting
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014, Thm 1)]]
($5.1163051 < 41/8$, $(41/8)(3/8)(33/16) = 4059/1024 < 4$) for $m = 3$,
and Luchin–Salikhov–Zolotukhina (2019, Thm 1) ($15.5640221 < 16$,
$16(2/7) 3 < 14$) for $m = 5$. $\blacksquare$
