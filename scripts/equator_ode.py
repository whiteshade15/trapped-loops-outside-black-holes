"""Null data at the equator (closed ODE system, PROOF.md section 3), backwards from v=1.
Prints the two null second fundamental forms along the equator. Illustration only: the proof does not use it."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def bump(v):
    x=2*(v-0.25)/0.5*1.0
    x=(v-0.25)/0.24
    if abs(x)>=1: return 0.,0.
    f=np.exp(1-1/(1-x*x)); return f, f*(-2*x/(1-x*x)**2)/0.24
def run(M,R,d,lam):
    def rhs(v,y):
        ph,dp,a,kb,c=y; f,fp=bump(v); h=lam*f; hp=lam*fp
        k=2*dp/ph; K=np.exp(-h)/ph**2; dive=a*np.exp(-h)/ph**2
        return [dp,-hp**2/4*ph,-k*a-hp,-k*kb-2*K-2*dive,-k*c/2+kb*hp/4+dive]
    s=solve_ivp(rhs,[1,0],[R,d*(1-2*M/R),0,-2/(d*R),0],rtol=1e-10,atol=1e-14,max_step=2e-3)
    v=s.t; hp=np.array([lam*bump(t)[1] for t in v]); ph,dp,a,kb,c=s.y
    return v,dp/ph-hp/2,kb/2+c,2*dp[-1]/ph[-1],kb[-1],ph
for M,R in[(1,2),(1,3),(1,100)]:
    Ms=1e-3*M
    for d in[1e-2,1e-3,1e-4,1e-5]:
        lam=brentq(lambda l:run(M,R,d,l)[3]-2*d/R*(1-2*Ms/R),1e-9,d**.25)
        v,ch,cb,_,kb0,ph=run(M,R,d,lam); i=np.argmin(ch)
        tr=(ch<0)&(cb<0)
        print(f"M={M} R={R} delta={d:.0e} lambda/sqrt(d)={lam/d**.5:.3f} v*={v[i]:.3f} chi(e,e)/delta={ch[i]/d:.3g} delta*chib(e,e)={cb[i]*d:.4g} length/(2piR)={ph[i]*1/R:.5f} trapped fraction of v: {np.sum(np.abs(np.gradient(v))*tr):.3f}")
