# %%
import sys
from pathlib import Path
from typing import List, Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from tree.tree import TreeNode, list_to_tree_node
from utils.timer import Timer


class Solution:
    @Timer
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # (Left → Root → Right)
        #     B
        #    / \
        #   A   C
        # return: [A, B, C]
        # 先取左邊Ａ, 在取B, 最後取右邊C
        # 做完這小輪後回傳 recursive
        res = []
        if root is None:
            return []

        res.extend(self.inorderTraversal(root.left))
        res.append(root.val)
        res.extend(self.inorderTraversal(root.right))
        return res


if __name__ == "__main__":
    solution = Solution()
    print(solution.inorderTraversal(list_to_tree_node([1, None, 2, 3])))  # [1, 3, 2]
    print(
        solution.inorderTraversal(
            list_to_tree_node([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9])
        )
    )  # [4, 2, 6, 5, 7, 1, 3, 9, 8]

# %%
