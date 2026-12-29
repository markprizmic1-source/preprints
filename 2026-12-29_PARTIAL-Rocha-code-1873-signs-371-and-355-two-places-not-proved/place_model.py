# Sampling model: which places can stand at 355 and 371, given Morelia=360 and Sinaloa=366 in an alphabetical list
import random,collections
random.seed(1)
# (place, base chance to be listed, how well it fits "a revolution branching with ... " reported from Zacatecas/Durango, Jan 1873)
S=[('Acapulco',.15,.5),('Aguascalientes',.8,2),('California',.5,.3),('Campeche',.7,.3),('Chiapas',.7,.3),('Chihuahua',.8,2),('Coahuila',.8,2),('Colima',.7,1.5),('Durango',.8,1),('Guadalajara',.4,4),('Guanajuato',.8,4),('Guaymas',.1,.5),('Guerrero',.8,1),('Hidalgo',.7,.7),('Jalisco',.8,5),('Lagos',.1,1),('Leon',.15,1),('Matamoros',.3,2),('Mazatlan',.3,3),('Mexico',.85,1),('Merida',.1,.2),('Michoacan',.5,1.5),('Monterrey',.35,3),
('Morelia',1,0),('Morelos',.7,0),('Nuevo Leon',.7,0),('Oaxaca',.85,0),('Orizaba',.15,0),('Pachuca',.15,0),('Parras',.05,0),('Perote',.05,0),('Puebla',.85,0),('Queretaro',.85,0),('Saltillo',.2,0),('San Blas',.1,0),('San Luis',.85,0),
('Sinaloa',1,0),('Sonora',.8,1.5),('Tabasco',.75,.3),('Tamaulipas',.8,2),('Tampico',.3,1),('Tehuacan',.1,.3),('Tepic',.45,6),('Tlaxcala',.7,.2),('Toluca',.2,.3),('Veracruz',.85,.8),('Yucatan',.75,.2),('Zacatecas',.8,.2)]
N=[s[0] for s in S]; im=N.index('Morelia'); isi=N.index('Sinaloa'); F={s[0]:s[2] for s in S}
A=[collections.Counter() for _ in range(2)]; B=[collections.Counter() for _ in range(2)]
for _ in range(400000):
    t=random.choice((.0,.5,1,1.6)); k=[]        # how freely towns are mixed in
    inc=[n for n,p,f in S if n in('Morelia','Sinaloa') or random.random()<(p if p>=.7 else min(.95,p*t))]
    a=inc.index('Morelia'); b=inc.index('Sinaloa')
    if b-a!=6 or a<5 or b+5>=len(inc): continue
    x,y=inc[a-5],inc[b+5]; A[0][x]+=1; A[1][y]+=1; B[0][x]+=F[x]; B[1][y]+=F[y]
for nm,C in(('position only',A),('position and history',B)):
    for l,c in zip((355,371),C):
        T=sum(c.values()); print(nm,l,[(k,round(100*v/T)) for k,v in c.most_common(6)])
