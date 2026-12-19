"""Finite independent tests for BULK.md. Needs NumPy and SciPy, no files or internet."""
from itertools import product
from fractions import Fraction as Fr
from math import prod
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply

def close(x,y,tol=3e-11):
    e=float(np.max(abs(np.asarray(x)-np.asarray(y))))
    assert e<tol,e
    return e

def local():
    count=0
    for q,u,preds,eps,r in product([Fr(1,101),Fr(2,7),Fr(2,5)],[0,1],
                product([0,1],repeat=3),[Fr(0),Fr(1,29),Fr(1)],[1,2,3]):
        a=Fr(sum(preds[:r]),r);c=eps+(1-eps)*a
        b=1-q if u else q
        # Actual accepted s flip, then paired-vs-single decision.
        s=c*b/2
        both=(1-c)*b/2
        t=c*(1-b/2)*b/(2-b)
        assert s==t and s+both==t+both==b/2
        assert 0<=s+t+both<=1
        assert b*c==s+t
        assert (q if u else 1-q)*s==q*(1-q)*c/2
        count+=1
    print('exact local marked-clock checks',count)

def controls(sites):
    ids={p:i for i,p in enumerate(sites)}
    return [[ids.get(tuple(y-int(k==j) for k,y in enumerate(z)),-1) for j in range(3)] for z in sites]
def activity(bits,parents):
    # a preactivated exterior gives a finite acyclic approximation
    padded=np.column_stack([bits,np.ones(len(bits),int)])
    return padded[:,parents]
def normalize(weight):
    return weight/weight.sum()
def matrix(rows,cols,data,n):
    z=coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    return z-diags(np.asarray(z.sum(1)).ravel())
def diff_balance(L,pi):
    W=diags(pi)@L
    delta=W-W.T
    if delta.nnz:close(delta.data,0.,3e-14)
    close(pi@L,0.,3e-14)
    close(L@np.ones(len(pi)),0.,3e-14)

def all_signs(sites,q,eps,r):
    N=len(sites);n=1<<(3*N)
    idx=np.arange(n)
    val=2*((idx[:,None]>>np.arange(3*N))&1)-1
    S,T,W=val[:,0::3],val[:,1::3],val[:,2::3]
    bit=(1+S*T)//2
    pi=normalize(np.prod(np.where(bit,q,1-q),axis=1))
    pred=activity(bit,controls(sites))
    rows=[];cols=[];data=[]
    flips=np.zeros_like(val,dtype=float)
    for i in range(N):
        co=eps+(1-eps)*pred[:,i,:r].mean(1)
        # Apply independently the permission, refresh, choice of sign and probe mark.
        for kind,mass in [(0,co),(1,1-co)]:
            for proposed,w in [(0,1-q),(1,q)]:
                rate=mass*w*(bit[:,i]!=proposed)
                choices=(1,2) if kind==0 else (0,3)
                for mask in choices:
                    if not mask: continue
                    rows.append(idx);cols.append(idx^(mask<<(3*i)));data.append(rate/2)
                    for j in range(2):
                        if mask&(1<<j):flips[:,3*i+j]+=rate/2
        for j in range(3):
            rows.append(idx);cols.append(idx^(4<<(3*i)));data.append(pred[:,i,j]/6)
            flips[:,3*i+2]+=pred[:,i,j]/6
    L=matrix(rows,cols,data,n)
    diff_balance(L,pi)
    close(flips[:,0::3],np.where(bit,1-q,q)/2)
    close(flips[:,1::3],np.where(bit,1-q,q)/2)
    close(flips[:,2::3],pred.mean(2)/2)
    close(L@(S+T),-(1-q)*(S+T))
    return L,pi,bit,W,S+T+W

def projected(sites,q,eps,r):
    N=len(sites)
    idx=np.arange(1<<N)
    bits=(idx[:,None]>>np.arange(N))&1
    pi=normalize(np.prod(np.where(bits,q,1-q),axis=1))
    preds=activity(bits,controls(sites))
    c=eps+(1-eps)*preds[:,:,:r].mean(2)
    g=preds.mean(2)
    rate=c*np.where(bits,1-q,q)
    L=matrix([idx]*N,[idx^(1<<i) for i in range(N)],list(rate.T),len(idx)).toarray()
    close(pi[:,None]*L,L.T*pi,2e-14)
    return L,pi,bits,c,g

def expect(L,pi,v,times,integral=False):
    h=np.sqrt(pi)
    H=h[:,None]*L/h
    lam,B=np.linalg.eigh((H.T+H)/2)
    amplitudes=(B.T@(h*v))**2
    keep=abs(lam)>1e-10
    if integral:
        assert np.sum(amplitudes[~keep])<1e-20
        return np.sum(amplitudes[keep]/(-lam[keep]))
    return np.exp(np.outer(times,lam))@amplitudes

def test(sites,q,eps,r):
    L,pi,U,W,S=all_signs(sites,q,eps,r)
    i=len(sites)-1
    p=1-q
    coefficients=np.arange(1,len(sites)+1)**.5
    x=np.column_stack([U[:,i]-q,W[:,i],S[:,i],S@coefficients])
    times=np.linspace(0,16,9)
    moments=expm_multiply(L,x,start=0,stop=16,num=len(times))
    corr=np.einsum('tab,ab,a->tb',moments,x,pi)/np.sum(x*x*pi[:,None],axis=0)
    l,pro,bits,c,g=projected(sites,q,eps,r)
    cu=expect(l-np.diag(c[:,i]),pro,np.ones(len(l)),times)
    cw=expect(l-np.diag(g[:,i]),pro,np.ones(len(l)),times)
    bulk=(4*q*np.exp(-p*times)+cw)/(1+4*q)
    # The active exterior makes finite boundary sites inequivalent. Average
    # their own Feynman--Kac terms with the correct squared coefficients.
    block=sum(weight*(4*q*np.exp(-p*times)+expect(l-np.diag(g[:,j]),pro,np.ones(len(l)),times))
              for j,weight in enumerate(normalize(coefficients**2)))/(1+4*q)
    err=close(corr,np.column_stack([cu,cw,bulk,block]))
    if eps==0 and r==3:close(cu,cw)
    # Lost targets counted with the *physical* tick on the full sign space.
    # A deterministic channel of the extra downstream probe sees exactly U_i/2.
    idx=np.arange(len(U))
    par=activity(U,controls(sites))
    allow=eps+(1-eps)*par[:,i,:r].mean(1)
    flag=(1-U[:,i])*q/2
    raw=0
    for move,prob in [(1,allow),(3,1-allow)]:
        col=idx^(move<<(3*i))
        delta=moments[:,col,0]-moments[:,:,0]
        if move==3:close(delta,0.)
        assert np.min(delta[:,U[:,i]==0])>=-2.e-13
        raw=raw+np.sum(delta*(pi*prob*flag),axis=1)/q
    derivative=np.einsum('ta,a,a->t',moments[:,:,0],L@x[:,0],pi)/(p*q)
    err=max(err,close(raw,-p*derivative/2))
    return err

def check_integrals():
    # A finite 2x2x2 cube, including all three active predecessor channels.
    sites=list(product(range(2),repeat=3))
    idx=np.arange(256);times=np.array([0.,.05,1,8,100])
    for q in [.025,.17]:
        for r in [1,2,3]:
            p=1-q
            L,pi,U,c,g=projected(sites,q,0.,r)
            u=U[:,-1]-q
            external=np.ones_like(pi)
            C=expect(L,pi,u,times)/(q*p)
            C1=expect(L-np.diag(c[:,-1]),pi,external,times)
            close(C,C1)
            # Weight a transition at the chosen site as an s-only flag if permitted.
            origin=pi*q/2*(1-U[:,-1])*c[:,-1]
            z=(origin[idx^128]-origin)/q
            # Direct first two unnormalized moments of the response.
            inverse=np.linalg.inv(-L+np.ones((256,1))*pi)
            y=inverse@u
            area=z@y
            mean=z@(inverse@y)/area
            T=expect(L,pi,u,times,True)/(q*p)
            Tw=expect(L-np.diag(g[:,-1]),pi,external,times,True)
            close(area,p/2)
            close(mean/T,1.)
            if r==3:close(mean/Tw,1.)
            print('cube q,r',q,r,'F0,area,mean,probe integral',z@u,area,mean,Tw)
if __name__=='__main__':
    local()
    line=[(k,0,0) for k in range(3)]
    branch=[(0,1,1),(1,0,1),(1,1,0),(1,1,1)]
    cases=[(layout,q,e,r) for layout,q,e,r in product([line,branch],[.035,.27],[0.,.02,1.],[1,2,3])]
    print('labeled sign configurations 512 and 4096, cases, maximal error',len(cases),
          max(test(*args) for args in cases))
    check_integrals()
    print('PASS')

