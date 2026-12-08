"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        # level order traverse
        if not root:
            return
        
        leftmost = root
        while leftmost.left:
            node = leftmost
            while  node:
                node.left.next = node.right
                if node.next:  
                    node.right.next = node.next.left
                node = node.next
            leftmost = leftmost.left

        return root
            