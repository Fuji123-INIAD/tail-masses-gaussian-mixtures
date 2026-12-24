"""Exact threshold/group tests and a direct real-arithmetic projection simulation."""
from itertools import combinations_with_replacement, product
from fractions import Fraction as F
from math import exp, sqrt, ceil, factorial, e, pi, log, comb
import numpy as np
if not __debug__:
    raise RuntimeError("run without optimization")
sets=tests=0
for n in range(1,9):
    for w0 in combinations_with_replacement(range(1,6),n):
        w=w0[::-1]
        tail=[sum(w[j:]) for j in range(n)]
        for q in range(1,n+1):
            pos=0
            fixed=None
            for j in range(q):
                if fixed is None and w[pos]*2*q>=tail[j]:
                    pos+=1
                    continue
                if fixed is None: fixed=tail[j]
                beta=0
                while 2*q*beta<fixed:
                    beta+=w[pos]
                    pos+=1
                assert tail[j]<=2*q*beta<=2*fixed
            sets+=1
        for d,L in product((1,2,3),(1,4,11,90)):
            # Test ties and saturation with rational monotone surrogate costs.
            h=[F(tail[0]-r, r) for r in tail for _ in range(d)]
            u=[L-F((j//3)**2,2) for j in range(len(h)+1)]
            b=sum(x>y for x,y in zip(u,h))
            s=max(u[b],h[b-1])
            assert sum(max(0,x-y) for x,y in zip(u,h))==sum(max(0,x-s) for x in u)+sum(max(0,s-y) for y in h)
            tests+=1
print('groups',sets,'splits',tests)
# Exact rank by rational elimination for gradients and normalized value differences.
def rank(rows):
    piv={}
    for row in rows:
        for j,v in enumerate(row):
            if not v:continue
            if j not in piv:
                piv[j]=[F(x,v) for x in row]
                break
            row=[x-v*y for x,y in zip(row,piv[j])]
    return len(piv)
for d,q in product((1,2,3),(1,2,3,4)):
    p=(d+1)*q-1
    m=1
    while comb(m+d,d)<=p+1+(m+1)**(d-1):m+=1
    I=[i for i in product(range(m+1),repeat=d) if 0<sum(i)<=m]
    from math import prod
    rows=[]; values=[]
    for j in range(1,q+1):
        x=[F(j**(l+1),3*q**(l+1)) for l in range(d)]
        a=[prod(t**k for t,k in zip(x,i)) for i in I]
        values.append(a)
        rows.extend([[v*i[l]/x[l] for i,v in zip(I,a)] for l in range(d)])
    assert rank(rows)==q*d
    rows.extend([[v-w for v,w in zip(a,values[-1])] for a in values[:-1]])
    assert rank(rows)==p
print('12 exact gradient and normalized rank pairs')
def moment(k):
    return 0 if k%2 else factorial(k)//(2**(k//2)*factorial(k//2))
def increment(Z,B,dot):
    return 1.5*Z/(B+dot)
def comparison(T):
    m=ceil(sqrt(T))
    r=.5/m
    K=1
    while True:
        z=r*sqrt(2*e/(K+1))
        tail=2*sqrt(2)*z**(K+1)/(1-z)
        if tail<=T**-2: break
        K+=1
    scale=np.array([sqrt((exp(2*r*r)-exp(-r*r))/(3**k*factorial(k))) for k in range(1,K+1)])
    C=1+tail+sum(s*s*(moment(2*k)-moment(k)**2) for k,s in enumerate(scale,1))
    bound=log(m)+1/3+T*log(C)
    M=ceil(sqrt(T)/2)
    grid=log(M+1)+T/(8*M*M)
    nml=log(1+sqrt(T/(2*pi)))
    outcomes=[]
    samples=[np.full(T,x) for x in (-1,0,.25,.5,1,2)]+[4*(np.arange(T)%2)-2]
    samples += [np.full(T,(i+.5)/M) for i in range(M)]
    for idx,y in enumerate(samples):
        u=np.zeros((m,K))
        ll=np.zeros(m)
        for t in y:
            x=t-(np.arange(m)+.5)/m
            Z=np.column_stack([s*(x**k-moment(k)) for k,s in enumerate(scale,1)])
            B=1+tail*np.exp(x*x/4)/sqrt(2)+(Z*Z).sum(1)
            ll+=np.log((B+(u*Z).sum(1))/C)-x*x/2
            u+=increment(Z,B[:,None],(u*Z).sum(1)[:,None])
            u/=np.maximum(1,np.linalg.norm(u,axis=1))[:,None]
        best=-.5*((y-y.mean().clip(0,1))**2).sum()
        llg=-.5*((y[:,None]-np.linspace(0,1,M+1))**2).sum(0)
        reg=best+log(m)-np.logaddexp.reduce(ll)
        rg=best+log(M+1)-np.logaddexp.reduce(llg)
        assert reg<=bound+1e-8 and rg<=grid+1e-8
        if idx>=7:
            # At a midpoint the two nearest components have equal likelihood.
            assert abs(best-max(llg)-T/(8*M*M))<1e-8
            assert rg<=grid-log(2)+1e-8
            if idx==7: print(T,'first midpoint projection/grid',round(reg,6),round(rg,6))
        outcomes.append((reg,rg))
    print(T,K,'max projection/grid, bounds, NML',*(round(x,6) for x in (*np.max(outcomes,0),bound,grid,nml)))
for T in (16,64,512):comparison(T)

# Direct observation stencils versus closed forms, including a nuisance constant.
from math import sinh
for rho,M in product((.5,1.),(4,6)):
    a=.8
    h=.5/M**rho
    locations=[(-.4,.25),(.1,-.3),(.35,.4)]
    mass=[.7,.25,.05]
    def mean(y):
        return sum(w*exp(-a*sum((t-v)**2 for t,v in zip(x,y))) for w,x in zip(mass,locations))
    selfterm=sum(w*mean(x) for w,x in zip(mass,locations))
    def recovered(i,j):
        ans=np.zeros(3)
        for r,s in product(range(i+1),range(j+1)):
            y=h*(i-2*r),h*(j-2*s)
            m=mean(y)
            ans+=((-1)**(r+s)*comb(i,r)*comb(j,s)*exp(a*sum(t*t for t in y))
                  *np.array([m,1.,m-selfterm/2]))
        return ans/(4*a*h)**(i+j)
    anchor=recovered(M,0)
    assert anchor[1]>0
    for i in range(M):
        for j in range(M-i):
            obs=recovered(i,j)
            direct=sum(w*exp(-a*(x*x+y*y))*(sinh(2*a*h*x)/(2*a*h))**i
                       *(sinh(2*a*h*y)/(2*a*h))**j for w,(x,y) in zip(mass,locations))
            assert abs(obs[0]-direct)<1e-8
            clean=obs-obs[1]*anchor/anchor[1]
            assert abs(clean[0]-clean[2])<1e-8
print('stencils 62, both observation regimes')

# A one-step certificate for the denominator used in the projection update.
u,z=-1.,.1
B=1+z*z
D=B+u*z
rhs=(u*u-(u+increment(z,B,u*z))**2)/3
assert D>=.75 and -log(D)<=rhs
print('one-step log loss and upper certificate',round(-log(D),6),round(rhs,6))
