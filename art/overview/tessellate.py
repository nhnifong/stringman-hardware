"""Tessellate every solid of a STEP file: tessellate.py <in.step> <out.pkl>. Run by render.py."""
import re,sys,numpy as np,pickle
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import *
from OCP.TopoDS import TopoDS
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
f,dest=sys.argv[1:]
txt=open(f,errors='ignore').read()
names={int(a):b for a,b in re.findall(r"#(\d+)\s*=\s*MANIFOLD_SOLID_BREP\('([^']*)'",txt)}
rep=re.search(r"ADVANCED_BREP_SHAPE_REPRESENTATION\('[^']*',\(([^)]*)\)",txt.replace('\n',''))
order=[names[int(x)] for x in re.findall(r'#(\d+)',rep.group(1)) if int(x) in names] if rep else list(names.values())
r=STEPControl_Reader(); r.ReadFile(f); r.TransferRoots(); sh=r.OneShape()
face=getattr(TopoDS,'Face_s',None) or TopoDS.Face; edge=getattr(TopoDS,'Edge_s',None) or TopoDS.Edge
ex=TopExp_Explorer(sh,TopAbs_SOLID); out=[]; k=0
while ex.More():
    so=ex.Current(); BRepMesh_IncrementalMesh(so,.03,False,.12,True); T=[]
    fe=TopExp_Explorer(so,TopAbs_FACE)
    while fe.More():
        fc=face(fe.Current()); loc=TopLoc_Location(); t=BRep_Tool.Triangulation_s(fc,loc)
        if t:
            tr=loc.Transformation(); P=np.array([(lambda p:(p.X(),p.Y(),p.Z()))(t.Node(i+1).Transformed(tr)) for i in range(t.NbNodes())])
            I=np.array([t.Triangle(i+1).Get() for i in range(t.NbTriangles())])-1
            if fc.Orientation()==TopAbs_REVERSED: I=I[:,::-1]
            T.append(P[I])
        fe.Next()
    seen=set(); L=[]; ee=TopExp_Explorer(so,TopAbs_EDGE)
    while ee.More():
        e=edge(ee.Current()); h=hash(e.TShape())
        if h not in seen and not BRep_Tool.Degenerated_s(e):
            seen.add(h)
            try:
                c=BRepAdaptor_Curve(e); d=GCPnts_QuasiUniformDeflection(c,.02)
                p=np.array([(lambda q:(q.X(),q.Y(),q.Z()))(d.Value(i+1)) for i in range(d.NbPoints())])
                if len(p)>1: L.append(np.stack([p[:-1],p[1:]],1))
            except Exception as x: pass
        ee.Next()
    T=np.concatenate(T); L=np.concatenate(L); out.append((order[k],T.astype('f4'),L.astype('f4')))
    print(k,order[k],T.reshape(-1,3).min(0).round(1),T.reshape(-1,3).max(0).round(1),len(T),len(L),flush=True); k+=1; ex.Next()
pickle.dump(out,open(dest,'wb'))
