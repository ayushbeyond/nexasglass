from lib import *
mode,out,w,h,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]);reset();s=bpy.context.scene
wo=D.worlds.new('w');s.world=wo;wo.use_nodes=True;bg=wo.node_tree.nodes['Background']
g=glass()
if mode=='thermal':
    # units: 1 = 10 cm. Horizontal sash section, cut face towards the camera (+x is outside)
    bg.inputs[0].default_value=(.012,.010,.008,1);al=M('alu',(.05,.044,.04),.28,.9);ra=M('raw',(.62,.60,.58),.32,.9);pa=M('poly',(.80,.36,.09),.55);ga=M('epdm',(.012,.012,.012),.7);sp=M('spc',(.4,.4,.4),.35,.9)
    L=5.2
    def tube(x0,x1,z0,z1,t=.05):
        for a in((x0,x1,z0,z0+t),(x0,x1,z1-t,z1),(x0,x0+t,z0+t,z1-t),(x1-t,x1,z0+t,z1-t)):
            box(a[0],a[1],0,L,a[2],a[3],al,.006,None,2);box(a[0]+.004,a[1]-.004,-.004,0,a[2]+.004,a[3]-.004,ra)
    def bar(x0,x1,z0,z1,m):box(x0,x1,-.006,L,z0,z1,m,.004,None,2)
    tube(-1.05,-.32,0,.95);tube(.32,1.05,0,.95);box(-.7,-.66,0,L,.05,.9,al);box(.66,.7,0,L,.05,.9,al)
    for z in(.10,.76):bar(-.34,.34,z,z+.085,pa);bar(-.05,.05,z-.05,z+.13,pa)
    tube(-1.05,-.62,.95,1.5);tube(.72,1.05,.95,1.4)
    for x in(-.56,.60):bar(x-.05,x+.05,1.0,1.42,ga)
    bar(-.3,.35,.97,1.03,ga)
    for x0,x1 in((-.49,-.37),(.42,.54)):
        o=box(x0,x1,0,L,1.05,7.5,g,.004);
        box(x0+.01,x1-.01,-.004,0,1.06,7.5,M('gedge',(.10,.32,.25),.15,emit=.12))
    bar(-.36,.41,1.06,1.22,sp);bar(-.36,.41,1.22,1.27,ga)
    box(-30,30,-20,30,-.06,-.0,M('tb',(.02,.017,.014),.22,0,.02,2))
    def ar(x,y,z,t,sx,sy,p,c):
        o=area(x,y,z,0,0,0,sx,sy,p,c);o.rotation_euler=(Vector(t)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();o.visible_glossy=True
    ar(-6,-5,7,(0,0,1),3,3,900,(1,.86,.7));ar(7,-2,3,(0,0,1),.8,5,700,(1,.6,.32));ar(0,9,6,(0,0,2),6,3,600,(1,.75,.5));ar(-1,-9,3,(0,0,1),3,2,260,(1,.95,.9))
    cam((3.4,-6.4,3.7),(.25,.6,1.35),50,f=5.6,foc=7.6)
else:
    bg.inputs[0].default_value=(.80,.88,1,1);bg.inputs[1].default_value=1.15;pv=M('upvc',(.92,.93,.94),.25,0,coat=.3);al=M('alu',(.03,.10,.30),.3,.5);st=M('steel',(.62,.63,.65),.25,1);ga=M('epdm',(.02,.02,.025),.6);bl=M('blue',(.03,.17,.62),.4)
    box(-60,60,-60,60,-1,0,M('fl',(.86,.91,.98),.45))
    W,H=1.3,1.75;z=.06
    def ring(y,x0,x1,z0,z1,f,d,m):
        for a in((x0,x1,z0,z0+f),(x0,x1,z1-f,z1),(x0,x0+f,z0+f,z1-f),(x1-f,x1,z0+f,z1-f)):box(a[0],a[1],y-d/2,y+d/2,a[2],a[3],m,.004,None,2)
    ring(1.5,0,W,z,z+H,.07,.10,al)                       # outer frame
    ring(1.02,.05,W-.05,z+.05,z+H-.05,.012,.012,ga)       # gasket
    ring(.55,.07,W-.07,z+.07,z+H-.07,.065,.06,al)         # sash
    ring(.12,.12,W-.12,z+.12,z+H-.12,.02,.02,st)          # reinforcement
    box(.13,W-.13,-.33,-.322,z+.13,z+H-.13,g);box(.13,W-.13,-.30,-.292,z+.13,z+H-.13,g);ring(-.311,.13,W-.13,z+.13,z+H-.13,.014,.012,st)
    ring(-.75,.12,W-.12,z+.12,z+H-.12,.018,.018,al)       # bead
    for zz in(.5,1.35):box(-.12,-.09,.5,.6,zz,zz+.11,st,.006)
    box(W-.02,W+.02,-1.12,-1.10,.8,.95,al,.006);box(W-.012,W+.012,-1.17,-1.15,.68,.92,al,.006)
    area(-3,-3,5,30,-25,0,3,3,190,(1,1,1));area(4,1,4,0,50,0,3,3,90,(.85,.92,1))
    cam((-4.4,-4.3,2.2),(.50,.18,.90),56)
render(out,w,h,spp)
