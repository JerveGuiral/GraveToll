import os;H=os.path.dirname(os.path.abspath(__file__))
import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=H+'/../../blender/maren.glb')
S=bpy.context.scene
for o in S.objects:
    if o.type=='ARMATURE': arm=o
    print(o.type,o.name,tuple(round(x,2) for x in o.dimensions))
b=arm.data.bones; print([x.name for x in b][:40])
h=arm.matrix_world@b['head'].head_local if 'head' in b else Vector((0,0,1.6)); print('head',h)
def light(n,loc,e,c,s,to=None):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.color=c;l.size=s;o=bpy.data.objects.new(n,l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=((to or h)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
F=float(sys.argv[-1]) if sys.argv[-1].lstrip('-').replace('.','').isdigit() else -1
light('key',h+Vector((-1.4,-1.8,1.3)),95,(1,.82,.62),.7)
light('rimT',h+Vector((1.5,1.0,.6)),260,(.25,1,.85),.6)
light('rimR',h+Vector((-1.5,1.1,.2)),220,(1,.28,.12),.6)
light('fill',h+Vector((.8,-2,-.6)),14,(.5,.7,1),1.5)
c=bpy.data.cameras.new('c');c.lens=85;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
at=h+Vector((0,0,.02));co.location=at+Vector((.75,-2.7,.12));co.rotation_euler=(at-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';S.cycles.samples=96;S.cycles.use_denoising=False;S.render.film_transparent=True
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast' if False else 'None'
S.render.resolution_x=S.render.resolution_y=864;S.render.filepath=H+'/fg.png';bpy.ops.render.render(write_still=True)
