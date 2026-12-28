"""Reproduce the finite checks in The sharp cutoff for the Erdos sum of a primitive set.
All certificate calculations use integers. Run from the extracted directory.
"""
from common import S, need, log_bounds, lower_bound, sp
from math import comb, prod, gcd
from collections import defaultdict
import subprocess

P=[2,3,5,7,11,13,17]
M=2981
Z=8192
Q=40000
B=14
V=10**10
D=10**14
N=96
K=90
smooth=[1]
for p in P:
    for s in smooth:
        if s*p<2**24:
            smooth.append(s*p)
smooth.sort()
sm=[s for s in smooth if s<4096]
buckets=[4096<<i for i in range(5)]
def rep(s):
    return s if s<4096 else max(t for t in buckets if t<=s)
H=sm+buckets
rows=[list(map(int,row.split())) for row in open('profiles.txt')]
need(len(H)==len(rows)==615)
prof=dict(zip(H,rows))
power={}
for s,b in prof.items():
    need(len(b)==6 and b[0]==V and min(b)>0 and max(b)<=4*V)
    power[s]=[comb(5,i)*sum((-1)**(i-j)*comb(i,j)*b[j] for j in range(i+1)) for i in range(6)]
    need(sum(map(abs,power[s]))<=1000*V)
    der=[(j+2)*b[j]-(j*b[j-1] if j else 0) for j in range(6)]
    if s==8:
        while der:
            need(der[0]>0)
            der=[2*u+3*v for u,v in zip(der,der[1:])]
    else: need(min(der)>0)

def ceil(a,b):
    return -((-a)//b)
def setup():
    need(log_bounds(M)[0]>=8*S)
    pp=[]
    for p in range(2,200001):
        if sp[p]!=p:continue
        q=p
        while q<=200000:
            pp.append((q,p))
            q*=p
    pp.sort()
    a=b=0
    qs=[]
    for q,p in pp+[(200000,0)]:
        lo,hi=log_bounds(q)
        if q>=Q:need(a>=hi-580716*S//10**6)
        if p:
            l,u=log_bounds(p)
            a+=l//q
            if p>17 and q<=Q:
                qs.append((q,l//q,ceil(u,q),lo,hi))
                b+=ceil(u,q)
    shift=b+580716*S//10**6+sum(ceil(log_bounds(p)[1],p-1) for p in P)
    need(log_bounds(Q)[1]<=shift<=11*S)
    need(106006*S//10000 < shift < 106007*S//10000)
    need(len(qs)==4239)
    need(shift==10600671405131886884744235606285037033)
    print(len(qs),'prime powers, shift in units of 10^-36:',shift,flush=True)
    return qs,shift
qs,A=setup()

def run(data):
    with open(data) as f:subprocess.run(['./flow'],stdin=f,check=True)

def bc(i,k,r):
    return comb(N-i-k,r-i)*S//comb(N,r) if i<=r<=N-k else 0

def kernel():
    out=[[0]*(N+1) for i in range(6)]
    for i in range(6):
        vals=[0]*(K+1)
        for q,a,_,z,_ in qs:
            t=a*(B*S)**(i+2)//(B*S+z)**(i+2)
            for k in range(K+1):
                vals[k]+=t
                t=t*z//(B*S+z)
        t=(-A if i==0 else B*S)*(B*S)**(i+1)//((i+1)*(B*S+A)**(i+1))
        for k in range(K+1):
            u=vals[k]*comb(i+1+k,k)
            v=t*comb(i+k,k)
            for r in range(N-k+1):
                out[i][r]+=(u*bc(i,k,r)+v*bc(max(i-1,0),k,r))//S
            t=t*A//(B*S+A)
    return out

def weight(s):
    c=6*S-log_bounds(s)[0]
    t=c if c>=0 else c*B*S//(B*S-c)
    a,b=(c,B*S) if c>=0 else (-c,B*S-c)
    need(2*a<=b)
    vals=[0]*(N+1)
    for k in range(K+1):
        for r in range(N+1):
            vals[r]+=t*(bc(k,0,r) if c>=0 else bc(0,k,r))//S
        t=t*a//b
    return vals

def high():
    tr=kernel()
    h=[[B*(bc(i-1,0,r) if i else 0)-6*bc(i,0,r) for r in range(N+1)] for i in range(6)]
    tail=defaultdict(int)
    for s in smooth[len(sm):]:
        t=s
        while t>=4096:t//=next(p for p in reversed(P) if t%p==0)
        tail[rep(s),t]+=S//s
    W={s:weight(s) for s in H}
    err=2*S//10**5
    with open('high.in','w') as f:
        print(N+1,file=f)
        for r in range(N+1):
            surplus={}
            extra={}
            for s in H:
                J=sum(power[s][i]*tr[i][r] for i in range(6))//V-err
                O=ceil(sum(power[s][i]*h[i][r] for i in range(6)),V)+err
                surplus[s]=J-O
                extra[s]=max(0,W[s][r]+err-O)
                if s>=4096:
                    need(surplus[s]>=extra[s])
            credit=defaultdict(int)
            for (u,t),v in tail.items():credit[t]+=surplus[u]*v//S
            print(len(sm),file=f)
            for s in sm:
                print(s,(surplus[s]+s*credit[s])*D//(s*S),ceil(extra[s]*D,s*S),file=f)
    with open('high.in') as f:
        totals=[]
        for _ in range(int(next(f))):
            total=0
            for _ in range(int(next(f))):
                _,a,d=map(int,next(f).split())
                total+=d+max(0,-a)
            totals.append(total)
        need(len(totals)==97 and sum(totals)==321311382950191801)
        need([totals[i] for i in [0,48,96]]==[2705029266884523,3289155113579102,4087296025850189])
    run('high.in')
    print('High networks: sum of sink capacities',sum(totals),flush=True)

def moments(m):
    lo,hi=log_bounds(m)
    U=lo+6*S
    lower=[0]*6
    upper=[0]*6
    for q,a,b,z,t in qs:
        if q*m<M:continue
        L=U+z
        R=hi+6*S+t
        l=a*S*S//(R*R)
        u=ceil(b*S*S,L*L)
        for i in range(6):
            lower[i]+=l
            upper[i]+=u
            l=l*B*S//R
            u=ceil(u*B*S,L)
    for i in range(6):
        a=B**i*S**(i+2)
        lower[i]+=a//((i+1)*(hi+6*S+A)**(i+1))
        upper[i]+=ceil(a,(i+1)*(U+A)**(i+1))
    return lower,upper

def low():
    rough=[m for m in range(1,M) if gcd(m,prod(P))==1]
    core=[s for s in smooth if s<Z]
    count=len(core)*len(rough)-8
    groups=defaultdict(lambda:defaultdict(int))
    for s in smooth:
        t=s
        while t>=Z and t%2==0:t//=2
        while t>=Z:
            t//=next((p for p in reversed(P) if t%p==0 and t//p>=2048),
                     next(p for p in P if t%p==0))
        groups[t][rep(s)]+=S//s
    need(log_bounds(Q*19)[0]*2>27*S)
    need(sum(ceil(log_bounds(p)[1]*p,(p-1)*Q) for p in P)<S//1000)
    need(max(abs((j+2)*prof[8][j]-j*prof[8][j-1]) for j in range(6))<=6*V)
    with open('low.in','w') as f:
        print(1,count,file=f)
        actual=0
        demand=0
        for m in rough:
            l,u=moments(m)
            c={}
            for s in H:
                c[s]=sum(x*(a if x>=0 else b) for x,a,b in zip(power[s],l,u))//V
            c[8]=0 if m==1 else c[8]-S//25000
            need(min(c.values())>=0)
            for s in buckets[1:]:
                need(100000*log_bounds(s*m)[0]*sum(c[rep(s<<i)]>>i for i in range(12))>100001*S*S)
            for t in core:
                n=t*m
                if n<9:continue
                ln=log_bounds(m)[0]+log_bounds(t)[0]
                d=1+(D*S*100001)//(100000*n*ln)
                a=D*sum(v*c[s] for s,v in groups[t].items())//(S*S*m)
                print(n,a,d,file=f)
                actual+=1
                demand+=d
        need(actual==count==459880 and demand==156533858399688)
    print('Low network:',len(core),'smooth parts,',len(rough),'rough parts,',count,'labels',flush=True)
    run('low.in')

if __name__=='__main__':
    lower_bound()
    high()
    low()
    print('All checks passed.')
