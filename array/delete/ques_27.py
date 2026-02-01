# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    """
    Two-pointer(前後指針)解法。

    - front 指針指向「下一個需要被檢查/可能替換的位置」
    - back 指針指向「目前可用來替換的元素(非 val)所在位置」

    當 nums[front] == val 時，使用 back 指向的元素覆蓋，
    並將 back 向左移動以縮小有效區間。
    演算法在原地(in-place)完成，時間複雜度為 O(n)，空間複雜度為 O(1)。
    """

    @Timer
    def removeElement(self, nums: List[int], val: int) -> int:
        front = 0
        back = len(nums) - 1

        while front <= back:  # 用夾的方式通常都會有這一段 while loop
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
