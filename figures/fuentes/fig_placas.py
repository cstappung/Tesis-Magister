# Placas del prototipo (Cap. 7). Usa las imagenes exportadas de Altium, que no estan en el repositorio.
# Quita el fondo del visor de Altium. Dentro de la placa solo se vacian las perforaciones grandes.
import numpy as np
from PIL import Image
from scipy import ndimage as nd
S='placas/'
def car(n):
    im=Image.open(S+'z/'+n+'.png')
    if im.mode=='RGBA': b=Image.new('RGB',im.size,'white'); b.paste(im,mask=im.split()[3]); im=b
    return np.asarray(im.convert('RGB')).astype(int)
# nombre: (caja de la placa x0,y0,x1,y1), columnas de fondo, recorte vertical
C={'HB_T_Type_5R_superior':((36,36,2586,1684),(2,10),None),'HB_T_Type_5R_inferior':((82,36,2628,1684),(2,10),None),
   'GD_V3_superior':((510,163,2326,2622),(2,10),None),'FPGA_superior':((0,243,2668,2018),(2800,2840),(243,2192)),'T_Type_DC_BUS_superior':((0,400,2845,2408),None,(402,2406))}
for n,(b,cf,rv) in C.items():
    a=car(n)
    if cf:
        ref=np.median(a[:,cf[0]:cf[1]],axis=1)[:,None,:]; m=np.abs(a-ref).max(2)<=16; d=np.zeros(m.shape,bool); d[b[1]:b[3],b[0]:b[2]]=True
        l,k=nd.label(m&d); ar=np.bincount(l.ravel()); g=np.zeros(k+1,bool)
        for i,sl in enumerate(nd.find_objects(l),1):
            hh,ww=(sl[0].stop-sl[0].start),(sl[1].stop-sl[1].start); g[i]=ar[i]>400 and .85<hh/ww<1.18 and .72<ar[i]/(hh*ww)<.84
        m=(m&~d)|g[l]; m=nd.binary_dilation(m,iterations=2)&(~d|nd.binary_dilation(g[l],iterations=2)); a[m]=255
    if rv: a=a[rv[0]:rv[1]]
    r=np.where((a<245).any(2)); a=a[r[0].min():r[0].max()+1,r[1].min():r[1].max()+1]; print(n,a.shape)
    Image.fromarray(a.astype('uint8')).save(S+'l_'+n+'.png')


# ======== figuras
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'.')
from estilo import *
from PIL import Image
from scipy import ndimage as nd
from matplotlib.patches import Rectangle
revista(); S='placas/'; OUT=sys.argv[1]
cP,cO,cN,cS,cSe,c12,c33,cG='#cc3b33','#2f9a68','#1f66b3','#e8982e','#8a8a8a','#8e6bb8','#5bb8c9','#a88a3c'
def car(n): return np.asarray(Image.open(S+n+'.png').convert('RGB'))
def red(a,k): im=Image.fromarray(a); return np.asarray(im.resize((im.width//k,im.height//k),Image.LANCZOS))
def rot(ax,t,xy,xt,ha='center',va='center',c='k'):
    ax.annotate(t,xy,xt,ha=ha,va=va,fontsize=8,annotation_clip=False,linespacing=1.05,color=c,arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=.7,color='k',shrinkA=1,shrinkB=0),zorder=9)
def base(fig,x,y,w,shape):
    h=w*shape[0]/shape[1]; W,H=fig.get_size_inches(); ax=fig.add_axes([x/W,y/H,w/W,h/H]); ax.set_xlim(0,shape[1]); ax.set_ylim(shape[0],0); ax.axis('off'); return ax,h
def foto(fig,x,y,w,n,dpi=300):
    a=car(n); ax,h=base(fig,x,y,w,a.shape); k=max(1,int(a.shape[1]/(w*dpi))); im=Image.fromarray(a).resize((int(w*dpi),int(h*dpi)),Image.LANCZOS)
    ax.imshow(np.asarray(im),extent=(0,a.shape[1],a.shape[0],0),interpolation='none'); ax.set_xlim(0,a.shape[1]); ax.set_ylim(a.shape[0],0); return ax,h
def comp(m,amin=400,cie=3):
    m=nd.binary_closing(m,iterations=cie); l,k=nd.label(m); ar=np.bincount(l.ravel()); return l,[i for i in np.argsort(-ar) if i and ar[i]>amin]
def hexa(c): return [int(c[i:i+2],16) for i in (1,3,5)]
def pinta(l,reg,fondo='#f1f1f1'):
    o=np.zeros(l.shape+(3,),'uint8')+np.array(hexa(fondo),'uint8')
    for i,c in reg: o[l==i]=hexa(c)
    return o
def sv(f,n): f.savefig(OUT+n+'.pdf',dpi=300,bbox_inches='tight',pad_inches=.03); f.savefig(S+n+'.png',dpi=170,bbox_inches='tight',pad_inches=.03); plt.close(f)
def titulo(ax,t,sh,dy=.09): ax.text(sh[1]/2,sh[0]*(1+dy),t,ha='center',va='top',fontsize=9)

# ---------------- 1. placa de potencia
f=plt.figure(figsize=(5.93,5.95)); w=4.45; ax,h=foto(f,.62,2.33,w,'l_HB_T_Type_5R_superior'); sh=(h/w*2618,2618)
B=1652
rot(ax,'salidas a, b y c',(1155,20),(1155,-130)); 
for x in (878,1436): ax.annotate('',(x,20),(1155+(x-1155)*.28,-95),arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=.7,color='k'),annotation_clip=False)
rot(ax,'una placa de gate\ndrivers por fase',(410,330),(250,-150)); rot(ax,'conectores a la\nplaca de control',(2560,560),(2790,640),ha='left')
rot(ax,'medición de\ntemperatura',(140,470),(-60,560),ha='right'); rot(ax,'condensadores\ncerámicos',(530,1135),(-60,1120),ha='right')
rot(ax,'condensadores de película',(480,1560),(480,B+120)); rot(ax,'P, O y N',(1155,1640),(1155,B+120)); [ax.annotate('',(x,1640),(1155+(x-1155)*.28,B+85),arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=.7,color='k'),annotation_clip=False) for x in (878,1436)]; rot(ax,'condensadores de película',(1950,1560),(1950,B+120))
ax.text(1309,B+205,'(a) Vista superior',ha='center',va='top',fontsize=9)
R=[]
def hb(n,esp=False):
    a=np.asarray(Image.open(S+'z/HB_T_Type_5R_'+n+'.png').convert('RGB')).astype(int); a=a[:,::-1] if esp else a; return a[...,0],a[...,1],a[...,2]
tam=lambda l,i:(l==i).sum()>15000
r,g,b=hb('pistas_superior'); l,o=comp((r>190)&(g<100)&(b<100),200,3); R.append(('(b) Superior',pinta(l,[(o[0],cN)]+[(i,cSe) for i in o[1:]])))
r,g,b=hb('capa2_GND'); l,o=comp((r>120)&(g>95)&(b<70),200,2); R.append(('(c) Interna 1',pinta(l,[(i,cG if tam(l,i) else cSe) for i in o])))
r,g,b=hb('capa3_Vcc'); l,o=comp((g>130)&(b>150)&(r<120),200,2); R.append(('(d) Interna 2',pinta(l,[(o[0],cO),(o[1],c12)]+[(i,cSe) for i in o[2:]])))
r,g,b=hb('pistas_inferior',True); l,o=comp((b>190)&(r<90)&(g<90),200,2); R.append(('(e) Inferior',pinta(l,[(o[0],cP),(o[1],c33)]+[(i,cS) for i in o[2:5]]+[(i,cSe) for i in o[5:]])))
for i,(t,p) in enumerate(R):
    p=p[36:1700,36:2590]; x,_=base(f,.02+i*1.495,.8,1.42,p.shape); x.imshow(np.asarray(Image.fromarray(p).resize((600,int(600*p.shape[0]/p.shape[1])),Image.LANCZOS)),extent=(0,p.shape[1],p.shape[0],0)); x.add_patch(Rectangle((0,0),p.shape[1],p.shape[0],fc='none',ec='k',lw=.7,clip_on=False)); x.text(p.shape[1]/2,p.shape[0]*1.06,t,ha='center',va='top',fontsize=9)
le=f.add_axes([0,.01,1,.075]); le.axis('off'); le.set_xlim(0,5.93); le.set_ylim(0,2)
for k,(c,t) in enumerate([(cP,'P'),(cO,'O'),(cN,'N'),(cS,'salidas a, b y c'),(cG,'tierra de señales'),(c12,'12 V'),(c33,'3.3 V'),(cSe,'señales y pads')]):
    x0=(.75,1.75,2.75,3.85)[k%4] if k<4 else (.35,1.95,2.85,3.85)[k%4]; y0=1.28 if k<4 else .28; le.add_patch(Rectangle((x0,y0),.2,.42,fc=c,ec='k',lw=.4)); le.text(x0+.27,y0+.21,t,fontsize=8,va='center')
sv(f,'fig_placa_potencia')

# ---------------- 2. driver
f=plt.figure(figsize=(5.93,3.9)); ax,h=foto(f,.72,.35,2.45,'l_GD_V3_superior'); K=3.389; q=lambda x,y:(x*K,y*K)
rot(ax,'fuente\naislada',q(45,190),q(-22,215),ha='right'); rot(ax,'gate\ndriver',q(150,630),q(-22,470),ha='right'); rot(ax,'resistencias\nde compuerta',q(165,275),q(-22,330),ha='right')
rot(ax,'al módulo',q(118,322),q(-22,400),ha='right') if False else None
rot(ax,'compuertas',q(462,275),q(330,-22)); ax.annotate('',q(120,300),q(275,-14),arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=.7,color='k'),annotation_clip=False) if False else None
rot(ax,'señales',q(552,30),q(520,-22)); rot(ax,'luces de estado',q(312,700),q(312,772)); 
ax.text(1959/2,2541*1.075,'(a) Vista superior',ha='center',va='top',fontsize=9)
a=np.asarray(Image.open(S+'z/GD_V3_capa2_GND.png').convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]; m=(r>120)&(r<200)&(g>95)&(b<70); m=nd.binary_opening(m,iterations=2); m=nd.binary_closing(np.pad(m,20),iterations=8)[20:-20,20:-20]; l,k=nd.label(m); ar=np.bincount(l.ravel()); o=[i for i in np.argsort(-ar) if i and ar[i]>8000]; C=[(int(ar[i]),i,np.array(nd.center_of_mass(l==i))[::-1]) for i in o]; print([(a,c.astype(int).tolist()) for a,_,c in C])
reg=[(C[0][1],'#c9ced6')]
ref={1:((1344,744),'#b5475f'),2:((500,886),'#2f7f95'),3:((1500,1450),'#7a62a8'),4:((450,1800),'#d98a2b')}
for a_,i_,c_ in C[1:]:
    n_=min(ref,key=lambda n:np.hypot(*(c_-np.array(ref[n][0])))); reg.append((i_,ref[n_][1])); l[nd.binary_fill_holes(l==i_)]=i_
p2=pinta(l,reg,'#ffffff')[35:2500,72:1892]; x,_=base(f,3.5,.35,2.45*1816/1959*.98,p2.shape); x.imshow(np.asarray(Image.fromarray(p2).resize((900,int(900*p2.shape[0]/p2.shape[1])),Image.LANCZOS)),extent=(0,p2.shape[1],p2.shape[0],0)); x.add_patch(Rectangle((0,0),p2.shape[1],p2.shape[0],fc='none',ec='k',lw=.7,clip_on=False)); x.text(p2.shape[1]/2,p2.shape[0]*1.055,'(b) Zonas aisladas',ha='center',va='top',fontsize=9)
for n_,(px,py) in {1:(1285,740),2:(430,790),3:(1450,1440),4:(420,1760)}.items(): x.text(px,py,'transistor\n%d'%n_,color='w',ha='center',va='center',fontsize=8.5)
x.text(1000,2270,'lado de control',color='k',ha='center',va='center',fontsize=8.5)
sv(f,'fig_placa_driver')
# ---------------- 3. bus y control
f=plt.figure(figsize=(5.93,3.0)); ax,h=foto(f,.0,.45,2.85,'l_T_Type_DC_BUS_superior'); xs=[8,745,1435,2130]; ys=[(200,712),(745,1255),(1305,1812)]
for j,x0 in enumerate([45,745,1440,2140]):
    for y0,y1 in ys:
        ax.add_patch(Rectangle((x0,y0),640,y1-y0,fc=(cP if j<2 else cN),alpha=.6,ec='w',lw=.6)); ax.text(x0+320,(y0+y1)/2,'P–O' if j<2 else 'O–N',color='w',ha='center',va='center',fontsize=9)
rot(ax,'a las fuentes',(1420,1940),(1420,2004+190)) if False else None
for xx,t in zip((1097,1423,1752),'PON'): ax.text(xx,-55,t,ha='center',va='bottom',fontsize=9)
ax.text(1422,2004+60,'(a) Placa de bus DC',ha='center',va='top',fontsize=9)
ax,h=foto(f,3.08,.45,2.75,'l_FPGA_superior'); K=4.616; q=lambda x,y:(x*K,y*K)
rot(ax,'a la placa del conversor',q(290,2),q(290,-25)); [ax.text(*q(a_,b_),t_,ha='center',va='center',fontsize=7.5,bbox=dict(fc='w',ec='none',pad=1.2)) for a_,b_,t_ in ((278,222,'FPGA'),(398,263,'luces de estado'))]; rot(ax,'entradas de fibra óptica',q(240,405),q(240,438)); rot(ax,'12 V',q(478,402),q(478,438))
ax.text(1334,1913+215,'(b) Placa de control',ha='center',va='top',fontsize=9)
sv(f,'fig_placas_bus_control')
