"""Second pass: on the equator, is e_phi parallel along e4=d_v, and what is the sign of
R_abcd N^a N^c P^bd (Dotti (5), convention R_ac = g^{bd} R_abcd) in terms of x = chi(e_phi,e_phi)?
General shift b=(b1,b2)*u, so eta_phi is not assumed to vanish at the start."""
import sympy as sp
u,v,t,p=X=sp.symbols('u v t p',real=True)
A,B,P,Q,b1,b2,W=[sp.Function(n)(v,t) for n in ('A','B','P','Q','b1','b2','W')]
gt,gp,c1,c2=A+2*u*P,B+2*u*Q,u*b1,u*b2
g=sp.Matrix([[0,-2*(1+2*u*W),0,0],[-2*(1+2*u*W),gt*c1**2+gp*c2**2,-gt*c1,-gp*c2],[0,-gt*c1,gt,0],[0,-gp*c2,0,gp]])
gi=g.inv(); r4=range(4)
G=[[[sum(gi[a,d]*(g[d,m].diff(X[n])+g[d,n].diff(X[m])-g[m,n].diff(X[d])) for d in r4)/2 for n in r4] for m in r4] for a in r4]
z=lambda e: sp.simplify(e.subs(u,0).doit())
G0=[[[z(G[a][m][n]) for n in r4] for m in r4] for a in r4]
print('nabla_v d_v      =',[G0[a][1][1] for a in r4])
e=1/sp.sqrt(B)
print('nabla_v e_phi    =',[sp.simplify(e*G0[a][1][3]+(sp.diff(e,v) if a==3 else 0)) for a in r4])
print('eta_phi          =',sp.simplify(-sum(g.subs(u,0)[1,d]*G0[d][0][3] for d in r4)/2))
# Riemann R^a_{b c d} = d_c G^a_{bd} - ..., Ricci R_bd = R^a_{b a d}
def Riem(a,b,c,d):
    dd=lambda f,k: sp.diff(z(f),X[k]) if k else z(sp.diff(f,u))
    return dd(G[a][b][d],c)-dd(G[a][b][c],d)+sum(G0[a][c][k]*G0[k][b][d]-G0[a][d][k]*G0[k][b][c] for k in r4)
g0=g.subs(u,0)
low=sp.simplify(sum(g0[1,a]*Riem(a,3,1,3) for a in r4))         # R_{v phi v phi}
ric=sp.simplify(sum(Riem(a,1,a,1) for a in r4))
low2=sp.simplify(sum(g0[1,a]*Riem(a,2,1,2) for a in r4))
print('R_ac N N - g^{bd}R_abcd N N =',sp.simplify(ric-low/B-low2/A),'(convention of Dotti (6))')
x=sp.diff(B,v)/(2*B)
print('Dotti (5) + dx/dv + x^2 =',sp.simplify(low/B+sp.diff(x,v)+x**2))
