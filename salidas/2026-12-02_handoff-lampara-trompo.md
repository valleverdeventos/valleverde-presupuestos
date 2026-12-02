# 🟠 HANDOFF: Lámpara trompo impresa en 3D + capuchón para caño de 20 mm


Referencias: 🟢 terminado · 🟠 pendiente
## 🟢 1. Qué estamos haciendo
Diseño de una lámpara colgante para imprimir en 3D. Está inspirada en un farol de papel de arroz con forma de plato, del estilo Akari de Isamu Noguchi. La lámpara ya está **impresa y funciona**, y el portalámpara entró perfecto.

**Tarea pendiente:** diseñar un **capuchón** que fije la lámpara a un **caño rígido negro de 20 mm** (caño de instalación externa), para que la lámpara no gire con las corrientes de aire. La lámpara es ovalada y cuando gira se nota.

## 🟢 2. Cómo trabajar con el usuario (obligatorio)
- Escribir en castellano y tratarlo de vos. Usa voseo argentino.
- Respuestas cortas, directas y con estructura: tablas, listas y pasos.
- Decir lo importante primero. Cerrar con un próximo paso concreto.
- **Antes de cada STL, mandar un render o imagen** para que apruebe la forma.
- **Entregar cada archivo (STL o imagen) como adjunto descargable en el chat**, para que lo baje directo a Descargas. No mandarlo a buscar carpetas.
- No sabe usar Python ni la consola: el código lo corre Claude, nunca él.
- No tomar decisiones de diseño por cuenta propia. Si hay que desviarse de lo acordado, preguntar antes.
- No inventar medidas. Si falta un dato, pedirlo.
- Le preocupa el consumo de tokens: no iterar de más.
- Nombres de archivo: AAAA-MM-DD_nombre-descriptivo.extensión

## 🟢 3. Impresora y material
- **Creality Ender 3 Pro modificada.** Volumen útil: **X 380 mm, Y 220 mm, Z 250 mm**.
- **Boquilla de 0,6 mm.**
- **Material: PETG** blanco translúcido u opal. No usar PETG natural o transparente, porque deja ver el foco.
- Hotend original con tubo de teflón: no pasar de 240 °C.
- Sin soportes siempre que se pueda. Inclinación máxima usada: **55°** desde la vertical.

## 🟢 4. La lámpara impresa (estado actual, aprobado)
**Archivo:** `2026-12-01_lampara-trompo-1pieza-final.stl`

| Dato | Valor |
|---|---|
| Medidas totales | 349 x 219 x 240 mm (35 x 22 x 24 cm) |
| Forma | "Trompo" ovalado: se angosta desde la cintura hacia las 2 bocas |
| Nervaduras | Onda horizontal cada 30 mm, 2 mm de relieve |
| Pared del cuerpo | 0,8 mm horizontal (1 línea de 0,8) |
| Cuellos (bocas) | 15 mm de alto, bombeados 3 mm hacia afuera, el borde se cierra 1 mm hacia adentro, **3,5 mm de espesor** |
| Boca abierta (abajo al colgar) | Óvalo de 130 x 80 mm por fuera, 122 x 72 mm por dentro |
| Boca con tapa (arriba al colgar) | Óvalo de 130 x 80 mm por fuera, cerrado con **tapa plana de 3 mm** |
| Agujero del portalámpara | **Ø 40,5 mm**, centrado en la tapa |
| Inclinación máxima | 54° en el cuerpo, 36° en el cuello |
| Peso aproximado | 200 g de PETG |

**Orientación:**
- **Al imprimir:** parada, con la tapa apoyada en la cama.
- **Al colgar:** dada vuelta. La tapa con el portalámpara va arriba y la boca abierta abajo.

**Espacio sobre la tapa (lado de afuera, donde va el capuchón):**
- Óvalo de 130 x 80 mm en el plano de la tapa.
- El cuello se bombea hasta 135,5 x 85,5 mm a 8 mm de altura y vuelve a 132 x 82 mm a 15 mm.

**Espacio dentro del cuello (lado de adentro):** como mínimo 126,6 x 76,6 mm.

## 🟢 5. Configuración del slicer que funcionó (PETG, boquilla 0,6)
| Parámetro | Valor |
|---|---|
| Modo jarrón | Desactivado |
| Ancho de línea | 0,8 mm |
| Paredes | 5 líneas |
| Relleno | 0% |
| Capas de fondo | 10 (la tapa de 3 mm, maciza) |
| Capas de tapa | 0 |
| Altura de capa | 0,3 mm |
| Velocidad de pared | 40 mm/s |
| Boquilla / cama | 240 °C / 75 °C |
| Ventilador | 40%, y 60% cerca de las bocas |
| Costura | Alineada hacia atrás |
| Soportes | No |

## 🟢 6. Portalámpara (comprado y probado)
- E27 de plástico, **rosca exterior de 40,0 mm** (medida real: 39,999 mm).
- Trae **2 aros**, de unos 50 mm de diámetro exterior. Uno va arriba de la tapa y otro abajo, y la tapa queda apretada entre los dos.
- Cuerpo de unos 40 mm de diámetro y 60 mm de alto.
- Referencia: https://articulo.mercadolibre.com.ar/MLA-869476147-portalampara-plastico-e27-con-rosca-exterior-_JM

## 🟠 7. TAREA PENDIENTE: el capuchón
### Problema
Si la lámpara cuelga solo del cable, gira con el aire. El usuario la quiere colgar de un **caño rígido negro de 20 mm** con el cable por dentro.

### Pieza propuesta (el usuario está de acuerdo con la idea, falta definir medidas)
```
         │ │   ← caño negro de 20 mm (cable por dentro)
        ┌┴─┴┐  ← cuello del capuchón: el caño entra unos 25 mm
       ╱     ╲
      ╱ porta-╲  ← capuchón medio óvalo, tapa el portalámpara
     │ lámpara │
 ════╧══╤═╤══╧════ ← tapa de la lámpara (3 mm)
   ●    └─┘    ●   ← 2 tornillos con tuerca, uno a cada lado
```
- **Forma:** medio óvalo. La base es un óvalo de 130 x 80 mm, igual a la boca de la lámpara, que se cierra hacia arriba hasta un cuello cilíndrico. Tiene que seguir la línea de la lámpara.
- **Cuello para el caño:** el caño entra dentro de la pieza. Diámetro interior = diámetro exterior del caño + 0,3 mm. Profundidad de unos 25 mm y pared de unos 3 mm.
- **Fijación del caño:** epoxi, o tornillo prisionero lateral M4 con tuerca embutida. Así el caño no gira dentro del cuello.
- **Antigiro con la lámpara:** 2 tornillos M4 sobre el eje largo del óvalo. Atraviesan la base del capuchón y la tapa de la lámpara, con las tuercas por dentro. Se ponen metiendo la mano por la boca abierta. La lámpara ya impresa se perfora en 2 puntos, usando el capuchón como plantilla.
  - Atención: los tornillos tienen que quedar fuera de los aros del portalámpara (50 mm de diámetro, centrados) y dentro del óvalo útil de la tapa (122 x 72 mm por dentro). Una ubicación posible es a ±45 mm del centro sobre el eje largo. Confirmarla con el usuario.
- **Base del capuchón:** con una abertura central lo bastante grande para que pase el aro de arriba del portalámpara (más de 50 mm), o hueca, apoyada sobre la tapa alrededor del portalámpara.
- **Peso:** de la lámpara a los tornillos, al capuchón, al caño y al techo. El cable no carga.
- **Impresión:** base apoyada en la cama, sin soportes, inclinación de 55° como máximo, PETG negro o blanco (preguntar el color).

### Datos que faltan (pedirlos antes de diseñar)
1. **Diámetro exterior real del caño**, medido con calibre. Puede ser 19,8 o 20,2 mm.
2. **Cuánto sobresale el portalámpara por encima de la tapa**, con el aro de arriba puesto y el cable conectado. Define el alto interior del capuchón.
3. **¿Le sirven los 2 tornillos M4 con tuerca?** La otra opción es pegar con epoxi, pero no se desarma.
4. **Color del capuchón**: negro, como el caño, o blanco, como la lámpara.

### 🟠 Después del capuchón
- **Pieza de techo (florón):** el caño también tiene que quedar fijo arriba, sin girar. Hace falta una pieza con el mismo cuello para el caño y agujeros para atornillar al techo.

### Pasos sugeridos para el nuevo chat
1. Pedir los 4 datos que faltan.
2. Mandar un render del capuchón montado sobre la lámpara, con medidas.
3. Con la aprobación, generar el STL y comprobar que esté cerrado y sin errores.
4. Entregar el STL como adjunto y la configuración del slicer.
5. Ofrecer la pieza de techo.

## 🟢 8. Archivos y repositorio
- Repositorio GitHub `valleverdeventos/valleverde-presupuestos`, rama `claude/busy-wright-q7ywi4`, carpeta `salidas/`.
- STL final: `salidas/2026-12-01_lampara-trompo-1pieza-final.stl`
- Generadores: `salidas/2026-11-30_lampara-trompo-v3-generador.py` (cuerpo) y `salidas/2026-12-01_lampara-trompo-final-generador.py` (tapa + agujero).
- El código completo va abajo, por si el nuevo chat no tiene acceso al repositorio.

## 🟢 9. Código de la lámpara (Python: numpy, trimesh, manifold3d)
### 9.1 Cuerpo (genera la v3)
```python
import numpy as np, trimesh
OUT='lampara-trompo-v3.stl'
A0,B0=173.0,107.5; AO,BO=65.0,40.0   # semiejes en mm; +2 mm de nervadura en la cintura = 350 x 219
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
A1,B1,_,_=prof(z)
k=np.exp(-0.5*(np.arange(-8,9)*DZ/1.5)**2); k/=k.sum()
sm=lambda v: np.convolve(np.pad(v,8,mode='edge'),k,'valid')
A1,B1=sm(A1),sm(B1); dA1,dB1=np.gradient(A1,DZ),np.gradient(B1,DZ)
T1=espesor(z)
Z,TH=np.meshgrid(z,th,indexing='ij')
A,B,dA,dB,Tz=[np.repeat(v[:,None],NT,1) for v in (A1,B1,dA1,dB1,T1)]
x,y=A*np.cos(TH),B*np.sin(TH); nx,ny=x/A**2,y/B**2; n=np.hypot(nx,ny); nx/=n; ny/=n
th_=Tz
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
print('cerrado',m.is_watertight,'medidas',np.round(m.extents,1))
m.export(OUT)
```

### 9.2 Tapa con agujero (genera el STL final a partir de la v3)
```python
import trimesh, numpy as np
from manifold3d import Manifold, Mesh
IN='lampara-trompo-v3.stl'; OUT='lampara-trompo-final.stl'
TAPA,HOLE=3.0,40.5
t=trimesh.load(IN)
l=sorted([x[:,:2] for x in t.section(plane_origin=[0,0,0.2],plane_normal=[0,0,1]).discrete],key=lambda l:-np.ptp(l[:,0]))
ai,bi=np.ptp(l[1][:,0])/2,np.ptp(l[1][:,1])/2
lamp=Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
plato=Manifold.cylinder(TAPA,1,1,256).scale((ai+1.0,bi+1.0,1))
agujero=Manifold.cylinder(TAPA*3,HOLE/2,HOLE/2,128).translate((0,0,-TAPA))
r=(lamp+plato)-agujero
m=r.to_mesh(); o=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
print('cerrado',o.is_watertight,'medidas',np.round(o.extents,1))
o.export(OUT)
```
**Nota:** en estos scripts la tapa queda en z = 0, que es la posición de impresión.
