import csv,sys,collections
r=list(csv.DictReader(open(sys.argv[1],encoding="utf-8"),delimiter="\t"));T=collections.Counter()
def p(k,c):
    n=c['n'];print(k,"words",n,"| firm",c['F'],"(alike in both readings",c['Fboth'],", settled on review",c['Freview'],") tentative",c['T'],"unread",c['U'],"| firm %.0f%% alike %.0f%%"%(100*c['F']/n,100*(c['Fboth']+c['Tboth'])/n))
for k in sorted({x["letter"] for x in r}):
    c=collections.Counter()
    for x in r:
        if x["letter"]==k:c['n']+=1;c[x["status"]]+=1;c[x["status"]+x["basis"]]+=1
    p(k,c);T.update(c)
p("ALL",T)
