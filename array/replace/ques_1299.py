# %%
from pathlib import Path
from typing import List
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def replaceElements(self, arr: List[int]) -> List[int]:
        # 如果向前之後又要向後,那為何不一開始就從後面開始向後呢
        max_right = -1

        for i in range(len(arr) - 1, -1, -1):
            current = arr[i]
            max_right = max(max_right, current)
            arr[i] = max_right
            print(
                f"current_idx: {i}, arr: {arr}, max_right: {max_right}, current: {current}"
            )

        return arr


if __name__ == "__main__":
    solution = Solution()
    print(solution.replaceElements(arr=[17, 18, 5, 4, 6, 1]))

# %%
