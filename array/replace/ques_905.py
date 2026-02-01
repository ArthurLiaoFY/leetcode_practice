from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        front_idx = 0  # odd idx
        end_idx = len(nums) - 1  # even idx

        while front_idx < end_idx:
            if nums[front_idx] % 2 == 0:
                front_idx += 1
            else:
                # odd in front
                if nums[end_idx] % 2 == 0:
                    # even in back
                    nums[front_idx], nums[end_idx] = nums[end_idx], nums[front_idx]
                    end_idx -= 1
                else:
                    end_idx -= 1

        return nums

    @Timer
    def sortArrayByParityForLoop(self, nums: List[int]) -> List[int]:
        front_idx = 0  # even idx

        for i in range(len(nums)):  # i is odd idx
            if nums[i] % 2 == 0:
                nums[front_idx], nums[i] = nums[i], nums[front_idx]
                front_idx += 1

        return nums


if __name__ == "__main__":
    solution = Solution()
    print(solution.sortArrayByParity(nums=[3, 1, 2, 4]))
    print(solution.sortArrayByParityForLoop(nums=[3, 1, 2, 4]))
    print(solution.sortArrayByParity(nums=[1, 1, 1, 2]))
    print(solution.sortArrayByParityForLoop(nums=[1, 1, 1, 2]))
