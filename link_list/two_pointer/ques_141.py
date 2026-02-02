# %%
import sys
from pathlib import Path
from typing import List, Optional, Tuple

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from link_list.list_node import ListNode
from utils.timer import Timer


class Solution:
    @Timer
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        if head is None:
            return False
        while head:
            if head in seen:
                return True
            seen.add(head)
            head = head.next
        return False


if __name__ == "__main__":
    solution = Solution()
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = head
    print(solution.hasCycle(head=head))
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    print(solution.hasCycle(head=head))
