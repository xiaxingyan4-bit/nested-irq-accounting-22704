cases=[[1,10,[[0,0,'S',1],[2,0,'I',3],[3,0,'I',4],[5,0,'Q',0],[5,0,'E',0],[7,0,'E',0]]],[2,8,[[0,0,'S',1],[3,0,'S',0],[3,1,'S',1],[3,0,'Q',0]]],[2,0,[]],[1,4,[[1,0,'I',4],[2,0,'I',4],[2,0,'Q',0],[2,0,'Q',0]]],[1,5,[[0,0,'S',1],[2,0,'S',2]]]]
def oracle(x):
    n,stop,events=x
    timeline=[[] for _ in range(n)]
    state=[[0] for _ in range(n)]
    ans=[]
    for t,c,op,v in events+[[stop,0,'Q',0]]:
        for j,series in enumerate(timeline):
            series.extend([state[j][-1]]*(t-len(series)))
        if op=='Q':
            ans.append([[row.count(k) for k in range(5)] for row in timeline])
        elif op=='S':
            state[c][0]=v
        elif op=='I':
            state[c].append(v)
        else:
            state[c].pop()
    return ans
def sample(r):
    stack=[0,0]
    active=[0,0]
    events=[]
    for t in sorted(r.randrange(45) for _ in range(32)):
        c=r.randrange(2)
        op=r.choice(['I','Q']+(['E','E'] if stack[c] else ['S','S']))
        v=0
        if op=='I':
            stack[c]+=1
            v=r.choice([3,4])
        elif op=='E':
            stack[c]-=1
        elif op=='S':
            v=r.choice([k for k in [0,1,2] if k==0 or k!=active[1-c]])
            active[c]=v
        events.append([t,c,op,v])
    return [2,45,events]
def scale():
    return [2,10**9,[[0,0,'S',1],[3,0,'S',0],[3,1,'S',1],[5,0,'Q',0]]],[[[2,3,0,0,0],[3,2,0,0,0]],[[999999997,3,0,0,0],[3,999999997,0,0,0]]]
def relation(x):
    return [x[0],3*x[1],[[3*t,c,k,v] for t,c,k,v in x[2]]]
def mapped(y):
    return [[[3*n for n in row] for row in snapshot] for snapshot in y]

def mutate(x):
    x[2]=[[t,c,op,3 if op=='I' else v] for t,c,op,v in x[2]]
    return x
