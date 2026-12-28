"""Integer bounds for logarithms and the third-layer integral."""
from functools import lru_cache

def need(test):
    if not test:
        raise ArithmeticError("certificate failure")

S=10**36
def atanh2(a,b):
    x,y=a,b
    lo=0
    for i in range(1,85,2):
        lo+=(2*S*x)//(i*y)
        x*=a*a
        y*=b*b
    return lo

b2=atanh2(1,3)
@lru_cache(None)
def log_bounds(n):
    k=n.bit_length()-1
    m=1<<k
    lo=k*b2+atanh2(n-m,n+m)
    return lo,lo+43*(k+1)

def sieve(n):
    sp=list(range(n+1))
    for i in range(2,n+1):
        if sp[i]==i:
            for j in range(i*i,n+1,i):
                sp[j]=i
    return sp

sp=sieve(200000)
def ratio_log(a,b):
    need(a>=b>0)
    k=a.bit_length()-b.bit_length()
    if a<(b<<k):
        k-=1
    z=b<<k
    lo=k*b2+atanh2(a-z,a+z)
    return lo,lo+43*(k+1)

def power_interval(n,t):
    l,u=log_bounds(n)
    den=S*2**20
    lo=S-(u*t+den-1)//den
    hi=S-(l*t)//den+((u*t)**2+2*S*den**2-1)//(2*S*den**2)
    for _ in range(20):
        lo=lo*lo//S
        hi=(hi*hi+S-1)//S
    return lo,hi

def lower_bound():
    N=64
    total=0
    t=4*S
    for _ in range(1800):
        next_t=99*t//100
        need(t>next_t>0)
        z=power_interval(N+1,t)[0]*S//t
        loss=(S+2*N-1)//(2*N)
        p2=p3=0
        for n in range(1,N+1):
            l,u=power_interval(n,t)
            z+=l//n
            if n>1 and sp[n]==n:
                a=l//n
                c=(u+n-1)//n
                loss+=ratio_log(S,S-c)[1]-c
                p2+=a*a//S
                p3+=a**3//(S*S)
        p=max(0,ratio_log(z,S)[0]-loss)
        total+=(t-next_t)*(p**3+3*p*p2*S+2*p3*S*S)
        t=next_t
    print("Lower bound for 1000 f(N_3):",1000*total//(6*S**4),flush=True)
    need(1000*total>1016*6*S**4)

