def solve(x):
    """Bill only the changing core; a read observes a copy, never a new epoch."""
    cores,end,events=x
    last=[0]*cores
    stack=[[0] for _ in range(cores)]
    total=[[0]*5 for _ in range(cores)]
    def snapshot(t):
        out=[row[:] for row in total]
        for cpu,row in enumerate(out):
            row[stack[cpu][-1]]+=t-last[cpu]
        return out
    history=[]
    for t,cpu,op,key in events:
        if op=='Q':
            history.append(snapshot(t))
            continue
        frames=stack[cpu]
        total[cpu][frames[-1]]+=t-last[cpu]
        last[cpu]=t
        if op=='I':
            frames.append(key)
        elif op=='E':
            frames.pop()
        else:
            frames[0]=key
    return history+[snapshot(end)]
