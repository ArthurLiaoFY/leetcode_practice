# %%
from typing import List
import sys
import os
import numpy as np

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from timer import Timer


class Solution:
    @Timer
    def numberOfSteps(self, num: int) -> int:
        step = 0
        while num > 0:
            step += 1
            if num % 2 == 0:
                # not odd
                num /= 2
            else:
                num -= 1
        return step


if __name__ == "__main__":
    solution = Solution()
    num = 14
    print(solution.numberOfSteps(num))
