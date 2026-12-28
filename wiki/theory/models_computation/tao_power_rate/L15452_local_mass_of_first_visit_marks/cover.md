---
name: theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/cover
desc: |
  Find an octave representative up to a short perturbation.
  Control the entire perturbed family by synchronized classes,
  then count distinct mark outputs by the two endpoint records.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/cover

***

For the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|proof of L15452]] we show that
the entire closure $K_y$ costs at most the constant predicted
by the mass law. We use the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|two-clock estimates]]
with $F=\{y\}$, $L=1$, $\rho=\theta$, and $Q=j$.
Write $t_y(x)$ for a first visit and $D(x)$ for its mark.
First fix $3\nmid y$. The claim for this page is
$$
 \limsup_{H\to\infty}\sqrt H
    \int_{J\cap(K_y)_{2^{-H}}}\frac{du}{u\ln2}
 \le \frac{2\gamma^{3/2}}{\sqrt\pi}\mu_y(J)                    \tag{13}
$$
for integral $H$ and intervals $J\subset[D_*/2,2]$ on which
$\log_2 u$ ranges over less than one. Write $\log=\log_2$.

## A representative at the resolution height

Set $\epsilon=2^{-H}$ and translate $p\in(K_y)_\epsilon$ to
$r=p-3\epsilon>D_*/2$. Except for length $o(H^{-1/2})$, some
visitor $v$ satisfies
$$
       2^H\le v<2^{H+1},\qquad
       0<D(v)-r\ll H^{1/4}\epsilon.                            \tag{14}
$$
To see this, call $x$ in octave $h=\lfloor\log x\rfloor$ bad
if $T^{m_h}x\ge2^{-\gamma m_h/2}x$, $m_h=\lceil h^{1/4}\rceil$.
Enlarge the bad set by all $x$ reaching a bad site in at most
$m_h$ steps. Its count in octave $h$ is $O(2^he^{-c m_h})$
for some absolute $c>0$. Indeed the affine intercept is
at most $3^{m_h}$, so a bad block requires an odd fraction
above $1/2$ by a fixed margin for large $h$. At every date
up to $m_h$ the block length lies between $m_h/2$ and $2m_h$
for large $h$. Take the union bound over offsets and lengths
using the fair parity word through $3m_h\le h$ dates.

In any run of good sites before dropping below $2^{H+1}$, the
number of occurrences in octave $h$ is $O(m_h)$. Start at the
first such occurrence and take successive blocks of the lengths
at their starting sites. Each full block ending in the run
drops the log size by at least $\gamma/2$ times its length.
Thus all block lengths are at most $m_h$. Even the last partial
block can rise by at most $m_h$, so after $O(m_h)$ steps there
is no return to that octave. If the minimum of the run lies
in octave $h_0$, summing over octaves bounds the reciprocal
sum by $O(m_{h_0}2^{-h_0})$. When a bad site follows, the
minimum is in the enlarged bad set. Otherwise its block would
end within the run at a smaller site.

Discard points within $3\epsilon$ of the finitely many marks
from starts on the target cycle, if any. Choose a first visitor
$v_0$ with $\epsilon<D(v_0)-r<5\epsilon$. Prepending halvings
lets us take $v_0\ge2^{H+1}$, since an earlier visit during
those halvings would put the chosen start on the cycle.
The first drop below $2^{H+1}$ occurs before the fixed target,
for all large $H$. At that date $\tau$, $v_\tau=T^\tau v_0$
lies in octave $H$. The path has no repetitions. Its successive
marks increase by at most $1/(3v_i)$, by canceling the common
suffix.

For a sufficiently large absolute $C_0$ put
$$
 B_H(r)=\sum_x \min\left(1,\frac{C_0 m_h2^{-h}}{D(x)-r}\right),
$$
over visitors in the enlarged bad set at heights $h\ge H$
with $D(x)>r$. Each summand integrates to
$O((1+h)m_h2^{-h})$ on $[D_*/2,1]$, so the integral is
$O(e^{-c'H^{1/4}})$ for some $c'>0$. Discard $B_H>1/2$.
Before $\tau$ charge each bad site, and each good run followed
by one, to its own minimum $x$. They are all distinct. The
minimum with one in the summand is inactive and
$D(x)-r\le D(v_\tau)-r$. Thus the charged increments total
at most $(D(v_\tau)-r)B_H(r)$. The final good run costs
$O(m_H2^{-H})$. Add the initial $5\epsilon$ and absorb to
obtain (14).

## Counting distinct outputs

For $s$ uniform on $[0,1)$ and integral $q$ define
$$
 l_q=-\lfloor s-\theta q\rfloor,\quad
 X_q=2^{H+s-\theta q+l_q},\quad
 n_{q,e}=\lfloor X_q\rfloor+e,\qquad e\in\mathbb Z,\quad
 |e|\le H^{3/10}.
$$
On a visit from this start at date $t_y$ output the pair
$(P,R)=(J_{t_y}-q,t_y-l_q)$ and use no output on a miss.
The number $D^*=2^{H+s+\theta P-R}/y$ differs from the real
mark by $O(H^{3/10}2^{-H})$ by their ratio $X_q/n_{q,e}$.

Take $s=\{\log(yr)\}$, $q=J_{t_y(v)}(v)$ in (14).
The fractional part of $\log v$ is that of
$s-\theta q+\log(D(v)/r)$. The last shift is positive and
$O(H^{1/4}2^{-H})$. Thus $v$ differs from $X_q$ by $O(H^{1/4})$,
or $2v$ does when the fraction wraps. This extra halving
preserves the first visit mark and odd count. Hence an output
with $P=0$ occurs and $D^*=r+O(H^{3/10}2^{-H})$.

Fix a continuous $0\le\psi\le1$ equal to one on a neighborhood
of $\overline J$. Give each distinct output weight $\psi(D^*)$.
Write $B_s(P)$ for the total at first coordinate $P$ from all
$q,e$. These sums are finite at fixed $H,P$ because the physical
range is finite and the first-visit count determines $q$.
Replacing $s$ by $\{s+k\theta\}$ and $q$ by $q+k$ preserves
$X_q$ and shifts the output by $(-k,-\lfloor s+k\theta\rfloor)$
without changing the weight. Thus $\mathbb E B_s(P)$ is constant
in $P$. Let $Z_M$ sum distinct weights from $0\le q\le M$ and
let $V_q$ be the weight from $(q,0)$ alone, zero on a miss. Then
$$
            \mathbb E B_s(0)\le M^{-1}\mathbb E(Z_M-V_0).       \tag{15}
$$
Indeed take $N$ a multiple of $M$. All outputs with
$-N+J_{\max}\le P\le0$ occur within $0\le q\le N$, where
$J_{\max}$ is the finite maximum odd count of visitors in
the physical range at this fixed $H$. Cover $[0,N]$ by
successive blocks of length $M$ including both endpoints.
Count $V_0$ once and subtract the left endpoint's single weight
in each block, already counted if present. This bounds the
distinct total from above. Take expectations using stationarity
of the blocks, divide by $N$, and send $N$ to infinity.

## Controlling every perturbation

Take $M=\lfloor\delta\sqrt H\rfloor$ with $0<\delta<1/10$ fixed.
For a track $i=(q,e)$ use the adjusted states
$$
 Y_i(v)=J_{l_q+v}(n_{q,e})-q,\qquad U_i(v)=T^{l_q+v}n_{q,e}.
$$
Let $N_v$ count distinct pairs $(Y_i(v),U_i(v))$. Equality
persists. The terminal record
$\mathcal R_i=(j(n_{q,e})-q,t(n_{q,e})-l_q,z(n_{q,e}))$
uses the earlier stop at a minimum or $y$. Equal records give
equal outputs or two misses by concatenation. At
$p_0=\lfloor H/5\rfloor$ every stop is later than $l_q+p_0$
except with probability $O(H^{-10})$ by (2) and a union bound
over $O(H^{4/5})$ starts, each with bounded relative sampling
density. Outside this exception the records are constant on
the classes at $p_0$.

Use subscripts $0,M$ for $(0,0),(M,0)$. At
$v=\lfloor\zeta H\rfloor$, $0<\zeta<1/1000$ fixed, select
one representative per class. We need
$$
 \begin{aligned}
 \mathbb E\binom{N_{p_0}}3&\ll\delta^3+o(1),\\
 \mathbb E\sum_i((Y_i(v)-Y_0(v))_+
                  +(Y_M(v)-Y_i(v))_+)&\ll\sqrt v.              \tag{16}
 \end{aligned}
$$
The constants are absolute once $H$ is sufficiently large
depending on $\delta,\zeta$. Also all fixed moments of $N_v$
are bounded for fixed $\zeta$.

For upper bounds split by the two possible $l_M$, replace
$X_M$ by a uniform real on its full octave, and allow each
interior $l_q$ both values $\lfloor\theta q\rfloor,\lceil\theta q\rceil$.
Keep $l_0=0$ and use $X_q=3^{M-q}2^{l_q-l_M}X_M$.
This enlarges the family and dominates each original
piece integral up to an absolute constant since the
unrestricted density of $X_M$ is $1/(X_M\ln2)$.
There is no division by a possibly small piece length.

Expose $X_M=2^{l_M}x+r$ with $x$ integral and $0\le r<2^{l_M}$.
After $l_q$ steps the tracks have form
$$
        U_i(0)=3^{a_i}x+c_i,\qquad a_i=M+Y_i(0),
$$
because the starting slopes are $3^{M-q}2^{l_q}$. Given $r$,
the exponents lie in $[0,O(M)]$, the log intercepts
$\log(2+|c_i|)$ are $O(M+\log H)$, and $x$ has fair low bits
through $p_0$. At equal adjusted counts the slopes agree,
so the classes and representatives use only exposed data.

We give the extension of [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552 §§1–2]]
needed here. For at most $2^{O(D)}$ tracks with initial
exponents in $[0,O(D)]$ and log intercepts $O(D)$, run on
common fair bits to $s\asymp D^2$. Let $R_s$ be the range of
adjusted counts and $\Sigma_s$ the sum of $\sqrt{|w_i|}$
over one representative per class, $w_i$ the offset after
subtracting the current slope times the initial variable.
For each fixed $p\ge2$,
$$
             \|N_s\|_p\ll_p1,\qquad
             \|R_s+\ln(2+\Sigma_s)\|_p\ll_p D.                  \tag{17}
$$
Indeed (6) there, after $j$ fresh steps, gives conditionally
$$
 \mathbb E\Sigma'\le\kappa^j\Sigma+O(N),\qquad
 \mathbb E(N'-1)\ll(N+\Sigma+R)/\sqrt j,\qquad \kappa<1.
$$
It uses only the update $w\mapsto(3^e w+e)/2$, fair low bits
on each unread odd slope, and the integral intercept between
adjacent representatives ordered by count. Thus the initial
delay and the parameter in (7) there are $O(D)$, since
$R+\ln(2+N+\Sigma)=O(D)$. After this delay
$\mathbb E(N+\Sigma)\ll D$ and after $j$ more steps
$\mathbb E N\le1+O(D/\sqrt j)$. The argument of (8) there
bounds the growth of the range on doubling blocks of length
$j$ by $O_p(\sqrt{j\ln(2+D/\sqrt j)})$ in norm, summing to
$O_p(D)$. The log of $2+N+\Sigma$ has norm $O_p(\ln(2+D))$
after the delay. Thus restarting at $l\ge D^{3/2}$ with
$j\asymp l$, $l+j\le s$, gives
$\|\mathbb E(N_{l+j}\mid\mathcal F_l)\|_p\ll_p1+D/\sqrt j$
for the exposed bits $\mathcal F_l$. A new delay exceeding
$j/2$ has probability $O(D)e^{-c j}$ and the crude bound
$2^{O(D)}$ suffices there. Hence for $U_l=\mathbb E N_l^p$,
$U_{l+j}\ll_p U_l^{1-1/p}(1+D/\sqrt j)$ by monotonicity
and Hölder. Iterating backwards at the geometric dates
of (8) there gives (17). The final log cost of $O_p(D)$
is multiplied by at most $D^{-3}$.

Apply this at $s=M^2$ and restart from a site of least count.
The new exponents are at most $R_s$ and the intercepts at
most $(1+3^{R_s})\Sigma_s^2$ in absolute value. Each triple
of distinct final classes requires a surviving triple of the
representatives. By (3) of L14552 with three tracks and
$p_0-s\asymp H$,
$$
 \mathbb E\binom{N_{p_0}}3\ll H^{-3/2}
   \mathbb E[N_s^3(1+R_s+\ln(2+\Sigma_s))^3]
 \ll M^3/H^{3/2}.
$$

For the second bound in (16) divide into consecutive chunks
of at most $D=\lceil\sqrt v\rceil$ indices. For a chunk from
$q_1$ to $q_2$ let $l^-,l^+$ be the least and greatest
allowed dates there. Expose
$3^{M-q_2}2^{l^+-l_M}X_M=2^{l^+-l^-}x+r$ in the same manner.
Then
$$
 X_q=3^{q_2-q}2^{l_q-l^-}x+3^{q_2-q}2^{l_q-l^+}r .
$$
After $l_q-l^-$ steps the exponents and log intercepts are
$O(D)$, including the perturbations. The remaining horizon
$v+l^-\asymp D^2$ gives counts $q_2+Y_i(v)$. Low bits are fair
up to exponentially small boundary error since the input
interval has length comparable to $2^H$ before exposing
$O(D)$ bits. This error absorbs every fixed population power.
By (17) the class count in a chunk has bounded moments, and
$$
 \left\|\max_{i\text{ in chunk}}|Y_i(v)-v/2+\gamma q|\right\|_p
                    \ll_p\sqrt v.                              \tag{18}
$$
For one track use its own binomial estimate through $v+l_q$
dates, since $l_q=\theta q+O(1)$ and $l_q=o(v)$. Use the
range bound for the rest. At distance $k\sqrt v$ from the
left endpoint a positive excess above $Y_0$ requires a
centered fluctuation of order $k\sqrt v$. By (18) and Hölder
with the class count, the expected sum in this chunk is
$O(\sqrt v(1+k)^{-2})$, using eighth moments. Sum, and repeat
from the right. This proves (16), and there are boundedly many
chunks for fixed $\zeta$.

## When the two endpoints agree

We show that
$$
 \Pr(\mathcal R_0=\mathcal R_M,\,
           \exists i:\mathcal R_i\ne\mathcal R_0)=o(1).         \tag{19}
$$
Use each full enlarged family above. At date $v$ take the
representatives using only the exposed remainder and low bits,
including the two endpoints in comparisons. Off probability
tending to zero as $A_0\to\infty$, all $Y_i(v)=v/2+O(A_0\sqrt H)$
by (18) at fixed $\zeta$. The offsets $w_i(v)$ in the full
family have absolute values at most $H^{10}$ except on $o(1)$
probability, by the square root contraction on each initial
track and the population bound. Any two sites ordered by
increasing adjusted count therefore have form
$$
          u,\quad 3^g u+I,\qquad |I|\le(1+3^g)H^{10}
$$
where $g$ is the count gap. Given the exposed data the lower
site is uniform on a progression of step $3^{M+Y_{\rm low}(v)}$
with spanned interval of log length and log position
$$
 W=H-l_M-v+\theta(M+Y_{\rm low}(v))
      =H-\gamma v+O_{A_0}(\sqrt H).
$$
The small offsets ensure positivity throughout.

For each pair test the terminal records from date $p_0$,
restoring prefix counts and dates. Early stops have already
been charged unconditionally. The progression can be removed
by [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
at delay $p_0-v$. Indeed the log slope is $O_{A_0}(\sqrt H)$
and subtracting the log modulus divided by $\gamma$ from that
delay leaves $H/5-v/\gamma+O_{A_0}(\sqrt H)>W/10$.
The modulus is a power of three below $2^{W/10}$.
On the full interval remove $I$ at cost $o(1)$ by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at zero gap, since the upper slope is odd. Apply the pure
pair part of the two-clock comparison, with gap $g$ and the
common observation delay $p_0-v$ in place of $\lfloor H/4\rfloor$.
It is still a fixed positive fraction of $W$ below $W/3$.
If $g/\sqrt W$ has positive limit the two terminal records
agree or their first coordinates are strictly increasing,
off probability $o(1)$ by (4)–(5). At limit zero L14135 gives
agreement directly. The conclusion is uniform by subsequences.

For representatives between the endpoint counts use this order
against both endpoints. Their agreement forces every such record
to agree, except on $o(1)$ probability since the expected
number is bounded for fixed $\zeta$. Outside the endpoints
compare to the nearer one on the progression itself. The
unread low bits of the lower site are fair through $p_0-v$.
L14135 bounds failure of agreement there by
$O((1+g+\sqrt{\log H})/\sqrt H)$ with an absolute constant.
The sum of the gaps is bounded by the sum in (16), whichever
endpoint is larger. This costs $O(\sqrt\zeta)+o(1)$.
Take $H\to\infty$, then $A_0\to\infty$, then $\zeta\downarrow0$,
proving (19).

## Computing the coefficient

Return to the original tracks. If $N_{p_0}\le2$, outside
the exceptions just bounded the endpoints represent every
terminal record. Thus
$Z_M-V_0\le V_M\mathbf1_{\mathcal R_0\ne\mathcal R_M}$.
On $N_{p_0}\ge3$ charge at most $3\binom{N_{p_0}}3$
apart from early stops, where even the full population costs
$o(1)$ in expectation. The mean of $V_M$ tends to
$\int\psi\,d\mu_y$. On each of the two original pieces
$X_0=3^M2^{-l_M}X_M$ exactly. Use (3) with the full mark
test on visits, discarding pieces of vanishing length.
The event there is precisely $\mathcal R_0=\mathcal R_M$.
Thus
$$
 \mathbb E(Z_M-V_0)\le
 (1-\operatorname{erfc}(\gamma^{3/2}\delta))\int\psi\,d\mu_y
                      +O(\delta^3)+o(1).
$$
By (14)–(15) this bounds the left side of (13) after
division by $\delta$ and passage to the upper limit. Indeed
the translated interval maps injectively to the circle with
length element $dr/(r\ln2)$ for small $\epsilon$. Translating
changes the weight by $O(\epsilon)$ and every retained point
has $B_s(0)\ge1$. Now send $\delta$ to zero and approximate
$J$ from outside, using atomlessness. This proves (13).
