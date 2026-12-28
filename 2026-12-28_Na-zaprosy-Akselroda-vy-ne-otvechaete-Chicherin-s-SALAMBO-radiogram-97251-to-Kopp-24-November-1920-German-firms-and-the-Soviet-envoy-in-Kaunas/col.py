def dec(ct, order, conv):
    W=len(order); n=len(ct); R=-(-n//W); full=n%W or W
    L=[R if c<full else R-1 for c in range(W)]
    cols={}; p=0
    if conv=='A':   # order[k]= plain column read k-th
        seq=order
    else:           # order[c]= rank of plain column c
        seq=sorted(range(W), key=lambda c: order[c])
    for c in seq:
        cols[c]=ct[p:p+L[c]]; p+=L[c]
    return ''.join(cols[c][r] for r in range(R) for c in range(W) if r<L[c])
