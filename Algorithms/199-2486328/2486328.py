# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        # do bfs and at the end of each level, you'll find the rightmost node
        ret=[]
        if not root:
            return ret
        q1=[root]
        ind=0
        size=1
        while ind<len(q1):
            a=q1[ind]
            if a.left:
                q1.append(a.left)
            if a.right:
                q1.append(a.right)
            if ind==size-1:
                ret.append(a.val)
                size=len(q1)
            ind+=1
        return ret
