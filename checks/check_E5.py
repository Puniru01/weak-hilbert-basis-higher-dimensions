"""Independent exact check. Each vector is in coordinates (a,b,c,r,t)."""
from itertools import combinations, product
from collections import Counter
from math import gcd

U=((1,0,0,0,0),(0,1,0,0,0),(-1,-1,0,0,1),
   (0,0,1,0,0),(-1,1,1,3,0),(1,-1,-2,-3,1),
   (-1,0,-1,0,1),(1,-2,-1,-3,1),(0,2,2,3,-1),
   (0,1,0,1,0))
h=(1,1,1,0,3)
C=(0,0,0,0,1)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def det(A):
    if len(A)==0:return 1
    return sum((-1)**j*v*det(tuple(row[:j]+row[j+1:] for row in A[1:]))
               for j,v in enumerate(A[0]) if v)
def box(V):
    # Solve an independent five-row subsystem for every binary right hand side.
    R=min((r for r in combinations(V,5) if det(r)),key=lambda r:abs(det(r)))
    H=det(R)
    inv=tuple(tuple((-1)**(i+j)*det(tuple(row[:i]+row[i+1:] for row in R[:j]+R[j+1:]))
                        for j in range(5)) for i in range(5))
    for b in product(range(2),repeat=5):
        y=tuple(dot(row,b) for row in inv)
        if any(a%H for a in y):continue
        x=tuple(a//H for a in y)
        assert tuple(dot(row,x) for row in R)==b
        if all(0<=dot(row,x)<=1 for row in V):yield x
def audit(V):
    assert {dot(row,h) for row in V}=={1}
    D=Counter(abs(det(rows)) for rows in combinations(V,5))
    M=Counter(abs(det((C,)+rows)) for rows in combinations(V,4))
    assert max(M)==dot(C,h)==3
    B=sorted(box(V))
    assert B==[(0,)*5,h]
    return dict(D),gcd(*D),dict(M),B
if __name__=='__main__':
    for V in (U[:9],U):
        print(len(V),audit(V))
    for k in range(5,10):
        keep=[]
        for I in combinations(range(len(U)),k):
            V=tuple(U[i] for i in I)
            if not any(det(R) for R in combinations(V,5)):continue
            if len(list(box(V)))==2:
                keep.append((tuple(i+1 for i in I),audit(V)[:2]))
        print('subsets',k,len(keep),keep[:3])
