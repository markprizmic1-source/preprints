# Sampling model: which places can stand at 355 and 371, given Morelia=360, Saltillo=364, Sinaloa=366 and Coahuila=353 or 355 in an alphabetical list
import random,collections
random.seed(1)
# (place, base chance to be listed, how well it fits "a revolution branching with ... " reported from Zacatecas/Durango, Jan 1873)
S=[('Acapulco',.15,.5),('Aguascalientes',.8,2),('California',.5,.3),('Campeche',.7,.3),('Chiapas',.7,.3),('Chihuahua',.8,2),('Coahuila',.8,2),('Colima',.7,1.5),('Durango',.8,1),('Guadalajara',.4,4),('Guanajuato',.8,4),('Guaymas',.1,.5),('Guerrero',.8,1),('Hidalgo',.7,.7),('Jalisco',.8,5),('Lagos',.1,1),('Leon',.15,1),('Matamoros',.3,2),('Mazatlan',.3,3),('Mexico',.85,1),('Merida',.1,.2),('Michoacan',.5,1.5),('Monterrey',.35,3),
('Morelia',1,0),('Morelos',.7,0),('Nuevo Leon',.7,0),('Oaxaca',.85,0),('Orizaba',.15,0),('Pachuca',.15,0),('Parras',.05,0),('Perote',.05,0),('Puebla',.85,0),('Queretaro',.85,0),('Saltillo',1,0),('San Blas',.1,0),('San Luis',.85,0),
('Sinaloa',1,0),('Sonora',.8,1.5),('Tabasco',.75,.3),('Tamaulipas',.8,2),('Tampico',.3,1),('Tehuacan',.1,.3),('Tepic',.45,6),('Tlaxcala',.7,.2),('Toluca',.2,.3),('Veracruz',.85,.8),('Yucatan',.75,.2),('Zacatecas',.8,.2)]
F={s[0]:s[2] for s in S}; P={k:collections.Counter() for k in('355, position only','355, position and history','371, position only','371, position and history','number of Coahuila')}
FIX=('Morelia','Saltillo','Sinaloa','Coahuila')      # known to be in the list
for _ in range(1500000):
    t=random.choice((.3,.7,1.2,2))                    # how freely towns are mixed in
    inc=[n for n,p,f in S if n in FIX or random.random()<(p if p>=.7 else min(.95,p*t))]
    i=inc.index('Morelia')
    if inc.index('Saltillo')-i!=4 or inc.index('Sinaloa')-i!=6 or i+11>=len(inc) or i<7: continue
    c=360-(i-inc.index('Coahuila'))
    if c not in(353,355): continue
    x,y=inc[i-5],inc[i+11]; P['number of Coahuila'][c]+=1
    P['355, position only'][x]+=1; P['371, position only'][y]+=1; P['355, position and history'][x]+=F[x]; P['371, position and history'][y]+=F[y]
for k,c in P.items(): T=sum(c.values()); print(k,[(a,round(100*b/T)) for a,b in c.most_common(6)])
