# %%
from typing import List
import sys

from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[1]))

from utils.timer import Timer


class Solution:
    @Timer
    def fizzBuzz(self, n: int) -> List[str]:
        ans = []
        for i in range(1, n + 1):
            cond_1 = i % 3 == 0
            cond_2 = i % 5 == 0

            if cond_1 and cond_2:
                ans.append("FizzBuzz")
            else:
                if cond_1:
                    ans.append("Fizz")

                elif cond_2:
                    ans.append("Buzz")

                else:
                    ans.append(str(i))
        return ans


if __name__ == "__main__":
    solution = Solution()
    n = 5
    print(solution.fizzBuzz(n))


# %%
