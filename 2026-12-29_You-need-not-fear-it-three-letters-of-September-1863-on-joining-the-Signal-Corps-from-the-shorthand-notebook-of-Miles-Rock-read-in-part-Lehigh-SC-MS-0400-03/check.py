import csv,sys,collections
r=list(csv.DictReader(open(sys.argv[1],encoding="utf-8"),delimiter="\t"))
for k in sorted({x["letter"] for x in r}):
    c=collections.Counter(x["status"] for x in r if x["letter"]==k);n=sum(c.values())
    print(k,"words",n,"firm",c["F"],"tentative",c["T"],"unread",c["U"],"firm%%=%.0f read%%=%.0f"%(100*c["F"]/n,100*(c["F"]+c["T"])/n))
