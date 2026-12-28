def verify(solve):
    """Targeted regression examples, including the failure mode."""
    events=[[0,0,'S',1],[2,0,'I',3],[3,0,'I',4],[5,0,'Q',0],[5,0,'E',0],[7,0,'E',0]]
    assert solve([1,10,events])==[[[0,2,0,1,2]],[[0,5,0,3,2]]]
    assert solve([2,8,[[0,0,'S',1],[3,0,'S',0],[3,1,'S',1]]])==[[[5,3,0,0,0],[3,5,0,0,0]]]
