import numpy as np, trimesh
from manifold3d import Manifold, CrossSection
OUT='/home/user/valleverde-presupuestos/salidas/2026-11-30_globo-'
A,C,T=110.0,79.0,1.2          # radio, media altura, pared (mm)
ZC=66.2                       # corte de tapas
HOLE=42.0                     # agujero portalámpara
TG_H,TG_T,CL=2.0,0.8,0.15     # pestaña: alto, espesor, juego
G=0.5                         # profundidad ranura (ancho 1 mm)
SEG=256
ph=np.linspace(-np.pi/2,np.pi/2,801)
ro,zo=A*np.cos(ph),C*np.sin(ph)
nr,nz=np.cos(ph)/A,np.sin(ph)/C; n=np.hypot(nr,nz); nr/=n; nz/=n
ri,zi=ro-T*nr,zo-T*nz
def rev(pts): return Manifold.revolve(CrossSection([[(float(r),float(z)) for r,z in pts]]),SEG)
outer=rev([(0,-C)]+list(zip(ro[1:-1],zo[1:-1]))+[(0,C)])
inner=rev([(0,-C+T)]+list(zip(ri[1:-1],zi[1:-1]))+[(0,C-T)])
shell=outer-inner
def slab(z0,z1): return Manifold.cylinder(z1-z0,400,400,SEG).translate((0,0,z0))
def rin(z): return float(np.interp(z,zi,ri))
def rout(z): return float(np.interp(z,zo,ro))
def ranura(z):
    k=np.argmin(abs(zo-z)); P=np.array([rout(z),z]); N=np.array([nr[k],nz[k]]); Tn=np.array([-N[1],N[0]])
    pts=[P-G*N,P+2*N+2.5*Tn,P+2*N-2.5*Tn]
    d1,d2=pts[1]-pts[0],pts[2]-pts[0]
    if d1[0]*d2[1]-d1[1]*d2[0]<0: pts=[pts[0],pts[2],pts[1]]
    return rev(pts)
def pestana(z,hacia):            # hacia=-1 sobresale hacia abajo, +1 hacia arriba
    r=rin(z); z2=z+hacia*TG_H; z3=z-hacia*1.0
    a=rev(sorted_rect(r-CL-TG_T,r-CL,min(z2,z3),max(z2,z3)))
    b=rev(sorted_rect(r-CL-TG_T,r+0.8,min(z,z3),max(z,z3)))
    return (a+b)^outer
def sorted_rect(r0,r1,z0,z1): return [(r0,z0),(r1,z0),(r1,z1),(r0,z1)]
grooves=ranura(0)+ranura(ZC)+ranura(-ZC)
base=shell-grooves
sup=(base^slab(0,ZC))+pestana(0,-1)
inf=base^slab(-ZC,0)
tinf=(base^slab(-C-1,-ZC))+pestana(-ZC,+1)
tsup=((base^slab(ZC,C+1))+pestana(ZC,-1))-Manifold.cylinder(200,HOLE/2,HOLE/2,128).translate((0,0,0))
def save(m,name,flip,dz):
    mesh=m.to_mesh(); t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts,process=False)
    if flip: t.apply_transform(np.diag([1,1,-1,1]))
    t.apply_translation((0,0,-t.bounds[0][2]))
    print(name,t.is_watertight,round(t.volume),np.round(t.extents,1)); t.export(OUT+name+'.stl')
save(sup,'mitad-superior',False,0)
save(inf,'mitad-inferior',True,0)
save(tinf,'tapa-inferior',True,0)
save(tsup,'tapa-superior',False,0)
print('rin ecuador',round(rin(0),2),'rin corte',round(rin(ZC),2),'rout corte',round(rout(ZC),2))
for nm,m in [('tinf',tinf),('tsup',tsup)]:
    print(nm,m.status(),m.genus(),m.volume())
    mm=m.to_mesh(); t=trimesh.Trimesh(mm.vert_properties[:,:3],mm.tri_verts,process=False)
    from trimesh.grouping import group_rows
    e=t.edges_sorted; g=group_rows(e,require_count=1); print(' bordes abiertos',len(g))
