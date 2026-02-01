# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def checkIfExist(self, arr: List[int]) -> bool:
        sorted_arr = sorted(arr)
        slow_idx = 0
        tmp_idx = 1
        while tmp_idx < len(arr):
            if sorted_arr[slow_idx] < 0:
                factor = 0.5
            else:
                factor = 2
            if sorted_arr[tmp_idx] > factor * sorted_arr[slow_idx]:
                slow_idx += 1
                tmp_idx = slow_idx + 1
            elif sorted_arr[tmp_idx] == factor * sorted_arr[slow_idx]:
                return True
            else:
                tmp_idx += 1

        return False

    @Timer
    def checkIfExistGPT(self, arr: List[int]) -> bool:
        seen = set()

        for x in arr:
            if 2 * x in seen:
                return True
            if x % 2 == 0 and x // 2 in seen:
                return True
            seen.add(x)

        return False


if __name__ == "__main__":
    solution = Solution()
    print(solution.checkIfExist(arr=[10, 2, 5, 3]))
    print(solution.checkIfExistGPT(arr=[10, 2, 5, 3]))
    print("--------" * 3)
    print(solution.checkIfExist(arr=[3, 1, 7, 11]))
    print(solution.checkIfExistGPT(arr=[3, 1, 7, 11]))
    print("--------" * 3)
    print(solution.checkIfExist(arr=[-2, 0, 10, -19, 4, 6]))
    print(solution.checkIfExistGPT(arr=[-2, 0, 10, -19, 4, 6]))
    print("--------" * 3)
    print(solution.checkIfExist(arr=[1, 2, 7, 11]))
    print(solution.checkIfExistGPT(arr=[1, 2, 7, 11]))
    print("--------" * 3)
    print(solution.checkIfExist(arr=[-2, 0, 10, -19, 4, 6]))
    print(solution.checkIfExistGPT(arr=[-2, 0, 10, -19, 4, 6]))
    print("--------" * 3)
    print(solution.checkIfExist(arr=[4, -7, 11, 4, 18]))
    print(solution.checkIfExistGPT(arr=[4, -7, 11, 4, 18]))
