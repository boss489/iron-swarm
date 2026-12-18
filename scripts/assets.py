"""Original deterministic raster artwork. Pillow 10+; no runtime 3D or remote assets."""
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
import math, random, json, wave, struct

ROOT = Path(__file__).resolve().parents[1] / 'public/assets'
random.seed(741)
TAU = math.tau
INK='#10181e'; STEEL=['#17212c','#253646','#3b5061','#617784','#91a0a2','#c1c7b8']
SHELL=['#201c1a','#3f3028','#654838','#916846','#ba9160','#dfb87d']
def image(w,h=None): return Image.new('RGBA',(w,h or w))
def col(c): return tuple(bytes.fromhex(c.lstrip('#'))) if isinstance(c,str) else c
def mix(c,v): return tuple(max(0,min(255,int(x*v))) for x in col(c)[:3])
def poly(d,ps,fill,outline=None): d.polygon([(round(x),round(y)) for x,y in ps], fill=fill, outline=outline)
def ellipse(d,x,y,rx,ry,fill): d.ellipse((int(x-rx),int(y-ry),int(x+rx),int(y+ry)), fill=fill)
def line(d,ps,fill,width=1): d.line([(round(x),round(y)) for x,y in ps], fill=fill,width=width)

class Atlas:
    def __init__(self,name,width=2048): self.name=name; self.width=width; self.items=[]
    def add(self,name,im): self.items.append((name,im))
    def save(self):
        x=y=row=0; frames={}; placements=[]
        for name,im in self.items:
            if x+im.width+2>self.width: x=0; y+=row+2; row=0
            frames[name]={'frame':{'x':x+1,'y':y+1,'w':im.width,'h':im.height},'rotated':False,'trimmed':False,'spriteSourceSize':{'x':0,'y':0,'w':im.width,'h':im.height},'sourceSize':{'w':im.width,'h':im.height}}
            placements.append((im,x+1,y+1)); x+=im.width+2; row=max(row,im.height)
        h=2**math.ceil(math.log2(y+row+2)); sheet=image(self.width,h)
        for im,x,y in placements: sheet.alpha_composite(im,(x,y))
        out=ROOT/self.name; out.parent.mkdir(parents=True,exist_ok=True)
        sheet.save(str(out)+'.png',optimize=True)
        Path(str(out)+'.json').write_text(json.dumps({'frames':frames,'meta':{'app':'IRON SWARM Raster Foundry','image':out.name+'.png','size':{'w':sheet.width,'h':sheet.height},'scale':'1'}}))
        print(self.name,len(frames),sheet.size)

class Painter:
    """Offline orthographic raster projection keeps directional armor volumes coherent."""
    def __init__(self,size,angle,cy=None):
        self.im=image(size); self.d=ImageDraw.Draw(self.im); self.a=angle; self.cx=size/2; self.cy=cy or size*.72
    def p(self,x,y,z=0):
        return (self.cx+x*math.sin(self.a)+y*math.cos(self.a),self.cy-x*math.cos(self.a)*.62+y*math.sin(self.a)*.62-z)
    def box(self,x,y,z,w,l,h,pal=STEEL):
        b=[self.p(x-w/2,y-l/2,z),self.p(x+w/2,y-l/2,z),self.p(x+w/2,y+l/2,z),self.p(x-w/2,y+l/2,z)]
        t=[(a,b-h) for a,b in b]
        for i in sorted(range(4),key=lambda i:(b[i][1]+b[(i+1)%4][1])):
            j=(i+1)%4; poly(self.d,[b[i],b[j],t[j],t[i]],pal[1 if i%2 else 2],pal[0])
        poly(self.d,t,pal[3],pal[0]); line(self.d,[t[3],t[0],t[1]],pal[4])
        # Recessed panels, bevels, rivets and wear are authored in projected material space.
        if w>=7 and l>=6:
            inner=[self.p(x-w/2+2,y-l/2+2,z+h+.1),self.p(x+w/2-2,y-l/2+2,z+h+.1),self.p(x+w/2-2,y+l/2-2,z+h+.1),self.p(x-w/2+2,y+l/2-2,z+h+.1)]
            poly(self.d,inner,pal[2]);line(self.d,[inner[3],inner[0],inner[1]],pal[5])
            for s in (-1,1):
                u,v=self.p(x+s*(w/2-2),y+l/2-2,z+h+1);self.d.point((round(u),round(v)),fill=pal[5])
            for j in range(max(1,int(w*l/70))):
                u,v=self.p(x+math.sin(j*7+x)*w*.35,y+math.cos(j*3+y)*l*.3,z+h+.2);self.d.line((round(u),round(v),round(u+1),round(v)),fill=pal[4])
        if h>7 and w>7:
            a=self.p(x-w*.35,y+l/2,z+h*.35);b=self.p(x+w*.35,y+l/2,z+h*.35);line(self.d,[a,b],pal[0]);line(self.d,[(u,v+1) for u,v in (a,b)],pal[3])
        if w>8:
            for i in (0,2):
                a,b=t[i]; self.d.point((round(a),round(b+1)),fill=pal[5])
    def limb(self,points,width,pal=STEEL):
        ps=[self.p(*p) for p in points]; line(self.d,ps,pal[0],width+2);line(self.d,ps,pal[2],width);line(self.d,[(x-1,y-1) for x,y in ps],pal[4],max(1,width//3))
    def oval(self,x,y,z,rx,ry,pal):
        cx,cy=self.p(x,y,z)
        ellipse(self.d,cx,cy,rx,ry,pal[0]);ellipse(self.d,cx,cy-1,rx-1,ry-1,pal[1]);ellipse(self.d,cx-1,cy-2,rx-2,max(1,ry-3),pal[2]);ellipse(self.d,cx-2,cy-3,max(1,rx-4),max(1,ry-5),pal[3]);line(self.d,[(cx-rx+3,cy-3),(cx-2,cy-ry+2),(cx+rx/2,cy-ry+3)],pal[4])

def player():
    a=Atlas('player/soldier',1024)
    for dr in range(8):
        for f in range(8):
            p=Painter(96,dr*TAU/8); gait=math.sin(f*TAU/8)
            for side in sorted((-1,1),key=lambda s:p.p(s*7,0)[1]):
                step=gait*side*6
                p.box(side*6,step,0,9,13,7)
                p.limb([(side*6,step,7),(side*7,step*.6,16),(side*6,0,23)],6)
                p.box(side*6,step*.5,12,8,7,6)
                p.oval(side*6,step*.5,12,3,3,STEEL)
                p.box(side*6,0,21,10,10,5)
            p.box(0,0,23,17,9,5)
            a.add(f'legs-{dr}-{f}',p.im)
    for dr in range(16):
        angle=dr*TAU/16
        p=Painter(96,angle)
        p.box(0,-6,27,19,9,20)
        for s in (-1,1):
            p.box(s*8,-8,29,4,7,17)
            p.limb([(s*8,-8,43),(s*8,-8,36)],2,['#10181e','#194454','#276477','#308a99','#6cf1d4','#d6ffeb'])
        a.add(f'pack-{dr}',p.im)
        p=Painter(96,angle)
        p.box(0,0,28,21,13,15)
        p.box(0,4,34,16,7,7)
        p.box(0,6,28,16,5,4)
        for s in (-1,1):
            p.box(s*15,0,36,11,13,9)
            p.box(s*9,5,24,6,6,6,['#181e20','#343935','#5a604d','#7a7b5b','#a4a17a','#c5bd8b'])
        # Cartridge belt and a distinctive amber unit marking.
        for j in range(5): p.box(-6+j*3,8,31+j*.8,2,2,4,['#27251d','#5d4d2c','#93703b','#c49a50','#e6c57c','#fff1b5'])
        x,y=p.p(-15,0,45);line(p.d,[(x-2,y),(x+2,y)],'#f4c15a',2)
        a.add(f'torso-{dr}',p.im)
        p=Painter(96,angle);p.box(0,0,43,16,14,10)
        p.box(0,-2,51,12,10,4);p.box(-9,0,45,3,6,6);p.box(9,0,45,3,6,6)
        a.add(f'head-{dr}',p.im)
        p=Painter(96,angle)
        p.limb([(-6,7,48),(0,8,47),(6,7,48)],3,['#102530','#174c5a','#237788','#46c9cc','#91fff0','#d9fff0'])
        a.add(f'visor-{dr}',p.im)
    a.save()

def weapons():
    a=Atlas('weapons/arsenal',2048)
    for typ in range(15):
        for dr in range(16):
            p=Painter(96,dr*TAU/16); l=[25,19,26,33,38,30,31,35,28,25,37,26,33,32,29][typ]
            p.limb([(-13,1,36),(-12,12,31),(-2,17,34)],5);p.limb([(13,0,36),(15,9,30),(7,9,34)],5)
            gun=['#0d151b','#1a252d','#30404b','#4b6069','#839097','#c4ceca']
            p.box(3,10,31,7,l*.58,7,gun); p.box(3,10+l*.42,34,3,l*.55,3,gun)
            p.box(3,7,26,4,6,7,gun);p.box(3,12,39,3,7,3,gun)
            if typ in (3,7):
                for s in (-1,0,1):p.box(3+s*3,26,33,2,17,3,gun)
                p.box(3,29,33,12,3,4,gun)
            if typ in (5,6,10,11,13):
                for j in range(4):p.box(0,11+j*3,37,2,2,3,['#13242a','#175057','#267e83','#50c5ba','#8bffe2','#d9fff0'])
            if typ in (8,9,12,14):p.box(3,16,33,12,15,10,gun)
            a.add(f'gun-{typ}-{dr}',p.im)
        icon=image(96,64);d=ImageDraw.Draw(icon)
        # Side profile icon avoids reducing the combat arm layer into an unreadable thumbnail.
        poly(d,[(7,25),(19,27),(23,22),(58,22),(65,25),(84,25),(89,28),(84,32),(62,32),(55,37),(35,37),(29,46),(22,45),(25,34),(17,35),(7,34)],'#131d24','#0a1219')
        d.rectangle((23,24,60,32),fill='#4d616b');line(d,[(24,23),(58,23),(63,26)],'#9da6a1');d.rectangle((62,27,89,30),fill='#8a9698')
        poly(d,[(35,32),(45,32),(47,44),(38,44)],'#344854','#15232b');line(d,[(38,34),(40,41)],'#748281');d.rectangle((34,17,51,21),fill='#24343d');line(d,[(35,17),(50,17)],'#b5b5a1')
        for j in range(7):d.line((27+j*4,25,27+j*4,29),fill='#1f303b')
        line(d,[(8,26),(16,28),(16,32),(9,32)],'#73818b');d.rectangle((51,27,54,29),fill='#deb373')
        if typ in (3,7):
            for y in (24,28,32):d.line((55,y,90,y),fill='#71808b',width=2)
            d.rectangle((75,23,79,34),fill='#a4a58d');d.rectangle((22,32,32,44),fill='#575f58')
        if typ in (5,6,10,11,13):
            for x in range(28,58,5):d.rectangle((x,25,x+2,29),fill='#72e0cb' if typ!=13 else '#caa1f4')
        if typ in (8,9,12,14):
            d.rectangle((19,19,68,34),fill='#485b61',outline='#8b9b98');d.rectangle((64,21,75,32),fill='#1b2a31');line(d,[(22,21),(60,21)],'#adb1a0')
        a.add(f'icon-{typ}',icon)
    a.save()

BUG_COLORS=[SHELL,['#1c1820','#38272d','#663b44','#985859','#ca8b6b','#efbc8d'],['#171c22','#293742','#435563','#697d87','#9baaaa','#d3cdaf'],['#15251f','#294234','#466c48','#73984b','#a9c66b','#e1eb9b'],['#291921','#582c30','#8c3e37','#c46648','#ed9a61','#ffe6a1'],['#1c1d25','#393947','#595965','#7c8186','#a3b3ad','#dde3c3'],['#23192a','#493354','#725778','#a07b9a','#d5afbb','#f3dfcd'],['#241a17','#503529','#795038','#a57a4d','#d6a86e','#f6d9a1'],['#1c2022','#314846','#4e7162','#72967b','#a1c39b','#dce6bc'],['#24172e','#4c2c59','#754381','#a765b3','#de9acb','#ffdcdf']]
def bug(typ,dr,f,size=64,layer='all'):
    p=Painter(size,dr*TAU/8,cy=size*.58);sc=size/64; pal=BUG_COLORS[typ];phase=f*TAU/6
    # Limbs are projected individually, alternating tripod gait.
    if layer in ('all','legs'):
        for side in (-1,1):
            for j in range(3 if size<200 else 4):
                walk=math.sin(phase+j*math.pi+side)*3*sc
                y=(-11+j*10)*sc; wing=2 if typ==6 else 0
                p.limb([(side*7*sc,y,5*sc),(side*(17+j%2*3)*sc,y-4*sc+walk,7*sc),(side*(23+j%2*3)*sc,y+5*sc+walk,wing*sc)],max(1,int(2*sc)),pal)
                p.oval(side*16*sc,y-4*sc+walk,6*sc,2*sc,2*sc,pal)
        if typ==6:
            for s in (-1,1):
                cx,cy=p.p(s*13,0,18+math.sin(phase)*5)
                poly(p.d,[(cx,cy),(cx+s*19,cy-10),(cx+s*14,cy+9),(cx,cy+5)],(151,182,187,130),'#7896a3')
    if layer in ('all','body'):
        for j,(y,rx,ry,z) in enumerate([(-11,11,12,8),(0,9,10,12),(10,8,7,12)]):
            if typ in (3,4,8) and j==0:rx=14;ry=14
            if typ==1:rx*=.7
            p.oval(0,y*sc,z*sc,rx*sc,ry*sc,pal)
            cx,cy=p.p(0,y*sc,z*sc)
            line(p.d,[(cx,cy-ry*sc+2),(cx+sc,cy+ry*sc-2)],pal[0],max(1,int(sc)))
            for s in (-1,1):
                for k in range(2):line(p.d,[(cx+s*2*sc,cy+(k*4-2)*sc),(cx+s*(rx-2)*sc,cy+(k*4-4)*sc)],pal[4],max(1,int(sc)))
        for s in (-1,1):
            x,y=p.p(s*5*sc,13*sc,15*sc);ellipse(p.d,x,y,2*sc,1*sc,'#ff7445' if typ not in (3,8) else '#baf798')
            p.limb([(s*5*sc,15*sc,8*sc),(s*9*sc,23*sc,5*sc),(s*3*sc,26*sc+math.sin(phase)*2,6*sc)],max(1,int(2*sc)),pal)
        if typ in (3,4,8,9):
            glow=['#89e169','#ff7148','#a4ea7a','#d983eb'][[3,4,8,9].index(typ)]
            for j in range(3):
                x,y=p.p((j-1)*5*sc,-12*sc,18*sc);ellipse(p.d,x,y,2*sc,2*sc,glow)
        if typ in (2,5):
            for s in (-1,1):
                x,y=p.p(s*6*sc,7*sc,21*sc);poly(p.d,[(x,y),(x+s*5*sc,y-9*sc),(x+s*7*sc,y+5*sc)],pal[3],pal[0])
        if typ==1:
            for s in (-1,1):p.limb([(s*6,10,10),(s*20,17,13),(s*12,29,8)],3,pal)
    return p.im
def enemies():
    a=Atlas('enemies/swarm',2048)
    for t in range(10):
        for d in range(8):
            for f in range(6):a.add(f'bug-{t}-{d}-{f}',bug(t,d,f))
    a.save()
    a=Atlas('bosses/dread',2048)
    original=Image.open(ROOT/'source/dread-original.png').convert('RGBA');cw=original.width//4;ch=original.height//2
    for d in range(8):
        for f in range(6):a.add(f'legs-{d}-{f}',bug(5,d,f,256,'legs'))
        body=original.crop(((d%4)*cw,(d//4)*ch,(d%4+1)*cw,(d//4+1)*ch))
        bbox=body.getchannel('A').point(lambda v:255 if v>45 else 0).getbbox()
        if bbox:body=body.crop(bbox)
        body.thumbnail((170,170),Image.Resampling.NEAREST);im=image(256);im.alpha_composite(body,((256-body.width)//2,130-body.height//2));a.add(f'body-{d}',im)
        p=Painter(256,d*TAU/8,256*.58)
        for s in (-1,1):
            p.limb([(s*24,24,36),(s*68,42,26),(s*68,76,12)],12,BUG_COLORS[5])
            p.limb([(s*68,76,12),(s*45,93,8),(s*37,73,14)],9,BUG_COLORS[5])
            p.limb([(s*68,76,12),(s*80,94,8),(s*79,66,14)],9,BUG_COLORS[5])
        a.add(f'claws-{d}',p.im)
    a.save()

def vehicles():
    a=Atlas('vehicles/armor',2048)
    for dr in range(8):
        for f in range(4):
            p=Painter(160,dr*TAU/8,102)
            for s in (-1,1):
                p.box(s*25,0,0,15,72,13)
                for y in range(-33,34,7):p.box(s*25,y+f*1.7,10,15,3,4)
            p.box(0,0,12,45,64,13)
            for s in (-1,1):
                p.box(s*20,0,24,8,63,4)
                for y in (-23,-8,7,22):p.box(s*16,y,25,8,10,3)
                x,y=p.p(s*20,33,21);ellipse(p.d,x,y,3,2,'#f9e9b7')
            p.box(0,-24,25,22,16,3)
            for k in range(6):p.limb([(-9,-29+k*2,29),(9,-29+k*2,29)],1)
            for s in (-1,1):p.box(s*15,-38,18,7,10,8)
            a.add(f'hull-{dr}-{f}',p.im)
    for dr in range(16):
        p=Painter(160,dr*TAU/16,102);p.box(0,0,26,32,32,14);p.box(0,1,39,24,22,4)
        p.box(0,31,32,7,43,7);p.box(0,53,32,11,8,8);p.box(-10,5,42,4,23,4)
        p.box(8,-4,43,9,10,3);p.limb([(12,-12,42),(12,-12,67)],1)
        x,y=p.p(0,7,45);line(p.d,[(x-3,y),(x+3,y)],'#eac46d',2)
        a.add(f'turret-{dr}',p.im)
    # Mech upper body and articulated legs share the same military materials.
    for dr in range(8):
        for f in range(8):
            p=Painter(160,dr*TAU/8,120);g=math.sin(f*TAU/8)*10
            for s in (-1,1):
                p.box(s*19,s*g,0,19,26,9);p.limb([(s*19,s*g,10),(s*22,-s*g,28),(s*16,0,53)],10);p.box(s*22,-s*g,25,15,13,14)
            p.box(0,0,50,39,23,28);p.box(0,2,78,18,13,12)
            p.limb([(-6,10,85),(6,10,85)],3,['#11232c','#1b4857','#27798a','#39bac1','#85ffe5','#eafff4'])
            for s in (-1,1):
                p.box(s*29,1,59,15,20,18);p.box(s*31,18,46,12,29,11)
                for k in (-1,1):p.box(s*31+k*3,34,48,3,18,4)
            a.add(f'mech-{dr}-{f}',p.im)
    a.save()

def effects():
    a=Atlas('effects/fx',1024)
    blast=Image.open(ROOT/'source/explosion-original.png').convert('RGBA');cell=blast.width//4
    for f in range(16):
        im=blast.crop(((f%4)*cell,(f//4)*cell,(f%4+1)*cell,(f//4+1)*cell)).resize((128,128),Image.Resampling.NEAREST)
        a.add(f'explosion-{f}',im)
    for f in range(8):
        k=2+f//2;im=blast.crop(((k%4)*cell,(k//4)*cell,(k%4+1)*cell,(k//4+1)*cell)).resize((64,64),Image.Resampling.NEAREST)
        a.add(f'flame-{f}',im)
    for f in range(4):
        im=image(64);d=ImageDraw.Draw(im);rng=random.Random(f)
        ps=[]
        for j in range(16):
            an=j*TAU/16;r=rng.randint(8,12) if j%2 else rng.randint(20,29);ps.append((32+math.cos(an)*r,32+math.sin(an)*r*.6))
        poly(d,ps,'#f39831');ellipse(d,32,32,15,8,'#ffe284');ellipse(d,32,32,9,4,'#ffffe6');a.add(f'muzzle-{f}',im)
    for name,color in [('blood','#5b713e'),('scorch','#241f1d'),('acid','#7da34b'),('dust','#b8a078')]:
        im=image(96);d=ImageDraw.Draw(im);rng=random.Random(52)
        for j in range(40):
            x=48+rng.gauss(0,15);y=48+rng.gauss(0,9);r=rng.randint(2,10);ellipse(d,x,y,r,r*.65,(*mix(color,rng.uniform(.6,1.2)),rng.randint(75,165)))
        a.add(name,im)
    im=image(96,48);d=ImageDraw.Draw(im)
    for r in range(22,0,-1):ellipse(d,48,24,r*1.8,r*.7,(10,16,18,int((23-r)*2.5)))
    a.add('shadow',im)
    im=image(96);d=ImageDraw.Draw(im)
    for r in range(47,0,-1):ellipse(d,48,48,r,r,(255,215,144,int((1-r/48)**2*150)))
    a.add('glow',im)
    for name,c in [('spark','#ffe0a1'),('chip','#75855b'),('shell','#d4b877'),('xp','#6de3ba')]:
        im=image(16);d=ImageDraw.Draw(im)
        if name=='xp':poly(d,[(8,1),(13,7),(8,14),(3,7)],'#24594f');poly(d,[(8,2),(11,7),(8,11),(5,7)],c);line(d,[(8,2),(8,7)],'#d9ffeb')
        else:d.rectangle((5,6,10,9),fill=c);d.line((5,6,10,6),fill='#fff3cc')
        a.add(name,im)
    im=image(64);d=ImageDraw.Draw(im)
    for s in (-1,1):
        for y in range(3,61,7):d.rectangle((32+s*18-4,y,32+s*18+4,y+3),fill=(32,27,22,110))
    a.add('track',im)
    a.save()

def terrain():
    im=image(512,256)
    for tile in range(32):
        t=image(64);d=ImageDraw.Draw(t);base=(103,85,65) if tile<16 else (70,72,65);d.rectangle((0,0,64,64),fill=base)
        rng=random.Random(tile*13)
        for j in range(600):
            x=rng.randrange(64);y=rng.randrange(64);v=rng.choice([-.15,-.08,.06,.12]);c=tuple(int(q*(1+v)) for q in base);d.rectangle((x,y,x+rng.randrange(3),y+rng.randrange(2)),fill=c)
        for j in range(7):
            x=rng.randrange(64);y=rng.randrange(64);d.line((x,y,x+3,y),fill=(143,122,87) if tile<16 else (104,109,98));d.line((x+1,y+1,x+4,y+1),fill=(69,58,46))
        if tile%4==0:
            x=rng.randrange(64);y=0
            for j in range(14):
                nx=x+rng.randint(-7,7);ny=y+5;line(d,[(x,y),(nx,ny)],(59,50,41));x=nx;y=ny
        if tile>=24:
            d.rectangle((0,0,63,63),outline='#404845');d.line((1,1,62,1),fill='#77796a');d.rectangle((6,6,8,8),fill='#a1a18a')
            if tile==31:
                for j in range(-60,80,16):poly(d,[(j,0),(j+6,0),(j+70,64),(j+64,64)],'#c4a254')
        im.alpha_composite(t,((tile%8)*64,(tile//8)*64))
    im.save(ROOT/'tiles/desert.png')
    # Explicit map data: broken landing strip, maintenance yard, organic sand around it.
    rng=random.Random(741);grid=[]
    for y in range(48):
        row=[]
        for x in range(48):
            road=(19<=x<=26 or 20<=y<=26);i=rng.randrange(16,24) if road else rng.randrange(16)
            if 21<=x<=24 and 21<=y<=24:i=24+rng.randrange(7)
            if x in (19,26) and 17<y<31:i=31
            row.append(i)
        grid.append(row)
    (ROOT/'tiles/map.json').write_text(json.dumps({'width':48,'height':48,'tileSize':64,'data':grid}))

def props():
    source=Image.open(ROOT/'source/props-original.png');a=Atlas('environment/props',1024)
    sizes=[(240,230),(240,210),(340,280),(210,245),(200,180),(160,165),(175,190),(115,115)]
    for i,name in enumerate(['wreck','container','transport','antenna','wall','crates','nest','barrel']):
        im=source.crop(((i%4)*384,(i//4)*512,(i%4+1)*384,(i//4+1)*512))
        # Generated alpha is preserved. Cell bounds remove neighboring sprites.
        bbox=im.getchannel('A').point(lambda v:255 if v>80 else 0).getbbox()
        if bbox:im=im.crop(bbox)
        im.thumbnail(sizes[i],Image.Resampling.NEAREST);a.add(name,im)
    a.save()
    bg=Image.open(ROOT/'source/hangar-original.png').convert('RGB');bg.save(ROOT/'environment/hangar.jpg',quality=92)
    hero=Image.open(ROOT/'source/vanguard-original.png').convert('RGBA')
    bbox=hero.getchannel('A').point(lambda v:255 if v>30 else 0).getbbox()
    if bbox:hero=hero.crop(bbox)
    hero.thumbnail((192,240),Image.Resampling.NEAREST)
    hero.save(ROOT/'player/hangar-vanguard.png')
    icon=image(512);d=ImageDraw.Draw(icon);d.rectangle((0,0,512,512),fill='#111c25');poly(d,[(256,50),(435,140),(406,348),(256,461),(106,348),(77,140)],'#d6ae65');poly(d,[(256,77),(407,155),(382,332),(256,429),(130,332),(105,155)],'#192b38')
    d.rectangle((159,185,353,255),fill='#425868');poly(d,[(159,255),(256,310),(353,255),(330,343),(256,384),(182,343)],'#617583');d.rectangle((174,218,338,241),fill='#6be5db');d.rectangle((246,126,265,179),fill='#dab370')
    for s in (192,512):icon.resize((s,s),Image.Resampling.NEAREST).save(ROOT/f'ui/icon-{s}.png')

def audio():
    rate=22050;rng=random.Random(741)
    specs={'rifle':(.16,180),'smg':(.10,240),'shotgun':(.28,75),'heavy':(.23,105),'sniper':(.45,62),'energy':(.27,660),'gatling':(.12,125),'flame':(.32,80),'grenade':(.7,48),'rail':(.6,960),'electric':(.3,1400),'missile':(.5,120),'plasma':(.55,330),'explosion':(1.0,42),'reload':(.42,1800),'hit':(.1,190),'pickup':(.17,800),'level':(.8,550),'siren':(1.5,480),'engine':(1.2,45),'step':(.09,85),'bug':(.32,320),'victory':(1.5,440),'defeat':(1.5,165)}
    for name,(dur,freq) in specs.items():
        b=[];last=0
        for i in range(int(rate*dur)):
            t=i/rate;env=(1-t/dur)**2;noise=rng.uniform(-1,1);last=.72*last+.28*noise
            tonal=name in ('pickup','level','victory','defeat','siren','energy','rail','plasma','electric')
            f=freq*(1+t*2 if tonal else math.exp(-t*9))
            if name=='siren':f=freq+150*math.sin(t*9)
            if name in ('level','victory'):f=freq*[1,1.25,1.5,2][min(3,int(t/dur*4))]
            tone=math.sin(TAU*f*t)
            v=(tone*.65+noise*.1) if tonal else (tone*.25+last*.65+noise*.3)
            b.append(struct.pack('<h',max(-32768,min(32767,int(v*env*26000)))))
        with wave.open(str(ROOT/f'audio/{name}.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(b''.join(b))

if __name__=='__main__':
    player();weapons();enemies();vehicles();effects();terrain();props();audio()
    (ROOT/'player/animations.json').write_text(json.dumps({'directions':8,'aimDirections':16,'walk':{'frames':8,'fps':12},'run':{'frames':8,'fps':18},'idle':{'frames':8,'fps':6,'layerMotion':'breath'},'shoot':{'frames':4,'fps':24,'layerMotion':'recoil'},'reload':{'frames':10,'fps':10,'layerMotion':'magazine'},'hit':{'frames':4,'fps':30},'dodge':{'frames':8,'fps':30},'switch':{'frames':8,'fps':20},'throw':{'frames':8,'fps':20},'death':{'frames':12,'fps':12},'pivot':[48,72]}))
