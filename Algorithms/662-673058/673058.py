# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        q1,q2=deque(),deque()
        q1.append((root,0))
        start=-1
        m=0
        while len(q1)!=0:
            a,n=q1.popleft()
            val=n-start
            if a.left:
                q2.append((a.left,2*n+1))
            if a.right:
                q2.append((a.right,2*n+2))
            if len(q1)==0:
                m=max(m,val)
                if len(q2)==0:
                    break
                start=q2[0][1]-1
                val=0
                q1,q2=q2,q1
        return m
            