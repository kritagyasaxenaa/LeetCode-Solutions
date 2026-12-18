# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        #use tuples to store column,row use count to store level and n to store row
        ret=[]
        if not root:
            return ret
        map={}
        q,q1=deque([(root,0,0)]),deque()
        while len(q):
            a,n,r=q.pop()
            if n not in map:
                map[n]=[[r,a.val]]
            else:
                map[n].append([r,a.val])
            if a.left:
                q1.append((a.left,n-1,r+1))
            if a.right:
                q1.append((a.right,n+1,r+1))
            if len(q)==0:
                q,q1=q1,q
        
        map=dict(sorted(map.items()))
        print(map)
        for a,b in map.items():
            temp=[]
            b.sort()
            for c in b:
                temp.append(c[1])
            ret.append(temp)
        return ret