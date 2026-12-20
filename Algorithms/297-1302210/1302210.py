# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        :type root: TreeNode
        :rtype: str
        """
        var=[]
        ind=0
        q=[root]
        while ind<len(q):
            a=q[ind]
            ind+=1
            if not a:
                var.append("_")
                continue
            if a.left:
                q.append(a.left)
            else: 
                q.append(None)
            if a.right:
                q.append(a.right)
            else:
                q.append(None)
            var.append(str(a.val))
        var=",".join(var)
        return var

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        :type data: str
        :rtype: TreeNode
        """
        var=data.split(",")
        if var[0]=="_":
            return None
        for i in range(len(var)):
            if var[i]=="_":
                var[i]=None
            else:
                var[i]=TreeNode(int(var[i]))
        #use two pointers, one for child the other for parent
        i=0
        j=1
        while j<len(var) and i<j:
            if var[i]:
                var[i].left=var[j]
                j+=1
                var[i].right=var[j]
                j+=1
                i+=1
            else:
                i+=1
        root=var[0]
        return root

        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))