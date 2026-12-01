import trimesh, numpy as np
from manifold3d import Manifold, Mesh
IN='/home/user/valleverde-presupuestos/salidas/2026-11-30_lampara-trompo-1pieza-v3.stl'
OUT='/home/user/valleverde-presupuestos/salidas/2026-12-01_lampara-trompo-1pieza-final.stl'
TAPA,HOLE=3.0,40.5
t=trimesh.load(IN)
l=sorted([x[:,:2] for x in t.section(plane_origin=[0,0,0.2],plane_normal=[0,0,1]).discrete],key=lambda l:-np.ptp(l[:,0]))
ai,bi=np.ptp(l[1][:,0])/2,np.ptp(l[1][:,1])/2
print('boca interior',round(ai*2,1),'x',round(bi*2,1),'mm')
lamp=Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
plato=Manifold.cylinder(TAPA,1,1,256).scale((ai+1.0,bi+1.0,1))
agujero=Manifold.cylinder(TAPA*3,HOLE/2,HOLE/2,128).translate((0,0,-TAPA))
r=(lamp+plato)-agujero
m=r.to_mesh(); o=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
print('cerrado',o.is_watertight,'medidas',np.round(o.extents,1),'volumen cm3',round(o.volume/1000,1))
o.export(OUT)
