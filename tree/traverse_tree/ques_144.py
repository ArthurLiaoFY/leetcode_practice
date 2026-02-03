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
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # (Root → Left → Right)
        #     A
        #    / \
        #   B   C
        # return: [A, B, C]
        res = []

        if not root:
            return []
        res.append(root.val)  # Root
        res.extend(self.preorderTraversal(root.left))  # Left
        res.extend(self.preorderTraversal(root.right))  # Right

        return res


if __name__ == "__main__":
    solution = Solution()
    print(solution.preorderTraversal(list_to_tree_node([1, None, 2, 3])))  # [1, 2, 3]
    print(
        solution.preorderTraversal(
            list_to_tree_node([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9])
        )
    )  # [1,2,4,5,6,7,3,8,9]
