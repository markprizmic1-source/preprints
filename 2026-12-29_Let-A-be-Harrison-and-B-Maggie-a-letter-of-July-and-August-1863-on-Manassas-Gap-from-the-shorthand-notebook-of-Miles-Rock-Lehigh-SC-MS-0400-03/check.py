import csv,collections
r=list(csv.DictReader(open("rock.tsv",encoding="utf-8"),delimiter="\t"));T=collections.Counter()
def p(k,c):
    n=c['F']+c['T']+c['U'];print(k,"words",n,"| firm",c['F'],"(alike",c['Fboth'],", settled",c['Freview'],") tentative",c['T'],"unread",c['U'],"| firm %.1f%% firm+tentative %.1f%%"%(100*c['F']/n,100*(c['F']+c['T'])/n))
for k in dict.fromkeys((x["image"],x["date"]) for x in r):
    c=collections.Counter()
    for x in r:
        if (x["image"],x["date"])==k:c[x["status"]]+=1;c[x["status"]+x["basis"]]+=1
    p(' '.join(k),c);T.update(c)
p("ALL",T);print("figure labels, not counted:",T['L'])
