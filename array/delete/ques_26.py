# %%
from pathlib import Path
from typing import List, Tuple
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def removeDuplicates(self, nums: List[int]) -> Tuple[int, List[int]]:
        slow = 0
        fast = 1
        if len(nums) == 1:
            return 1, nums
        else:
            while fast < len(nums):
                if nums[fast] == nums[slow]:
                    fast += 1
                else:
                    nums[slow + 1] = nums[fast]
                    slow += 1
                    fast += 1

            return slow + 1, nums

    @Timer
    def removeDuplicatesGPT(self, nums: List[int]) -> int:
        slow = 0

        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow] = nums[fast]

        return slow + 1


if __name__ == "__main__":
    solution = Solution()
    print(solution.removeDuplicates(nums=[3, 2, 2, 3]))
    print("--------" * 3)
    print(solution.removeDuplicates(nums=[0, 1, 2, 2, 3, 0, 4, 2]))
    print("--------" * 3)
    print(solution.removeDuplicates(nums=[1]))
    print("--------" * 3)
    print(solution.removeDuplicates(nums=[3, 3]))
    print("--------" * 3)

# %%
