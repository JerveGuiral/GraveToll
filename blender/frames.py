"""Buttons, panels, slots and boards for Gravetoll's interface, rendered in Blender. usage: frames.py outdir samples [name ...]"""
import sys; A=sys.argv[:]; sys.argv=['x',A[1],'64','8']; exec(open('/tmp/ic/icons.py').read().split("if __name__=='__main__':")[0]); SPP=int(A[2]); ONLY=A[3:]
def rr(w,h,r,n=5): return sum([arc(r,a,a+pi/2,n,x,y) for x,y,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,3*pi/2))],[])
def frame(w,h,r,t,z,d,m,bev): # a rounded border with a hole
    a=rr(w,h,r); b=rr(w-2*t,h-2*t,max(.01,r-t)); n=len(a); v=[(x,y,z) for x,y in a]+[(x,y,z) for x,y in b]+[(x,y,z+d) for x,y in a]+[(x,y,z+d) for x,y in b]; f=[]
    for i in range(n): j=(i+1)%n; f+=[(2*n+i,2*n+j,3*n+j,3*n+i),(i,j,2*n+j,2*n+i),(n+j,n+i,3*n+i,3*n+j)]
    me=bpy.data.meshes.new('f'); me.from_pydata(v,[],f); me.validate(); return ob(me,m,False,bev)
def rivet(x,y,z,r,m='gold'): S(x,y,z,r,r,r*.6,m)
F={}
def fr(w,h,scale): # picture size and world width
    def d(f): F[f.__name__]=(f,w,h,scale); return f
    return d
@fr(224,224,2.0)
def panel():
    frame(1.96,1.96,.1,.13,-.04,.07,'iron',.022); frame(1.75,1.75,.05,.028,.0,.06,'bronze',.01)
    for x in(-1,1):
        for y in(-1,1):
            P([(x*.985,y*.985),(x*.56,y*.985),(x*.52,y*.9),(x*.6,y*.82),(x*.82,y*.82),(x*.82,y*.6),(x*.9,y*.52),(x*.985,y*.56)],.02,.07,'bronze',.02); rivet(x*.89,y*.89,.1,.045); rivet(x*.66,y*.915,.09,.022); rivet(x*.915,y*.66,.09,.022)
def plate(m,e,g): P(rr(1.96,.96,.12),-.1,.08,'dark',.02); frame(1.94,.94,.12,.055,-.02,.07,e,.02); P(rr(1.82,.82,.08),-.03,.05,m,.03); [rivet(x,y,.03,.026,g) for x in(-.86,.86) for y in(-.36,.36)]
@fr(224,112,2.0)
def btn(): plate('iron2','iron','bronze')
@fr(224,112,2.0)
def btngo(): plate('bronze2','gold','gold')
@fr(224,112,2.0)
def btnon(): plate('ember','bronze','gold')
@fr(144,144,2.0)
def slot(): P(rr(1.94,1.94,.2),-.2,.06,'pit',.02); frame(1.96,1.96,.22,.15,-.1,.16,'iron',.05); frame(1.7,1.7,.12,.035,-.06,.1,'bronzeD',.012)
@fr(144,144,2.0)
def sloton(): P(rr(1.94,1.94,.2),-.2,.06,'pit2',.02); frame(1.96,1.96,.22,.16,-.1,.18,'gold',.05); frame(1.7,1.7,.12,.035,-.06,.1,'hot2',.012)
@fr(256,256,2.0)
def ring():
    LA([(0,-.2),(.72,-.16),(.8,-.05)],'pit',(0,0,0),(pi/2,0,0),n=80); LA([(.78,-.1),(.79,.02),(.83,.08),(.92,.08),(.97,.02),(.98,-.1)],'iron',(0,0,0),(pi/2,0,0),n=80); TO(0,0,.0,.79,.022,'bronze')
    for i in range(8): a=i*tau/8+tau/16; rivet(.875*cos(a),.875*sin(a),.08,.034,'bronze')
@fr(256,256,2.0)
def ringgo():
    LA([(0,-.2),(.7,-.16),(.78,-.05)],'pit',(0,0,0),(pi/2,0,0),n=80); LA([(.76,-.1),(.77,.02),(.82,.1),(.9,.1),(.95,.02),(.96,-.1)],'bronze',(0,0,0),(pi/2,0,0),n=80); TO(0,0,.02,.77,.024,'gold')
    for i in range(12): a=i*tau/12; P(move([(-.07,.0),(.07,.0),(.0,.1)],.9*cos(a),.9*sin(a),1,a-pi/2),.02,.1,'gold',.012)
@fr(256,48,2.0)
def bar(): P(rr(1.96,.33,.08),-.2,.05,'pit',.01); frame(1.97,.345,.09,.05,-.1,.14,'iron',.02); [BX(x,0,.03,.06,.35,.1,'bronze',bev=.02) for x in(-.955,.955)]
@fr(448,512,2.26)
def note():
    random.seed(8); e=[]; W,H=.93,1.07
    def side(x0,y0,x1,y1,n,q):
        for i in range(n): t=i/n; e.append((x0+(x1-x0)*t+rn(-q,q),y0+(y1-y0)*t+rn(-q,q)))
    side(-W,H,W,H,26,.012); side(W,H,W,-H,30,.012); side(W,-H,-W,-H,22,.034); side(-W,-H,-W,H,30,.012); P(e,-.02,.03,'paper2',.006); S(0,.98,.06,.06,.06,.05,'iron'); S(0,.98,.09,.035,.035,.03,'steel')
@fr(1280,640,9.0)
def board(): # old planks, for the pages behind the panels
    y=-2.6; random.seed(4)
    while y<2.7:
        h=rn(.62,.8); x=-5+rn(-2,0)
        while x<5: w=rn(3,5.2); o=BX(x+w/2,y+h/2,rn(-.05,.03),w-.03,h-.03,.3,random.choice(('plank','plank','plank2')),(rn(-.012,.012),rn(-.004,.004),0),bev=.03); [rivet(x+q,y+h*k,.18,.035,'iron') for q in(.14,w-.16) for k in(.25,.75)]; x+=w
        y+=h
def grain(name,a,b,sx,sy,rough):
    m=mat(name,a,rough,0,0,0); t=m.node_tree; p=t.nodes['Principled BSDF']; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sx,sy,1); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=.6; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(*hx(b),1); r.color_ramp.elements[1].color=(*hx(a),1); g=t.nodes.new('ShaderNodeTexCoord'); L=t.links.new; oi=t.nodes.new('ShaderNodeObjectInfo'); ad=t.nodes.new('ShaderNodeVectorMath'); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],ad.inputs[0]); L(oi.outputs['Location'],ad.inputs[1]); L(ad.outputs[0],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.22 if 'plank' not in name else .5; u.inputs['Distance'].default_value=.04; L(n.outputs[0],u.inputs['Height']); L(u.outputs[0],p.inputs['Normal'])
grain('plank',0x4a3628,0x20160f,.7,9,.75); grain('plank2',0x3e3029,0x1a1310,.8,10,.8); grain('paper2',0xcdb383,0x9c7c4e,2.2,2.2,.9); grain('pit',0x1a222d,0x0c1118,3,3,.7); grain('pit2',0x4a2412,0x1c0d08,3,3,.6); grain('iron2',0x3a4552,0x1e2630,4,7,.42); grain('bronze2',0xe08a34,0x9a4a14,4,7,.38); grain('ember',0xa8481a,0x5a200c,4,7,.45)
MATS['iron2'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.35; MATS['bronze2'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.3
for n,(f,w,h,s) in F.items():
    if ONLY and n not in ONLY: continue
    for o in list(sc.objects): sc.collection.objects.unlink(o) if o in STAGE else bpy.data.objects.remove(o)
    f(); [sc.collection.objects.link(o) for o in STAGE]; sc.camera=co; cam.ortho_scale=s; cy.samples=SPP; sc.render.resolution_x=w; sc.render.resolution_y=h
    for o,p in zip(STAGE[1:],((-3,3.6,6),(4,-4,3),(-5,-2,3),(0,5,2))): o.location=Vector(p)*(1 if s<3 else 1.6); o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
    for o,e in zip(STAGE[1:],(620,240,140,160)): o.data.energy=e*(1 if s<3 else 2.2)
    sc.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
