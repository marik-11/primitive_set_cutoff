"""Exact scalar checks. Analytic inequalities used as inputs are proved or cited in the paper."""
from math import comb
from fractions import Fraction as F
from common import S, need, log_bounds, ratio_log

def lo(n):
    return F(log_bounds(n)[0], S)

def hi(n):
    return F(log_bounds(n)[1], S)

need(F(2, 85*3**85) / (1-F(1,9)) < F(1,S))
N = 2_000_000
H = F(sum(S//j for j in range(1,N+1)), S)
need(H-hi(N)-F(1,N) > F(577215,10**6))
need(H+F(N,S)-lo(N) < F(577216,10**6))
need(hi(2980) < 8 < lo(2981))
need(F("1.31")**2 < 2980*F("0.025")**2)
need(F("1.31")**2 <= 40000*F("0.00655")**2)
need(F("1.31")**2 < 200000*F("0.0035")**2)
need(F("1.833")/lo(10**10)**2 < F("0.0035"))
need(F("0.580716")-F("0.577215")+F("0.00655")+F("0.001")+F(1,10**28) < F("0.012"))
need(hi(40000)<F("10.6006"))
need(F(14,1)/(14+lo(40000)) < F(3,5))
need(F(14,1)/(6+lo(19*40000)) < F("0.72"))
need(F("0.012")*6*F("0.72")*F("0.12")/196 < F(1,25000))
print("Logarithm, Euler constant, prime-power and variation bounds passed.")
need(comb(97,6) < 2*10**9)
need((1+F(6,92))/2 < F(2,3))
tail = 3*F(comb(97,6),2**91)
need(tail*972*(11+14)<F(1,10**12))
need(12*F(1,2**91)<F(1,10**12))
err = 1000*91*5000*2*10**9*(F(1,10**28)+F(16,S))+F(10**6,S)
need(err<F(1,10**10))
need(err+F(1,10**12)<F(1,10**9))
print("Uniform truncation and rounding allowances passed.")
u = F(1,10**6)
delta = 20*u-F(1,10**9)
need(2*delta*F(8,14)**2>10*u)
need(hi(54)<4 and F(54*8,2981)+F(55,54)*(1+hi(54))/54 < F(1,4))
need(hi(2980)+F("0.05")+F("0.25")<9)
need(F(ratio_log(5,3)[0],S)>F("0.51"))
need(F("0.51")/36-F(1,90)>F("0.003"))
need(lo(9)>F("2.1") and lo(19)>F("2.9"))
need((F("2.9")-F("2.1"))*14>F("2.1")*F("2.9"))
need(2*delta>(31+F("0.4")+8)*u)
need(62*u*F(8,14)**2>=20*u)
need(F("0.4")*u*F(8,14)**2>=u/10)
need(8*u*F("2.1")**2*F("0.003")>u/10)
print("Prime sum and all three allocations of the high surplus passed.")
