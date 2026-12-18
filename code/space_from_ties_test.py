import numpy as np
from scipy.linalg import fractional_matrix_power as fmp
from scipy.sparse.csgraph import shortest_path
r=np.random.default_rng(7);n=6;N=n*n
xy=np.array([(i%n,i//n) for i in range(N)],float)
L=np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if abs(xy[i]-xy[j]).sum()==1:L[i,j]=-1;L[i,i]+=1
def ent(X,P):
    v=np.sqrt(np.abs(np.linalg.eigvals(X@P)));v=np.maximum(v.real,.5+1e-12)
    return sum((a+.5)*np.log(a+.5)-(a-.5)*np.log(a-.5) for a in v)
perm=r.permutation(N)
def ties(K):
    X=.5*fmp(K,-.5).real;P=.5*fmp(K,.5).real
    S=[ent(X[[i]][:,[i]],P[[i]][:,[i]]) for i in range(N)]
    I=np.zeros((N,N))
    for i in range(N):
        for j in range(i):
            q=[i,j];I[i,j]=I[j,i]=S[i]+S[j]-ent(X[np.ix_(q,q)],P[np.ix_(q,q)])
    return I[np.ix_(perm,perm)]          # labels shuffled: positions hidden
def rebuild(I):
    M=I+np.eye(N)*I.max(); d=-np.log(np.maximum(M,1e-15)/I.max()); np.fill_diagonal(d,0)
    J=np.eye(N)-1/N; w,V=np.linalg.eigh(-.5*J@(d**2)@J); w,V=w[::-1],V[:,::-1]
    return V[:,:2]*np.sqrt(np.maximum(w[:2],0)),w
def score(Y):
    T=xy[perm]-xy.mean(0);Y=Y-Y.mean(0);U,s,Vt=np.linalg.svd(Y.T@T);k=s.sum()/(Y**2).sum();Z=k*Y@U@Vt
    return Z+xy.mean(0),np.sqrt(((Z-T)**2).sum(1).mean()),1-((Z-T)**2).sum()/(T**2).sum()
for m in(.1,.3,.5,1.):
    I=ties(L+m*m*np.eye(N));Y,w=rebuild(I);Z,e,R=score(Y)
    near=np.mean([abs(xy[perm[i]]-xy[perm[np.argmax(I[i])]]).sum()==1 for i in range(N)])
    print(m,'rms',round(e,3),'R2',round(R,3),'strongest tie is a neighbour',near,'eig',np.round(w[:4],1))
# control: random ties
A=r.random((N,N));A=(A+A.T)/2;np.fill_diagonal(A,0);print('random ties R2',round(score(rebuild(A)[0])[2],3))
# still whole -> turning arrow (Page-Wootters), periodic clock
D=64;E=1;t=np.arange(D)*2*np.pi/D
psi=np.array([[1,np.exp(-1j*E*a)] for a in t])/np.sqrt(2*D)
F=np.exp(2j*np.pi*np.outer(np.arange(D),np.arange(D))/D)/np.sqrt(D);k=np.fft.fftfreq(D,1/D)
HC=F@np.diag(k)@F.conj().T;Hs=np.diag([0,E])
print('|H Psi|',abs(HC@psi+psi@Hs).max(), 'arrow angle at clock 0,16,32:',np.round(np.degrees(np.angle(psi[[0,16,32],1]/psi[[0,16,32],0])),1))
