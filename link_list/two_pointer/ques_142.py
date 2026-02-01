# %%
from pathlib import Path
from typing import List, Tuple, Optional
import sys

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.timer import Timer


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    @Timer
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return None

        slow = fast = head

        # Phase 1: 判斷是否有 cycle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        else:
            # 沒有 cycle
            return False

        # Phase 2: 找 cycle 起點
        slow = head
        while slow != fast:
            slow = slow.next
            fast = fast.next

        return True


if __name__ == "__main__":
    solution = Solution()
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = head
    print(solution.detectCycle(head=head))
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    print(solution.detectCycle(head=head))
