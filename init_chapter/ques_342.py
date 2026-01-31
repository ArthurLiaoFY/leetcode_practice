# %%
import sys
from pathlib import Path


# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.timer import Timer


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

# %%
