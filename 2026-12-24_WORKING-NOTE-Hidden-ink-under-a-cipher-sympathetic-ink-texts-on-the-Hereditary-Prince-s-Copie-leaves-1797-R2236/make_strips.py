import cv2,numpy as np,subprocess,os,sys
# leaf: (file, x0, x1)
L={'s089':('images/177591.png',2230,4520),'s264':('images/177766.png',0,2305),'s269':('images/177771.png',0,2289),
   's270R':('images/177772.png',2270,4520),'s272':('images/177774.png',0,2285)}
for name,(f,x0,x1) in L.items():
    d=f'strips/{name}'; os.makedirs(d,exist_ok=True)
    im=cv2.imread(f); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)[:,x0:x1]
    bg=cv2.GaussianBlur(cv2.medianBlur(g.astype(np.uint8),41).astype(np.float32),(0,0),10)
    s=((bg-g)>28)[:,150:-150].sum(1).astype(float); s=np.convolve(s,np.ones(25)/25,'same')
    rows=[];inr=False
    for y,v in enumerate(s):
        if v>40 and not inr: inr=True;a=y
        if v<=40 and inr: inr=False; rows.append((a,y))
    rows=[r for r in rows if r[1]-r[0]>25]
    H=im.shape[0]
    wins=[]
    if len(rows)>=4:
        b=[0]+[r for rr in rows for r in rr]+[H]
        gaps=[(b[i],b[i+1]) for i in range(0,len(b),2) if b[i+1]-b[i]>40]
        for a,c in gaps:
            if c-a>170:   # big blank: slide
                for y in range(a,c-60,90): wins.append((y,min(c,y+150)))
            else: wins.append((a-15,c+15))
    else:
        for y in range(0,H-100,90): wins.append((y,y+160))
    w=x1-x0; half=w//2
    k=0
    for (a,c) in wins:
        a=max(0,a); c=min(H,c)
        for side,(xa,xb) in (('L',(x0,x0+half+80)),('R',(x0+half-80,x1))):
            for flt,scr,extra in (('m','filter_masked.py',['11']),('b','filter_bandpass.py',['2.0','12'])):
                out=f'{d}/line{k:02d}_{side}_{flt}.jpg'
                subprocess.run(['python3',scr,f,out,str(xa),str(a),str(xb),str(c),'1600']+extra)
        k+=1
    print(name,len(wins),'lines')
