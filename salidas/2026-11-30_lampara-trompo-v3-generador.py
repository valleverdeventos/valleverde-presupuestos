import numpy as np, trimesh
OUT='/home/user/valleverde-presupuestos/salidas/2026-11-30_lampara-trompo-1pieza-v3.stl'
A0,B0=173.0,107.5; AO,BO=65.0,40.0   # semiejes (mm); +2 mm de nervadura en la cintura = 350 x 219
HD,HC=105.0,15.0; P=1.3; RIB=2.0; PER=30.0; T=0.8; TN=3.5; BUL=3.0; CURL=1.0
NT,DZ=240,0.75
def prof(zs):
    z=np.abs(zs); t=np.clip(z/HD,0,1); dome=z<HD
    w=1-t**4; dw=-4*t**3/HD
    A=A0-(A0-AO)*t**P; B=B0-(B0-BO)*t**P
    dA=np.where(dome,-(A0-AO)*P*np.maximum(t,1e-9)**(P-1)/HD,0); dB=np.where(dome,-(B0-BO)*P*np.maximum(t,1e-9)**(P-1)/HD,0)
    u=np.pi*(z+PER/2)/PER; r=RIB*np.sin(u)**2*w*dome; dr=(RIB*np.sin(2*u)*np.pi/PER*w+RIB*np.sin(u)**2*dw)*dome
    sn=np.clip((z-HD)/HC,0,1); neck=z>HD
    bu=(BUL*np.sin(np.pi*sn)-CURL*sn**4)*neck; dbu=(BUL*np.pi*np.cos(np.pi*sn)-4*CURL*sn**3)/HC*neck
    return A+r+bu,B+r+bu,dA+dr+dbu,dB+dr+dbu
def espesor(zs):
    z=np.abs(zs); k=np.clip((z-(HD-5))/5,0,1); k=k*k*(3-2*k)
    return T+(TN-T)*k
z=np.arange(-HD-HC,HD+HC+1e-9,DZ); th=np.linspace(0,2*np.pi,NT,endpoint=False)
z1=z; A1,B1,_,_=prof(z1)
k=np.exp(-0.5*(np.arange(-8,9)*DZ/1.5)**2); k/=k.sum()
sm=lambda v: np.convolve(np.pad(v,8,mode='edge'),k,'valid')
A1,B1=sm(A1),sm(B1); dA1,dB1=np.gradient(A1,DZ),np.gradient(B1,DZ)
T1=espesor(z1)
Z,TH=np.meshgrid(z,th,indexing='ij')
A,B,dA,dB,Tz=[np.repeat(v[:,None],NT,1) for v in (A1,B1,dA1,dB1,T1)]
x,y=A*np.cos(TH),B*np.sin(TH); nx,ny=x/A**2,y/B**2; n=np.hypot(nx,ny); nx/=n; ny/=n
slope=dA*np.cos(TH)*nx+dB*np.sin(TH)*ny
dome=np.abs(Z)<HD-1
print('inclinacion max cuerpo', round(float(np.degrees(np.arctan(np.abs(slope[dome]).max()))),1),'cuello',round(float(np.degrees(np.arctan(np.abs(slope[~dome]).max()))),1))
th_=Tz  # espesor horizontal: 1 línea de 0,8 en el cuerpo
np.save('sec.npy',np.stack([x[:,0],Z[:,0],x[:,0]-nx[:,0]*th_[:,0]]))
O=np.stack([x,y,Z],-1); I=np.stack([x-nx*th_,y-ny*th_,Z],-1)
nz,nt=O.shape[:2]; V=np.concatenate([O.reshape(-1,3),I.reshape(-1,3)]); off=nz*nt
i=np.arange(nz-1)[:,None]; j=np.arange(nt)[None,:]
a=(i*nt+j).ravel(); b=(i*nt+(j+1)%nt).ravel(); c=((i+1)*nt+(j+1)%nt).ravel(); d=((i+1)*nt+j).ravel()
F=[np.c_[a,b,c],np.c_[a,c,d],np.c_[a+off,c+off,b+off],np.c_[a+off,d+off,c+off]]
for row,s in((0,-1),(nz-1,1)):
    a=row*nt+np.arange(nt); b=row*nt+(np.arange(nt)+1)%nt
    F+= [np.c_[a,b+off,b],np.c_[a,a+off,b+off]] if s<0 else [np.c_[a,b,b+off],np.c_[a,b+off,a+off]]
m=trimesh.Trimesh(V,np.vstack(F),process=False)
if m.volume<0: m.invert()
m.apply_translation((0,0,-m.bounds[0][2]))
print('cerrado',m.is_watertight,'medidas',np.round(m.extents,1),'volumen cm3',round(m.volume/1000,1))
m.export(OUT)
