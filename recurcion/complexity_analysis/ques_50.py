# %%
import sys
from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class Solution:
    @Timer
    def myPowGPT(self, x: float, n: int) -> float:
        if n == 0:
            return 1

        if n < 0:
            return 1 / self.myPow(x, -n)

        half = self.myPow(x, n // 2)

        if n % 2 == 0:
            return half * half
        else:
            return half * half * x

    @Timer
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1

        if n < 0:
            return 1 / self.myPow(x, -1 * n)

        return x * self.myPow(x, n - 1)


if __name__ == "__main__":
    solution = Solution()
    print(solution.myPow(2, 10))
