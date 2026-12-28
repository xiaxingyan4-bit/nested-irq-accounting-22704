def solve(x):
    """Integrate each constant-state interval over the top frame of every core."""
    cores,end,rows=x
    work=[[0]*5 for _ in range(cores)]
    trace=[[0] for _ in range(cores)]
    saved=[]
    now=0
    for t,c,k,v in rows+[[end,0,'Q',0]]:
        for j,frames in enumerate(trace):
            work[j][frames[-1]]+=t-now
        now=t
        if k=='S':
            trace[c]=[v]
        elif k=='E':
            trace[c].pop()
        elif k=='I':
            trace[c].append(v)
        else:
            saved.append([r.copy() for r in work])
    return saved
