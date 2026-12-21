"""Finite checks for the progression argument. Python 3, no dependencies."""
from collections import Counter
from math import gcd
from fractions import Fraction as Q
from itertools import combinations

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]
D = [divs(i) for i in range(2049)]
def tau(n):
    return len(D[n])

for X in [8,16,32,64,128]:
    band = range(X//2+1,X+1)
    L = 16
    for e in band:
        total = sum(sum(e*j%f==0 for f in band) for j in range(1,L+1))
        assert total <= 4*L*tau(e)
        for f in band:
            K = sum(Q(gcd(b,f),b) for b in D[e])
            assert K <= tau(gcd(e,f))*sum(Q(1,b) for b in D[e])
            for start in [-11,0,13]:
                assert sum(tau(gcd(e,start+j*f)) for j in range(L)) <= L*K+tau(e)
    print("dyadic checks passed", X)

# Exhaust all start residues for one consecutive interval and all nonempty
# subfamilies. Count paths before any pruning and the projected triples.
def check(X,L):
    from math import lcm
    band = range(X//2+1,X+1)
    period = lcm(*band)
    tests = 0
    for m in range(period):
        P = {e: set(range((m//e+1)*e,(m//e+L+1)*e,e)) for e in band}
        for size in range(1,len(band)+1):
            for S in combinations(band,size):
                U = set.union(*(P[e] for e in S))
                triples = Counter()
                energy = 0
                for d in S:
                    hist = Counter(x%d for x in U)
                    energy += sum(v*v for v in hist.values())
                    for e in S:
                        if e==d:
                            continue
                        for u in P[d]&P[e]:
                            for w in P[e]-{u}:
                                if (w-u)%(2*e)==0:
                                    x = (w+u)//2
                                    assert x in P[e] and (2*x-w)%d==0
                                    triples[d,x,w] += 1
                assert len(triples)**2 <= 2*energy**2
                for (d,x,w),v in triples.items():
                    assert v <= sum((2*w-2*x)%f==0 for f in band)
                tests += 1
    print("projection tests",tests)
check(8,6)

# Check the complementary quotient estimate including y=0 and negative blocks.
for X in [8,16,32]:
    L = 8
    for m in (-X*L, -13, 0, 7*X*L):
        for e in range(X//2+1,X+1):
            P = range((m//e+1)*e,(m//e+L+1)*e,e)
            for y in range(m+1,m+X*L+1):
                pairs = sum((z-y)%d==0 for z in P if z!=y
                            for d in range(X//2+1,X+1))
                assert pairs <= 8*L*tau(gcd(e,y))
    print("complementary quotient passed",X)
