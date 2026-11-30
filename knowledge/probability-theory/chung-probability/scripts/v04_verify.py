"""Independent exact/numerical checks of selected new benchmark reference answers and F01. Not LLM evaluations."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb, exp, isclose, sqrt, erf

def chk(name, actual, expected):
    assert (isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-12) if isinstance(actual,float) else actual==expected), (name, actual, expected)
    print('PASS',name,actual)

chk('N01 exclusive OR',F(6,10)+F(5,10)-2*F(25,100),F(3,5))
chk('N02 exact allocation',sum(all(s.count(i)==2 for i in range(3)) for s in product(range(3),repeat=6)),90)
chk('N03 reciprocal probability',F(6-3,6-2),F(3,4))
chk('N04 Bayes joint',F(1,4)*F(2,3)/(F(1,4)*F(2,3)+F(3,4)*F(1,3)),F(2,5))
s=list(combinations(range(7),3));chk('N05 specified objects',F(sum(0 in x and 1 in x for x in s),len(s)),F(1,7))
s=list(product(range(4),repeat=4));chk('N06 two distinct',F(sum(len(set(x))==2 for x in s),len(s)),F(21,64))
x=[-2,1,4];w=[F(1,4),F(1,2),F(1,4)];mu=sum(a*b for a,b in zip(x,w));chk('N07 second moment',sum(a*a*b for a,b in zip(x,w)),F(11,2));chk('N07 variance direct',sum((a-mu)**2*b for a,b in zip(x,w)),F(9,2))
chk('N08 density tail',F(3,8)*F(8-1,3),F(7,8))
s=list(combinations(range(4),2));chk('N09 observed draw',F(sum(0 in x for x in s),len(s)),F(1,2))
pr=F(0)
for seq in product(range(2),repeat=3):
    balls=[2,1];p=F(1)
    for k in seq:p*=F(balls[k],sum(balls));balls[k]+=1
    if seq.count(0)==2:pr+=p
chk('N10 Polya paths',pr,F(3,10))
chk('N11 covariance',4*3+9*5+2*2*3*(-1),45)
chk('N12 factorial moment',sum(F(comb(6,k))*F(1,3)**k*F(2,3)**(6-k)*k*(k-1) for k in range(7)),F(10,3))
p=[F(1,5),F(2,5),F(4,5)]; chk('N13 all fail',(1-p[0])*(1-p[1])*(1-p[2]),F(12,125));chk('N13 all succeed',p[0]*p[1]*p[2],F(8,125))
from math import factorial
weights=[F(2**k*5**(3-k),factorial(k)*factorial(3-k)) for k in range(4)];chk('N14 conditional Poisson',weights[1]/sum(weights),F(150,343))
chk('N15 Poisson increments',exp(-2)*2**2/2*exp(-2),2*exp(-4))
P=[[F(4,5),F(1,5)],[F(2,5),F(3,5)]]; v=[F(0),F(1)]
for _ in range(2):v=[sum(v[i]*P[i][j] for i in range(2)) for j in range(2)]
chk('N18 two-step law',v,[F(14,25),F(11,25)])
chk('N19 variance',9*F(4,13)**2+4*F(9,13)**2,F(36,13))
R=F(21,20);delta=F(1,4);B=-delta*60/R;chk('N20 replication price',delta*80+B,F(40,7));chk('N20 upper payoff',delta*100+B*R,F(10));chk('N20 lower payoff',delta*60+B*R,F(0))
s=list(combinations(range(4),2));chk('M01 instruments',F(sum((0 in x)==(1 in x) for x in s),len(s)),F(1,3))
chk('M02 shared batch',((F(1,10)**2+F(3,10)**2)/2)/F(1,5),F(1,4))
p=[F(1,2),F(3,10),F(1,5)];chk('M03 coverage enum',sum(p[i]*p[j]*len({i,j}) for i,j in product(range(3),repeat=2)),F(81,50))
chk('M06 block count',F(factorial(6)*factorial(3),factorial(8)),F(3,28))
chk('M08 latent rate', (F(1,5)**3+F(4,5)**3)/2,F(13,50))
chk('M10 aggregated multinomial',10*F(9,10)*F(1,10),F(9,10))
chk('M13 sample size',F(9)/(F(3,10)**2*F(1,20)),F(2000))
chk('M14 geometric',1-F(3,4)**3,F(37,64))
chk('M19 correlated errors', (1+1+2*F(9,10))/4,F(19,20))
chk('M20 replication',F(1,2)*10-F(40,11),F(15,11))
# F01: Borel truncated stopping (sum over all fair paths, not simply formula).
for t in range(1,9):
    b=[]
    for n in range(1,t+1):b.append(sum(b)+2**n)
    assert b==[(n+1)*2**(n-1) for n in range(1,t+1)]
    pay=[]
    for s in product([-1,1],repeat=t):
        k=s.index(1)+1 if 1 in s else t
        pay.append(sum(b[i]*s[i] for i in range(k)))
    assert sum(pay)==0
print('PASS F01 Borel truncated expectation t=1..8')
# P10: independent Gaussian counterexample, variance of average converges to 1/2.
chk('P10 independent Gaussian variance n=100',F(sum(range(1,101)),100**2),F(101,200))
# Stronger exact indicator check than the historical predicate test.
assert all(sum(x[i]*x[j] for i in range(3) for j in range(i+1,3))-3*x[0]*x[1]*x[2]==int(sum(x)==2) for x in product([0,1],repeat=3))
print('PASS exact indicator value, all 8 cases')
# Remaining two N questions: standardization and walk residual.
phi=lambda x:(1+erf(x/sqrt(2)))/2
chk('N16 normal interval endpoints',phi((9-5)/2)-phi((3-5)/2),phi(2)-phi(-1))
h=[F(i,6) for i in range(7)]; m=[i*(6-i) for i in range(7)]
assert h[0]==0 and h[-1]==1 and m[0]==m[-1]==0
assert all(h[i]==(h[i-1]+h[i+1])/2 and m[i]==1+F(m[i-1]+m[i+1],2) for i in range(1,6))
chk('N17 walk probability',h[2],F(1,3));chk('N17 walk mean',m[2],8)
