"""Integer certificate for the block lemma. Python 3.9+, standard library."""
from itertools import combinations_with_replacement
from functools import lru_cache
from math import factorial, prod

D = 6 * 2**32  # coordinates
S = 2**36      # directed rounding of ratios and harmonic means
words = [w for n in range(4,8) for w in combinations_with_replacement(range(3), n)]
stats = dict(nodes=0, excluded=0, certified=0, depth=0, blocks=0)

def ratio(n, d, upper):
    return (n*S + (d-1 if upper else 0)) // d

def vectors(l, h, upper=False):
    if upper:
        l, h = h, l
    for i in range(3):
        x, u = l[i], h[i]
        y, z = l[(i+1)%3], l[(i+2)%3]
        yield (ratio(D+u+y+z,D+2*u,upper), ratio(x,D+2*x,upper),
               ratio(y,D+2*u,upper), ratio(z,D+2*u,upper))

@lru_cache(None)
def terms(n):
    # For one repeated letter, group the four possible labels by counts.
    out = []
    for labels in combinations_with_replacement(range(4), n):
        c = tuple(labels.count(i) for i in range(4))
        mult = factorial(n)//prod(map(factorial,c))
        out.append((c, (c[2]+c[3])%2, mult))
    return out

@lru_cache(1024)
def powers(v,n):
    out = []
    for c,p,m in terms(n):
        x = prod(v[j]**c[j] for j in range(4))
        y = prod(v[j^1]**c[j] for j in range(4))
        out.append((x,y,p,m))
    return out

def score(V,w,upper=False):
    rows = [powers(V[i], w.count(i)) for i in sorted(set(w))]
    scale = S**(len(w)-1)
    sums = [0,0]
    def visit(i,x,y,p,m):
        if i == len(rows):
            d = (x+y)*scale
            sums[p] += m*((2*x*y + (d-1 if upper else 0))//d)
            return
        for a,b,q,r in rows[i]:
            visit(i+1,x*a,y*b,p^q,m*r)
    visit(0,1,1,0,1)
    return sums

def certify(l,h,depth=0):
    stats['nodes'] += 1
    stats['depth'] = max(stats['depth'],depth)
    if h[2] < 2*D:
        U = list(vectors(l,h,True))
        for i in range(3):
            for n in (1,2,3):
                if 2*score(U,(i,)*n,True)[0] < S:
                    stats['excluded'] += 1
                    return
    V = list(vectors(l,h))
    free = [l[i]>=2*D or score(V,(i,))[0]>=S for i in range(3)]
    for w in words:
        if any(free[i] for i in w):
            continue
        e,o = score(V,w)
        stats['blocks'] += 1
        if 2*e<S or e+o<S:
            break
    else:
        stats['certified'] += 1
        return
    i = 0
    for j in (1,2):
        if h[j]*l[i]>h[i]*l[j]:
            i = j
    mid = (l[i]+h[i])//2
    if not l[i]<mid<h[i]:
        raise ArithmeticError((l,h))
    certify(l,[min(x,mid) if j<=i else x for j,x in enumerate(h)],depth+1)
    certify([max(x,mid) if j>=i else x for j,x in enumerate(l)],h,depth+1)

if __name__ == '__main__':
    certify([D//6]*3,[2*D]*3)
    print('PASS',stats)
