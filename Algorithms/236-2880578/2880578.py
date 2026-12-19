# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def dfs(self, node, nodes, ret):
        var=list(ret)
        if node.left:
            a=list(var)
            self.dfs(node.left,nodes,a)
            ret[0]=ret[0] or a[0]
            ret[1]=ret[1] or a[1]
            ret[2]=a[2]
        if node.right:
            a=list(var)
            self.dfs(node.right,nodes,a)
            ret[0]=ret[0] or a[0]
            ret[1]=ret[1] or a[1]
            if not ret[2]:
                ret[2]=a[2]
        if node==nodes[0]:
            ret[0]=True
        elif node==nodes[1]:
            ret[1]=True
        if ret[0] and ret[1] and not ret[2]:
            ret[2]=node
        return
        


        
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        ret=[False,False,None] # foundP, foundQ, LCA
        nodes=[p,q]
        self.dfs(root,nodes,ret)
        return ret[2]
