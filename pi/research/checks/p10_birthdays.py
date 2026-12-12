import mpmath as mp, json, calendar
from collections import Counter
mp.mp.dps=100020
s=mp.nstr(mp.pi,100010,strip_zeros=False)
d=s[2:]
f=open('../../src/data/pi-digits.txt').read().strip()
assert d[:30000]==f[:30000]
days=[31,29,31,30,31,30,31,31,30,31,30,31]
tab={}
for m in range(12):
    for day in range(1,days[m]+1):
        key=f"{day:02d}{m+1:02d}"
        tab[key]=d.find(key)+1
vals=sorted(tab.items(), key=lambda kv: kv[1])
print('earliest',vals[:3],'latest',vals[-3:])
print('within 10000', sum(1 for v in tab.values() if v and v+3<=10000), 'missing', [k for k,v in tab.items() if v==0])
print('1403',tab['1403'],'2207',tab['2207'],'2512',tab['2512'],'2307',tab['2307'])
json.dump(tab, open('birthdays.json', 'w'))
D='3'+d
for n in (101,315,1001): print(n, [Counter(D[:n])[str(k)] for k in range(10)])
print('first 101', D[:101])
# pi walk distances
import math
x=y=0
for i,ch in enumerate(d[:10000]):
    a=math.radians(36*int(ch)); x+=math.cos(a); y+=math.sin(a)
    if i+1 in (100,1000,10000): print('walk',i+1, math.hypot(x,y))
