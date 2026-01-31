from collections import Counter
import sys
import os

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from timer import Timer


class Solution:
    @Timer
    def canConstructCounter(self, ransomNote: str, magazine: str) -> bool:
        big = Counter(magazine)
        small = Counter(ransomNote)
        for i in small:
            if small[i] > big[i]:
                return False
        else:
            return True

    @Timer
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        for i in ransomNote:
            if i not in magazine:
                return False
            else:
                magazine = magazine.replace(i, "", 1)
        return True


if __name__ == "__main__":
    solution = Solution()
    print(solution.canConstructCounter("a", "b"))
    print(solution.canConstruct("a", "b"))
