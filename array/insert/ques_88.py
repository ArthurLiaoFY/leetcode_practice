# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    """
    後方指針型（從尾部開始合併）解法。

    問題核心：
    - nums1 後面有額外空間存放 nums2
    - 若從前往後合併，會遇到「覆蓋尚未比較的元素」的問題
    - 從後往前比較，較大的元素直接放在 nums1 尾部，不會覆蓋尚未處理的元素

    算法特點：
    - 原地合併 (in-place)
    - 時間複雜度 O(m + n)
    - 空間複雜度 O(1)

    指針方向選擇案例：
    1. 後方指針（尾部掃描）：
       - 適用場景: nums1 後面有空格可直接覆蓋
       - 優點: 邏輯簡單、O(1) 空間、不會覆蓋尚未處理元素
       - 本題採用此方法

    2. 前方指針（頭部掃描）：
       - 適用場景: nums1 沒空格或必須保留原位順序
       - 缺點: 可能覆蓋尚未處理元素，需要額外暫存或搬移
       - 不適合本題，但在其他 merge 類題可能需要考慮
    """

    @Timer
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m - 1
        j = n - 1
        k = m + n - 1

        while i >= 0 and j >= 0:
            print(f"current k: {k}, current i: {i}, current j: {j}")
            if nums2[j] >= nums1[i]:
                # nums2 insert behind
                nums1[k] = nums2[j]
                j -= 1

            else:
                nums1[k] = nums1[i]
                i -= 1
            print(nums1)

            k -= 1

        while j >= 0:
            print(f"current k: {k}, current i: {i}, current j: {j}")
            nums1[k] = nums2[j]
            print(nums1)
            j -= 1
            k -= 1

        return nums1


if __name__ == "__main__":
    solution = Solution()
    print(solution.merge([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))
    print("--------" * 3)
    print(solution.merge([2, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3))
    print("--------" * 3)
    print(solution.merge([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3))
# %%
