"""Small exact-state and finite-dimensional checks for ELASTIC.md (NumPy)."""
import numpy as np
from itertools import product
from bulk_check import projected,close

def stiffness(L,m,kappa):
    # Build the compatibility residual in real space by a least-squares projection.
    n=L**3;I=np.eye(n)
    D=np.concatenate([np.roll(I.reshape(L,L,L,n),-1,axis=i).reshape(n,n)-I for i in range(3)])
    P=np.eye(3*n)-D@np.linalg.pinv(D)
    A=m*I+kappa*P[:n,:n]
    freq=[np.abs(np.exp(2j*np.pi*np.fft.fftfreq(L))-1)**2]*3
    x,y,z=np.meshgrid(*freq,indexing='ij')
    total=x+y+z
    multiplier=m+kappa*(1-np.divide(x,total,out=np.zeros_like(x),where=total>0))
    kernel=np.fft.ifftn(multiplier)
    close(kernel.imag,0.)
    err=close(A[0],kernel.real.ravel())
    print('compatibility grid',L,'symbol error',err,'range',np.linalg.eigvalsh(A)[[0,-1]])
    return A

def projectors(A):
    n=len(A)
    # Columns of the first-chaos basis for w are a Cholesky factor of the covariance.
    C=np.linalg.inv(A);U=np.linalg.cholesky(C).T
    allQ=[]
    for i in range(n):
        g=U@A[:,i]
        close(g@g,A[i,i])
        R=np.outer(g,g)/A[i,i]
        Q=np.eye(n)-R
        close(Q@Q,Q)
        test=U.copy();test[:,i]=U[:,i]-g/A[i,i]
        close(Q@U,test)
        allQ.append(Q)
    return U,np.array(allQ)
def sector(A,sites,q,eps,r,nu,k):
    n=len(sites)
    assert len(A)==n
    L,pi,bits,c,g=projected(sites,q,eps,r)
    h=np.sqrt(pi)
    G=-h[:,None]*L/h
    close(G,G.T)
    gap=np.linalg.eigvalsh(G)[1]
    m,M=np.linalg.eigvalsh(A)[[0,-1]]
    bound=m/(3*M)*q*min(nu,gap)
    U,Q=projectors(A)
    H=np.kron(G,np.eye(n**k))
    for i in range(n):
        V=Q[i]
        for j in range(1,k):V=np.kron(V,Q[i])
        R=np.eye(n**k)-V
        lower=np.kron(np.eye(n)-Q[i],np.eye(n**(k-1)))
        assert np.linalg.eigvalsh(R-lower)[0]>-1.e-12
        H+=nu*np.kron(np.diag(g[:,i]),R)
    lam=np.linalg.eigvalsh(H)[0]
    assert lam>=bound-1e-12
    if k==1:
        # Independent coefficient-space evolution for linear functions using
        # conditional regression rows instead of orthogonal chaos projectors.
        H2=np.kron(-L,np.eye(n))
        for j in range(n):
            V=np.zeros_like(A);V[:,j]=A[:,j]/A[j,j]
            H2+=nu*np.kron(np.diag(g[:,j]),V)
        B=np.kron(np.diag(h),U)
        close(B@H2,H@B)
        f=np.array([1.,-.5,2.])
        data=np.tile(f,len(pi))
        F=B@data
        direct=F@np.linalg.solve(H,F)/(F@F)
        tmp=np.linalg.solve(H2,data).reshape(-1,n)
        other=(pi@tmp@np.linalg.solve(A,f))/(f@np.linalg.solve(A,f))
        close(direct/other,1.)
        assert direct*lam<=1+1.e-12
    return float(lam/bound)

def main():
    for side in [2,3,4]:stiffness(side,.35,1.9)
    sites=[(i,0,0) for i in range(3)]
    A=np.array([[1.4,-.5,.17],[-.5,1.,-.4],[.17,-.4,1.3]])
    for k in [1,2,3]:
        ratios=[sector(A,sites,q,eps,r,nu,k) for q,eps,r,nu in
            product([.09,.27],[0.,.05,1.],[1,2,3],[.04,1.])]
        print('degree, cases, smallest ratio to lower bound',k,len(ratios),min(ratios))
    print('PASS')
if __name__=='__main__':main()
