class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode]) -> tuple[int, int]:
            if not node:
                return (0, 0)

            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)

            rob_here = node.val + left_skip + right_skip
            skip_here = max(left_rob, left_skip) + max(right_rob, right_skip)
            return (rob_here, skip_here)

        return max(dfs(root))
