# %%
from typing import List
import sys
import os
import numpy as np

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from timer import Timer


class Solution:
    @Timer
    def RunningSum(self, nums: List[int]) -> List[int]:
        return [sum(nums[: i + 1]) for i in range(len(nums))]

    @Timer
    def RunningSumNumpy(self, nums: List[int]) -> List[int]:
        return np.cumsum(nums).tolist()


if __name__ == "__main__":
    solution = Solution()
    nums = [1, 2, 3, 4]
    print(solution.RunningSum(nums))
    print(solution.RunningSumNumpy(nums))

# %%
