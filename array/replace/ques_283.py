# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def moveZeroesGPT(self, nums: List[int]) -> None:
        insert_pos = 0  # 0 的位置

        for i in range(len(nums)):
            if nums[i] != 0:  # i 是非0的位置
                nums[insert_pos], nums[i] = (
                    nums[i],
                    nums[insert_pos],
                )  # 把它放到insert_pos的位置
                insert_pos += 1  # 3. insert_pos已經不是0的所以給它+1

            print(f"current nums: {nums}")


if __name__ == "__main__":
    solution = Solution()
    print(solution.moveZeroesGPT(nums=[0, 1, 0, 3, 12]))
