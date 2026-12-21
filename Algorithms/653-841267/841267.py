# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bfs(self,root):
        if not root:
            return []
        ret=set()
        ind=0
        q=[root]
        while ind<len(q):
            a=q[ind]
            ind+=1
            ret.add(a.val)
            if a.left:
                q.append(a.left)
            if a.right:
                q.append(a.right)
        return ret

    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        l=self.bfs(root)
        if len(l)==0:
            return False
        for i in l:
            if k-i in l and k-i!=i:
                return True
        return False