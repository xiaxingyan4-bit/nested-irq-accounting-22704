"""Each virtual CPU tick belongs to exactly one execution context."""
from collections import Counter


def charge(events):
    result = Counter()
    stack = ['task']
    last = 0
    for t, op in events:
        if t < last:
            raise ValueError
        result[stack[-1]] += t-last
        last = t
        if op == 'exit':
            stack.pop()
        elif op != 'sample':
            stack.append(op)
    return +result


actual = charge([(2,'irq1'),(3,'irq2'),(5,'exit'),(7,'exit'),(10,'sample')])
assert actual == dict(task=5,irq1=3,irq2=2)
for a in range(11):
    for b in range(a,11):
        for c in range(b,11):
            totals = charge([(a,'outer'),(b,'inner'),(c,'exit'),(10,'exit')])
            assert sum(totals.values()) == 10 and totals['inner']==c-b
print("286 nested timelines and 5/3/2 sample passed")
