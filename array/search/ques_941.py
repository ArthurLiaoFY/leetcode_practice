# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def validMountainArray(self, arr: List[int]) -> bool:
        diff_arr = [arr[i] - arr[i - 1] for i in range(1, len(arr))]
        chance = 1
        neg = False
        pos = False
        if len(arr) < 3:
            return False

        current_idx = 0
        while current_idx < len(diff_arr):
            if diff_arr[current_idx] > 0 and chance == 1:
                pos = True
                current_idx += 1
            elif diff_arr[current_idx] < 0 and chance == 0:
                neg = True
                current_idx += 1
            elif diff_arr[current_idx] == 0:
                return False
            else:
                if chance > 0:
                    chance -= 1
                else:
                    return False
        return True if chance == 0 and pos and neg else False

    @Timer
    def validMountainArrayGPT(arr: List[int]) -> bool:
        n = len(arr)
        if n < 3:
            return False

        i = 0
        # 上升段
        while i + 1 < n and arr[i] < arr[i + 1]:
            i += 1

        # 峰不能在首尾
        if i == 0 or i == n - 1:
            return False

        # 下降段
        while i + 1 < n and arr[i] > arr[i + 1]:
            i += 1

        return i == n - 1


if __name__ == "__main__":
    solution = Solution()
    print(solution.validMountainArray([2, 1]))
    print(solution.validMountainArrayGPT([2, 1]))
    print(solution.validMountainArray([3, 5, 5]))
    print(solution.validMountainArrayGPT([3, 5, 5]))
    print(solution.validMountainArray([0, 3, 2, 1]))
    print(solution.validMountainArrayGPT([0, 3, 2, 1]))

# %%
