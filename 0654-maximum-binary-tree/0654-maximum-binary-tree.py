# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]) -> TreeNode | None:

        def build(nums, l, r):
            if l > r:
                return None
            
            max_num = -1
            max_idx = -1
            for i in range(l, r + 1):
                if nums[i] > max_num:
                    max_num = nums[i]
                    max_idx = i

            node = TreeNode(val=max_num)
            node.left = build(nums, l, max_idx - 1)
            node.right = build(nums, max_idx + 1, r)

            return node

        return build(nums, 0, len(nums) - 1)

        