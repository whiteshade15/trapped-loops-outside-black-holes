"""Exact (rational) checks of the geometric identities used in PROOF.md. Run: python3 check_geometry.py (about 1 min)
1. sign convention: a contracting Kasner circle is future trapped with H = -(nabla_e e)^perp
2. for a random double-null metric, H of a loop in S equals -1/2 chi(e,e) e3 - 1/2 chibar(e,e) e4 - (geodesic curvature part)
3. on a cone with Omega=1, b=0: transport equations for eta, tr chibar, hat chibar hold modulo Ricci components
"""
import sympy as sp, random
random.seed(7)
R=sp.Rational
def christ(g,x):
    gi=g.inv(); n=len(x)
    return [[[sum(gi[a,d]*(g[d,b].diff(x[c])+g[d,c].diff(x[b])-g[b,c].diff(x[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
# 1. Kasner (-1/3,2/3,2/3), exact vacuum
t,X,Y,Z=sp.symbols('t x y z',positive=True); x=[t,X,Y,Z]
g=sp.diag(-1,t**R(-2,3),t**R(4,3),t**R(4,3)); G=christ(g,x)
def ricci(G,x):
    n=len(x)
    return sp.Matrix(n,n,lambda b,c:sum(G[a][b][c].diff(x[a])-G[a][b][a].diff(x[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n)))
assert sp.simplify(ricci(G,x))==sp.zeros(4)
Ht=sp.simplify(-G[0][1][1]/g[1,1]); assert Ht==1/(3*t)   # future timelike
print("1. Kasner contracting circle: H = (1/(3t)) d_t, future timelike, vacuum OK")
# 2-3. random metric, evaluated at p=(0,0,0,0) from its Taylor jet
u,v,p,q=c=sp.symbols('u v p q'); O={s:0 for s in c}
rr=lambda:R(random.randint(-5,5),random.randint(2,5))
def poly(k0,vs,deg=2):
    e=k0
    for i,a in enumerate(vs):
        e+=rr()*a
        for b in vs[i:]:
            e+=rr()*a*b
            if deg>2:
                for d in vs[vs.index(b):]: e+=rr()*a*b*d
    return e
A=poly(R(3,2),c); B=poly(R(1,5),c); C=poly(R(5,4),c)
Om2=1+u*poly(rr(),c,1) ; b1=u*poly(rr(),c); b2=u*poly(rr(),c)   # Omega=1, b=0 on u=0
gs=sp.Matrix([[A,B],[B,C]]); b=sp.Matrix([b1,b2])
g=sp.zeros(4); g[0,1]=g[1,0]=-2*Om2
bl=gs*b; g[1,1]=(b.T*gs*b)[0]
for i in range(2):
    g[1,2+i]=g[2+i,1]=-bl[i]
    for j in range(2): g[2+i,2+j]=gs[i,j]
at=lambda e:sp.nsimplify(e.subs(O)) if hasattr(e,'subs') else e
# metric 2-jet -> Christoffels and Ricci at the point, exactly
g0=g.subs(O); gi=g0.inv()
d1=[[[at(g[a,b_].diff(s)) for s in c] for b_ in range(4)] for a in range(4)]
d2=[[[[at(g[a,b_].diff(s,w)) for w in c] for s in c] for b_ in range(4)] for a in range(4)]
Gl=lambda d,b_,s:(d1[d][b_][s]+d1[d][s][b_]-d1[b_][s][d])/2
Gam=[[[sum(gi[a,d]*Gl(d,b_,s) for d in range(4)) for s in range(4)] for b_ in range(4)] for a in range(4)]
dgi=[-gi*sp.Matrix(4,4,lambda a,b_:d1[a][b_][w])*gi for w in range(4)]
def dG(a,b_,s,w): return sum(dgi[w][a,d]*Gl(d,b_,s)+gi[a,d]*(d2[d][b_][s][w]+d2[d][s][b_][w]-d2[b_][s][d][w])/2 for d in range(4))
Ric=sp.Matrix(4,4,lambda b_,s:sum(dG(a,b_,s,a)-dG(a,b_,a,s)+sum(Gam[a][a][d]*Gam[d][b_][s]-Gam[a][s][d]*Gam[d][b_][a] for d in range(4)) for a in range(4)))
# chi, chibar as fields on u=0 : e4=L=d_v, e3=Lbar=d_u (g(e3,e4)=-2)
# chibar_AB = 1/2 d_u g_AB; chi = 1/2 d_v g_AB on u=0 (b=0 there); eta from b
chi=(gs.diff(v)/2).subs(u,0); chb=(gs.diff(u)/2).subs(u,0); h=gs.subs(u,0); hi=h.inv()
# 2. loop q->(0,0,k q^2/2,q): acceleration by Christoffels vs formula
k=R(3,7); acc=[Gam[a][3][3]+(k if a==2 else 0) for a in range(4)]
N=sp.sqrt(at(h[1,1])); n2=at(h[1,1])
perp=lambda V:sp.Matrix(V)-sp.Matrix([0,0,0,1])*((sp.Matrix(V).T*g0*sp.Matrix([0,0,0,1]))[0]/n2)
H=-perp(acc)/n2
assert sp.simplify(H[0]+at(chi[1,1])/n2/2)==0 and sp.simplify(H[1]+at(chb[1,1])/n2/2)==0
print("2. normal part of H = -chi(e,e)/2 e3 - chibar(e,e)/2 e4 : OK")
# 3. transport equations
coord=[p,q]
Gs=[[[sum(hi[a,d]*(h[d,b_].diff(coord[s])+h[d,s].diff(coord[b_])-h[b_,s].diff(coord[d])) for d in range(2))/2 for s in range(2)] for b_ in range(2)] for a in range(2)]
tr=lambda T:(hi*T).trace()
kap=tr(chi); kab=tr(chb); hat=lambda T:T-h*tr(T)/2
chh=hat(chi); chbh=hat(chb)
# eta_A = -1/2 g(nabla_3 e_A, e4)   (Omega=1 on the cone, so etabar=-eta up to nabla log Omega=0)
def eta_field():
    # g(nabla_{e3}e_A,e4)=Gamma_{v,uA} ; as a function on u=0
    out=[]
    for i in range(2):
        A_=2+i
        out.append(-(((g[1,0].diff(c[A_])+g[1,A_].diff(u)-g[0,A_].diff(v))/2).subs(u,0))/2)
    return sp.Matrix(out)
eta=eta_field()
D=lambda T,i:T.diff(coord[i])
def nab1(w,i,j): return w[j].diff(coord[i])-sum(Gs[s][i][j]*w[s] for s in range(2))
def nab2(T,i,j,k_): return T[j,k_].diff(coord[i])-sum(Gs[s][i][j]*T[s,k_]+Gs[s][i][k_]*T[j,s] for s in range(2))
divc=[sum(hi[i,j]*nab2(chh,i,j,k_) for i in range(2) for j in range(2)) for k_ in range(2)]
for A_ in range(2):
    res=at(eta[A_].diff(v)+kap*eta[A_]-divc[A_]+kap.diff(coord[A_])/2)
    assert res==-Ric[1,2+A_]
print("3. d_v eta = -kappa eta + div chi^ - grad kappa/2          (mod Ric_vA) : OK")
Gaus=sp.Matrix(2,2,lambda b_,s:sum(Gs[a][b_][s].diff(coord[a])-Gs[a][b_][a].diff(coord[s])+sum(Gs[a][a][d]*Gs[d][b_][s]-Gs[a][s][d]*Gs[d][b_][a] for d in range(2)) for a in range(2)))
K=tr(Gaus)/2
dive=sum(hi[i,j]*nab1(eta,i,j) for i in range(2) for j in range(2)); n_e=(eta.T*hi*eta)[0]
RicS=Ric[2:,2:]; h0=h.subs(O); h0i=h0.inv(); trR=(h0i*RicS).trace()
res=at(kab.diff(v)+kap*kab+2*K+2*dive-2*n_e)
assert sp.simplify(res-trR)==0
print("   d_v kb = -kappa kb - 2K - 2 div eta + 2|eta|^2           (mod tr Ric_S) : OK")
otimes=sp.Matrix(2,2,lambda i,j:nab1(eta,i,j)+nab1(eta,j,i))-h*dive
etet=2*eta*eta.T-h*n_e
inner=(hi*chh*hi*chbh).trace()
rhs=inner*h+kap*chbh/2-kab*chh/2-otimes+etet
assert sp.simplify((chbh.diff(v)-rhs).subs(O)-(RicS-h0*trR/2))==sp.zeros(2)
print("   d_v chib^ = (chi^,chib^)g + kappa chib^/2 - kb chi^/2 - Dxeta + etaxeta (mod Ric_S^) : OK")
