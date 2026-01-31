# %%
from typing import List
import sys
import os

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from timer import Timer


class Solution:
    @Timer
    def findNumbers(self, nums: List[int]) -> int:
        ans = 0
        for n in nums:
            if len(str(n)) % 2 == 0:
                # even
                ans += 1

        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.findNumbers([12, 345, 2, 6, 7896]))
# %%
