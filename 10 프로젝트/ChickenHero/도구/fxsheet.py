import numpy as np, sys
from PIL import Image
C=256; N=8; SS=2; S=C*SS
rng=np.random.default_rng(5)
y,x=np.mgrid[0:S,0:S]; x=(x+.5)/S*2-1; y=1-(y+.5)/S*2
r=np.hypot(x,y); th=np.arctan2(y,x)
def ss(a,b,v): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def noise(freq,seed,oct=3,tile=False):
    g=np.random.default_rng(seed); out=np.zeros((S,S)); amp=1; tot=0
    for o in range(oct):
        f=int(freq*2**o)+2; grid=g.random((f+1,f+1)).astype(np.float32)
        out+=amp*np.asarray(Image.fromarray(grid).resize((S,S),Image.BICUBIC)); tot+=amp; amp*=.5
    return np.clip(out/tot,0,1)
def edge(h): return h*ss(1.0,.93,np.maximum(abs(x),abs(y)))
def seg(ax,ay,bx,by):
    dx,dy=bx-ax,by-ay; t=np.clip(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy+1e-9),0,1); return np.hypot(x-ax-t*dx,y-ay-t*dy)
cells={}
def put(row,col,h): cells[(row,col)]=np.clip(edge(h),0,1)
put(0,0,np.clip(1-r,0,1)**1.7)
put(0,1,ss(.92,.80,r)*(.55+.45*ss(.8,.1,r)))
put(0,2,np.exp(-((r-.82)/.05)**2)+.35*ss(.82,.45,-r+1.64)*ss(.35,.82,r)*(r<.82))
put(0,3,np.exp(-((r-.7)/.13)**2)*(.6+.4*noise(5,3)))
star=np.clip(1-(abs(x)**.5+abs(y)**.5),0,1); put(0,4,np.clip(star*2.6,0,1)+.35*np.clip(1-r*1.6,0,1)**2)
t=(y+1)/2; w=.05+.55*t**1.5; tail=np.clip(1-abs(x)/w,0,1)**.8*ss(0,.55,t)*ss(1,.86,np.hypot(x/.62,(y-.38)/.6)*(y>.38)+(y<=.38)*0)
put(0,5,tail*(.75+.4*t)*(.8+.35*noise(4,8)))
a=np.mod(th+np.pi,2*np.pi)/(2*np.pi); ww=.30*np.sin(np.pi*np.clip(a*1.35,0,1))**.8
put(0,6,np.clip(1-abs(r-.72+ww*.35)/(ww*.5+1e-3),0,1)**.7*ss(0,.12,a)*ss(.74,.55,a)*(.55+.6*ss(.05,.6,a)))
q=np.maximum(abs(x)*2.6+np.where(y>0,y*.95,-y*1.7),0); put(0,7,ss(1,.9,q)*(.5+.25*(x*1.0<y*.12)+.35*ss(.5,.1,q)))
for k in range(8):
    p=k/7; n=noise(4,20)*.6+noise(8,21+k)*.4
    yy=(y+.75)/(1.55); wid=(.52-.18*p)*np.sin(np.pi*np.clip(yy,0,1)**.62)**.8
    sway=.16*np.sin(yy*4+k*1.1)*yy
    h=1-abs(x-sway)/(wid+1e-3); h=np.clip(h,0,1)*ss(0,.12,yy)*ss(1.05,.6,yy+(n-.5)*.7)
    h=h*1.25-(n-.35)*(.5+p*1.5)*ss(.0,.9,yy+.15*p); put(1,k,np.clip(h,0,1)*(1-.35*p)*ss(.02,.25,1-abs(x-sway)/(wid+.12))*ss(1.08,.98,yy))
blobs=[(np.cos(i*2.399)*.42*np.sqrt((i+.5)/11),np.sin(i*2.399)*.42*np.sqrt((i+.5)/11),.30+.13*rng.random()) for i in range(11)]
for k in range(8):
    p=k/7; g=.45+.62*(1-(1-p)**2); f=np.zeros((S,S))
    for i,(bx,by,br) in enumerate(blobs):
        d=np.hypot(x-bx*g*1.55,y-by*g*1.55); f=np.maximum(f,np.clip(1-d/(br*g*1.5),0,1)*(1 if i%2 else .92))
    n=noise(5,40); h=np.clip(f*1.22,0,1)*(.8+.35*n)
    hole=ss(p*1.12-.12,p*1.12+.1,n*.62+f*.5) if p>.25 else 1
    put(2,k,h*hole*(1.15-.55*p))
for k in range(4):
    f=np.zeros((S,S)); g2=np.random.default_rng(60+k)
    for i in range(9):
        an=g2.random()*6.28; rr=g2.random()*.42; br=.28+g2.random()*.2
        d=np.hypot(x-np.cos(an)*rr,y-np.sin(an)*rr); lit=.5+.5*((-(x-np.cos(an)*rr)*.4+(y-np.sin(an)*rr)*.8)/br)
        m=ss(1,.88,d/br); f=np.where(m>.02,np.maximum(f*(1-m)*.98,m*(.42+.33*np.clip(lit,0,1))) if i else m*(.42+.33*lit),f)
    put(3,k,f)
for k in range(4):
    n=noise(3+k,80+k,4); put(3,4+k,np.clip((1-r)*1.5,0,1)*ss(.28,.75,n+.25*(1-r))*.75)
for k in range(8):
    g2=np.random.default_rng(100+k); h=np.zeros((S,S))
    def bolt(ax,ay,bx,by,depth,wd,am):
        global h
        pts=[(ax,ay),(bx,by)]; d=am
        for _ in range(depth):
            q=[pts[0]]
            for (px,py),(qx,qy) in zip(pts,pts[1:]):
                L=np.hypot(qx-px,qy-py); o=(g2.random()-.5)*d; q+=[((px+qx)/2-(qy-py)/L*o,(py+qy)/2+(qx-px)/L*o),(qx,qy)]
            pts=q; d*=.55
        for (px,py),(qx,qy) in zip(pts,pts[1:]):
            s=seg(px,py,qx,qy); h=np.maximum(h,np.maximum(ss(wd*1.5,wd*.5,s),np.exp(-(s/(wd*3.2))**2)*.5))
        return pts
    pts=bolt(-1.02,0,1.02,0,4,.055,.75)
    for b in range(3):
        px,py=pts[2+int(g2.random()*(len(pts)-5))]; an=(g2.random()-.5)*2.4; L=.25+g2.random()*.3; bolt(px,py,np.clip(px+np.cos(an)*L,-.9,.9),np.clip(py+np.sin(an)*L*1.3,-.85,.85),3,.026,.3)
    cells[(4,k)]=np.clip(h*ss(1,.9,abs(y)),0,1)
crack=np.zeros((S,S)); g2=np.random.default_rng(7)
for i in range(11):
    an=i/11*6.283+g2.random()*.35; px=py=0.
    for j in range(5):
        an+=(g2.random()-.5)*.8; L=.09+g2.random()*.11; qx,qy=px+np.cos(an)*L,py+np.sin(an)*L; crack=np.maximum(crack,ss(.045-.007*j,.01,seg(px,py,qx,qy))); px,py=qx,qy
n=noise(4,130); frost=np.zeros((S,S))
for i in range(26):
    an=i/26*6.283; L=.62+.33*g2.random(); d=seg(0,0,np.cos(an)*L,np.sin(an)*L); tt=np.clip((x*np.cos(an)+y*np.sin(an))/L,0,1); frost=np.maximum(frost,ss(.10*(1-tt)+.004,.0,d)*.8)
put(5,0,np.clip(ss(.80,.55,r+(n-.5)*.35)*.34+frost*ss(.2,.7,r)*.65+np.exp(-((r-.62-(n-.5)*.2)/.05)**2)*.25,0,1))
rune=np.exp(-((r-.88)/.018)**2)+np.exp(-((r-.70)/.012)**2)
for i in range(6):
    an=i*np.pi/3; rune=np.maximum(rune,ss(.022,.006,seg(0,0,np.cos(an)*.62,np.sin(an)*.62)))
    for f0 in(.28,.45):
        for sg in(-1,1): rune=np.maximum(rune,ss(.02,.005,seg(np.cos(an)*f0,np.sin(an)*f0,np.cos(an)*f0+np.cos(an+sg*.9)*.17,np.sin(an)*f0+np.sin(an+sg*.9)*.17)))
put(5,1,rune)
put(5,2,np.clip(ss(.85,.2,r+(n-.5)*.5)*.62+crack*.55*ss(.95,.5,r),0,1))
g2=np.random.default_rng(12); m=.30/(r*r+.02)
for i in range(9):
    an=i/9*6.283+g2.random()*.5; L=.42+g2.random()*.22; sz=.035+.035*g2.random(); m=m+sz/((x-np.cos(an)*L)**2+(y-np.sin(an)*L)**2+.004)
sp=ss(1.35,1.75,m*ss(1.0,.72,r))
for i in range(6):
    an=i/6*6.283+.4+g2.random()*.5; L=.80+g2.random()*.06; sz=.04+.035*g2.random(); sp=np.maximum(sp,ss(sz,sz*.7,np.hypot(x-np.cos(an)*L,y-np.sin(an)*L)))
put(5,3,sp*(.42+.25*ss(.3,.75,noise(5,140))))
put(5,4,np.clip(np.exp(-((r-.72)/.09)**2)*.8+.22*(r<.72)+ss(.17,.08,np.hypot(x+.28,y-.32)),0,1))
fl=np.zeros((S,S))
for i in range(6):
    an=i*np.pi/3+np.pi/6; fl=np.maximum(fl,ss(.075,.03,seg(0,0,np.cos(an)*.78,np.sin(an)*.78)))
    for sg in(-1,1): fl=np.maximum(fl,ss(.06,.025,seg(np.cos(an)*.45,np.sin(an)*.45,np.cos(an)*.45+np.cos(an+sg*.8)*.27,np.sin(an)*.45+np.sin(an+sg*.8)*.27)))
put(5,5,fl*.9)
lf=np.maximum(np.hypot(x-.42,y)/.98,np.hypot(x+.42,y)/.98); put(5,6,ss(.93,.88,lf)*(.45+.25*(x>0))+ss(.03,.01,abs(x))*(abs(y)<.7)*.25)
sr=.42+.40*abs(np.cos(th*4+.3))**3*(1+.25*np.sin(th*3)); put(5,7,ss(sr+.03,sr-.05,r)*(.5+.6*ss(sr,.05,r)))
for k in range(8):
    ph=k/8*2*np.pi; ex,ey=x/.93,y/.36; er=np.hypot(ex,ey); et=np.arctan2(ey,ex); a=np.mod(et-ph,2*np.pi)/(2*np.pi)
    wd=.05+.16*a; band=np.clip(1-abs(er-.80)/wd,0,1)**.6*ss(.05,.5,a)*ss(1,.93,a)
    a2=np.mod(et-ph-2.6,2*np.pi)/(2*np.pi); band2=np.clip(1-abs(er-.62)/(.02+.08*a2),0,1)*ss(.3,.8,a2)*ss(1,.93,a2)*.7
    front=.62+.38*ss(.1,-.3,ey); put(6,k,np.maximum(band,band2)*front)
for k in range(8):
    p=k/7; g2=np.random.default_rng(170); h=np.zeros((S,S)); grow=min(1,.35+p*2.2); fade=ss(1.15,.6,p)
    for i in range(12):
        an=i/12*6.283+(g2.random()-.5)*.3; L=(.55+.4*g2.random())*grow; c0,s0=np.cos(an),np.sin(an); u=(x*c0+y*s0)/L; v=abs(-x*s0+y*c0); wd=.12*np.where(u<.35,np.clip(u/.35,0,1),(1-u)/.65); side=(-x*s0+y*c0)>0
        m=ss(wd+.006,wd-.012,v)*(u>0)*(u<1); h=np.maximum(h,m*np.where(side,.48,.82))
    put(7,k,h*ss(p*.9-.1,p*.9+.12,noise(6,171)+.25) if p>.4 else h)
sheet=np.zeros((C*N,C*N),np.float32)
for (a,b),h in cells.items(): sheet[a*C:(a+1)*C,b*C:(b+1)*C]=h.reshape(C,SS,C,SS).mean((1,3))
Image.fromarray((np.clip(sheet,0,1)*255).astype('uint8'),'L').save(sys.argv[1])
v=np.clip(sheet,0,1)[...,None]; col=np.array([1,.45,.1]); core=ss2=np.clip((v-.55)/.4,0,1); rgb=(col*col*(1-np.clip(v*2,0,1))+col*np.clip(v*2,0,1))*(1-core)+core; al=np.clip(v*3,0,1)
bg=np.array([.75,.65,.5]); Image.fromarray(((rgb*al+bg*(1-al))*255).astype('uint8')).resize((1536,1536)).save(sys.argv[2])
