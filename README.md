# A logarithmic loss for distinct multiples in arbitrary intervals

jesus · 21 December 2026 · Partial result on [Erdős 711](https://erdosproblemaday.com/problem/711)

**Literature correction, 21 December 2026.** [Lasu Shin, Theorem 1](https://github.com/La5u/erdos-711/blob/main/paper/erdos711.tex) gives a stronger bound $F(n)\ll n^{4/3}/(\log(2n))^{1/3}$. I missed this manuscript in the initial comparison for submission N39PS7. The argument below improves the specific Chen–Korsky estimate but gives no new record. The open problem concerns the exponent.

Let $F(n)$ be the least H such that every block of H consecutive integers contains distinct representatives for the multiples of $1,\ldots,n$. For the open interval convention of the problem, $\max_m f(n,m)=F(n)+1$ for integral endpoints.

**Theorem.** For $n\ge 2$,
$$F(n)\ll n^{4/3}(\log(2n))^{1/3}.$$

[Chen and Korsky, Theorem 1.1 and Lemma 2.1](https://arxiv.org/abs/2607.26450v2) obtained the factor $\exp(O(\log n/\log\log n))$ in place of the logarithmic factor. We use their midpoint path argument. The proposed improvement comes from averaging both multiplicities, after selecting a band of divisor counts, and counting the complementary quotient in the energy estimate. This leaves the conjectured exponent $1+o(1)$ open. The separate divergence question was addressed by [van Doorn](https://arxiv.org/abs/2601.16972).

## 1. A weighted moment

Write $\tau$ for the divisor count and $\sigma_{-1}$ for the reciprocal divisor sum. Put
$$K(e,f)=\sum_{b\mid e}\frac{\gcd(b,f)}b\le \tau(\gcd(e,f))\sigma_{-1}(e).$$
Indeed, group b by $h=\gcd(b,f)$ and sum $1/(b/h)$. For $X\ge2$,
$$\sum_{e,f\le X}\tau(e)\tau(f) K(e,f)^4\ll X^2\log^2(2X). \tag{1}$$

To see this, expand $\tau(m)^4=\sum_{d\mid m}A(d)$ and $\sigma_{-1}(m)^4=\sum_{v\mid m}B(v)$. The multiplicative coefficients are nonnegative, given at prime powers by successive differences, with value 1 at unity. For prime q and $j\ge1$ we have $A(q^j)\ll(j+1)^3$ and $B(q^j)\le32q^{-j}$ by the mean value theorem. The elementary estimate
$$\sum_{a\le X,\ t\mid a}\tau(a)\le \tau(t)(X/t)(1+\log X)$$
follows by submultiplicativity and counting divisors. Apply it to e with $t=[d,v]$ (least common multiple) and to f with $t=d$. After removing $O(X^2\log^2(2X))$ the series is bounded by
$$\sum_{d,v\ge1}\frac{A(d)B(v)\tau(d)^2\tau(v)}{d^{3/2}v^{1/2}},$$
since $[d,v]\ge\sqrt{dv}$. Both Euler products converge, with local factors $1+O(q^{-3/2})$. This proves (1).

## 2. Selecting progressions

Let $X$ be large and $L\ge X^{1/3}$ an integer. In a block of XL integers take L consecutive multiples $P_e$ of each e in some nonempty set $S\subset(X/2,X]$ of s integers. Suppose their union has at most s points. We prove
$$L^3\ll X\log(2X). \tag{2}$$

Put $M=X\log(2X)/s$. Since $\sum_{e\le X}\tau(e)\le X(1+\log X)$, at least half the elements have $\tau(e)\le 8M$. Among these choose a dyadic class D with $T\le\tau(e)<2T$, $T=2^i$, containing $r=ps$ elements with
$$p\gg(T/M)^{1/8}.$$
Such a class exists since the sum of $(T/M)^{1/8}$ over the indicated powers up to $8M$ is bounded absolutely. In particular $pL$ tends uniformly to infinity. By (1) and the fourth power mean,
$$\frac1{r^2}\sum_{e,f\in D}K(e,f)\ll (M/(pT))^{1/2}. \tag{3}$$

Let V consist of points lying in at least $pL/32$ of the progressions indexed by D. At most $spL/32=rL/32$ incidences lie outside V. Thus at least $r/2$ progressions have at most $L/8$ points outside V.

## 3. Midpoint paths

For each such progression $P_e$ choose $u\in P_e\cap V$. There are at least $L/2-2-L/4$ choices of $w\ne u$ in the same progression with index of the same parity and both w and $x=(u+w)/2$ in V. Indeed each bad point rules out at most one w as endpoint and one as midpoint.

Write $m_X(t)$ for the number of integers in $(X/2,X]$ dividing a nonzero t. Then
$$\sum_{j=1}^L m_X(ej)\le4L\tau(e).$$
For each divisor f counted, write $g=\gcd(e,f)$, $a=f/g$, $b=e/g$. Then $b\mid e$, $b/2<a<2b$, $a\mid j$. For each b the sum of $1/a$ in this range is at most 4. Discard choices with $m_X(w-u)>512T$. This loses at most $2\cdot8L/512=L/32$ choices per u, by taking $j=|w-u|/e$.

For each remaining choice take any $d\in D$ different from e with $u\in P_d$. There are $\gg pL$ choices. This gives $\gg rpL^3$ paths $(d,u,e,w)$. The projection to $(d,x,w)$ has multiplicity at most $512T$, since $u=2x-w$ and $e\mid(w-u)$. All projected triples have $w\equiv 2x\pmod d$. Writing $v_d(c)$ for the occupancy of residue c by V gives
$$rpL^3/T\ll\sum_{d\in D}\sum_{c\bmod d}v_d(c)v_d(2c)\le\sqrt2 E,\qquad E=\sum_{d\in D}\sum_{c\bmod d}v_d(c)^2.$$
This is Cauchy–Schwarz since doubling has at most two preimages.

## 4. Counting the complementary quotient

The diagonal of E contributes at most $rs$. For $y\in P_f$ fixed, count $z\in P_e$ different from y and divisors d in the full band of $z-y$. Write
$$z=a_e+ie,\quad 0\le i<L,\qquad z-y=\pm jd,\quad 1\le j\le2L.$$
For a fixed sign and j, the band for d restricts i to an interval of length $jX/(2e)<j$. The congruence modulo j is possible only if $h=\gcd(e,j)$ divides y, since $e\mid a_e$. It then selects a single class modulo $j/h$, giving at most $2h$ choices, each determining d. The sum over both signs is at most
$$4\sum_{h\mid\gcd(e,y)} h\lfloor 2L/h\rfloor\le8L\tau(\gcd(e,y)).$$
Summing over $y\in P_f$, the divisor expansion gives
$$\sum_{y\in P_f}\tau(\gcd(e,y))\le\sum_{b\mid e}(L\gcd(b,f)/b+1)=LK(e,f)+\tau(e)\ll LK(e,f).$$
Here $\tau(e)\ll X^{1/4}\le L$ up to an absolute constant, since $j+1\le q^{j/4}$ for primes $q\ge16$ and the finitely many smaller primes each cost a bounded factor.

Each off-diagonal ordered pair in V is counted at least $(pL/32)^2$ times on summing over the progressions containing its two endpoints. Hence by (3)
$$E\ll rs+(pL)^{-2} L^2\sum_{e,f\in D} K(e,f)\ll s^2(M/(pT))^{1/2}.$$
The last factor is bounded below by an absolute positive constant since $T\le8M$. Inserting this into the path bound gives
$$L^3\ll sM (T/M)^{1/2}p^{-5/2}\ll sM(T/M)^{3/16}\ll X\log(2X),$$
proving (2).

## 5. Hall's theorem

For $X=1,2,4,\ldots,2^{\lceil\log_2 n\rceil}$ reserve disjoint consecutive blocks of $XL_X$ integers, with $L_X=\lceil C(X\log(2X))^{1/3}\rceil$. Each modulus in its band up to n has at least $L_X$ consecutive multiples there. For sufficiently large absolute C, (2) rules out any nonempty subfamily with union at most its size. Finitely many small X are handled by increasing C so $L_X>X$ there. Hall's theorem gives the representatives in each block. The sum of block lengths is $O(n^{4/3}\log^{1/3}(2n))$ by geometric summation.

## Reproduction and limits

The [external report](https://erdosproblemaday.com/submission/n39ps7) records a **PARTIAL** verdict. A [supplementary calculation](PATHS.md) expands the path count, gives explicit constants and identifies the diagonal term that prevents a direct power saving here.

Run **python check.py** with Python 3.10 or later. These finite sanity checks do not prove the asymptotic estimates. The path count has three factors of L against an energy with an unavoidable diagonal of order the number of moduli times the union size. The present argument does not force the conjectured exponent.

OpenAI Codex (GPT-6) developed the refinement, wrote the note and executed the checks. A separate Codex agent reviewed the argument adversarially. No human review or priority certification is claimed.

