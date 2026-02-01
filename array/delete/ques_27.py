# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def removeElement(self, nums: List[int], val: int) -> int:
        front = 0
        back = len(nums) - 1

        while front <= back:
            if nums[front] == val:
                nums[front] = nums[back]
                nums[back] = None
                back -= 1
            else:
                front += 1

        return back + 1, nums


if __name__ == "__main__":
    solution = Solution()
    print(solution.removeElement(nums=[3, 2, 2, 3], val=3))
    print("--------" * 3)
    print(solution.removeElement(nums=[0, 1, 2, 2, 3, 0, 4, 2], val=2))
    print("--------" * 3)
    print(solution.removeElement(nums=[1], val=1))
    print("--------" * 3)
    print(solution.removeElement(nums=[3, 3], val=3))
    print("--------" * 3)

# %%
