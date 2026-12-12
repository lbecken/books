import math, random
from math import comb, gcd, sqrt, pi
import mpmath as mp
# counting squares
for r in (5,10,20,50):
    inside=partial=centre=0
    for i in range(-r,r):
        for j in range(-r,r):
            xs=[i,i+1]; ys=[j,j+1]
            far=max(x*x for x in xs)+max(y*y for y in ys)
            near=(0 if i<=0<=i+1 else min(x*x for x in xs))+(0 if j<=0<=j+1 else min(y*y for y in ys))
            if far<=r*r: inside+=1
            if near<r*r: partial+=1
            if (i+.5)**2+(j+.5)**2<r*r: centre+=1
    print('squares',r,inside,partial,inside/r**2,partial/r**2,centre,centre/r**2)
# archimedes
B,C,n=2*sqrt(3),3.0,6
for k in range(11):
    print('arch',n,f"{C:.8f}",f"{B:.8f}")
    B=2*B*C/(B+C); C=sqrt(B*C); n*=2
# buffon l=d: X~Bin(N,2/pi), estimate 2N/X; 95% range by quantiles
p=2/pi
for N in (100,300,1000):
    cdf=0; lo=hi=None
    for x in range(N+1):
        cdf+=comb(N,x)*p**x*(1-p)**(N-x)
        if lo is None and cdf>=0.025: lo=x
        if hi is None and cdf>=0.975: hi=x
    print('buffon',N,lo,hi, 2*N/hi, 2*N/lo)
# monte carlo +-
for N in (100,1000,10000,100000):
    q=pi/4; print('mc',N, 1.96*4*sqrt(q*(1-q)/N))
# coprime exact
for n in (6,10,20,100,1000):
    c=sum(1 for a in range(1,n+1) for b in range(1,n+1) if gcd(a,b)==1)
    print('coprime',n,c,c/n/n, sqrt(6/(c/n/n)))
# pendulum
g=9.81
for L in (0.25,0.5,0.75,1.0,1.25,1.5): print('pend',L, 2*pi*sqrt(L/g), 20*2*pi*sqrt(L/g))
print('grad', 4*pi*pi/g, 'seconds pendulum', g/pi**2)
# coin widths
print('50p', pi*27.3, '20p', pi*21.4)
# card weighing
print('square g', 0.2*0.2*160, 'circle', pi*0.1**2*160)
# rope
print('rope', 1/(2*pi))
mp.mp.dps=30
R=6371000
h=mp.findroot(lambda h: 2*mp.sqrt((R+h)**2-R**2)-2*R*mp.acos(R/(R+h))-1, 120)
print('rope peak', h)
print('e^pi',mp.e**mp.pi,'pi^e',mp.pi**mp.e)
print('circle/square string', 1/(4*pi)*1e4, 625)
print('pizza', 81*pi, 72*pi, 81/72, 24*pi, 18*pi)
print('peg', pi/4, 2/pi, pi/6, 2/(pi*sqrt(3)))
print('tube', pi/3)
print('napkin', 36*pi)
print('22/7-pi', mp.quad(lambda x: x**4*(1-x)**4/(1+x**2),[0,1]), mp.mpf(22)/7-mp.pi)
print('pi^3',mp.pi**3,'pi^2',mp.pi**2,'pi4+pi5',mp.pi**4+mp.pi**5,'e6',mp.e**6,'pi e7',mp.pi*1e7, 365.25*86400, mp.sqrt(2)+mp.sqrt(3))
mp.mp.dps=50; print('ram', mp.e**(mp.pi*mp.sqrt(163)))
mp.mp.dps=30
goat=mp.findroot(lambda r: r**2*mp.acos(r/2)+mp.acos(1-r**2/2)-(r/2)*mp.sqrt(4-r**2)-mp.pi/2, 1.15)
print('goat',goat)
print('quarter', 1+mp.pi/3-mp.sqrt(3))
print('track', 2*pi*1.22, 2*pi*1.12)
print('arbelos', pi/8*(100-36-16), 6*pi)
# leibniz etc
s=0
for k in range(1000):
    s+=(-1)**k/(2*k+1)
    if k+1 in (10,100,1000): print('leib',k+1,4*s)
s=3
for k in range(1,11):
    s+=(-1)**(k+1)*4/((2*k)*(2*k+1)*(2*k+2))
print('nila10',s)
w=1
for k in range(1,1001): w*=(2*k)**2/((2*k-1)*(2*k+1))
print('wallis1000',2*w)
