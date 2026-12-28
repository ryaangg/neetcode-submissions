# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        answer = TreeNode()
        if not root:
            return None
        else:
            answer.val = (root.val)
            answer.left = (self.invertTree(root.right))
            answer.right = (self.invertTree(root.left))
            return answer
            


