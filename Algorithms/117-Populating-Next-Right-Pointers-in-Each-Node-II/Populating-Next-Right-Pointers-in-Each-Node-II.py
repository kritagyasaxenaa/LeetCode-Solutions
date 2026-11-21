"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        #bfs direct
        if not root:
            return
        q1,q2=deque(),deque()
        q1.append(root)
        prev=None
        while len(q1):
            a=q1.popleft()
            if a.right:
                q2.append(a.right)
            if a.left:
                q2.append(a.left)
            a.next=prev
            prev=a
            if len(q1)==0:
                prev=None
                var=q1
                q1=q2
                q2=var
        return root