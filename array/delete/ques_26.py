# %%
from pathlib import Path
from typing import List, Tuple
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    """
    Two Pointers 題型核心概念：

    - 一個 pointer 用來「保留答案區(valid / result region)」
    - 另一個 pointer 用來「探索世界(traverse 整個陣列)」

    在此題中：
    - fast(快指針)負責從左到右遍歷整個 nums
    - slow(慢指針)指向目前「不重複元素區」的最後一個位置

    當 fast 發現新的、不重複的元素時：
    - slow 向右移動一格
    - 將 nums[fast] 覆蓋到 nums[slow]

    最終：
    - nums 的前 slow + 1 個元素即為去重後結果
    - 回傳值為不重複元素的數量(slow + 1)
    """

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

        return slow + 1, nums[: slow + 1]

    @Timer
    def removeDuplicatesGPT(self, nums: List[int]) -> int:
        slow = 0

        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                # slow 以前(含)的都是唯一的
                slow += 1
                nums[slow] = nums[fast]

        return slow + 1, nums[: slow + 1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.removeDuplicatesGPT(nums=[1, 1, 2]))
    print("--------" * 3)
    print(solution.removeDuplicatesGPT(nums=[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))
    print("--------" * 3)
    print(solution.removeDuplicatesGPT(nums=[1]))
    print("--------" * 3)
    print(solution.removeDuplicatesGPT(nums=[3, 3]))
    print("--------" * 3)

# %%
