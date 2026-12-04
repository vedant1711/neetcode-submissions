# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(l_bound, root, r_bound):
            if not root:
                return True
            if (l_bound >= root.val) or (root.val >= r_bound):
                return False
            if valid(l_bound, root.left, root.val) and valid(root.val, root.right, r_bound):
                return True
            return False
        return valid(float("-inf"), root, float("inf"))
            