# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode], out: Optional[list[int]] = None) -> bool:
        if out is None:
            out = [0]

        if root is None:
            out[0] = 0
            return True

        if not self.isBalanced(root.left, out):
            out[0] = -1
            return False
        left_h = out[0]

        if not self.isBalanced(root.right, out):
            out[0] = -1
            return False
        right_h = out[0]

        if abs(left_h - right_h) > 1:
            out[0] = -1
            return False

        out[0] = 1 + max(left_h, right_h)
        return True