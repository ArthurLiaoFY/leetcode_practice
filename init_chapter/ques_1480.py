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
    def runningSum(self, nums: List[int]) -> List[int]:
        return [sum(nums[: i + 1]) for i in range(len(nums))]

    @Timer
    def runningSumNumpy(self, nums: List[int]) -> List[int]:
        return np.cumsum(nums).tolist()


if __name__ == "__main__":
    solution = Solution()
    nums = [1, 2, 3, 4]
    print(solution.runningSum(nums))
    print(solution.runningSumNumpy(nums))

# %%
