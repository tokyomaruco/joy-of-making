import cv2, numpy as np, os
from PIL import Image
INC='/home/claude/joy-of-making/incoming'; SRC='/home/claude/site/img'; OUT='/home/claude/site/scene'; os.makedirs(OUT,exist_ok=True)
def masks(img, thr_v=225, thr_s=28):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    m=((g[:,:,2]>thr_v)&(g[:,:,1]<thr_s)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    comps=[]
    for i in range(1,n):
        a=st[i][4]
        if a<25000: continue
        mk=(lab==i).astype(np.uint8)*255
        mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
        cs,_=cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); c=max(cs,key=cv2.contourArea)
        hull=cv2.convexHull(c); fill=a/cv2.contourArea(hull)
        mk=np.zeros_like(mk); cv2.drawContours(mk,[hull],-1,255,-1)
        comps.append((a,fill,mk,hull,st[i][:4]))
    comps.sort(key=lambda c:-c[0]); return comps
def quad(hull):
    pts=hull.reshape(-1,2).astype(float); s=pts.sum(1); d=pts[:,0]-pts[:,1]
    return np.array([pts[s.argmin()],pts[d.argmax()],pts[s.argmax()],pts[d.argmin()]],np.float32)  # tl,tr,br,bl
def load_art(name, box=None):
    a=Image.open(f'{SRC}/{name}.webp').convert('RGB'); W,H=a.size
    if box: a=a.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    return cv2.cvtColor(np.asarray(a),cv2.COLOR_RGB2BGR)
def fit(art, aspect, mode='cover', anchor='top', pad=(255,255,255)):
    h,w=art.shape[:2]
    if mode=='cover':
        if w/h>aspect: nw=int(h*aspect); x0=(w-nw)//2 if anchor!='left' else 0; art=art[:,x0:x0+nw]
        else:
            nh=int(w/aspect); y0=0 if anchor in('top','left') else (h-nh)//2; art=art[y0:y0+nh]
    else:
        if w/h>aspect: nh=int(w/aspect); c=np.full((nh,w,3),pad,np.uint8); c[(nh-h)//2:(nh-h)//2+h]=art; art=c
        else: nw=int(h*aspect); c=np.full((h,nw,3),pad,np.uint8); c[:,(nw-w)//2:(nw-w)//2+w]=art; art=c
        # inner margin
        m=int(min(art.shape[:2])*.08); c=np.full((art.shape[0]+2*m,art.shape[1]+2*m,3),pad,np.uint8); c[m:-m,m:-m]=art; art=c
    return art
def place(img, comp, art, mode='cover', anchor='top', blend='screen', pad=(255,255,255)):
    _,_,mk,hull,_=comp; q=quad(hull)
    wq=(np.linalg.norm(q[1]-q[0])+np.linalg.norm(q[2]-q[3]))/2; hq=(np.linalg.norm(q[3]-q[0])+np.linalg.norm(q[2]-q[1]))/2
    art=fit(art, wq/hq, mode, anchor, pad)
    h,w=art.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q)
    warp=cv2.warpPerspective(art,M,(img.shape[1],img.shape[0]),flags=cv2.INTER_LANCZOS4)
    alpha=cv2.GaussianBlur(cv2.erode(mk,np.ones((3,3),np.uint8)),(3,3),0).astype(float)[...,None]/255
    base=img.astype(float); wf=warp.astype(float)
    if blend=='paper': wf=base*wf/255*1.04   # keep paper shading
    else: wf=wf*.96+base*.04                   # a little of the glass
    return np.clip(base*(1-alpha)+wf*alpha,0,255).astype(np.uint8)
PLAN={
 'oneai':[(0,'oneai',None,'cover','top','screen')],
 'autolp':[(0,'autolp',None,'cover','top','screen')],
 'choinori':[(0,'choinori',None,'cover','top','screen')],
 'jinslab':[(0,'jinslab2',None,'cover','mid','screen')],
 'aibo':[(0,'aibo2',None,'cover','top','screen')],
 'medical':[(0,'medical2',(0,0,.26,1),'cover','top','screen')],
 'nhn':[(0,'nhn2',None,'cover','top','screen'),(1,'nhn3',None,'cover','top','paper')],
 'atomico':[(0,'atomico2',None,'cover','mid','screen')],
 'aws':[(0,'aws',None,'cover','mid','screen')],
 'hangame':[(0,'hangame2',None,'cover','mid','screen')],
 'comicolive':[(0,'comicolive',(.04,.08,.32,.95),'cover','top','screen')],
 'comicosym':[(1,'comicosym2',None,'contain','mid','screen')],
 'happyfuku':[(0,'happyfuku',None,'contain','mid','paper'),(1,'happyfuku',(0,0,1,.55),'contain','mid','paper')],
 'wefamily':[(0,'wefamily',(.15,.05,.85,.95),'cover','mid','paper')],
 'lastmtg':[(0,'lastmtg',(.57,.28,.925,.9),'contain','mid','black')],
 'poster':[],
}
def manual(q):
    q=np.array(q,np.int32); mk=np.zeros((1500,2400),np.uint8); cv2.fillConvexPoly(mk,q,255); return (0,1,mk,q.reshape(-1,1,2),None)
MANUAL={'lastmtg':[manual([(306,230),(2128,230),(2128,866),(306,866)])],'poster':[manual([(504,212),(1150,212),(1150,1162),(504,1162)]), manual([(1306,208),(1998,208),(1998,1166),(1306,1166)])]}
PLAN.pop('poster')
for pid,items in PLAN.items():
    img=cv2.imread(f'{INC}/{pid}-cover.png'); comps=MANUAL.get(pid) or masks(img)
    for ci,name,box,mode,anchor,blend in items:
        if blend=='black': img=place(img, comps[ci], load_art(name,box), mode, anchor, 'paper', (14,14,14))
        else: img=place(img, comps[ci], load_art(name,box), mode, anchor, blend)
    cv2.imwrite(f'/tmp/sc_{pid}.png', img)
    Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)).resize((1600,1000),Image.LANCZOS).save(f'{OUT}/{pid}-cover.webp','WEBP',quality=86)
print('done')
