def solve(x):
    """Bug: every frame on the stack gets the same elapsed time."""
    n,end,events=x
    stack=[[0] for _ in range(n)]
    count=[[0]*5 for _ in range(n)]
    snapshots=[]
    prev=0
    for t,c,op,v in events+[[end,0,'Q',0]]:
        for core,frames in enumerate(stack):
            for key in frames:
                count[core][key]+=t-prev
        prev=t
        if op=='S':
            stack[c][0]=v
        elif op=='I':
            stack[c].append(v)
        elif op=='E':
            stack[c].pop()
        else:
            snapshots.append([row[:] for row in count])
    return snapshots
