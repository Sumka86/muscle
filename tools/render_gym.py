import numpy as np, math
from numba import njit, prange
from PIL import Image
from pathlib import Path
O=[]
def B(p,s,c,m=0):O.append([0,*p,*s,*c,m])
def E(p,s,c,m=0):O.append([1,*p,*s,*c,m])
steel=(.28,.33,.39); black=(.065,.08,.105); silver=(.62,.68,.75); light=(1,.72,.43); wall=(.37,.40,.46)
B((0,-.10,-2),(9,.1,12),(.32,.35,.39),2); B((0,2.5,-6.2),(8,2.5,.12),wall);B((5.6,2.5,-2.5),(.12,2.5,5),(.27,.32,.40));B((0,4.9,-2),(8,.12,12),(.17,.20,.27))
for z in [-5.6,-3.2,-.8,1.6,4]:
 B((0,4.7,z),(6,.12,.12),(.13,.16,.22));B((0,4.48,z+.17),(2.65,.035,.045),light,3)
 B((3.9,4.48,z+.17),(.75,.026,.042),(.38,.68,1),3)
for x in [-4.6,-1.8,1.8,4.6]:B((x,4.66,-1.5),(.095,.12,8),(.20,.24,.31))
for z in [-5,-2.8,-.6,1.6,3.8]:
 B((-5.6,2.48,z),(.08,2.12,1.06),(.70,.84,1),4)
 for y in [.38,2.47,4.6]:B((-5.48,y,z),(.075,.055,1.10),steel)
 for zz in [z-1.08,z+1.08]:B((-5.48,2.5,zz),(.08,2.14,.055),steel)
B((-5.48,.16,-.3),(.14,.17,6.7),wall)
for x in [-4.4,-.05,4.4]:B((x,2.5,-5.98),(.11,2.5,.18),(.25,.29,.35))
for x in [1.12,2.42,3.72]:B((x,1.78,-5.91),(.62,1.34,.035),(.44,.55,.68),5)
for y in [.42,3.16]:B((2.42,y,-5.83),(1.98,.025,.045),light,3)
for x in [.44,4.4]:B((x,1.8,-5.83),(.025,1.39,.045),light,3)
for x in [-4.35,-1.96]:B((x,.65,-1.65),(.075,.65,.43),steel)
for y in [.28,.75,1.22]:
 B((-3.15,y,-1.65),(1.36,.055,.35),steel)
 for i in range(6):
  x=-4.25+i*.44; rr=.13+i*.008; B((x,y+.13,-1.63),(.09,.035,.035),silver,1)
  for d in [-1,1]:E((x+d*.105,y+.15,-1.63),(.078,rr,rr),black,1)
B((-2.75,.36,-3.65),(.075,.36,.75),steel);B((-2.75,.12,-3.65),(.46,.055,.09),steel);B((-2.75,.56,-3.50),(.33,.105,.68),black,1);B((-2.75,.78,-4.17),(.33,.27,.16),black,1)
for x in [-3.75,-1.85]:
 for z in [-5.4,-4.9]:B((x,1.58,z),(.065,1.58,.065),steel,1)
 B((x,3.16,-5.15),(.09,.08,.31),steel)
B((-2.8,3.16,-5.15),(1,.08,.095),steel)
for y in np.arange(.25,1.33,.105):B((-3.35,y,-5.25),(.24,.035,.18),black)
B((-3.35,1.86,-5.25),(.022,.65,.022),silver,1)
for x in [1.95,4.0]:
 for z in [-3.95,-2.9]:
  B((x,1.65,z),(.085,1.65,.085),steel,1)
  for y in np.arange(.45,3.1,.30):B((x,y,z+.091),(.027,.033,.008),black)
  B((x,.075,z),(.25,.075,.22),steel)
 B((x,3.32,-3.42),(.09,.09,.60),steel)
B((2.98,3.32,-3.95),(1.15,.09,.09),steel);B((2.98,1.67,-2.80),(1.64,.025,.025),silver,1)
for x in [1.63,4.31]:
 for j in range(3):E((x+(-1 if x<3 else 1)*j*.105,1.67,-2.8),(.065,.37,.37),black,1)
B((3.05,.52,-3.55),(.34,.075,.68),black,1);B((3.05,.25,-3.55),(.095,.24,.56),steel)
for i in range(6):E((4.4,.10+i*.115,-1.25),(.46,.071,.46),black if i%2 else steel,1)
for x,z,rr in [(2.75,.1,.29),(3.5,-.1,.34)]:
 E((x,rr,z),(rr,rr*.95,rr),black,1)
 for j in range(13):
  a=j*np.pi/12;E((x+math.cos(a)*rr*.64,rr*1.55+math.sin(a)*rr*.66,z),(.052,.054,.06),steel,1)
for x,z in [(-4.8,-4.3),(-4.65,.05)]:
 E((x,.28,z),(.31,.32,.31),(.57,.48,.36))
 for j in range(8):
  a=j*2.4;E((x+.29*math.cos(a),.72+.12*(j%3),z+.29*math.sin(a)),(.22,.39,.12),(.20+.02*(j%3),.36+.03*(j%2),.14))
A=np.array(O,dtype=np.float64)
@njit
def hit(ox,oy,oz,dx,dy,dz,A,skip=-1,limit=1e8):
 best=limit;idx=-1;nx=ny=nz=0.
 for i in range(len(A)):
  if i==skip:continue
  k,x,y,z,sx,sy,sz=A[i,:7]
  px=ox-x;py=oy-y;pz=oz-z
  if k==0:
   ax=( -sx-px)/(dx if abs(dx)>1e-9 else 1e-9);bx=(sx-px)/(dx if abs(dx)>1e-9 else 1e-9)
   ay=(-sy-py)/(dy if abs(dy)>1e-9 else 1e-9);by=(sy-py)/(dy if abs(dy)>1e-9 else 1e-9)
   az=(-sz-pz)/(dz if abs(dz)>1e-9 else 1e-9);bz=(sz-pz)/(dz if abs(dz)>1e-9 else 1e-9)
   xx=min(ax,bx);yy=min(ay,by);zz=min(az,bz);t=max(xx,yy,zz)
   if t<.001 or t>=best or t>min(max(ax,bx),max(ay,by),max(az,bz)):continue
   nx=ny=nz=0.
   if t==xx:nx=-1. if dx>0 else 1.
   elif t==yy:ny=-1. if dy>0 else 1.
   else:nz=-1. if dz>0 else 1.
  else:
   ux=dx/sx;uy=dy/sy;uz=dz/sz;vx=px/sx;vy=py/sy;vz=pz/sz
   aa=ux*ux+uy*uy+uz*uz;bb=ux*vx+uy*vy+uz*vz;cc=vx*vx+vy*vy+vz*vz-1;dd=bb*bb-aa*cc
   if dd<0:continue
   t=(-bb-math.sqrt(dd))/aa
   if t<.001 or t>=best:continue
   nx=(px+t*dx)/(sx*sx);ny=(py+t*dy)/(sy*sy);nz=(pz+t*dz)/(sz*sz);nn=math.sqrt(nx*nx+ny*ny+nz*nz);nx/=nn;ny/=nn;nz/=nn
  best=t;idx=i
 return best,idx,nx,ny,nz
@njit
def shade(ox,oy,oz,dx,dy,dz,A):
 t,i,nx,ny,nz=hit(ox,oy,oz,dx,dy,dz,A)
 if i<0:return np.array([.2,.25,.34])
 x=ox+t*dx;y=oy+t*dy;z=oz+t*dz;c=A[i,7:10].copy();m=A[i,10]
 if m==3:return c*1.35
 if m==4:
  a=.5+.5*math.sin(z*6.7+math.sin(y*8.5))*math.cos(y*4.1+z*2);green=max(0.,min(1.,(2.5-y)*.65+a*.38));return c*(1-green*.65)+np.array([.22,.37,.12])*green*.66
 if m==5:return c*.68+np.array([.12,.16,.22])*max(0.,y/4)+math.exp(-((math.sin(x*2.7+y*.18))/.13)**2)*.12
 if m==2:
  if min(abs((x+.5)%1-.5),abs((z+.5)%1-.5))<.014:c*=.48
  c*=.93+.06*math.sin(x*13+z*21)+.025*math.sin(x*111+z*79)
 out=c*(.45+.14*max(ny,0)+.07*max(-nx,0))
 for lx,ly,lz,cr,cg,cb,power in [(-4.9,3.8,1.6,1.,.83,.58,1.35),(0.,4.55,-.8,1.,.83,.67,.90),(3.8,3.6,-4.6,.50,.72,1.,.65)]:
  a=lx-x;b=ly-y;d=lz-z;dist=math.sqrt(a*a+b*b+d*d);a/=dist;b/=dist;d/=dist;nd=max(0.,a*nx+b*ny+d*nz)
  if nd<.001:continue
  _,ii,_,_,_=hit(x+nx*.004,y+ny*.004,z+nz*.004,a,b,d,A,i,dist-.12);vis=.49 if ii>=0 else 1.
  fall=power/(1+dist*.12)*vis;lc=np.array([cr,cg,cb]);out+=c*lc*nd*fall
  hx=a-dx;hy=b-dy;hz=d-dz;hn=math.sqrt(hx*hx+hy*hy+hz*hz);spec=max(0.,(hx*nx+hy*ny+hz*nz)/max(.001,hn))**(24 if m==1 else 18);out+=lc*spec*fall*(.52 if m==1 else .12)
 if m==2:
  # reflective floor: reflect the bright window/LED geometry at a low intensity
  dot=dx*nx+dy*ny+dz*nz;rx=dx-2*dot*nx;ry=dy-2*dot*ny;rz=dz-2*dot*nz;_,j,_,_,_=hit(x+nx*.004,y+ny*.004,z+nz*.004,rx,ry,rz,A,i)
  if j>=0:out=out*.87+A[j,7:10]*(.20 if A[j,10]==3 or A[j,10]==4 else .08)
 return out
@njit(parallel=True)
def render(w,h,A):
 out=np.zeros((h,w,3),np.uint8)
 for y in prange(h):
  for x in range(w):
   rgb=np.zeros(3)
   for a,b in [(0.25,.25),(.75,.75)]:
    u=(x+a-w/2)/h*1.07;v=(h/2-y-b)/h*1.07;dx=u-.12;dy=-.095+v*.995;dz=-.995-v*.095;n=math.sqrt(dx*dx+dy*dy+dz*dz);rgb+=shade(1.1,2.03,6.2,dx/n,dy/n,dz/n,A)*.5
   rgb*=1-.12*((x-w/2)/(w/2))**2-.08*((y-h/2)/(h/2))**2
   for k in range(3):out[y,x,k]=np.uint8(min(255,max(0,255*(max(0.,rgb[k])**.78))))
 return out
if __name__=='__main__':
 im=Image.fromarray(render(840,840,A));
 from PIL import ImageDraw,ImageFont,ImageFilter,ImageEnhance
 # subdued window light bloom and color grading
 arr=np.asarray(im).astype(float);bright=np.maximum(0,(arr.max(2)-190)/65)[...,None];mask=Image.fromarray(np.uint8(np.clip(arr*bright,0,255))).filter(ImageFilter.GaussianBlur(12));im=Image.blend(im,Image.fromarray(np.uint8(np.clip(arr+np.asarray(mask)*.23,0,255))),.68)
 im=ImageEnhance.Contrast(im).enhance(1.06);p=Path(__file__).resolve().parents[1]/'public/assets/gym.webp';im.save(p,quality=91,method=6);print(p,p.stat().st_size)
