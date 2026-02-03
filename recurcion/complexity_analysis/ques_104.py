# %%
import sys
from pathlib import Path
from typing import Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    @Timer
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxDepth(2, 10))
