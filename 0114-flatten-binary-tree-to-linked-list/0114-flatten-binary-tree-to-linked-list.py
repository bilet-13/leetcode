# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        if not root:
            return

        self.flatten(root.left)    # 左邊先攤平
        self.flatten(root.right)   # 右邊先攤平

        right = root.right         # 1. 記住右邊那條
        root.right = root.left     # 2. 左邊那條搬到右邊
        root.left = None

        tail = root                # 3. 找到尾巴
        while tail.right:
            tail = tail.right
        tail.right = right         
        