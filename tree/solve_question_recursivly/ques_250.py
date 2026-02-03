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
    def countUnivalSubtrees(self, root: Optional[TreeNode]) -> int:
        self.count = 0

        def dfs(node):
            if not node:
                return True  # 空樹視為 univalue

            left = dfs(node.left)
            right = dfs(node.right)

            # 左右其中一邊不是 univalue → 直接失敗
            if not left or not right:
                return False

            # 左子樹存在但值不同
            if node.left and node.left.val != node.val:
                return False

            # 右子樹存在但值不同
            if node.right and node.right.val != node.val:
                return False

            # 到這裡代表是 univalue subtree
            self.count += 1
            return True

        dfs(root)
        return self.count


if __name__ == "__main__":
    solution = Solution()
    print(solution.countUnivalSubtrees(list_to_tree_node([5, 1, 5, 5, 5, 5, 5])))

# %%
