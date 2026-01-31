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
                    arr[i + 1] = 0  # 明確寫出 duplicate
                i += 2
            else:
                i += 1

        return arr

    def duplicateZerosOn(self, arr: List[int]) -> List[int]:
        pass


if __name__ == "__main__":
    solution = Solution()
    print(solution.duplicateZerosOnSquare([1, 0, 2, 3, 0, 4, 5, 0]))
    print(solution.duplicateZerosOnSquare([0, 0, 0, 0, 0, 0]))
    print(solution.duplicateZerosOn([1, 0, 2, 3, 0, 4, 5, 0]))
    print(solution.duplicateZerosOn([0, 0, 0, 0, 0, 0]))

# %%
