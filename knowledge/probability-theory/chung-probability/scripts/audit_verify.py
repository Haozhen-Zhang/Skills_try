"""Independent numerical and optional symbolic checks for v0.2; not proofs."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, exp, isclose
import sys

def check(name, ok):
    if not ok: raise AssertionError(name)
    print('PASS', name)

# Exact enumeration, not reuse of the closed-form calculation.
check('exactly two indicator', all((sum(x)==2)==(sum(x[i]*x[j] for i in range(3) for j in range(i+1,3))-3*x[0]*x[1]*x[2]==1) for x in product((0,1),repeat=3)))
seq=list(permutations(range(8),5))
check('unobserved pre-sampling', F(sum(sum(v<5 for v in x[3:])==1 for x in seq),len(seq))==F(15,28))
p=[F(1,5),F(3,10),F(1,2)]; n=3
weights=[]
for s in product(range(3),repeat=n):
    w=F(1)
    for i in s:w*=p[i]
    weights.append((s,w))
ex=sum(w*s.count(0) for s,w in weights);ey=sum(w*s.count(1) for s,w in weights)
check('multinomial covariance enumeration',sum(w*s.count(0)*s.count(1) for s,w in weights)-ex*ey==-n*p[0]*p[1])
check('reinforced urn marginal',F(1,2)*F(3,4)+F(1,2)*F(1,4)==F(1,2))
# Check first-step residual for fair and biased walk
for p0 in (F(1,2),F(2,3)):
    q0=1-p0;L=8
    h=[F(i,L) if p0==q0 else (1-(q0/p0)**i)/(1-(q0/p0)**L) for i in range(L+1)]
    check('walk harmonic residual '+str(p0),h[0]==0 and h[-1]==1 and all(h[i]==p0*h[i+1]+q0*h[i-1] for i in range(1,L)))
m=[i*(8-i) for i in range(9)]
check('fair walk mean residual',all(F(m[i])==1+F(m[i-1]+m[i+1],2) for i in range(1,8)))
pi=[F(2,3),F(1,3)];P=[[F(3,4),F(1,4)],[F(1,2),F(1,2)]]
check('stationary vector',all(sum(pi[i]*P[i][j] for i in range(2))==pi[j] for j in range(2)))
check('periodic Cesaro',sum(i%2 for i in range(100))/100==.5)
S=F(100);u=F(13,10);d=F(4,5);R=F(21,20);q=(R-d)/(u-d);delta=F(3,5);B=-F(48)/R
check('replication both states',delta*S*u+B*R==30 and delta*S*d+B*R==0)
check('replication price',delta*S+B==q*30/R)
check('minimum variance two assets',F(4,5)**2+4*F(1,5)**2==F(4,5))
check('martingale finite stopping mean',isclose(sum(k/2**k for k in range(1,80)),2))
check('binomial rare event limit',abs(comb(1000,3)*(.002**3)*(.998**997)-exp(-2)*2**3/6)<.001)
try:
    import sympy as s
except ImportError:
    print('SKIP symbolic checks: install sympy'); sys.exit(0)
x,y,a,b,t,mu,v=s.symbols('x y a b t mu v',real=True)
check('symbolic covariance expansion',s.expand((a*x+b*y)**2-(a*a*x*x+2*a*b*x*y+b*b*y*y))==0)
check('symbolic normal square completion',s.simplify(t*x-(x-mu)**2/(2*v)+ (x-mu-v*t)**2/(2*v)-mu*t-v*t*t/2)==0)
lam,z=s.symbols('lambda z',positive=True);g=s.exp(lam*(z-1))
check('symbolic Poisson mean variance',s.simplify(s.diff(g,z,2).subs(z,1)+s.diff(g,z).subs(z,1)-s.diff(g,z).subs(z,1)**2-lam)==0)
A,B,C,m=s.symbols('A B C m',real=True);D=A*C-B*B;al=(C-B*m)/D;be=(A*m-B)/D
check('symbolic constrained optimization',s.simplify(A*al+B*be-1)==0 and s.simplify(B*al+C*be-m)==0)
