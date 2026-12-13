# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]) -> TreeNode | None:
        
        stack = []

        for num in nums:
            node = TreeNode(val=num)
            
            last = None
            while stack and stack[-1].val < num:
                last = stack.pop()

            if last:
                node.left = last

            if stack:
                stack[-1].right = node
            stack.append(node)

        return stack[0]
                

      

        