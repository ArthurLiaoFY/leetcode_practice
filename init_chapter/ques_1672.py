# %%
from typing import List
import sys
import numpy as np
from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[1]))

from utils.timer import Timer


class Solution:
    @Timer
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        max_value = 0
        for account in accounts:
            max_value = max(max_value, sum(account))

        return max_value

    @Timer
    def maximumWealthNumpy(self, nums: List[int]) -> List[int]:
        return np.cumsum(nums, axis=1).max()


if __name__ == "__main__":
    solution = Solution()
    nums = [[2, 8, 7], [7, 1, 3], [1, 9, 5]]
    print(solution.maximumWealth(nums))
    print(solution.maximumWealthNumpy(nums))

# %%
