# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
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
