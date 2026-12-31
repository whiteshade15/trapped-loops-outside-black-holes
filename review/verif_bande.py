"""Independent check, part 2 (numerical).
In the strip |theta-pi/2|<pi/8 the data depend on (v,theta) only and the equations are
ODEs in v with tangential derivatives, so they close on the strip.  Integrate the ODEs
obtained in part 1 from Ricci=0 (odes.txt) backwards from v=1, theta by Chebyshev
collocation, then evaluate Lemma 1's two coefficients on the equator."""
import numpy as np, re
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
txt=dict(l.split(' = ',1) for l in open('odes.txt').read().splitlines())
def conv(s):
    s=s.replace('(v, t)','')
    s=re.sub(r'Derivative\((\w), t, v\)',r'\1tv',s); s=re.sub(r'Derivative\((\w), \(t, 2\)\)',r'\1tt',s)
    return compile(re.sub(r'Derivative\((\w), (\w)\)',r'\1\2',s),'o','eval')
code={k:conv(s) for k,s in txt.items()}
N=16; h=0.35
x=np.cos(np.pi*np.arange(N+1)/N); c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1)
dX=x[:,None]-x[None,:]; Dm=np.outer(c,1/c)/(dX+np.eye(N+1)); Dm-=np.diag(Dm.sum(1)); Dm/=h
th=np.pi/2+h*x; m=N//2
def bump(v):          # a different profile from the scripts/ folder: exp(-1/(1-y^2)), y=4v-1
    y=4*v-1
    if abs(y)>=1-1e-9: return 0.,0.,0.
    q=1-y*y; f=np.exp(-1/q); f1=f*(-2*y/q**2); f2=f*((2*y/q**2)**2-2/q**2-8*y*y/q**3)
    return f,4*f1,16*f2
J=quad(lambda v:bump(v)[1]**2,0,.5,limit=200)[0]
def run(M,R,Ms,d,out=False):
    def e(v,l,psi): return l*l/4*bump(v if v<.5 else v-.5)[1]**2     # both pulses: value at any generator
    def kap0(l,which):                  # Raychaudhuri; which=0: equator (first pulse only)
        f=lambda v,k:[-2*(l*l/4*bump(v if which==0 else v-.5)[1]**2)-k[0]**2/2]
        return solve_ivp(f,(1,0),[d*2/R*(1-2*M/R)],rtol=1e-11,atol=1e-16,max_step=.01).y[0,-1]
    tgt=d*2/R*(1-2*Ms/R)
    l=brentq(lambda l:kap0(l,0)-tgt,0,d**.25,xtol=1e-14)
    dk=kap0(l,1)-kap0(l,0)              # generator hit by the second pulse only (poles)
    s2=np.sin(th)**2
    def rhs(v,y):
        Ph,Pd=y[0],y[1]; n,P,Q=y[2:].reshape(3,-1)
        f,f1,_=bump(v); a=l*f
        A=np.full(N+1,Ph**2*np.exp(a)); B=Ph**2*np.exp(-a)*s2
        Av=A*(2*Pd/Ph+l*f1); Bv=B*(2*Pd/Ph-l*f1)
        E=dict(n=n,P=P,Q=Q,A=A,B=B,Av=Av,Bv=Bv,At=0*A,Bt=Dm@B,Btt=Dm@(Dm@B),Btv=Dm@Bv,nt=Dm@n)
        return np.r_[Pd,-l*l/4*f1**2*Ph,eval(code['n_v'],E),eval(code['P_v'],E),eval(code['Q_v'],E)]
    y0=np.r_[R,d*(1-2*M/R),np.zeros(N+1),np.full(N+1,-R/d),-R/d*s2]
    s=solve_ivp(rhs,(1,0),y0,method='LSODA',rtol=1e-9,atol=1e-13*max(1,1/d),dense_output=True,max_step=.01)
    vs=np.linspace(0,1,2001); r=[]
    for v in vs:
        y=s.sol(v); f,f1,_=bump(v); B=y[0]**2*np.exp(-l*f); Av=y[0]**2*np.exp(l*f)
        n,P,Q=y[2:].reshape(3,-1)
        r.append((y[1]/y[0]-l*f1/2, Q[m]/B, 2*np.pi*np.sqrt(B), abs(n).max(),
                  abs(P[m]/Av+Q[m]/B+2/(d*R)), abs(P[m]/Av-Q[m]/B)/2, y[1]/y[0]*2))
    return l,dk,vs,np.array(r)
print('J =',J)
print(' M   R      delta | lam/sqrt(d) | v*     chi/sqrt(d)  d*chibar | len/2piR | max over v: eta/sqrt(d) |kb+2/dR|  sqrt(d)|cbhat| trchi/d | dk0/d^2')
for M,R in ((1,2),(1,3),(1,20),(1,200)):
    for d in (1e-2,1e-3,1e-4,1e-6):
        l,dk,vs,r=run(M,R,0.01,d); i=r[:,0].argmin()
        print(f'{M:2} {R:4} {d:9.0e} | {l/d**.5:9.4f} | {vs[i]:.3f} {r[i,0]/d**.5:10.4f} {r[i,1]*d:10.5f} | {r[i,2]/2/np.pi/R:.5f} |'
              f' {r[:,3].max()/d**.5:9.3f} {r[:,4].max():9.3f} {r[:,5].max()*d**.5:9.4f} {r[:,6].max()/d:8.4f} | {dk/d/d:.3f}'
              + ('  TRAPPED' if r[i,0]<0 and r[i,1]<0 else '  no'))
