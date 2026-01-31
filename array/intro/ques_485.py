# %%
from typing import List
import sys
from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        max_ans = 0
        for n in nums:
            if n == 1:
                ans += 1
            else:
                max_ans = max(max_ans, ans)
                ans = 0

        return max(max_ans, ans)


if __name__ == "__main__":
    solution = Solution()
    print(solution.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]))
# %%
