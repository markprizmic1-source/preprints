"""Recounts every figure in the tables and checks that paper.md prints them and the readings. Python 3, no packages."""
import re, datetime
def load(f):
    return [(l.split('\t')[0],[x.strip() for x in l.rstrip('\n').split('\t')[1].split('|')]) for l in open(f,encoding='utf8') if l.strip()]
def counts(rows):
    g=[x for k,v in rows for x in v]
    u=sum(x[0]=='[' for x in g); d=sum(x[0]=='{' for x in g)
    return len(g),len(g)-u-d,d,u
def lines(rows):
    for k,v in rows:
        w=[]
        for x in v:
            if x[0]=='[':
                if not(w and w[-1]=='[…]'): w.append('[…]')
            elif x[0]=='{': w.append('['+x[1:-1]+'?]')
            else: w.append(x)
        yield re.sub(r"\b([dD]') ",r'\1',' '.join(w))
def pct(a,b): return f"{100*a/b:.1f}%"
paper=open('paper.md',encoding='utf8').read()
bad=0
def need(s,what):
    global bad
    ok=s in paper; bad+=not ok
    if not ok: print('MISSING in paper.md:',what,s)
allrows=[]
for r in ('R3138','R3190','R3191'):
    rows=load(r+'_reading.txt'); allrows+=rows
    sets=[(r,rows)]+([(r+' without the P.S.',[x for x in rows if x[0][0]!='P'])] if r=='R3138' else [])
    for n,rr in sets:
        c=counts(rr); print(f"{n}: groups {c[0]}, firm {c[1]} ({pct(c[1],c[0])}), doubtful {c[2]}, not read {c[3]}, read {c[1]+c[2]} ({pct(c[1]+c[2],c[0])})")
        need(f"| {c[0]} | {c[1]} ({pct(c[1],c[0])}) | {c[2]} | {c[3]} | {c[1]+c[2]} ({pct(c[1]+c[2],c[0])}) |",n)
    for s in lines(rows): need(s,r)
c=counts(allrows); print(f"all three: groups {c[0]}, firm {c[1]} ({pct(c[1],c[0])}), doubtful {c[2]}, not read {c[3]}, read {c[1]+c[2]} ({pct(c[1]+c[2],c[0])})")
need(f"| all three | {c[0]} | {c[1]} ({pct(c[1],c[0])}) | {c[2]} | {c[3]} | {c[1]+c[2]} ({pct(c[1]+c[2],c[0])}) |",'total')
d=datetime.date(1910,9,24).strftime('%A'); print('24 September 1910:',d); bad+=d!='Saturday'
print('paper.md agrees with the readings' if not bad else f'{bad} problem(s)')
