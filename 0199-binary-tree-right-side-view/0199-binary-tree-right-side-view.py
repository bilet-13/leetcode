# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        res = []

        def dfs(node, depth):
            if not node:
                return
            if depth == len(res):        # 第一次來到這一層
                res.append(node.val)
            dfs(node.right, depth + 1)   # 先右
            dfs(node.left, depth + 1)    # 再左

        dfs(root, 0)
        return res