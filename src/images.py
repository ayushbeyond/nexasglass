"""Makes the responsive AVIF/WebP files in assets/img from the masters in src/img."""
import glob,os,json
from PIL import Image,ImageEnhance
CALM={}  # optional colour strength per photo, e.g. {'trade':.7}
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));out={}
import sys
if sys.argv[1:]:out=json.load(open(R+'/src/images.json'))
for f in sorted(glob.glob(R+'/src/img/*.webp')):
    if sys.argv[1:] and os.path.basename(f)[:-5] not in sys.argv[1:]:continue
    n=os.path.basename(f)[:-5];im=Image.open(f).convert('RGB');W,H=im.size
    ws=[w for w in (480,800,1200) if w<W*.92]+[W];out[n]={'w':W,'h':H,'ws':ws}
    for w in ws:
        m=im if w==W else im.resize((w,round(H*w/W)),Image.LANCZOS)
        m.save(f'{R}/assets/img/{n}-{w}.avif',quality=52,speed=4);m.save(f'{R}/assets/img/{n}-{w}.webp',quality=74,method=6)
def og(n,o,cy):
    im=Image.open(f'{R}/src/img/{n}.webp').convert('RGB');im=ImageEnhance.Color(im).enhance(CALM.get(n,1));W,H=im.size;h=round(W*630/1200);t=int((H-h)*cy)
    im.crop((0,t,W,t+h)).resize((1200,630),Image.LANCZOS).save(f'{R}/assets/img/{o}.jpg',quality=82,progressive=True)
og('lux-room','og-luxury',.4);og('room-day','og-windows',.4);og('villa-day','og-profile',.45);og('hero','og-studio',.4);og('curtainwall','og-corporate',.5)
json.dump(out,open(R+'/src/images.json','w'))
