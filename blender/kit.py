"""Modelling kit for Gravetoll characters. Runs inside Blender (bpy). Characters face -Y, Z is up."""
import bpy, math, random
import numpy as np
from mathutils import Vector as V, Matrix, Euler
from mathutils.bvhtree import BVHTree
R=math.radians
def hexc(h,k=1.0):
    c=[((h>>s)&255)/255 for s in(16,8,0)]
    return tuple(min(1,(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4)*k) for x in c)
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
class Char:
    def __init__(s,name): s.name=name; s.parts=[]; s.bones={}; s.warp=None; s.tag=None
    def add(s,verts,faces,color,bones,sub=1,smooth=True,solid=0,front=False,glow=False):
        """color: rgb or f(co)->rgb; bones: list of candidate bone names"""
        me=bpy.data.meshes.new('p'); me.from_pydata([tuple(v) for v in verts],[],faces); me.update()
        ob=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(ob)
        bpy.context.view_layer.objects.active=ob
        if solid:
            m=ob.modifiers.new('s','SOLIDIFY'); m.thickness=solid; m.offset=0
        if sub:
            m=ob.modifiers.new('u','SUBSURF'); m.levels=sub
        dg=bpy.context.evaluated_depsgraph_get(); me2=bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); ob.modifiers.clear(); ob.data=me2
        import bmesh
        bm=bmesh.new(); bm.from_mesh(me2); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        if front and sum(f.normal.y*f.calc_area() for f in bm.faces)>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
        bm.to_mesh(me2); bm.free()
        for p in me2.polygons: p.use_smooth=smooth
        a=me2.color_attributes.new('Col','FLOAT_COLOR','POINT')
        for i,v in enumerate(me2.vertices):
            c=color(v.co) if callable(color) else color; a.data[i].color=(*c,1)
        me2.materials.clear(); me2.materials.append(mat_for('glow' if glow is True else glow or s.tag or 'body'))
        s.parts.append((ob,bones)); return ob
    def bone(s,name,head,tail,parent=None): s.bones[name]=(V(head),V(tail),parent)
    def finish(s,ao=True,decimate=None):
        if s.warp:
            for ob,bones in s.parts:
                for v in ob.data.vertices: v.co=s.warp(v.co,bones)
            s.bones={n:(s.warp(h,[n]),s.warp(t,[n]),p) for n,(h,t,p) in s.bones.items()}
        arm=bpy.data.armatures.new(s.name+'Rig'); ao_=bpy.data.objects.new(s.name+'Rig',arm); bpy.context.collection.objects.link(ao_)
        bpy.context.view_layer.objects.active=ao_; bpy.ops.object.mode_set(mode='EDIT')
        for n,(h,t,p) in s.bones.items():
            b=arm.edit_bones.new(n); b.head=h; b.tail=t
            if p: b.parent=arm.edit_bones[p]
        bpy.ops.object.mode_set(mode='OBJECT')
        for ob,bones in s.parts:
            segs=[s.bones[b][:2] for b in bones]; gs=[ob.vertex_groups.new(name=b) for b in bones]
            for v in ob.data.vertices:
                w=[]
                for h,t in segs:
                    d=t-h; k=max(0,min(1,(v.co-h).dot(d)/d.length_squared)); w.append(1/((v.co-(h+d*k)).length_squared+2e-4)**2.2)
                S=sum(w)
                order=sorted(range(len(w)),key=lambda i:-w[i])[:4]; S=sum(w[i] for i in order)
                for i in order:
                    if w[i]/S>.02: gs[i].add([v.index],w[i]/S,'REPLACE')
        bpy.ops.object.select_all(action='DESELECT')
        for ob,_ in s.parts: ob.select_set(True)
        me=s.parts[0][0]; bpy.context.view_layer.objects.active=me; bpy.ops.object.join(); me.name=s.name
        if decimate:
            m=me.modifiers.new('d','DECIMATE'); m.ratio=decimate; bpy.ops.object.modifier_apply(modifier='d')
        if ao: bake_ao(me)
        m=me.modifiers.new('rig','ARMATURE'); m.object=ao_; me.parent=ao_
        s.ob,s.rig=me,ao_; s.anims=[]; me.data.calc_loop_triangles(); print(s.name,'tris',len(me.data.loop_triangles)); return s
    # ---- animation: keys={time:{bone:(x,y,z) degrees in body axes, 'hips@':(dx,dy,dz)}}
    def action(s,name,keys,fps=30):
        rig=s.rig; rig.animation_data_create(); act=bpy.data.actions.new(s.name+'_'+name); rig.animation_data.action=act
        used={b for k in keys.values() for b in k}
        allb=set(s.bones)
        times=sorted(keys); cur={}
        for t in times:
            for b in allb:
                pb=rig.pose.bones[b]; pb.rotation_mode='QUATERNION'
                if b in keys[t]: cur[b]=keys[t][b]
                e=cur.get(b,(0,0,0)); W=Euler([R(a) for a in e],'XYZ').to_matrix(); r=pb.bone.matrix_local.to_3x3()
                q=(r.inverted()@W@r).to_quaternion()
                if (b+'#q') in cur and cur[b+'#q'].dot(q)<0: q=-q
                cur[b+'#q']=q
                pb.rotation_quaternion=q; pb.keyframe_insert('rotation_quaternion',frame=t*fps)
                if b=='hips':
                    if 'hips@' in keys[t]: cur['hips@']=keys[t]['hips@']
                    pb.location=r.inverted()@V(cur.get('hips@',(0,0,0))); pb.keyframe_insert('location',frame=t*fps)
        rig.animation_data.action=None
        tr=rig.animation_data.nla_tracks.new(); tr.name=name; st=tr.strips.new(name,0,act); st.name=name; tr.mute=True; s.anims.append((name,act,max(times)))
        for pb in rig.pose.bones: pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
def mat_for(n):
    glow=n.startswith('glow'); mat=bpy.data.materials.get(n)
    if mat: return mat
    mat=bpy.data.materials.new(n); mat.use_nodes=True; nt=mat.node_tree; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='Col'
    bs=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); nt.links.new(v.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.55
    if glow: nt.links.new(v.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=2.5
    return mat
def tall(leg=1.14,head=.8,wide=1.0,neck=1.5):
    """adult proportions: longer legs, smaller head"""
    HB={'head','jaw','tail1','tail2'}
    def f(p,bones):
        p=V(p)
        if all(b in HB for b in bones): p=V((0,0,neck))+(p-V((0,0,neck)))*head
        elif not any(b in('weapon','shield') for b in bones): p.x*=1+(wide-1)*max(0,min(1,(p.z-1.0)/.3)) if abs(p.x)<.17 or p.z>1.0 else 1; 
        p.z=p.z*leg if p.z<.93 else p.z+.93*(leg-1); return p
    return f
def plate(at,out,up,w,h,bulge=.02,tip=.4,thick=.012,ridge=.016,n=7):
    """angular armour plate: a pointed shield shape with a centre ridge"""
    at,o,u=V(at),V(out).normalized(),V(up).normalized(); s_=o.cross(u).normalized(); u=s_.cross(o).normalized(); vs=[];fs=[]
    prof=[(0,.72),(.12,1),(.45,.94),(.75,.62),(1,.02)]
    for t,k in prof:
        for x in(-1,-.55,0,.55,1): vs.append(at-u*h*t+s_*x*w*k+o*(bulge*(1-x*x)+(ridge if x==0 else 0)-abs(t-.35)*bulge*1.2))
    for i in range(len(prof)-1):
        for j in range(4): a=i*5+j; fs.append((a,a+1,a+6,a+5))
    return vs,fs
def spike(p0,p1,p2,w,flat=.5,seg=4,n=6):
    """sharp blade-like lock: thick at the root, needle at the end"""
    a,b,c=V(p0),V(p1),V(p2); q=[a*(1-t)**2+b*2*t*(1-t)+c*t*t for t in[i/(n-1) for i in range(n)]]
    return loft([(c_,(max(.0015,w*(1-(i/(n-1))**1.6)*(1 if i else .6)),max(.0012,flat*w*(1-(i/(n-1))**1.6)*(1 if i else .6)))) for i,c_ in enumerate(q)],seg,ref=V((0,1,.01)))
def bake_ao(ob):
    n=len(ob.data.vertices); bvh=BVHTree.FromPolygons([v.co for v in ob.data.vertices],[tuple(p.vertices) for p in ob.data.polygons])
    rs=np.random.RandomState(3); dirs=rs.normal(size=(40,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]; dirs=[V(d) for d in dirs]
    col=ob.data.color_attributes['Col'].data
    gl={i for p in ob.data.polygons if ob.data.materials[p.material_index].name=='glow' for i in p.vertices}
    for v in ob.data.vertices:
        if v.index in gl: continue
        o=v.co+v.normal*.004; hit=tot=0
        for d in dirs:
            k=d.dot(v.normal)
            if k<.1: continue
            tot+=k; h=bvh.ray_cast(o,d,.22)
            if h[0] is not None: hit+=k*(1-h[3]/.22)**.6
        a=1-.62*(hit/tot if tot else 0); a*=.86+.14*max(0,min(1,v.normal.z*.5+.5)); c=col[v.index].color; col[v.index].color=(c[0]*a,c[1]*a**1.12,c[2]*a**1.06,1)
def ringpts(c,d,rx,ry,seg,ref=V((0,1,0)),n=2.0,arc=None,wob=None):
    d=d.normalized(); a=d.cross(ref)
    if a.length<.05: a=d.cross(V((0,0,1)))
    a.normalize(); b=a.cross(d); out=[]
    # angle 0 = side, 90deg = front (-Y) for vertical paths
    if b.y>0: b=-b
    if a.x<0: a=-a
    for i in range(seg if arc is None else seg+1):
        t=2*math.pi*i/seg if arc is None else R(arc[0]+(arc[1]-arc[0])*i/seg)
        ct,st=math.cos(t),math.sin(t); f=(abs(ct)**n+abs(st)**n)**(-1/n); k=wob(t) if wob else 1
        out.append(c+a*ct*f*rx*k+b*st*f*ry*k)
    return out
def loft(rings,seg=12,caps=(True,True),arc=None,ref=V((0,1,0)),n=2.0):
    """rings: [(center,(rx,ry)[,wobble fn]),...]"""
    cs=[V(r[0]) for r in rings]; vs=[];fs=[];m=seg if arc is None else seg+1
    for i,r in enumerate(rings):
        d=cs[min(i+1,len(cs)-1)]-cs[max(i-1,0)]; rx,ry=r[1] if isinstance(r[1],tuple) else (r[1],r[1])
        vs+=ringpts(cs[i],d,rx,ry,seg,ref,n,arc,r[2] if len(r)>2 else None)
    for i in range(len(rings)-1):
        for j in range(seg):
            a,b=i*m+j,i*m+(j+1)%m; fs.append((a,b,b+m,a+m))
    if arc is None:
        for k,on in((0,caps[0]),(len(rings)-1,caps[1])):
            if on:
                vs.append(cs[k]); o=len(vs)-1
                for j in range(seg): fs.append((k*m+j,k*m+(j+1)%m,o))
    return vs,fs
def lathe(prof,at,axis=(0,0,1),seg=14):
    """prof: [(radius,height)] along axis from at"""
    ax=V(axis).normalized(); return loft([(V(at)+ax*h,(r,r)) for r,h in prof],seg,ref=V((0,1,0)) if abs(ax.y)<.9 else V((1,0,0)))
def ell(c,r,seg=12,rings=8,rot=(0,0,0)):
    M=Euler([R(a) for a in rot]).to_matrix(); vs=[];fs=[]
    for i in range(1,rings):
        p=math.pi*i/rings
        for j in range(seg):
            t=2*math.pi*j/seg; vs.append(V(c)+M@V((r[0]*math.sin(p)*math.cos(t),r[1]*math.sin(p)*math.sin(t),r[2]*math.cos(p))))
    for i in range(rings-2):
        for j in range(seg): a,b=i*seg+j,i*seg+(j+1)%seg; fs.append((a,a+seg,b+seg,b))
    t=len(vs); vs+=[V(c)+M@V((0,0,r[2])),V(c)-M@V((0,0,r[2]))]
    for j in range(seg): fs.append((t,j,(j+1)%seg)); q=(rings-2)*seg; fs.append((t+1,q+(j+1)%seg,q+j))
    return vs,fs
def boxm(c,s,rot=(0,0,0)):
    M=Euler([R(a) for a in rot]).to_matrix(); v=[V(c)+M@V((x*s[0]/2,y*s[1]/2,z*s[2]/2)) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    return v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def join(*ms):
    vs=[];fs=[]
    for v,f in ms: o=len(vs); vs+=v; fs+=[tuple(i+o for i in q) for q in f]
    return vs,fs
def sculpt(c,r,brushes,sub=4,taper=None):
    """head: icosphere pushed around by soft brushes. brush=(point in head units, radius, push vector); mirrored in x"""
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); P=[v.co.copy() for v in bm.verts]; F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); out=[]
    for p in P:
        q=p.copy()
        if taper: q=taper(q)
        o=q.copy()
        for b,rad,push in brushes:
            for sx in((1,-1) if abs(b[0])>1e-6 else (1,)):
                d=(o-V((b[0]*sx,b[1],b[2]))).length/rad
                if d<1: k=(1-d*d)**2; q+=V((push[0]*sx,push[1],push[2]))*k
        out.append(V(c)+V((q.x*r[0],q.y*r[1],q.z*r[2])))
    return out,F
def project(bvh,x,z,eps,y0=-1):
    h=bvh.ray_cast(V((x,y0,z)),V((0,1,0))); return V((x,(h[0].y if h[0] else -.1)-eps,z))
def decal(bvh,c,pts,eps,rings=2):
    """flat shape laid on the face; pts are (x,z) outline, c is centre"""
    n=len(pts); vs=[project(bvh,c[0],c[1],eps)]; fs=[]
    for k in range(1,rings+1):
        for p in pts: t=k/rings; vs.append(project(bvh,c[0]+(p[0]-c[0])*t,c[1]+(p[1]-c[1])*t,eps))
    for j in range(n): fs.append((0,1+j,1+(j+1)%n))
    for k in range(rings-1):
        for j in range(n): a,b=1+k*n+j,1+k*n+(j+1)%n; fs.append((a,a+n,b+n,b))
    return vs,fs
def bez(p0,p1,p2,p3,n):
    a,b,c,d=map(V,(p0,p1,p2,p3)); return [a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3 for t in[i/(n-1) for i in range(n)]]
def lock(p,w,flat=.45,seg=6,n=6,ref=V((0,1,0))):
    """hair lock / tapered strand along 4 bezier points"""
    q=bez(*p,n); return loft([(c,(max(.002,w*math.sin(math.pi*min(1,.22+.78*i/(n-1)))**.8),max(.002,flat*w*math.sin(math.pi*min(1,.22+.78*i/(n-1)))**.8))) for i,c in enumerate(q)],seg,ref=ref)
def bvh_of(ob): return BVHTree.FromPolygons([v.co for v in ob.data.vertices],[tuple(p.vertices) for p in ob.data.polygons])
def skeleton(c,h=1.0,wide=1.0,arm=((.19,1.40),(.29,1.17),(.36,.96)),reach=.1):
    w=wide; b=c.bone
    b('root',(0,0,0),(0,0,.2)); b('hips',(0,0,.93*h),(0,0,1.05*h),'root'); b('spine',(0,0,1.05*h),(0,0,1.23*h),'hips'); b('chest',(0,0,1.23*h),(0,0,1.44*h),'spine')
    b('neck',(0,0,1.44*h),(0,0,1.52*h),'chest'); b('head',(0,0,1.52*h),(0,0,1.8*h),'neck')
    for s,k in(('L',1),('R',-1)):
        (sx,sz),(ex,ez),(hx,hz)=arm
        b('uarm'+s,(k*sx*w,0,sz*h),(k*ex*w,.015,ez*h),'chest'); b('farm'+s,(k*ex*w,.015,ez*h),(k*hx*w,-.01,hz*h),'uarm'+s); b('hand'+s,(k*hx*w,-.01,hz*h),(k*(hx+.03)*w,-.02,(hz-reach)*h),'farm'+s)
        b('thigh'+s,(k*.09*w,0,.92*h),(k*.1*w,-.01,.5*h),'hips'); b('shin'+s,(k*.1*w,-.01,.5*h),(k*.105*w,.02,.09*h),'thigh'+s); b('foot'+s,(k*.105*w,.02,.09*h),(k*.115*w,-.15,.03*h),'shin'+s)
def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def preview(c,path,cams=((0,-3.4,1.1),),action=None,t=0,size=(420,620),focus=.95,lens=60):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=12; s.cycles.use_denoising=False; s.render.resolution_x,s.render.resolution_y=size; s.view_settings.view_transform='Standard'
    if not s.world: s.world=bpy.data.worlds.new('w')
    s.world.use_nodes=True; bg=s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.10,.13,.18,1); bg.inputs[1].default_value=.9
    if 'sun' not in bpy.data.objects:
        l=bpy.data.lights.new('sun','SUN'); l.energy=4; l.angle=.1; o=bpy.data.objects.new('sun',l); o.rotation_euler=(R(50),0,R(-35)); s.collection.objects.link(o)
        cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera=cam
    cam=s.camera; cam.data.lens=lens
    if action:
        a=next(a for a in c.anims if a[0]==action); c.rig.animation_data.action=a[1]
        try: c.rig.animation_data.action_slot=a[1].slots[0]
        except Exception as e: print('slot',e)
        s.frame_set(int(t*30))
    for i,p in enumerate(cams):
        cam.location=p; cam.rotation_euler=(V((0,0,focus))-V(p)).to_track_quat('-Z','Y').to_euler(); s.render.filepath=f'{path}{i}.png'; bpy.ops.render.render(write_still=True)
    if action: c.rig.animation_data.action=None
def export(c,path):
    bpy.ops.object.select_all(action='DESELECT'); c.ob.select_set(True); c.rig.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,use_selection=True,export_animation_mode='NLA_TRACKS',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=False,export_optimize_animation_size=True,export_force_sampling=True)
