---
name: theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_proof
desc: |
  Fixing the valuation of the common input gives the signed means
  exactly. A uniform product estimate allows averaging after the
  limits. The second moment telescopes to binary digits, and a
  recurrence test detects an escape on the outer circle.
tags: []
sources: []
created: 2026-12-26T08:21:23Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_index|the reconstruction and moment laws]].
The finite calculation in Section 1 and the decoding in
Section 4 require only parity arithmetic. For the order of
limits we use [the joint survival estimates](joint_survival.md).
The [integer mark argument](marks.md) is separate.

## 1. Fixing the valuation

Write $p_h(x)=T^h x\bmod2$ and $J_t(x)=\sum_{h<t}p_h(x)$.
For fixed positive $a$ put
$$
 \begin{aligned}
 D_t(x)&=J_t(x+a)-J_t(x+1),\qquad b_h=D_h(0),\\
 e_h&=p_h(a)-p_h(1),\qquad
 \xi_h=b_h-e_h=2b_h-b_{h+1},\qquad w_h=2^{-h-1}.
 \end{aligned}
$$
The first $t$ parities depend only on the input modulo $2^t$,
and the lift from $x$ to $x+2^t v$ changes the site at $t$
by $3^{J_t(x)}v$. This follows successively from the two
branches. Each new low bit thus selects the next parity
bijectively, giving the parity bijection at every depth.

For Haar odd $u$, the first $h$ parities at $2^h u+y$,
$y=a,1$, agree with those at $y$. The next parity is the
opposite one. All subsequent parities of each row are fair,
conditionally on the earlier bits. Thus
$$
 \mathbb E_u D_t(2^h u)=
 \begin{cases}
     b_t & t\le h,\\
     \xi_h & t>h .
 \end{cases}                                                 \tag{15}
$$

Take $U$ uniform modulo $2^{t+1}$ and independently take
$r$ independent uniform odd multipliers $c_i$ there.
Conditionally on $U$ the arguments $c_iU$ are independent
and uniform among residues with the same valuation as $U$,
with the zero residue fixed. Hence
$$
     \mathbb E\prod_i D_t(c_iU)
            =2^{-t}b_t^r+\sum_{h<t}w_h\xi_h^r.                \tag{16}
$$
The same identity holds with $|D_t|,|b_t|$ and
$\mathbb E_u|D_t(2^h u)|$ in place of $D_t,b_t,\xi_h$.
The slopes in this calculation are independent as residues.
One can realize them by distinct integers prime to six,
one chosen uniformly among the admissible integers in each
of $r$ disjoint positive intervals of $3\cdot2^{t+1}$
consecutive integers. Each interval has two representatives
per odd residue.

For $r=2$ the identity
$\xi_h^2=2b_h^2-b_{h+1}^2+2e_h^2$ telescopes, including
the endpoint in (16), to give
$$
 \mathbb E D_t(c_1U)D_t(c_2U)=\sum_{h<t}2^{-h}e_h^2 .
                                                               \tag{17}
$$
For $Q_t=D_{t+1}-D_t$ the conditional mean is zero at
valuation below $t$, $-e_t$ at $U=2^t$, and $e_t$ at
$U=0$. Therefore
$$
             \mathbb E Q_t(c_1U)Q_t(c_2U)=2^{-t}e_t^2 .         \tag{18}
$$
These identities include $t=0$.

## 2. The absolute mean on a valuation class

Write $d_h=\lim_t\mathbb E_u |D_t(2^h u)|$. To see existence
and bounds, set $u=1+2v$. At date $h+1$ the row from $y$
is $3^{A_y}v+B_y$, with adjusted initial count $A_y$, where
$$
 q_y=1-p_h(y),\qquad A_y=J_h(y)+q_y,\qquad
 B_y=(3^{A_y}+3^{q_y}T^h y+q_y)/2 .                           \tag{19}
$$
This follows from the lift through $h$ and the next step.
Using the row of smaller exponent as a fresh Haar input
gives a pair $x,3^d x+I$, with $d=|\xi_h|$ and
$I=B_{\rm high}-3^dB_{\rm low}$. Either order works at a tie.
By [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|Section 1 of the L14401 proof]],
the limit exists and
$$
              0\le d_h-d\ll\sqrt{\ln(2+|I|/(1+3^d))}.           \tag{20}
$$
For $(d,I)=(0,0)$ take the distance to be zero directly.
The finite means after $h+1$ increase to $d_h$ by conditional
convexity of the absolute gap of the martingale.

If $a$ visits one, both paths eventually run around $1,2$.
Two more steps add one to each count and repeat the sites.
The terms $3^{A_y}$ cancel from $I$, so the state in (20)
and both $\xi_h,d_h$ repeat after two dates eventually.

If $a$ misses one, every odd departure is at least three.
Multiplying the shortcut ratios gives
$$
 J_h(a)\ge \frac{h-\log_2 a}{\log_2(10/3)},\qquad
 T^h a\,3^{-J_h(a)+h/2}
       \le a\left(\frac{5\sqrt3}{9}\right)^h.                  \tag{21}
$$
Indeed each odd factor $3/2$ is multiplied by at most $10/9$.
Since $J_h(1)=\lceil h/2\rceil$, eventually $A_a>A_1$.
After the same cancellation in (19), (21) bounds the
normalized intercept uniformly in $h$ by a constant depending
only on $a$. Thus for a miss
$$
       d_h=\xi_h+O_a(1)=J_h(a)-h/2+O_a(1),\qquad
                         \xi_h\gg_a h\quad(h\ \text{large}).  \tag{22}
$$
In all cases $d_h\ll_a1+h$ and the normalized intercept at
$h+1$ is bounded in terms of $a$.

## 3. Taking the depth limit first

For fixed distinct positive $c_i$ prime to six, use
$r$ groups with rows $c_iU+a,c_iU+1$. Let $S_t$ require
the two sites and counts in each pair to be different as
ordered pairs $(T^t x,J_t(x))$. A count tie alone is allowed.
For $F$ either absolute value or the identity put
$$
          A_t^F(c)=\mathbb E_U\prod_i F(D_t(c_i U)).
$$
By (7) of the [joint survival proof](joint_survival.md)
these have limits $W_r(c)$ and $V_r(c)$, respectively.
In (1) there each ordered pair contributes
$$
          \int_0^\infty z\,\frac{e^{-z^2/4}}{2\sqrt\pi}\,dz
                           =1/\sqrt\pi .
$$
Every $Y$ difference is twice a count difference. Thus
summing over orders with or without their signs gives
$$
 \left(\frac{\sqrt{\pi t}}2\right)^r
    \mathbb E_U\left[\mathbf1_{S_t}
        \begin{pmatrix}1\\ \prod_i\operatorname{sgn}D_t(c_iU)\end{pmatrix}
          \right]
             \longrightarrow \begin{pmatrix}W_r(c)\\ V_r(c)\end{pmatrix}.
                                                               \tag{23}
$$
The [mark transfer](marks.md), Sections 1 and 2, gives
the claimed integer interpretation, using $r$ pairs and
no singletons. It plays no role in the fair limit.

Now choose the slopes uniformly without replacement up to
$C$ among integers prime to six, keeping $r$ fixed. Set
$$
        t=\lfloor\log_2 C-(r+4)\log_2\log_2 C\rfloor .
$$
Their law modulo $2^t$ differs from independent uniform odd
residues by $O_r(2^t/C)$ in total variation. This follows
by counting periods of length $3\cdot 2^t$ and bounding
the chance of repetitions in sampling with replacement.
The error is negligible even multiplied by $t^r$.

Under the independent residue law, condition on $U$. When
$h=\nu_2(U)<t/2$, (19), (20), and (4) of the joint proof
give survival probability $O_a((1+h)/\sqrt t)$ for one
pair, for large $t$. Indeed the merger test depends only
on these $t$ bits, and the affine state in (19) has gap
$O(1+h)$ and bounded normalized intercept. Conditional
independence of the slopes gives the $r$th power. Larger
valuations have exponentially small total mass. Thus
$$
         \mathbb E_c\Pr_U(S_t)\ll_{a,r}t^{-r/2}
$$
also for the actual slope law. For each tuple the maximum
radius $R_t$ in the joint proof is at most $\sqrt t\ln t$
off a set of superpolynomially small probability by marginal
tails. Hence its $G_t$ with $p=r,j=1$ satisfies
$\mathbb E_c G_t\ll_{a,r}(1+\ln t)^{r+1}$. Apply (7) in
the uniform form of Section 5 there. We obtain
$$
       \mathbb E_c\left|\lim_{v\to\infty}A_v^F(c)-A_t^F(c)\right|
                             =o(1).                            \tag{24}
$$
This controls the tail after the depth where the independent
residue approximation is valid. Independence at arbitrarily
large depths has not been assumed.

We may now average the finite products using (16). Each
summand before the valuation weight is bounded in modulus
by $O_{a,r}((1+h)^r)$ by (20)–(22), and the uncovered
tail $2^{-t}|b_t|^r$ vanishes. Dominated convergence gives
$$
 \begin{aligned}
 M_r=\lim_C\mathbb E_c W_r(c)&=\sum_{h\ge0} w_h d_h^r,\\
 N_r=\lim_C\mathbb E_c V_r(c)&=\sum_{h\ge0} w_h \xi_h^r .
 \end{aligned}                                                 \tag{25}
$$
Use $M_0=N_0=1$. More generally, keeping any $k$ of
the gaps signed and taking absolute values on the rest
gives $\sum_h w_h\xi_h^k d_h^{r-k}$. In (16) multiply
the corresponding conditional means. In (23) use only
the signs of those $k$ pairs, and in (24) take the
corresponding signed sum over orders. The same restriction
of the sign test in the integer experiment works by
Section 2 of the mark transfer. The
[bounds for typical and extreme tuples](slopes.md)
use (24) and the uniform estimate behind it.

## 4. Reading an orbit

Combining (17) and (25) gives
$$
                 N_2/2=\sum_{h\ge0}2^{-h-1}e_h^2 .             \tag{26}
$$
Each digit tells whether $p_h(a)$ differs from the known
alternating $p_h(1)$. At an interior dyadic value the
expansions differ at one digit and all later digits.
From their first difference the two tails are $1000\ldots$
and $0111\ldots$. The switch in disagreement and the
switch in reference parity cancel at the next position.
Thus each candidate has two equal consecutive parities,
then alternates from the second one. One candidate has
two odds there. The second odd site would be $1$, since
the infinite alternating word starting odd determines
that site modulo every power of two. But no positive odd
site maps to $1$. Only the even alternative is possible,
giving sites $4,2$. The endpoints zero and one use all
zeros and all ones, giving starts $1$ and $2$ respectively.

The exact number in (26) therefore determines the parity
word, hence the positive integer itself by the parity
bijection. A dyadic expansion is equivalent to eventual
alternation, hence entry into $1,2$. A rational expansion
is equivalent to eventual periodicity of the parity word,
which gives a repeated site by equality of two infinite
parity tails. Conversely a repeated site gives such a
word. With no repetition the sites tend to infinity
because they are positive integers. This proves the
three-way distinction.

## 5. Size of the moments

For a visitor, (25) uses a law of finite support. For a path
entering a different cycle let $\rho$ be the odd fraction
on the cycle. The product of step ratios over a lap gives
$$
          1/2<1/\log_2(10/3)\le\rho<1/\theta.
$$
The upper inequality is strict from each odd correction.
Thus $d_h=(\rho-1/2)h+O_a(1)$. For nonnegative
$z_h=\lambda h+O(1)$ with $\lambda>0$, bound it above and
below by $\lambda(h+k)$ and $\lambda(h-k)_+$ for a fixed
integer $k$. Shifting indices and integrating on successive
unit intervals gives
$$
      \sum_{h\ge0}w_h z_h^r\asymp r!(\lambda/\ln 2)^r .
$$
The constants are independent of $r$, since in the
comparison with $\int_0^\infty 2^{-u}u^r\,du$ a unit shift
changes the exponential weight by just a factor two.

For every $a$, put $\lambda=\limsup_h J_h(a)/h-1/2$.
The series $\sum_h w_h\exp(z d_h)$ at real $z>0$ converges
if $z\lambda<\ln2$ and diverges if $z\lambda>\ln2$, by
(22) or boundedness. Expanding in nonnegative terms gives
$$
         \limsup_{r\to\infty}(M_r/r!)^{1/r}=\lambda/\ln2 .
$$

For escape use the occupation bound of
[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|L15343, Section 2]]
with $s=\mathcal H(1/\theta)$ for binary entropy
$\mathcal H$. The set of all sites has every fixed iterate
injective since no site repeats. Hence at most
$O(Y^s/(1+\ln Y)^{3/2})$ dates have $T^h a\le Y$.
One may also take $s=0.906311$ under the hypotheses of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
Its strict exponent for finite simple segments absorbs
the logarithm, and its uniform bound passes to the whole
path. Since $s<1$, dyadic summation gives
$\sum_h 1/T^h a<\infty$. In the product of step ratios
the log corrections $\ln(1+1/(3T^h a))$ at the odd dates
thus have bounded sum. With $\beta=1/\theta-1/2=\gamma/\theta$,
$$
                    d_h=\beta h+\log_3(T^h a)+O_a(1).
$$
For $|h-r/\ln 2|\le\sqrt r$, at least $\sqrt r$ dates
satisfy
$$
                  T^h a\ge c\big(r(\ln r)^3\big)^{1/(2s)}
$$
by choosing $c>0$ sufficiently small in the occupation bound.
At these dates
$$
 \left(\frac{d_h}{\beta h}\right)^r
            \gg_a \big(r(\ln r)^3\big)^{1/(2s\gamma)}.
$$
Indeed take the logarithm at the indicated lower bound,
use $r/h=\ln2+O(r^{-1/2})$ and
$\beta\ln3=\gamma\ln2$. The quadratic error is
$O((\ln r)^2/r)$. Stirling's formula gives
$2^{-h}(\beta h)^r\asymp r!(\beta/\ln2)^r/\sqrt r$
throughout the window. Summing proves the lower bound
without assuming a speed of escape.

## 6. The outer circle

The exponential generating function of $N_r$ equals
$A(e^z)$ near zero for
$$
                 A(w)=\sum_{h\ge0} w_h w^{\xi_h}.
$$
Indeed $|\xi_h|\le h+1$ gives absolute convergence there.
Only finitely many distinct negative powers can occur by
(22) and the visitor case. A visitor gives a Laurent
polynomial. For a different eventual cycle take $H$ an
even multiple of its period. Then eventually
$\xi_{h+H}=\xi_h+L$ with $L=H(\rho-1/2)>0$ integral.
The tail is a Laurent polynomial with positive coefficients
divided by $1-2^{-H}w^L$. Its pole at $2^{H/L}$ cannot
cancel.

On escape, (22) and the linear upper bound give a finite
outer radius $R>1$. Write $a_k$ for the coefficient of
$w^k$, a finite sum of distinct powers $2^{-h-1}$.
Suppose all points of $|w|=R$ are regular or poles.
Compactness gives finitely many poles and a larger annulus
of analyticity after subtracting their principal parts.
There is at least one pole since $R$ is the outer radius.
For some $R_1>R$ we obtain
$$
 a_k=\sum_\nu P_\nu(k)\lambda_\nu^k+O(R_1^{-k}),\qquad
                        |\lambda_\nu|=R^{-1},
$$
with distinct $\lambda_\nu$ and nonzero polynomials.
Let $b$ be the largest degree and $D=\sum_\nu(1+\deg P_\nu)$.
Then
$$
                  \max_{k\le j<k+D}a_j\asymp R^{-k}k^b .
$$
For the lower bound divide the vector by $R^{-k}k^b$.
Up to $o(1)$ it is a fixed Vandermonde matrix on the
degree-$b$ terms times a vector whose components have
fixed positive moduli. The matrix has full column rank.

A nonzero $a_j$ is between its largest binary summand
and twice that summand. Consequently
$$
   \min\{h:\xi_h\in[k,k+D)\}=f(k)+O(1),\qquad
   f(k)=k\log_2 R-b\log_2 k.
$$
For each large $h$ choose $k$ with $f(k)=h+O(1)$, since
$f$ eventually has positive bounded increments and tends
to infinity. The first visit to this window lies within
$O(1)$ dates of $h$. The increments of $\xi$ have modulus
at most three, so $\xi_h=k+O(1)$. This proves that **every**
visit to a large $j$ has date $f(j)+O(1)$.

The vectors $(a_k,\ldots,a_{k+D})$ multiplied by
$2^{\lfloor f(k)\rfloor}$ therefore range over a finite
set of dyadic vectors. The main exponential polynomial
satisfies a fixed monic recurrence of order $D$ with
characteristic polynomial
$\prod_\nu (x-\lambda_\nu)^{1+\deg P_\nu}$.
The recurrence residual on the scaled vectors tends to
zero by the error bound and takes only finitely many
values. Thus the unscaled recurrence holds exactly
from some date onward.

Choose a repeated **scaled** vector after that date with
indices differing by $L>0$ and floors of $f$ differing by
$H>0$. Forward iteration yields $a_{k+L}=2^{-H}a_k$
for all subsequent $k$. The binary sums are finite, so
their summands agree after that shift, giving
$\xi_{h+H}=\xi_h+L$ for all sufficiently large $h$.
Now $b_{h+1}=2b_h-\xi_h$, so $b_{h+H}-b_h-L$ doubles
at each step and must vanish by the linear bound.
Taking increments gives eventual period $H$ for $e_h$,
hence period $\operatorname{lcm}(2,H)$ for the parity
of $a$. Section 4 rules this out on escape. Thus some
outer singularity is not a pole.
