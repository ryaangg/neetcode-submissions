# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sametree(p,q):
            if (not p) and (not q):
                return True
            if ((not p) and q) or ((not q) and p) or (p.val != q.val):
                return False
            return (sametree(p.left,q.left)) and sametree(p.right,q.right)
        
        if not root and not subRoot:
            return True
        if ((not root) and subRoot) or ((not subRoot) and root):
            return False
        
        mid = sametree(root, subRoot)
        if mid:
            return True
        else:
            left = self.isSubtree(root.left, subRoot)
            right = self.isSubtree(root.right, subRoot)
        if left or right:
            return True
        return False


        