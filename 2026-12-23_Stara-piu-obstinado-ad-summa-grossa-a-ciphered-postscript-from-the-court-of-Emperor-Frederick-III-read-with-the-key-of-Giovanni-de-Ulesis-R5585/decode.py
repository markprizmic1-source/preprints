# prints the text of the slip line by line from transcription.tsv; no language model
rows=[l.rstrip('\n').split('\t') for l in open('transcription.tsv') if not l.startswith('#') and l.strip()]
cur=None; out=''
def flush():
    if cur is not None: print('L'+cur+': '+out.strip())
for line,pos,label,value,cls in rows:
    if line!=cur: flush(); cur=line; out=''
    if cls=='null': out+='·'
    elif cls=='lost': out+='[.]'
    elif cls=='word': out+=' ['+value+'] '
    else: out+=value
flush()
