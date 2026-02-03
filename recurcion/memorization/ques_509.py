# %%
import sys
from pathlib import Path
from typing import List, Optional, Tuple

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def getRow(self, rowIndex: int) -> List[int]:
        if rowIndex == 0:
            return [1]
        elif rowIndex == 1:
            return [1, 1]
        else:
            prev_row = self.getRow(rowIndex - 1)
            return [1] + [a + b for a, b in zip(prev_row[:-1], prev_row[1:])] + [1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.getRow(0))
    print(solution.getRow(1))
    print(solution.getRow(2))
    print(solution.getRow(3))
    print(solution.getRow(4))
