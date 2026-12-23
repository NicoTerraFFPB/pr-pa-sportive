# Corps 3D de l'appli : une image neutre par vue, une couche par muscle (opacite = sollicitation)
import numpy as np
from PIL import Image
W0,H0=760,1500
hx=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)],'f4')
F={'epaules':(.2,1.385,.05,.07),'pecs':(.075,1.33,.07,.042),'bras':(.252,1.24,.034,.085),'avantbras':(.318,.99,.04,.10),'abdos':(0,1.07,.055,.13),'obliques':(.103,1.05,.026,.10),'quadriceps':(.115,.67,.058,.15),'tibias':(.12,.33,.036,.12)}
B={'epaules':F['epaules'],'bras':F['bras'],'avantbras':F['avantbras'],'dos':(.085,1.29,.07,.12),'lombaires':(.035,1.03,.045,.08),'fessiers':(.07,.875,.06,.058),'ischios':(.108,.66,.052,.13),'mollets':(.118,.35,.042,.09)}
def L(n,v):v=np.array(v,'f4');v/=np.linalg.norm(v);return np.clip(n@v,0,1)
sheet=Image.new('RGB',(380*4,750),'#EDEFF1')
for fem in(0,1):
  for back in(0,1):
    d=np.load(f'/tmp/b{fem}{back}.npz');idx,p,n,ao=[d[k] for k in('idx','p','n','ao')]
    wx=np.interp(p[:,1],[0,.3,.6,.85,.95,1.08,1.2,1.4,1.52,1.6,1.8],[.93,.9,.95,1.02,1.0,.80,.80,.83,.86,.92,.92]) if fem else 1
    if fem:t=np.clip((np.abs(p[:,0])-.165)/.045,0,1)*np.clip((p[:,1]-.70)/.05,0,1);t=t*t*(3-2*t);wx=wx*(1-t)+.84*t
    ax=np.abs(p[:,0])/wx;y=p[:,1]
    sh=(.42+.55*L(n,(-.55,.6,.65))+.16*L(n,(.8,.2,.5))+.08*L(n,(0,1,.15)))*(.55+.5*ao)
    base=np.tile(hx('D9DEE4'),(len(idx),1))
    dark=(y<.955)&(y>.775+.25*np.clip(.1-ax,0,.1))&~((ax>.17)&(y<.9)&(ax>.185))&(ax<.21)
    if fem:dark|=(y>1.215)&(((y<1.335+(ax/.09)**2*.045)&(ax<.158-np.clip(y-1.30,0,1)*.55))|((ax>.062)&(ax<.098)&(y>1.3)&(y<1.50)))
    base[dark]=hx('363D46')
    def save(rgb,a,name,w,q):
        o=np.zeros((H0*W0,4),'f4');o[idx,:3]=np.clip(rgb,0,1);o[idx,3]=a
        pm=o.copy();pm[:,:3]*=o[:,3:]
        im=[Image.fromarray(pm[:,c].reshape(H0,W0)).resize((w,w*H0//W0),Image.LANCZOS) for c in range(4)]
        m=np.stack([np.asarray(i) for i in im],-1);al=np.clip(m[...,3:],0,1);m[...,:3]=np.where(al>.003,m[...,:3]/np.maximum(al,.003),0);m[...,3:]=al
        im=Image.fromarray((np.clip(m,0,1)*255+.5).astype('u1'));im.save('out/'+name,quality=q,method=6);return im
    pre=('f' if fem else 'h')+('d' if back else 'f')
    im=save(base*sh[:,None],1,pre+'.webp',570,86)
    hot=hx('C92C64' if fem else 'DE4A1C')
    for k,(cx,cy,sx,sy) in (B if back else F).items():
        a=np.exp(-((ax-cx)/sx)**2-((y-cy)/sy)**2);a[a<.02]=0
        l=save(hot*(sh*1.12)[:,None],a*.95,f'{pre}-{k}.webp',285,70)
        im.alpha_composite(l.resize(im.size,Image.BICUBIC).point(lambda v:v))
    sheet.paste(im.resize((380,750)),((fem*2+back)*380,0),im.resize((380,750)))
sheet.save('/tmp/sheet.png')
