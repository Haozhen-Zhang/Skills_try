"""Independent exact enumerations, algebraic/recurrence checks for v0.3.
Not a model benchmark and not a proof of general theorems. Python stdlib only.
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, factorial, exp, isclose

def check(label, cond):
    if not cond: raise AssertionError(label)
    print('PASS', label)

def enum_weights(ps):
    for bits in product((0,1), repeat=len(ps)):
        w=F(1)
        for b,p in zip(bits,ps): w*=p if b else 1-p
        yield bits,w

# W01 (check probability and mean separately)
seq=list(product(range(5),repeat=4)); D=[len(set(x)) for x in seq]
check('W01 indicator expectation via enumeration', F(sum(D),len(D))==F(369,125))
check('W01 complement probability', F(sum(d>=3 for d in D),len(D))==F(96,125))
for n in (3,4,5):
    count=sum(len(set(s))==n-1 for s in product(range(n),repeat=n))
    check(f'W02 occupancy n={n}',count==n*(n-1)*comb(n,2)*factorial(n-2))
s=list(permutations(range(7),4)); j=[s0 for s0 in s if s0[0]<3 and s0[1]<3]
check('W03 unobserved vs observed',F(sum(sum(x<3 for x in z[2:])==1 for z in s),len(s))==F(4,7) and F(sum(sum(x<3 for x in z[2:])==1 for z in j),len(j))==F(2,5))
w=[(b,z,F(1,2)*v) for z,p in enumerate((F(1,5),F(4,5))) for b,v in enum_weights([p,p])]
check('W04 latent conditional mixture',sum(v for b,z,v in w if b==(1,1))==F(17,50) and sum(v for b,z,v in w if b[0] and z==1)/sum(v for b,z,v in w if b[0])==F(4,5))
# W05 pointwise probabilities for a,b from direct conditioning vs independent masses
p=F(1,4);q=1-p;lam=8
check('W05 Poisson splitting factorial cancellation', all(F(lam**(a+b),factorial(a+b))*comb(a+b,a)*p**a*q**b==F(lam**a,factorial(a))*p**a*F(lam**b,factorial(b))*q**b for a,b in product(range(6),repeat=2)))
check('W06 CDF branch endpoints',F(2,3)==(1+1)/F(3) and (2+1)/F(3)==1)
ps=[F(i,10) for i in range(1,7)]; w=list(enum_weights(ps)); mean=sum(sum(b)*v for b,v in w); var=sum((sum(b)-mean)**2*v for b,v in w)
check('W07 non-identical variance by exact enumeration',var==sum(p*(1-p) for p in ps) and var<=F(len(ps),4))
for p in [F(1,3),F(1,2),F(1)]:
    m0=(1+p)/p**2; m1=1+(1-p)*m0
    # finite-horizon backward values independent of closed form
    a=b=F(0)
    for k in range(200): a,b=1+(1-p)*a+p*b,1+(1-p)*a
    check(f'W08 run wait p={p}',m0==1+(1-p)*m0+p*m1 and abs(float(a-m0))<1e-7)
# finite-horizon probability and expectation for absorbing walk
h=[F(0)]*5+[F(1)]; m=[F(0)]*6
for k in range(240):
    h=[F(0)]+[(h[i-1]+h[i+1])/2 for i in range(1,5)]+[F(1)]
    m=[F(0)]+[1+(m[i-1]+m[i+1])/2 for i in range(1,5)]+[F(0)]
check('W09 independent finite-horizon recursion',abs(float(h[2]-F(2,5)))<1e-12 and abs(float(m[2]-6))<1e-12)
check('W10 constraint boundary',F(9,10)**2+9*F(1,10)**2==F(9,10) and min((w*w+9*(1-w)**2,w) for w in [F(i,100) for i in range(61)])[1]==F(3,5))
check('W10 both state replication',F(1,4)*120-20==10 and F(1,4)*80-20==0 and F(1,4)*100-20==5)
check('Q03 hypergeometric vs replacement',F(sum(sum(i<4 for i in s)==2 for s in combinations(range(9),3)),comb(9,3))==F(5,14) and F(comb(3,2))*F(4,9)**2*F(5,9)==F(80,243))
check('Q06 different counts expectation',F(sum(len(set(s)) for s in product(range(6),repeat=3)),6**3)==F(91,36))
check('Q07 stage waiting expectations',sum(F(4,4-i) for i in range(4))==F(25,3) and sum(F(4,4-i) for i in range(3))==F(13,3))
check('Q09 PGF coefficient via path enumeration',sum(w for b,w in enum_weights([F(1,2),F(1,3),F(1,4)]) if sum(b)==2)==F(1,4))
check('Q13 Chebyshev bound',F(1,4*100)/F(1,5)**2==F(1,16))
check('Q17 periodic distribution',tuple(sum((i%2)==j for i in range(10))/10 for j in range(2))==(.5,.5) and 9%2==1)
check('Q19 min variance grid',min((4*w*w+(1-w)**2,w) for w in [F(i,100) for i in range(101)])==(F(4,5),F(1,5)))
check('Q20 both state replication',F(1,4)*60-10==5 and F(1,4)*40-10==0 and F(1,4)*50-10==F(5,2))
