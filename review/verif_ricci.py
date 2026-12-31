"""Independent check, part 1 (symbolic).
Build a 4-metric near the equator, to first order in u, with an arbitrary axisymmetric
diagonal sphere metric.  Compute Christoffel symbols, Ricci tensor and the loop's mean
curvature vector H directly.  Nothing is taken from PROOF.md's formulas until the
final comparison with (3),(4),(5),(9) and Lemma 1.
Signature -+++.  Coordinates (u,v,th,ph); d_u + d_v future; e3=d_u, e4=d_v at u=0."""
import sympy as sp, pickle, os
u,v,t,p=sp.symbols('u v t p',real=True)
F=lambda n: sp.Function(n)(v,t)
A,B,P,Q,b1,W=[F(n) for n in 'A B P Q b W'.split()]
X=[u,v,t,p]
g=sp.zeros(4)
gt=A+2*u*P; gp=B+2*u*Q; b=u*b1           # sphere metric + 2u chibar, shift b^theta
g[0,1]=g[1,0]=-2*(1+2*u*W)               # Omega^2 = 1+2 u omegabar
g[1,1]=gt*b**2; g[1,2]=g[2,1]=-gt*b; g[2,2]=gt; g[3,3]=gp
gi=g.inv().applyfunc(sp.simplify)
at0=lambda e: sp.simplify(e.subs(u,0).doit())
Gam=[[[sum(gi[a,d]*(sp.diff(g[d,m],X[n])+sp.diff(g[d,n],X[m])-sp.diff(g[m,n],X[d])) for d in range(4))/2
      for n in range(4)] for m in range(4)] for a in range(4)]
G0=[[[at0(Gam[a][m][n]) for n in range(4)] for m in range(4)] for a in range(4)]
def dG(a,m,n,k):
    return at0(sp.diff(Gam[a][m][n],u)) if k==0 else sp.diff(G0[a][m][n],X[k])
def Ric(m,n):
    r=0
    for a in range(4):
        r+=dG(a,m,n,a)-dG(a,m,a,n)
        for d in range(4): r+=G0[a][a][d]*G0[d][m][n]-G0[a][n][d]*G0[d][m][a]
    return sp.simplify(r)
R={k:Ric(*k) for k in [(1,1),(1,2),(2,2),(3,3)]}
g0=g.subs(u,0)
# connection coefficients straight from the definitions (KU, A.1.3)
low=lambda a,m,n: sum(g0[a,d]*G0[d][m][n] for d in range(4))
chi_t,chi_p=[sp.simplify(low(i,i,1)) for i in (2,3)]       # g(nabla_A e4,e_A)
cb_t,cb_p=[sp.simplify(low(i,i,0)) for i in (2,3)]
eta=sp.simplify(-sp.Rational(1,2)*low(1,0,2))              # -1/2 g(nabla_3 e_A,e4)
etabar=sp.simplify(-sp.Rational(1,2)*low(0,1,2))
print('chi_tt,chi_pp =',chi_t,',',chi_p,'  chibar =',cb_t,',',cb_p)
print('eta_th =',eta,'  etabar_th =',etabar)
print('omegabar occurs in R_vv,R_vth,R_AB:',[R[k].has(W) for k in R])
# mean curvature of the loop th=const symmetric point, by Christoffel symbols
Hvec=[sp.simplify(-G0[a][3][3]/B) for a in range(4)]       # -(nabla_e e); component along d_ph is 0
print('H^u,H^v,H^th,H^ph =',Hvec)
chi_ee=chi_p/B; cb_ee=cb_p/B
print('Lemma 1: H^u+chi/2 =',sp.simplify(Hvec[0]+chi_ee/2),' H^v+chibar/2 =',sp.simplify(Hvec[1]+cb_ee/2))
# compare with (3)-(5)
k=chi_t/A+chi_p/B; kb=cb_t/A+cb_p/B
s=(chi_t/A-chi_p/B)/2; sb=(cb_t/A-cb_p/B)/2       # chihat = s(th th - ph ph)
n=sp.Function('n')(v,t)
sol=sp.solve(eta-n,b1)[0]
rep=lambda e: sp.simplify(e.subs(b1,sol).doit())
# divergence of the traceless tensor s*diag(1,-1): lower theta component
divs=sp.diff(s,t)+s*sp.diff(B,t)/B
eq3=sp.diff(n,v)+k*n-divs+sp.diff(k,t)/2
sq=sp.sqrt(A*B); divn=sp.diff(sq*n/A,t)/sq
r=sp.sqrt(B); K=-sp.diff(sp.diff(r,t)/sp.sqrt(A),t)/(r*sp.sqrt(A))
n2=n**2/A
eq4=sp.diff(kb,v)+k*kb+2*K+2*divn-2*n2
# (5), orthonormal theta-theta component. D(chibar_hat)_tt = d_v(A sb)
nn=sp.diff(n,t)-sp.diff(A,t)/(2*A)*n              # nabla_t n_t
hatDn=2*nn/A-divn                                 # (nabla otimes-hat n)_tt / A
eq5=sp.diff(A*sb,v)/A-(2*s*sb+k*sb/2-kb*s/2-hatDn+n2)
Rv=rep(R[(1,2)]); T=rep(R[(2,2)]/A+R[(3,3)]/B); D=rep(R[(2,2)]/A-R[(3,3)]/B)
for nm,e,Rr in (('(3) vs R_vth',eq3,Rv),('(4) vs tr R_AB',eq4,T),('(5) vs tracefree R_AB',eq5,D)):
    ok=[c for c in (1,-1,2,-2,sp.Rational(1,2),-sp.Rational(1,2)) if sp.simplify(e-c*Rr)==0]
    print(nm,': equation = c*Ricci with c =',ok)
print('Raychaudhuri: R_vv+dk+k^2/2+2s^2 =',sp.simplify(R[(1,1)]+sp.diff(k,v)+k**2/2+2*s**2))
# ODEs obtained by solving Ricci=0, for part 2
sols={'n_v':sp.solve(Rv,sp.diff(n,v))[0]}
S=sp.solve([rep(R[(2,2)]),rep(R[(3,3)])],[sp.diff(P,v),sp.diff(Q,v)],dict=True)[0]
sols['P_v']=sp.simplify(S[sp.diff(P,v)]); sols['Q_v']=sp.simplify(S[sp.diff(Q,v)])
open('odes.txt','w').write('\n'.join(f'{a} = {sp.sstr(b)}' for a,b in sols.items()))
print(open('odes.txt').read())
