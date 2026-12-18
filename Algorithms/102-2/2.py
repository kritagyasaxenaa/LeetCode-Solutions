# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ret=[]
        if not root:
            return ret
        q1,q2=deque(),deque()
        q1.append(root)
        ret=[[root]]
        while len(q1):
            a=q1.popleft()
            if a.left:
                q2.append(a.left)
            if a.right:
                q2.append(a.right)
            if len(q1)==0:
                if len(q2)==0:
                    continue
                ret.append(list(q2))
                q1=q2.copy()
                q2=deque()
        a=ret.copy()
        ret=[]
        for i in a:
            temp=[]
            for j in i:
                temp.append(j.val)
            ret.append(temp)
        return ret
