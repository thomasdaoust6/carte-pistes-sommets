import sys,json,numpy as np
from PIL import Image,ImageDraw
from skimage.graph import route_through_array
S,src,only=sys.argv[1],sys.argv[2],sys.argv[3]
COL={'v':[(19,136,70),(0,131,64)],'b':[(22,114,188),(0,117,201)],'n':[(35,31,32),(0,0,0)]}
im=Image.open(f'{S}/hi_{only}.png').convert('RGB');A=np.asarray(im).astype(np.float32)
cost={}
for k,cs in COL.items():
    d=np.min([np.sqrt(((A-np.array(c))**2).sum(2)) for c in cs],0)
    cost[k]=1+14*np.clip((d-12)/70,0,1)
def smooth(P,s):
    if len(P)<5:return P
    n=int(3*s);w=np.exp(-np.arange(-n,n+1)**2/(2*s*s));w/=w.sum()
    a=2*P[0]-P[1:n+1][::-1] if len(P)>n+1 else None
    if a is None:return P
    b=2*P[-1]-P[-n-1:-1][::-1];Q=np.vstack([a,P,b])
    return np.stack([np.convolve(Q[:,i],w,'valid') for i in(0,1)],1)
def rdp(P,e):
    if len(P)<3:return P
    a,b=P[0],P[-1];d=b-a;L=np.hypot(*d)
    D=np.abs(d[0]*(P[:,1]-a[1])-d[1]*(P[:,0]-a[0]))/L if L else np.hypot(*(P-a).T)
    i=int(D.argmax())
    return np.vstack([rdp(P[:i+1],e)[:-1],rdp(P[i:],e)]) if D[i]>e else np.array([a,b])
def nearest(k,x,y,r=9):
    X,Y=int(x*2),int(y*2);x0,y0=max(0,X-r),max(0,Y-r);w=cost[k][y0:Y+r+1,x0:X+r+1]
    yy,xx=np.mgrid[y0:y0+w.shape[0],x0:x0+w.shape[1]]
    s=w+0.12*np.hypot(xx-X,yy-Y);i=np.unravel_index(s.argmin(),s.shape);return xx[i],yy[i]
def route(k,pts):
    pts=[nearest(k,*p) for p in pts];out=[]
    for (ax,ay),(bx,by) in zip(pts,pts[1:]):
        m=24;x0,x1=max(0,min(ax,bx)-m),max(ax,bx)+m;y0,y1=max(0,min(ay,by)-m),max(ay,by)+m
        p,_=route_through_array(cost[k][y0:y1,x0:x1],(ay-y0,ax-x0),(by-y0,bx-x0),geometric=True)
        out+=[(q[1]+x0,q[0]+y0) for q in p][(1 if out else 0):]
    P=np.array(out,float);n=len(P)
    # lissage fort seulement là où le tracé traverse un nom ou une icône
    c=np.array([cost[k][int(y),int(x)] for x,y in P])
    w=np.ones(41)/41;t=(np.convolve(np.pad(c,20,'edge'),w,'valid')>1.9).astype(float)
    t=np.convolve(np.pad(t,20,'edge'),w,'valid')[:n,None]
    F=smooth(P,min(26,max(5,(n-3)//6)));t=np.clip(t*1.6,0,1)
    return rdp(smooth(P,5)*(1-t)+F*t,0.6)/2
res={'pistes':{},'remontees':{}};m=None
for l in open(src,encoding='utf8'):
    l=l.strip()
    if l.startswith('=='):m=l[2:].strip();continue
    if m!=only or not l or l[0]=='#':continue
    n,k,rest=l.split('|');n=n.replace(' \\ ',' | ')
    P=[]
    for br in rest.split(';'):
        pts=[tuple(map(float,q.split(','))) for q in br.split()]
        R=route(k,pts) if k!='s' else np.array(pts)
        P.append([[round(float(a),1),round(float(b),1)] for a,b in R])
    if n[0]=='@':res['remontees'][n[1:]]=P
    else:res['pistes'][n]=P
json.dump(res,open(f'{S}/t_{only}.json','w'),ensure_ascii=False)
d=ImageDraw.Draw(im)
pal=[(255,0,255),(255,140,0),(0,255,255),(255,255,0)]
for i,(n,P) in enumerate(list(res['pistes'].items())+list(res['remontees'].items())):
    for b in P:
        c=pal[i%4]
        if len(b)>1:d.line([(x*2,y*2) for x,y in b],fill=c,width=3)
        x,y=b[0];d.ellipse([x*2-6,y*2-6,x*2+6,y*2+6],outline=c,width=3)
im.save(f'{S}/o_{only}.png');print(only,len(res['pistes']),len(res['remontees']))
