"""Draw the overview image from cad/step/. See README.md."""
from xray import *; from PIL import Image
import math
W,H=3840,1920; K=2
canvas=np.zeros((H,W,3)); yy,xx=np.mgrid[0:H,0:W]
canvas+=np.array([.0010,.0014,.0038])+np.array([.0018,.0045,.010])*np.exp(-(((xx-W/2)/1500)**2+((yy-H*.45)/900)**2))[...,None]
G=load('Gripper'); A=load('Anchor')
def box(parts,name):
    """(min corner, max corner) of each part with this name."""
    b=[(T.reshape(-1,3).min(0).astype(float),T.reshape(-1,3).max(0).astype(float)) for n,T,_ in parts if n==name]
    if not b: sys.exit(f'No part named {name!r} in the STEP file. Was it renamed in Onshape? Update art/overview/render.py')
    return b
if len(box(A,'Spool B'))==1:
    # Anchor.step has held only one of the two side Bs. The lower spool is the
    # upper one turned half a turn about y, so place its side B the same way.
    up,low=[sum(box(A,n)[0])/2 for n in('Spool A Power','Spool A Regular')]
    f=lambda P:(P*np.array([-1,1,-1])+np.array([up[0]+low[0],0,up[2]+low[2]])).astype('f4')
    A+=[('Spool B',f(T),f(L)) for n,T,L in A if n=='Spool B']
def equalise(parts,wt,mix=.75):
    z=np.concatenate([t.mean(1)[:,2] for n,t,_ in parts]); a=np.concatenate([np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)*wt.get(n,1) for n,t,_ in parts])
    lo=min(t[...,2].min() for _,t,_ in parts); hi=max(t[...,2].max() for _,t,_ in parts); b=np.linspace(lo,hi,200)
    h,_=np.histogram(z,b,weights=a); c=np.concatenate([[0],np.cumsum(h)])/h.sum(); f=lambda q:mix*np.interp(q,b,c)+(1-mix)*(q-lo)/(hi-lo)
    def g(T): T=T.copy(); T[...,2]=f(T[...,2]); return T
    return g
def put(parts,ax,cx,cy,scale,center,box,wt={},wire=.2,kf=.2,kl=.8,sat=1.35,bright=1.,ghosts=[],gkl=.5):
    """scale px/mm; center: view coords placed at canvas (cx,cy); box: half size in px"""
    R=AX[ax] if isinstance(ax,str) else ax; ps=[(n,view(T,R),view(L,R) if len(L) else L) for n,T,L in parts]; g=equalise(ps,wt)
    ps=[(n,g(T),g(L)) for n,T,L in ps]; bw,bh=box; size=(2*bw*K,2*bh*K); h=(bw/scale,bh/scale)
    F,L=accumulate(ps,center,h,size,(0,1),weights=wt,wire=wire); F,L=down(F,K),down(L,K); img=shade(F,L,kf,kl,bright)
    for gp,w in ghosts:
        q=[(n,view(T,R),view(l,R)) for n,T,l in gp]; q=[(n,g(T),g(l)) for n,T,l in q]
        F2,L2=accumulate(q,center,h,size,(0,1)); img=img+shade(down(F2,K)*0,down(L2,K),0,gkl)*w+shade(down(F2,K),down(L2,K)*0,.05,0)*w*.5
    m=img.mean(-1,keepdims=True); img=np.maximum(m+(img-m)*sat,0)
    x0,y0=cx-bw,cy-bh; X0,Y0=max(x0,0),max(y0,0); X1,Y1=min(cx+bw,W),min(cy+bh,H); canvas[Y0:Y1,X0:X1]+=img[Y0-y0:Y1-y0,X0-x0:X1-x0]
# --- gripper
drop={'Horn','Solid head','parking hook','parking support bar','flat marker','hang bar','Face Back','Face Front'}
def lid(n,T,L):
    if n!='mechanism lid': return n,T,L   # side wings are print supports
    return n,T[(np.abs(T[...,0])<50.05).all(1)],L[(np.abs(L[...,0])<50.05).all(1)]
g=[lid(*p) for p in G if p[0] not in drop]
# Left finger's linkage pivots, found from the CAD: three are shoulder bolts, and
# the fourth is the centre of the linkage's round end (radius 5 mm).
bolts=sorted((sum(b)/2 for b in box(G,'shoulder bolt 20mm, D3x M2.5')),key=lambda c:c[0]); bolts=[c[:2] for c in bolts if c[0]<0]
if len(bolts)!=3: sys.exit(f'Expected 3 shoulder bolts on the left of the gripper, found {len(bolts)}: update the pivots in art/overview/render.py')
lever=max(bolts,key=lambda c:c[1]); outer,inner=[c for c in bolts if c is not lever]
hi=box(G,'Linkage')[0][1]; link=np.array([-(hi[0]-5),hi[1]-5])
wt={'back plate':.2,'mechanism lid':.2,'geared lever left':1.7,'geared lever right':1.7,'drive gear':2.2,'Wrist pole helical gear':1.8,'Wrist servo helical gear':1.5,'wrist removal block':.5,'Servo body':.8,'Finger':1.1,'motor bracket':.6,'camera mount':.25,'rpi zero2w':.6,'gripper hat':.6}
def pose(deg):
    """The fingers and linkages with the levers opened by deg."""
    a,b,c,d=lever,link,inner,outer; t=-math.radians(deg)
    rot=lambda v,t:np.array([v[0]*math.cos(t)-v[1]*math.sin(t),v[0]*math.sin(t)+v[1]*math.cos(t)])
    c1=a+rot(c-a,t); r1,r2=np.linalg.norm(d-c),np.linalg.norm(d-b); e=b-c1; l=np.linalg.norm(e); q=(r1*r1-r2*r2+l*l)/(2*l); h=math.sqrt(r1*r1-q*q)
    d1=min([c1+e/l*q+k*h*np.array([-e[1],e[0]])/l for k in(1,-1)],key=lambda p:np.linalg.norm(p-(d+c1-c))); an=lambda v:math.atan2(v[1],v[0])
    ft=an(d1-c1)-an(d-c); lt=an(d1-b)-an(d-b)
    def mv(P,p,q,t,s):
        P=P.copy(); x=P[...,0]*s-p[0]; y=P[...,1]-p[1]; P[...,0]=(x*math.cos(t)-y*math.sin(t)+q[0])*s; P[...,1]=x*math.sin(t)+y*math.cos(t)+q[1]; return P
    out=[]
    for n,T,L in G:
        for nm,p,q,t in(('lever',a,a,t),('Finger',c,c1,ft),('Linkage',b,b,lt),('rod L',b,b,lt)):
            if nm in n:
                s=-1 if T[...,0].mean()>0 else 1; f=lambda P:mv(P,p,q,t,s)
                T2,L2=f(T),f(L)
                if nm=='lever': L2=L2[(L[...,1]<18).all(1)]; T2=T2[(T[...,1]<18).all(1)]
                out.append((n,T2,L2))
    return out
sc=6.75; my=975  # px per mm, the same for all three; vertical middle
def mid(parts,i,j,skip=()):
    q=np.concatenate([T.reshape(-1,3) for n,T,_ in parts if n not in skip]); c=(q.min(0)+q.max(0))/2; return (float(c[i]),float(c[j]))
put(g,'z',W//2,my,sc,mid(g,0,1,('carbon rod','coupler')),(900,1000),wt,wire=.25,kf=.23,kl=1.5,sat=1.5,ghosts=[(pose(d),w) for d,w in((8,.8),(16,.66),(24,.53),(32,.41),(40,.3))])
# --- anchor, two views
aw={'cover':.28,'frame':.5,'sunglasses':.5,'Spool A Power':1.7,'Spool A Regular':1.7,'Spool B':1.7,'slip ring block':1.6}
ax=round(82*sc)+90
put(A,'z',ax,my,sc,mid(A,0,1),(ax,700),aw,kf=.2,kl=1.6,sat=1.5,bright=.95)
put(A,'yb',W-ax,my,sc,mid(A,0,2),(ax,700),aw,kf=.2,kl=1.6,sat=1.5,bright=.95)
# glow
lum=np.clip(canvas,0,2); small=np.asarray(lum[::4,::4]); from scipy.ndimage import gaussian_filter,zoom
bl=np.stack([gaussian_filter(small[...,i],9) for i in range(3)],-1); bl=np.stack([zoom(bl[...,i],4,order=1) for i in range(3)],-1); canvas+=bl*.16
im=Image.fromarray(tosrgb(canvas)); im.save(HERE/'overview.png',optimize=True)
# The docs copy: smaller, and lossless because lossy WebP bands the background.
w,h=2560,1280
small=np.stack([np.asarray(Image.fromarray(np.asarray(im)[...,i].astype('f4')).resize((w,h),Image.LANCZOS)) for i in range(3)],-1)
Image.fromarray(tosrgb((np.clip(small,0,255)/255)**2.2)).save(ROOT/'docs'/'images'/'overview.webp',lossless=True,quality=80,method=4)
print('Wrote art/overview/overview.png and docs/images/overview.webp')
