# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:

        def findDepth(node):
            if node is None:
                return 0
            
            l = findDepth(node.left)
            r = findDepth(node.right)

            return max(l, r) + 1

        
        return findDepth(root)
        