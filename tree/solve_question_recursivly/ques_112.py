# %%
import sys
from pathlib import Path
from typing import Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from tree.tree import TreeNode, list_to_tree_node
from utils.timer import Timer


class Solution:
    @Timer
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def dfs(node: Optional[TreeNode], cum_sum: int):
            if not node.left and not node.right:
                # 到底了
                if cum_sum + node.val == targetSum:
                    return True
                else:
                    return False

            if node.left:
                if dfs(node.left, cum_sum + node.val):
                    return True

            if node.right:
                if dfs(node.right, cum_sum + node.val):
                    return True

            return False

        return dfs(node=root, cum_sum=0) if root else False


if __name__ == "__main__":
    solution = Solution()
    print(solution.hasPathSum(list_to_tree_node([1, 2, 3]), targetSum=5))
    print(solution.hasPathSum(list_to_tree_node([]), targetSum=0))
    print(
        solution.hasPathSum(
            list_to_tree_node([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]),
            targetSum=22,
        )
    )

# %%
