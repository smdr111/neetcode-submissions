# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return root

        def invert(curr_node):
            if curr_node.left is not None:
                invert(curr_node.left)
            if curr_node.right is not None:
                invert(curr_node.right)
            
            curr_node.left,curr_node.right = curr_node.right,curr_node.left
            return curr_node
        return invert(root)
            

        
        