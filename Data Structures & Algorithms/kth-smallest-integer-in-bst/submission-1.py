# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        results = []
        n = 0
        def traverse(current_node):
            nonlocal n
            if current_node.left is not None:
                traverse(current_node.left)
                
            results.append(current_node.val)
            n += 1
            if n == k:
                return 
            if current_node.right is not None:
                traverse(current_node.right)
    
        traverse(root)
        return results[k-1]