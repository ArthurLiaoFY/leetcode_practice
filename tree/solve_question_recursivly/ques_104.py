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
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        def dfs(node: Optional[TreeNode], ans: int) -> int:
            if node is None:
                return ans
            else:
                return max(dfs(node.left, ans + 1), dfs(node.right, ans + 1))

        ans = dfs(node=root, ans=0)
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxDepth(list_to_tree_node([3, 9, 20, None, None, 15, 7])))  # 3
    print(solution.maxDepth(list_to_tree_node([1, None, 2])))  # 2
    print(solution.maxDepth(list_to_tree_node([])))  # 0

# %%
