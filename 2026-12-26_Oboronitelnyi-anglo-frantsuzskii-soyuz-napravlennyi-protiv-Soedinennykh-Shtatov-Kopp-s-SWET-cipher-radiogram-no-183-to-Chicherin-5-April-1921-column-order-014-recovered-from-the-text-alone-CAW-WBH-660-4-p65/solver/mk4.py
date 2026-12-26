import gzip,numpy as np
raw=np.frombuffer(gzip.decompress(open('cs/targets/swet1921/dvp.u32.gz','rb').read()),dtype='<u4')
h=raw[:30].astype(np.int64);start=30;p=(h+50/30)/(h.sum()+50); outs=[p]
for j,w in ((2,50),(3,25),(4,12)):
    old=h;h=raw[start:start+30**j].astype(np.int64);start+=len(h)
    p=(h+w*np.tile(p,30))/np.repeat(old+w,30); outs.append(p)
allp=np.concatenate([np.log(x)+np.log(30) for x in outs]).astype(np.float32); allp.tofile('lm4.bin'); print(allp.shape)
