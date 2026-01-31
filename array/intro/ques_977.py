# %%
from typing import List
import sys
from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))

from utils.timer import Timer


class Solution:
    @Timer
    def sortedSquares(self, nums: List[int]) -> List[int]:
        res = []
        for n in nums:
            res.append(n**2)

        return sorted(res)


if __name__ == "__main__":
    solution = Solution()
    print(solution.sortedSquares([-4, -1, 0, 3, 10]))

# %%
