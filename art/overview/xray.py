"""X-ray renderer: adds up every surface along each ray, coloured by depth (OpenGL, headless)."""
import hashlib,pickle,subprocess,sys,numpy as np,moderngl
from pathlib import Path
from matplotlib import colormaps
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]; CACHE=HERE/'cache'
def feat(T,deg=22):
    q=np.round(T.reshape(-1,3)/2e-3).astype(np.int64); _,inv=np.unique(q,axis=0,return_inverse=True); I=inv.reshape(-1,3)
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]).astype(float); l=np.linalg.norm(n,axis=1); ok=l>1e-9; n/=l[:,None]+1e-30
    E=np.concatenate([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]); P=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); N=np.concatenate([n]*3); K=np.concatenate([ok]*3)&(E[:,0]!=E[:,1])
    E,P,N=E[K],P[K],N[K]; key=np.sort(E,1); key=key[:,0]*(I.max()+1)+key[:,1]; o=np.argsort(key,kind='stable'); key,P,N=key[o],P[o],N[o]
    s=np.nonzero(key[1:]==key[:-1])[0]; sharp=(N[s]*N[s+1]).sum(1)<np.cos(np.radians(deg)); return P[s[sharp]]
def load(w):
    """[(part name, triangles, sharp edges)] of cad/step/<w>.step, in mm. Cached under the file's checksum."""
    step=ROOT/'cad'/'step'/f'{w}.step'; data=step.read_bytes()
    if data.startswith(b'version https://git-lfs'): sys.exit(f'{step} is a Git LFS pointer, not the file (run git lfs pull)')
    c=CACHE/f'{w}-{hashlib.sha256(data).hexdigest()[:16]}.pkl'
    if not c.exists():
        CACHE.mkdir(exist_ok=True); print(f'Tessellating {step.name}'); raw=c.with_suffix('.raw')
        subprocess.run([sys.executable,str(HERE/'tessellate.py'),str(step),str(raw)],check=True,stdout=subprocess.DEVNULL)
        with open(raw,'rb') as f: parts=[(n,T,feat(T)) for n,T,_ in pickle.load(f)]
        with open(c,'wb') as f: pickle.dump(parts,f)
        raw.unlink()
    with open(c,'rb') as f: return pickle.load(f)
ctx=moderngl.create_context(standalone=True,backend='egl')
VS='''#version 330
in vec3 p; in vec3 n; uniform vec2 c,h; uniform vec2 zr; out float d; out float f;
void main(){ gl_Position=vec4((p.xy-c)/h,0,1); d=clamp((p.z-zr.x)/(zr.y-zr.x),0,1); f=abs(n.z);}'''
FT='''#version 330
in float d; in float f; uniform sampler2D cm; uniform float w; uniform float graze; out vec4 o;
void main(){ float k=w*(1.+graze*(1.-f)); o=vec4(texture(cm,vec2(d*.996+.002,.5)).rgb*k,k);}'''
prog=ctx.program(vertex_shader=VS,fragment_shader=FT)
def cmap(name,lo=0,hi=1):
    a=(colormaps[name](np.linspace(lo,hi,256))[:,:3]**2.2).astype('f4'); t=ctx.texture((256,1),3,a.tobytes(),dtype='f4'); t.filter=(moderngl.LINEAR,)*2; return t
def view(T,R): return T@np.asarray(R,'f4').T
AX={'z':[[1,0,0],[0,1,0],[0,0,1]],'zb':[[-1,0,0],[0,1,0],[0,0,-1]],'y':[[1,0,0],[0,0,-1],[0,1,0]],'yb':[[1,0,0],[0,0,1],[0,-1,0]],'x':[[0,0,-1],[0,1,0],[1,0,0]],'xs':[[0,1,0],[0,0,1],[1,0,0]]}
def accumulate(parts,c,h,size,zr=None,cm=None,graze=1.5,wire=0.0,weights={}):
    """parts:[(name,T,L)] already in view space. Returns face sum (rgb,w) and line sum."""
    W,H=size; res=[]
    if zr is None: a=np.concatenate([t.reshape(-1,3)[:,2] for _,t,_ in parts]); zr=(a.min(),a.max())
    cm=cm or cmap('viridis'); cm.use(0)
    ctx.enable(moderngl.BLEND); ctx.blend_func=(moderngl.ONE,moderngl.ONE)
    prog['c']=c; prog['h']=h; prog['zr']=zr
    for pas in('f','l'):
        fb=ctx.framebuffer([ctx.texture((W,H),4,dtype='f4')]); fb.use(); fb.clear()
        for n,T,L in parts:
            k=weights.get(n,1.)
            if k==0: continue
            if pas=='f':
                N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-20
                d=np.concatenate([T.reshape(-1,3),np.repeat(N,3,0)],1).astype('f4'); prog['w']=k; prog['graze']=graze
                b=ctx.buffer(d.tobytes()); v=ctx.vertex_array(prog,[(b,'3f 3f','p','n')]); v.render(moderngl.TRIANGLES)
                if wire: ctx.wireframe=True; prog['w']=k*wire; v.render(moderngl.TRIANGLES); ctx.wireframe=False
            elif len(L):
                P=L.reshape(-1,3); d=np.concatenate([P,np.tile([0,0,1],(len(P),1))],1).astype('f4'); prog['w']=k; prog['graze']=0
                b=ctx.buffer(d.tobytes()); v=ctx.vertex_array(prog,[(b,'3f 3f','p','n')]); v.render(moderngl.LINES)
        a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(H,W,4)[::-1].copy(); fb.color_attachments[0].release(); fb.release(); res.append(a)
    return res
def down(a,k): H,W=a.shape[:2]; return a.reshape(H//k,k,W//k,k,-1).mean((1,3))
def shade(F,L,kf=.16,kl=.9,bright=1.):
    w=F[...,3:]; hue=F[...,:3]/np.maximum(w,1e-6); body=hue*(1-np.exp(-w*kf))*bright
    lw=L[...,3:]; lh=L[...,:3]/np.maximum(lw,1e-6); g=1-np.exp(-lw*kl); return body+(lh*1.1+.06)*g
def tosrgb(a):
    """8-bit, with triangular dither so dark gradients don't band."""
    r=np.random.default_rng(1); n=r.random(a.shape)-r.random(a.shape)
    return np.clip(np.round(np.clip(a,0,1)**(1/2.2)*255+n),0,255).astype('uint8')
