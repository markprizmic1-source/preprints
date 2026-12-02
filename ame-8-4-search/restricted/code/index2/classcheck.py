import sys, random, pickle, time
m=int(sys.argv[1]); trials=int(sys.argv[2])
src=open('classm.py').read().split('t0=time.time()')[0].replace('m=int(sys.argv[1])',f'm={m}')
exec(src)
elems_s,reps=pickle.load(open(f'codes_m{m}.pkl','rb'))
assert elems_s==elems
known=set(cert(c) for c in reps)
assert len(known)==len(reps)
rng=random.Random(12345); found=0; t0=time.time(); tries=0
while found<trials and time.time()-t0<240:
    tries+=1
    # biased random multiset: mostly lines
    conf=[]
    for _ in range(8):
        r=rng.random()
        if r<0.75 and m>=2: conf.append(1+NP+rng.randrange(len(lines)))
        elif r<0.97: conf.append(1+rng.randrange(NP))
        else: conf.append(0)
    conf=tuple(sorted(conf))
    if not ok(conf) or rank(conf)<m: continue
    found+=1
    if cert(conf) not in known: print('MISSING class!',conf); sys.exit(1)
print(f'm={m}: {found} random valid configurations (from {tries} draws), all isomorphic to a stored representative')
