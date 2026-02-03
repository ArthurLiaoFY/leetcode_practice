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
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # （Left → Right → Root）
        #     C
        #    / \
        #   A   B
        # return: [A, B, C]
        res = []
        if root is None:
            return []

        res.extend(self.postorderTraversal(root.left))
        res.extend(self.postorderTraversal(root.right))
        res.append(root.val)
        return res


if __name__ == "__main__":
    solution = Solution()
    print(solution.postorderTraversal(list_to_tree_node([1, None, 2, 3])))  # [3,2,1]
    print(
        solution.postorderTraversal(
            list_to_tree_node([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9])
        )
    )  # [4,6,7,5,2,9,8,3,1]
