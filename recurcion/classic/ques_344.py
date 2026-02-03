# %%
import sys
from pathlib import Path
from typing import List

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        for i in range(len(s) // 2):
            s[i], s[len(s) - i - 1] = s[len(s) - i - 1], s[i]

        return s


if __name__ == "__main__":
    solution = Solution()
    print(solution.reverseString(["h", "e", "l", "l", "o"]))
