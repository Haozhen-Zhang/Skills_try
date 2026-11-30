"""Original numerical helpers. Python 3 standard library only; not a theorem prover."""
import math
import itertools


def binomial_pmf(n, k, p):
    if n < 0 or not 0 <= p <= 1:
        raise ValueError('invalid parameters')
    return math.comb(n,k)*p**k*(1-p)**(n-k) if 0<=k<=n else 0.0


def poisson_pmf(lam, k):
    if lam < 0:
        raise ValueError('lambda must be nonnegative')
    if k < 0: return 0.0
    if lam == 0: return float(k==0)
    return math.exp(-lam+k*math.log(lam)-math.lgamma(k+1))


def normal_cdf(z):
    return math.erfc(-z/math.sqrt(2))/2


def bayes(prior, likelihood):
    if len(prior)!=len(likelihood) or not prior or any(not 0<=x<=1 for x in list(prior)+list(likelihood)) or not math.isclose(sum(prior),1):
        raise ValueError('invalid prior or likelihood')
    weights=[p*l for p,l in zip(prior,likelihood)]
    total=sum(weights)
    if total==0: raise ValueError('conditioning on zero probability')
    return [x/total for x in weights]


def multinomial_cov(n, p):
    if n<0 or any(x<0 for x in p) or not math.isclose(sum(p),1):
        raise ValueError('invalid multinomial parameters')
    return [[n*((a if i==j else 0)-a*b) for j,b in enumerate(p)] for i,a in enumerate(p)]


def markov_step(mu, P, n=1):
    if n<0 or len(P)!=len(mu) or any(len(r)!=len(mu) or any(x<0 for x in r) or not math.isclose(sum(r),1) for r in P) or any(x<0 for x in mu) or not math.isclose(sum(mu),1):
        raise ValueError('invalid transition matrix or initial distribution')
    result=list(mu)
    for _ in range(n):
        result=[sum(result[i]*P[i][j] for i in range(len(mu))) for j in range(len(mu))]
    return result


def binomial_option(S, u, d, R, K, N, call=True):
    if S<=0 or not 0<d<R<u or K<0 or N<0:
        raise ValueError('invalid or no-arbitrage condition violated')
    q=(R-d)/(u-d)
    return sum(binomial_pmf(N,k,q)*max((S*u**k*d**(N-k)-K)*(1 if call else -1),0) for k in range(N+1))/R**N


def self_test():
    checks=[]
    def check(name, value):
        assert value, name
        checks.append(name)
    close=math.isclose
    check('binomial normalization',close(sum(binomial_pmf(10,k,.3) for k in range(11)),1))
    check('Poisson normalization (truncated at k=80)',close(sum(poisson_pmf(5,k) for k in range(81)),1))
    check('Poisson mean and variance',all(close(sum((k if r==1 else (k-5)**2)*poisson_pmf(5,k) for k in range(81)),5) for r in (1,2)))
    check('Poisson zero parameter',poisson_pmf(0,0)==1 and poisson_pmf(0,1)==0)
    check('normal symmetry',close(normal_cdf(1.2)+normal_cdf(-1.2),1))
    check('Bayes base rate',close(bayes([.01,.99],[.9,.05])[0],2/13))
    C=multinomial_cov(8,[.2,.3,.5])
    check('multinomial covariance',close(C[0][1],-.48) and close(C[0][0],1.28))
    check('fixed total variance zero',abs(sum(map(sum,C)))<1e-12)
    P=[[0,1],[1,0]]
    check('periodic chain',markov_step([1,0],P,3)==[0,1] and markov_step([1,0],P,4)==[1,0])
    check('stationary distribution',markov_step([.5,.5],P)==[.5,.5])
    check('one-period option',close(binomial_option(100,1.2,.9,1.05,100,1),10/1.05))
    c=binomial_option(100,1.2,.9,1.05,100,3); p=binomial_option(100,1.2,.9,1.05,100,3,False)
    check('put-call parity',close(c-p,100-100/1.05**3))
    # Enumerate fair bit pairs to distinguish pairwise and mutual independence.
    outcomes=list(itertools.product((0,1),repeat=2))
    indicators=[(u==1,v==1,u==v) for u,v in outcomes]
    check('pairwise but not mutual independence',all(sum(row[i] and row[j] for row in indicators)==1 for i,j in ((0,1),(0,2),(1,2))) and sum(all(row) for row in indicators)==1)
    for name in checks: print('PASS',name)
    print(f'{len(checks)} checks passed.')

if __name__=='__main__': self_test()
