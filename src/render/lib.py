import bpy,math,random,sys,warnings
warnings.filterwarnings('ignore')
from mathutils import Vector,noise,Matrix
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03;s.cycles.max_bounces=9;s.cycles.transparent_max_bounces=24;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False;s.cycles.sample_clamp_indirect=6
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.threads_mode='AUTO';return s
def M(n,col=(.8,.8,.8),r=.5,met=0,bump=0,bs=8,emit=0,coat=0,var=0,stretch=None):
    if n in D.materials:return D.materials[n]
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=r;I['Metallic'].default_value=met
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.1
    if emit:I['Emission Color'].default_value=(*col,1);I['Emission Strength'].default_value=emit
    if bump or var:
        tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=bs;no.inputs['Detail'].default_value=8
        if stretch:mp.inputs['Scale'].default_value=stretch
        t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],no.inputs['Vector'])
        if bump:bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;t.links.new(no.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],I['Normal'])
        if var:
            cr=t.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.3;e[1].position=.7;e[0].color=(*[c*(1-var) for c in col],1);e[1].color=(*[min(1,c*(1+var)) for c in col],1);t.links.new(no.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],I['Base Color'])
    return m
def glass(tint=(.965,.985,.975)):
    if 'glass' in D.materials:return D.materials['glass']
    m=D.materials.new('glass');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');mx=t.nodes.new('ShaderNodeMixShader');tr=t.nodes.new('ShaderNodeBsdfTransparent');g=t.nodes.new('ShaderNodeBsdfGlossy');f=t.nodes.new('ShaderNodeFresnel');ge=t.nodes.new('ShaderNodeNewGeometry');mi=t.nodes.new('ShaderNodeMix');mi.inputs[2].default_value=1.38;mi.inputs[3].default_value=1/1.38;t.links.new(ge.outputs['Backfacing'],mi.inputs[0]);t.links.new(mi.outputs[0],f.inputs[0]);tr.inputs[0].default_value=(*tint,1);g.inputs['Roughness'].default_value=.0
    t.links.new(f.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(g.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);return m
def box(x0,x1,y0,y1,z0,z1,m,bev=0,par=None,seg=3):
    me=D.meshes.new('b');v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));me.from_pydata([Vector(p)-c for p in v],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.update()
    o=D.objects.new('b',me);o.location=c;bpy.context.scene.collection.objects.link(o);o.data.materials.append(m)
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    if bev:
        k=o.modifiers.new('b','BEVEL');k.width=bev;k.segments=seg;k.limit_method='NONE'
        if seg>2:
            for p in me.polygons:p.use_smooth=True
    if par:o.parent=par
    return o
def cyl(x,y,z0,z1,r,m,par=None,r2=None,n=48):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=z1-z0,location=(x,y,(z0+z1)/2));o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth_by_angle(angle=.6)
    if par:o.parent=par
    return o
def ball(x,y,z,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=48,ring_count=24);o=bpy.context.object;o.scale=sc;bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def empty(x,y,z,par=None):
    o=D.objects.new('e',None);o.location=(x,y,z);bpy.context.scene.collection.objects.link(o)
    if par:o.parent=par
    return o
def area(x,y,z,rx,ry,rz,sx,sy,p,c=(1,.72,.45),cam=False):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=p;l.color=c;o=D.objects.new('a',l);o.location=(x,y,z);o.rotation_euler=[math.radians(a) for a in(rx,ry,rz)];o.visible_camera=cam;o.visible_glossy=cam;bpy.context.scene.collection.objects.link(o);return o
def sky(el,rot,st,sun=True,si=1.,dens=1.):
    s=bpy.context.scene;w=D.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;n=t.nodes.new('ShaderNodeTexSky');n.sky_type='MULTIPLE_SCATTERING';n.sun_elevation=math.radians(el);n.sun_rotation=math.radians(rot);n.sun_disc=sun;n.sun_intensity=si;n.aerosol_density=dens
    b=t.nodes['Background'];b.inputs[1].default_value=st
    # soft high cloud
    tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,1.2,7);no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=9;no.inputs['Roughness'].default_value=.6;cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.48;cr.color_ramp.elements[1].position=.78;cr.color_ramp.elements[0].color=(1,1,1,1);cr.color_ramp.elements[1].color=(1.75,1.6,1.55,1)
    mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1
    for a,c in((tc.outputs['Generated'],mp.inputs[0]),(mp.outputs[0],no.inputs['Vector']),(no.outputs[0],cr.inputs[0]),(n.outputs[0],mu.inputs[6]),(cr.outputs[0],mu.inputs[7]),(mu.outputs[2],b.inputs[0])):t.links.new(a,c)
def sea(z=-9,col=(.012,.035,.05),y0=26,hill=(.05,.055,.06),haze=(.5,.35,.3),hz=.0,seed=3,h=150):
    m=M('sea',col,.1,0,.55,.22);box(-6000,6000,y0,9000,z-1,z,m)
    for k,(y,H,hh) in enumerate(((1500,h,.35),(2600,h*1.7,.6),(4200,h*2.5,.82))):
        N=170;me=D.meshes.new('h');v=[];f=[]
        for j in range(24):
            for i in range(N):
                x=(i/N-.5)*9000;q=j/23;e=noise.fractal(Vector((x/900+seed+k*7,q*1.6+k*3,k)),1,2.1,8)*.5+.42;side=min(1,max(0,(abs(x-500+k*700)-250)/1700));v.append((x,y+q*900,z+max(-2,H*e*math.sin(q*math.pi)*(.15+side))))
        for j in range(23):
            for i in range(N-1):a=j*N+i;f.append((a,a+1,a+N+1,a+N))
        me.from_pydata(v,[],f);me.update();o=D.objects.new('h',me);bpy.context.scene.collection.objects.link(o)
        for p in me.polygons:p.use_smooth=True
        mt=M(f'hill{k}',hill,.95);o.data.materials.append(mt)
        if hz:
            t=mt.node_tree;em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*haze,1);em.inputs[1].default_value=hz;mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=hh;ou=t.nodes['Material Output'];t.links.new(t.nodes['Principled BSDF'].outputs[0],mx.inputs[1]);t.links.new(em.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],ou.inputs[0])
def tree(x,y,z,h,r,seed=1,n=9000,leaf=(.10,.14,.05),trunk=True,ls=.055):
    random.seed(seed);bark=M('bark',(.09,.06,.04),.9,0,.6,20);tips=[]
    if trunk:
        for k in range(3):
            p=Vector((x+random.uniform(-.08,.08),y+random.uniform(-.08,.08),z));d=Vector((random.uniform(-.25,.25),random.uniform(-.25,.25),1))
            for s in range(6):
                q=p+d.normalized()*h*.12;me=(q-p);bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=.055*(1-s*.12)*h/3.2,radius2=.055*(1-(s+1)*.12)*h/3.2,depth=me.length*1.08,location=(p+q)/2);o=bpy.context.object;o.rotation_euler=me.to_track_quat('Z','Y').to_euler();o.data.materials.append(bark);p=q;d+=Vector((random.uniform(-.35,.35),random.uniform(-.35,.35),0))
    cl=[(Vector((random.gauss(0,.42),random.gauss(0,.42),random.gauss(0,.3)))*r,random.uniform(.25,.5)*r) for _ in range(26)];v=[];f=[]
    for i in range(n):
        c,s=random.choice(cl);u=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*s*random.random()**.4;p=Vector((x,y,z+h*.78))+c+u;a=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();b=a.orthogonal().normalized()*ls*.32;a=a*ls;k=len(v);v+=[p-a,p+b,p+a,p-b];f.append((k,k+1,k+2,k+3))
    me=D.meshes.new('l');me.from_pydata(v,[],f);o=D.objects.new('l',me);bpy.context.scene.collection.objects.link(o);m=M('leaf'+str(leaf),leaf,.55);m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=0;o.data.materials.append(m)
def cam(p,t,lens,shift=(0,0),f=0,foc=None):
    c=D.cameras.new('c');o=D.objects.new('c',c);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.shift_x,c.shift_y=shift;c.clip_end=20000;c.clip_start=.02
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=foc or (Vector(t)-Vector(p)).length
    bpy.context.scene.camera=o;return o
def render(path,w,h,spp,exp=0):
    s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=spp;s.view_settings.exposure=exp;s.render.filepath=path;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
# ---- window parts. Wall lies on y=0, room on -y, outside on +y
def sash(par,x,y,w,h,m,f=.05,d=.045,z=0,handle=None,bar=False,bug=False,panel=None,hm=None):
    """pivot at left-bottom of the sash (x,y,z)"""
    e=empty(x,y,z,par);B=.003
    for a in((0,w,0,f),(0,w,h-f,h),(0,f,f,h-f),(w-f,w,f,h-f)):box(a[0],a[1],-d/2,d/2,a[2],a[3],m,B,e,2)
    if panel:box(f,w-f,-d/3,d/3,f,h-f,panel,0,e)
    elif bug:box(f,w-f,-.001,.001,f,h-f,mesh(),0,e)
    else:
        box(f*.8,w-f*.8,.005,.011,f*.8,h-f*.8,glass(),0,e);box(f*.8,w-f*.8,-.013,-.007,f*.8,h-f*.8,glass(),0,e)
    hm=hm or M('hw',(.02,.02,.02),.3,.6)
    if handle:
        hx=w-f/2 if handle=='r' else f/2;box(hx-.014,hx+.014,-d/2-.012,-d/2,min(1.0,h*.45)-.06,min(1.0,h*.45)+.06,hm,.003,e,2);box(hx-.01,hx+.01,-d/2-.05,-d/2-.034,min(1.0,h*.45)-.13,min(1.0,h*.45)+.03,hm,.004,e,2);box(hx-.008,hx+.008,-d/2-.04,-d/2,min(1.0,h*.45),min(1.0,h*.45)+.02,hm,0,e)
    if bar:
        hx=w-f/2 if bar=='r' else f/2;zc=min(1.05,h/2);box(hx-.012,hx+.012,-d/2-.055,-d/2-.035,zc-.45,zc+.45,hm,.004,e,2)
        for k in(-.38,.38):box(hx-.008,hx+.008,-d/2-.04,-d/2,zc+k-.01,zc+k+.01,hm,0,e)
    return e
def mesh():
    if 'mesh' in D.materials:return D.materials['mesh']
    m=D.materials.new('mesh');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.17;a=t.nodes.new('ShaderNodeBsdfTransparent');b=t.nodes.new('ShaderNodeBsdfDiffuse');b.inputs[0].default_value=(.16,.17,.18,1);t.links.new(a.outputs[0],mx.inputs[1]);t.links.new(b.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);return m
def outer(x0,x1,z0,z1,m,f=.045,d=.12,sill=True):
    for a in((x0,x0+f,z0+(f if sill else 0),z1-f),(x1-f,x1,z0+(f if sill else 0),z1-f),(x0,x1,z1-f,z1))+(((x0,x1,z0,z0+f),) if sill else ()):box(a[0],a[1],-d/2,d/2,a[2],a[3],m,.003,None,2)
def wall(X0,X1,Z1,x0,x1,z0,z1,m,th=.3):
    y0,y1=-.1,th-.1
    if x0>X0:box(X0,x0,y0,y1,0,Z1,m)
    if x1<X1:box(x1,X1,y0,y1,0,Z1,m)
    if z1<Z1:box(x0,x1,y0,y1,z1,Z1,m)
    if z0>0:box(x0,x1,y0,y1,0,z0,m)
