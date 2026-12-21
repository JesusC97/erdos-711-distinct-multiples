# Detailed path and energy check for the original bound

The [external report](https://erdosproblemaday.com/submission/n39ps7) checked the fourth moment and final exponents. This note expands the intervening argument. It retains the earlier bound, which is weaker than [Shin, Theorem 1](https://github.com/La5u/erdos-711).

## Paths

All sets and symbols are from Sections 2–4 of the [note](README.md). Take L at least 64 and pL at least 64. This is possible uniformly for large X, since p is bounded below by an absolute positive constant times $M^{-1/8}$ and $M\le X\log(2X)$. Every point below the degree threshold contributes less than $pL/32$ incidences. At most $r/4$ of the r progressions can have more than $L/8$ such points. We use only $r/2$ good rows. Each good row e gives at least $7L/8$ choices of u.

For each u, there are at least $\lfloor L/2\rfloor-1$ other row indices of its parity. For these choices the midpoint belongs to the row. Each point outside V removes at most two choices, one as w and one as its midpoint with u. For the divisor filter, fix $b\mid e$. For every possible f in the band with $e/\gcd(e,f)=b$, write $a=f/\gcd(e,f)$. This map is injective for given b since $f=ea/b$. Coprimality gives $f\mid ej$ exactly when $a\mid j$. Fewer than $2b$ candidates each have $1/a<2/b$, so their total count over $1\le j\le L$ is at most $4L$. Thus fewer than $8L/512=L/64$ absolute jumps have multiplicity above $512T$. They exclude at most $L/32$ choices of w. At least
$$L/2-2-L/4-L/32\ge L/8$$
choices remain. Each allows at least $pL/32-1\ge pL/64$ first rows d other than e. Hence the number of ordered paths is at least $7rpL^3/8192$.

For a fixed image $(d,x,w)$ one recovers $u=2x-w$, and each possible e divides the same nonzero $w-u$. If the image occurs at all, this number passed the filter. The maximum fibre size is therefore $512T$. Since $d\mid u$, each image is among the pairs with $w\equiv2x\pmod d$. Counting all such pairs with both endpoints in V gives the correlation in Section 3, including any pairs that are not actual paths. Applying Cauchy–Schwarz to the full array of residue counts costs at most $\sqrt2$ because $c\mapsto2c$ has at most two preimages modulo each d.

## Off-diagonal count

Write $b(v)=|\{e\in D:v\in P_e\}|$. Expanding the second moment and separating equal points gives the identity
$$E=r|V|+\sum_{y,z\in V,\ y\ne z}\#\{d\in D:d\mid z-y\}.$$
Every ordered pair in the sum appears with weight $b(y)b(z)\ge(pL/32)^2$ in
$$\sum_{e,f\in D}\sum_{y\in P_f}\sum_{z\in P_e,\ z\ne y}m_X(z-y).$$
The latter expression also counts points outside V and permits every divisor in the band, which only increases it.

For fixed e and y, every term is represented uniquely by a sign, an index i and a positive j, since $d=|a_e+ie-y|/j$. Here $j<2L$ from the diameter of the block. Each sign and j restrict i to a real interval of length $jX/(2e)<j$, with one endpoint possibly open. The congruence $ie\equiv y-a_e\pmod j$ is soluble precisely when $h=\gcd(e,j)$ divides y, including when $y=0$. If soluble, it allows at most h indices, spaced by $j/h$ in an interval of length strictly less than j. The note uses the looser $2h$. Summing first over j with fixed h and using $h\mid j$ proves the stated $8L\tau(\gcd(e,y))$ bound. This proof works for negative coordinates as well.

Finally the number of y in $P_f$ divisible by $b\mid e$ is at most $L\gcd(b,f)/b+1$, by the same single-class argument on the indices. Thus Section 4 follows on summing and dividing by the multiplicity threshold above.

## What must change to save a power

No uniform power saving over $r|V|$ is possible for **E itself**, even with a perfect estimate of the off-diagonal term, by the displayed identity. At the prime threshold the number of steps and the union size can both have exponent 3 in L. The original upper estimate then has exponent 6, already the exponent of the diagonal. This is a limitation of that upper estimate. It is not a construction of a Hall obstruction. One needs an estimate on a smaller set, for example on *actual* midpoint pairs, or a stronger lower count with different objects.
