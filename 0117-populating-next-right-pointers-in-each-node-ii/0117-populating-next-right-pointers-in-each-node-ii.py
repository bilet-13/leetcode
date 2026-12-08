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
    def connect(self, root: 'Node') -> 'Node':
        cur = root                
        while cur:
            # 準備串下一層
            dummy = Node()
            tail = dummy
            # 沿著 cur 這一層的 next 往右走
            node = cur
            while node:
                # 看 node.left、node.right，非 None 就串到下一層後面
                ...
                if node.left:
                    tail.next = node.left
                    tail = tail.next
                if node.right:
                    tail.next = node.right
                    tail = tail.next
                node = node.next
            # 換到下一層的起點
            cur = dummy.next
        
        return root