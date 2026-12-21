# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self, inord, ind, i, preorder, par):
        if i>=len(preorder):
            return None
        a=preorder[i]
        var=TreeNode(a)
        if ind[0]>=len(preorder):
            return var
        b=preorder[ind[0]]
        if inord[b]<inord[a]:
            #b is in left subtree
            ind[0]+=1
            var.left=self.solve(inord,ind,ind[0]-1, preorder, inord[a])
        if ind[0]>=len(preorder):
            return var
        b=preorder[ind[0]]
        if inord[b]>par: # it is on the right of the parent
            return var
        ind[0]+=1
        var.right=self.solve(inord,ind,ind[0]-1, preorder, par)
        return var

# logic: if value is at the left in inorder, it is the part of left subtree, if it is in the right of the parent: it is not a part of the subtree, if it is in the right but less than the parent, it is a part of right subtree

#use par to ensure right subtree surpasses the current node but stays under the parent

    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        #solve a subtree and then solve
        map={}
        for i in range(len(inorder)):
            map[inorder[i]]=i
        ind=[1]
        return self.solve(map,ind,0,preorder,len(preorder))