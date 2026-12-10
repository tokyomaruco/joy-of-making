exec(open('/tmp/mk/scene.py').read().split('PLAN={')[0])
def manual(q,shape=(1500,2400)):
    q=np.array(q,np.int32); mk=np.zeros(shape,np.uint8); cv2.fillConvexPoly(mk,q,255); return (0,1,mk,q.reshape(-1,1,2),None)
def circ(cx,cy,r,shape=(1500,2400)):
    mk=np.zeros(shape,np.uint8); cv2.circle(mk,(cx,cy),r,255,-1)
    q=np.array([(cx-r,cy-r),(cx+r,cy-r),(cx+r,cy+r),(cx-r,cy+r)],np.int32); return (0,1,mk,q.reshape(-1,1,2),None)
def save(pid,img):
    cv2.imwrite(f'/tmp/sc_{pid}.png',img)
    Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)).resize((1600,1000),Image.LANCZOS).save(f'{OUT}/{pid}-cover.webp','WEBP',quality=86)
# --- poster
img=cv2.imread(f'{INC}/poster-cover.png')
img=place(img,manual([(504,212),(1150,212),(1150,1162),(504,1162)]),cv2.imread('/tmp/mk/poster_p.png'),'cover','mid','paper')
img=place(img,manual([(1306,208),(1998,208),(1998,1166),(1306,1166)]),cv2.imread('/tmp/mk/poster_y.png'),'cover','mid','paper')
save('poster',img)
# --- wefamily
from PIL import Image as _I
_p=_I.open('/home/claude/site/img/wefamily.webp').convert('RGB').getpixel((20,20)); BG=(_p[2],_p[1],_p[0])
img=cv2.imread(f'{INC}/wefamily-cover.png'); cs=masks(img)
img=place(img,cs[0],cv2.imread('/tmp/mk/wef_sign.png'),'cover','mid','paper')
img=place(img,cs[1],load_art('wefamily',(.39,.5,.82,.76)),'contain','mid','paper',(234,243,253))
img=place(img,cs[2],load_art('wefamily2',(.855,.11,.955,.39)),'contain','mid','paper',(244,236,224))
logo=load_art('wefamily',(.44,.28,.81,.52))
img=place(img,manual([(330,90),(1480,90),(1480,500),(330,500)]),logo,'contain','mid','paper',(255,255,255))
save('wefamily',img)
# --- comicosym
img=cv2.imread(f'{INC}/comicosym-cover.png'); cs=masks(img)
img=place(img,cs[1],load_art('comicosym2'),'contain','mid','screen')
sym=load_art('comicosym',(.775,.44,.885,.6))
for (cx,cy) in [(1170,555),(1170,988)]:
    img=place(img,circ(cx,cy,150),sym,'contain','mid','paper')
img=place(img,circ(2097,415,175),sym,'contain','mid','paper')
save('comicosym',img)
print('ok')
# --- aibo
img=cv2.imread(f'{INC}/aibo-cover.png'); cs=masks(img)
img=place(img,cs[0],load_art('aibo2'),'cover','top','screen')
c1=list(cs[1]); c1[2]=cv2.dilate(c1[2],np.ones((9,9),np.uint8)); img=place(img,tuple(c1),cv2.imread('/tmp/mk/aibo_face.png'),'cover','mid','screen')
save('aibo',img)
