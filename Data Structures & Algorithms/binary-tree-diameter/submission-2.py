# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        result = 0

        def dfs(curr):
            if curr is None:
                return 0
            left = dfs(curr.left)
            right = dfs(curr.right)

            nonlocal result
            height = max(left, right) + 1
            result = max(result, left + right)
            return height
        
        dfs(root)
        return result
        