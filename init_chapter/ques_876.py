# %%
from typing import Optional
import sys
from pathlib import Path

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[1]))

from utils.timer import Timer


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    @Timer
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        middle = head
        final = head

        while final.next is not None:
            middle = middle.next
            final = final.next.next
            if final is None:
                break

        return middle


if __name__ == "__main__":
    solution = Solution()
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5, ListNode(6))))))
    print(solution.middleNode(head))
# %%
