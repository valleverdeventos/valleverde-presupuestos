import numpy as np, trimesh
OUT='/home/user/valleverde-presupuestos/salidas/'
A0,B0=174.0,109.0          # semiejes base (mm), +1 mm de nervadura = 350 x 220
AO,BO=65.0,40.0            # semiejes de la boca (130 x 80)
HD,HC=110.0,10.0; BAND=6.0           # altura cúpula, cuello recto
P=1.3; RIB=1.0; PER=12.0; T=0.8
NT,DZ=240,0.5
def g(t): return np.clip(t,0,1)**P
def dg(t): return P*np.clip(t,1e-9,1)**(P-1)
def shell(z0):
    z=np.clip(z0-BAND,0,None); t=z/(HD-BAND); HDe=HD-BAND
    A=A0-(A0-AO)*g(t); B=B0-(B0-BO)*g(t)
    dA=np.where(z<HDe,-(A0-AO)*dg(t)/HDe,0)*(z0>BAND); dB=np.where(z<HDe,-(B0-BO)*dg(t)/HDe,0)*(z0>BAND)
    r=RIB*np.sin(np.pi*z/PER)**2*(z<HDe); dr=RIB*np.pi/PER*np.sin(2*np.pi*z/PER)*(z<HDe)
    return A+r,B+r,dA+dr,dB+dr
def mitad():
    z=np.arange(0,HD+HC+1e-9,DZ); th=np.linspace(0,2*np.pi,NT,endpoint=False)
    Z,TH=np.meshgrid(z,th,indexing='ij')
    A,B,dA,dB=shell(Z)
    x,y=A*np.cos(TH),B*np.sin(TH)
    nx,ny=x/A**2,y/B**2; n=np.hypot(nx,ny); nx/=n; ny/=n
    slope=dA*np.cos(TH)*nx+dB*np.sin(TH)*ny
    th_=T*np.sqrt(1+slope**2)
    xi,yi=x-nx*th_,y-ny*th_
    return grid2mesh(np.stack([x,y,Z],-1),np.stack([xi,yi,Z],-1))
def grid2mesh(O,I):
    nz,nt=O.shape[:2]; V=np.concatenate([O.reshape(-1,3),I.reshape(-1,3)]); off=nz*nt
    idx=lambda i,j:i*nt+(j%nt); F=[]
    for i in range(nz-1):
        for j in range(nt):
            a,b,c,d=idx(i,j),idx(i,j+1),idx(i+1,j+1),idx(i+1,j)
            F+=[[a,b,c],[a,c,d],[a+off,c+off,b+off],[a+off,d+off,c+off]]
    for i,s in((0,-1),(nz-1,1)):
        for j in range(nt):
            a,b=idx(i,j),idx(i,j+1)
            if s<0: F+=[[a,b+off,b],[a,a+off,b+off]]
            else: F+=[[a,b,b+off],[a,b+off,a+off]]
    m=trimesh.Trimesh(V,np.array(F),process=True); m.fix_normals(); return m
def anillo():
    z=np.array([0,8.0]); th=np.linspace(0,2*np.pi,NT,endpoint=False)
    Z,TH=np.meshgrid(z,th,indexing='ij')
    ao,bo=A0-T-0.25,B0-T-0.25
    O=np.stack([ao*np.cos(TH),bo*np.sin(TH),Z],-1)
    I=np.stack([(ao-1.2)*np.cos(TH),(bo-1.2)*np.sin(TH),Z],-1)
    return grid2mesh(O,I)
for name,m in(('mitad-imprimir-x2',mitad()),('anillo-union',anillo())):
    print(name,m.is_watertight,np.round(m.extents,1),len(m.faces))
    m.export(OUT+'2026-11-30_lampara-'+name+'.stl')

import numpy as np
zz=np.arange(0,120,0.1); A,B,dA,dB=shell(zz)
print('angulo max', np.degrees(np.arctan(np.abs(dA).max())).round(1), 'A en z=0..6', A[0].round(2), A[60].round(2))
