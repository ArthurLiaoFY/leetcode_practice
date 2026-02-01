# %%
from typing import List
import sys
from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer
# %%


class Solution:
    @Timer
    def duplicateZerosOnSquare(self, arr: List[int]) -> List[int]:
        n = len(arr)
        i = 0

        while i < n:
            if arr[i] == 0:
                for j in range(n - 1, i, -1):
                    arr[j] = arr[j - 1]
                if i + 1 < n:
                    arr[i + 1] = 0
                i += 2
            else:
                i += 1

        return arr

    @Timer
    def duplicateZerosOn(self, arr: List[int]) -> List[int]:
        n = len(arr)
        zeros = arr.count(0)

        # i：原陣列索引
        # j：邏輯展開後的索引, 所以後續在填入數值的時候都是以j為主
        i = n - 1
        j = n + zeros - 1  # 0乘上2後的長度

        print(f"origin arr: {arr}")
        # 從後往前填
        while i >= 0:
            if j < n:
                # 因為超出n的都不紀錄,所以這裡直接下這個 if j < n:
                arr[j] = arr[i]

            if arr[i] == 0:
                # 先看這段
                j -= 1
                if j < n:
                    # 因為超出n的都不紀錄,所以這裡直接下這個 if j < n:
                    arr[j] = 0

            i -= 1
            j -= 1
            if j < n:
                print(f"current i: {i}, current j: {j}, n: {n}, current arr: {arr}")

        return arr


if __name__ == "__main__":
    solution = Solution()
    print(solution.duplicateZerosOnSquare([1, 0, 2, 3, 0, 4, 5, 0]))
    print(solution.duplicateZerosOnSquare([0, 0, 0, 0, 0, 0]))
    print(solution.duplicateZerosOn([1, 0, 2, 3, 0, 4, 5, 0]))
    print(solution.duplicateZerosOn([0, 0, 0, 0, 0, 0]))

# %%
