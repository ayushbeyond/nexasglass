from lib import *
import json
# python3 sysr.py spp w h job...   job = kind:theme
spp,w,h=map(int,sys.argv[1:4])
def one(kind,th):
    fin=kind if th=='f' else None
    if fin:kind,th='slider','d'
    reset();dk=th=='d'
    if dk:sky(1.6,-24,.2,True,.25,1.6);sea(hill=(.035,.03,.035),haze=(.62,.36,.24),hz=.2)
    else:sky(34,-38,.1,True,.8,.8);sea(col=(.02,.09,.13),hill=(.07,.10,.07),haze=(.55,.68,.82),hz=.9)
    wl=M('plaster',(.27,.21,.16) if dk else (.50,.62,.76),.9,0,.3,5,var=.07 if dk else .012);fl=M('floor',(.17,.13,.10) if dk else (.60,.44,.29),.3 if dk else .4,0,.05,3,var=.25,stretch=None if dk else (12,1,1))
    al=M('alu',(.016,.014,.013) if dk else (.055,.06,.07),.34,.8);pv=M('upvc',(.90,.91,.92),.25,0,coat=.3);wd=M('wood',(.20,.095,.04),.4,0,.1,3,var=.4,stretch=(10,10,.5));hs=M('steel',(.55,.55,.56),.25,1);hb=M('hw',(.02,.02,.02),.3,.6)
    fr,hm=(al,hb) if dk else (al,hb)
    if not dk and kind in('villa','tilt','casewin','sliderwin','fold','slider'):fr,hm=pv,hs
    if fin:
        c={'white':(.80,.79,.76),'grey':(.27,.285,.30),'gold':(.42,.29,.135),'black':(.012,.011,.01)}
        fr=M('fin',c[fin],.3 if fin!='white' else .25,.75 if fin in('grey','gold','black') else 0) if fin in c else M('fin',(.052,.023,.011) if fin=='walnut' else (.50,.29,.13),.42,0,.08,2.4,var=.35,stretch=(14,14,.7));hm=hb
    box(-5,5,-8,.2,-.2,0,fl);box(-8,8,.2,4,-.25,-.03,M('deck',(.2,.16,.13) if dk else (.8,.78,.74),.6,0,.1,3,var=.1));box(-5,5,-8,.2,3.3,3.5,wl);box(-5.2,-5,-8,.2,0,3.3,wl);box(5,5.2,-8,.2,0,3.3,wl);box(-5,5,-8.2,-8,0,3.3,wl)
    def op(x0,x1,z0,z1,f=.045,sill=True):wall(-5,5,3.3,x0,x1,z0,z1,wl);outer(x0,x1,z0,z1,fr,f,.13,sill)
    R=math.radians;win=(-.95,.95,.85,2.45)
    if kind=='slider':
        op(-1.7,1.7,0,2.75,.08 if fin else .035);sash(None,-1.68,.03,1.72,2.68,fr,.075 if fin else .03 if dk else .06,.05,.035);sash(None,-1.68+.75,-.035,1.72,2.68,fr,.075 if fin else .03 if dk else .06,.05,.035,None,'r',hm=hm)
    elif kind=='large':
        op(-2.1,2.1,0,2.95,.035);[sash(None,-2.08+i*1.38,.05-.045*i,1.42,2.88,fr,.03,.045,.035,None,'r' if i==1 else False,hm=hm) for i in(0,1)]
    elif kind=='sliderwin':
        op(*win);sash(None,-.91,.03,.96,1.51,fr,.04 if dk else .06,.045,.895);sash(None,-.5,-.03,.96,1.51,fr,.04 if dk else .06,.045,.895,'r',hm=hm)
    elif kind=='combo':
        op(-1.4,1.4,.7,2.5);sash(None,-1.36,.03,.94,1.71,fr,.037,.045,.745);sash(None,-.46,-.03,.94,1.71,fr,.037,.045,.745,'r',hm=hm);sash(None,.44,.03,.92,1.71,fr,.037,.045,.745,bug=True)
    elif kind=='casewin':
        op(*win);sash(None,-.91,0,.9,1.51,fr,.045 if dk else .06,.05,.895,'r',hm=hm).rotation_euler[2]=R(38);e=empty(.91,0,.895);s=sash(e,-.9,0,.9,1.51,fr,.045 if dk else .06,.05,0,'l',hm=hm);e.rotation_euler[2]=R(-14)
    elif kind=='casedoor':
        op(-.95,.95,0,2.85,.045,False);sash(None,-.91,0,.9,2.8,fr,.05,.055,.01,'r',hm=hm).rotation_euler[2]=R(52);e=empty(.91,0,.01);sash(e,-.9,0,.9,2.8,fr,.05,.055,0,'l',hm=hm)
    elif kind=='tilt':
        op(-.7,.7,.75,2.45);sash(None,-.66,0,1.32,1.61,fr,.05 if dk else .07,.055,.795,'r',hm=hm).rotation_euler[0]=R(13)
    elif kind=='swing':
        op(-1.05,1.05,0,2.9,.04,False);sash(None,-1.0,0,1.0,2.84,fr,.06,.05,.012,None,'r',hm=hm).rotation_euler[2]=R(42);e=empty(1.0,0,.012);sash(e,-1.0,0,1.0,2.84,fr,.06,.05,0,None,'l',hm=hm);e.rotation_euler[2]=R(24)
    elif kind=='fold':
        op(-2.1,2.1,0,2.7,.05);P=.68;e=None;x=-2.05
        a=R(74)
        for i in range(4):
            sg=1 if i%2==0 else -1;s=sash(None,x,-.02 if i%2==0 else -.02-P*math.sin(a),P,2.6,fr,.05 if dk else .06,.05,.05,'r' if i==3 else None,hm=hm);s.rotation_euler[2]=-a if i%2==0 else a;x+=P*math.cos(a)+.012
        sash(None,1.37,-.02,P,2.6,fr,.05 if dk else .06,.05,.05,'l',hm=hm)
    elif kind=='railing':
        op(-1.7,1.7,0,2.75,.045);sash(None,-1.67,.03,1.7,2.66,fr,.053,.05,.045);sash(None,-.95,-.035,1.7,2.66,fr,.053,.05,.045,None,'l',hm=hm);box(-1.7,1.7,.21,.25,1.02,1.07,fr,.004,None,2);[box(-1.65+k*.11,-1.638+k*.11,.224,.236,.06,1.02,fr) for k in range(31)]
    elif kind=='villa':
        op(*win);sash(None,-.91,.05,.9,1.51,fr,.06,.05,.895).rotation_euler[2]=R(-55);e=empty(.91,.05,.895);sash(e,-.9,0,.9,1.51,fr,.06,.05,0);e.rotation_euler[2]=R(55)
        for k in range(9):box(-.9,.9,-.004,.004,1.05+k*.15,1.062+k*.15,hs)
        for k in range(1,8):box(-.9+k*.225-.006,-.9+k*.225+.006,-.006,.006,.9,2.4,hs)
        box(-.02,.02,-.06,0,.895,2.405,fr,.003,None,2);sash(None,-.91,-.05,.9,1.51,fr,.045,.035,.895,bug=True,handle='r',hm=hm).rotation_euler[2]=R(46);e=empty(.91,-.05,.895);sash(e,-.9,0,.9,1.51,fr,.045,.035,0,bug=True)
    elif kind=='louvre':
        op(-.75,.75,.6,2.5);box(-.02,.02,-.05,.05,.645,2.455,fr)
        for sx in(-.70,.02):
            for k in range(14):o=box(sx,sx+.68,-.055,.055,.71+k*.127,.722+k*.127,fr if sx<0 else glass(),.002,None,2);o.rotation_euler[0]=R(-38 if sx<0 else -24)
    elif kind=='entrance':
        op(-1.35,1.35,0,2.75,.05,False);e=empty(-.98,0,.01);sash(e,0,0,1.96,2.68,wd,.04,.07,0,panel=wd)
        for k in range(1,9):box(.04+k*.2,.046+k*.2,-.037,-.034,.04,2.64,M('groove',(.03,.015,.008),.9),0,e)
        for x in(.55,1.36):box(x,x+.055,-.04,-.036,.3,2.4,M('lit',(1,.8,.55),.4,emit=2.2),0,e)
        box(1.74,1.775,-.12,-.085,.55,2.0,hs,.006,e,3);[box(1.75,1.765,-.1,-.03,z,z+.02,hs,0,e) for z in(.7,1.85)]
        for x in(-1.3,.98):box(x,x+.32,.0,.008,.05,2.7,glass())
    # a few quiet props
    if h>w and kind not in('large','fold'):
        cyl(1.75 if kind not in('slider','railing') else 2.35,-.75,0,.42,.19,M('pot',(.11,.09,.07) if dk else (.93,.93,.91),.85),r2=.24);tree(1.75 if kind not in('slider','railing') else 2.35,-.75,.3,1.35,.42,5,3600,(.08,.11,.04) if dk else (.10,.20,.06),ls=.055)
    if kind in('sliderwin','casewin','tilt','villa','combo','louvre'):
        box(-1.0,.35,-.62,-.2,.40,.45,wd if dk else M('oak',(.55,.38,.22),.5,0,.08,4,var=.25,stretch=(.6,9,9)),.008,None,2);[box(x,x+.04,-.58,-.24,0,.4,hb) for x in(-.95,.26)];cyl(-.6,-.42,.45,.68,.075,M('vase',(.35,.25,.16) if dk else (.30,.45,.68),.4),r2=.045);box(-.2,.16,-.55,-.3,.45,.49,M('bk',(.5,.4,.3) if dk else (.8,.8,.8),.8),.003,None,2)
    if dk:area(0,-3.5,3.25,0,0,0,4,3,60,(1,.8,.6));area(2.6,-1.2,2.9,0,30,0,.3,.3,34);area(-2.6,-1.2,3.25,0,0,0,.25,.25,40);area(0,-7.5,1.8,90,0,0,5,2.5,46,(1,.8,.62))
    else:area(0,-3.5,3.25,0,0,0,5,4,45,(1,.98,.95));area(0,-7.5,1.8,90,0,0,6,2.6,75,(1,.98,.95))
    tz={'sliderwin':1.45,'casewin':1.45,'tilt':1.45,'villa':1.5,'combo':1.45,'louvre':1.45}.get(kind,1.42)
    dist={'slider':6.3,'large':6.9,'fold':6.9,'railing':6.3,'combo':5.6,'tilt':4.5,'louvre':4.6,'entrance':5.8,'casedoor':5.4,'swing':5.6}.get(kind,4.7)
    dist*=.86
    cam((1.0 if kind not in('fold',) else 1.5,-dist,1.5),(.05,0,tz),36,)
    bpy.context.scene.camera.rotation_euler[0]=math.radians(90) if kind in('slider','large','fold','railing','casedoor','swing','entrance') else bpy.context.scene.camera.rotation_euler[0]
    if fin:
        area(-1.2,-2.6,2.6,50,0,-10,1.2,1.2,70,(1,.9,.78));cam((.75,-3.5,1.45),(-.35,0,1.32),30)
    render(f'/tmp/r/out/{"f" if fin else th}-{fin or kind}.png' if spp>=24 else f'/tmp/r/{"t_" if spp<30 else ""}{th}_{kind}.png',w,h,spp,-.1 if dk else 0)
for j in sys.argv[4:]:one(*j.split(':'))
