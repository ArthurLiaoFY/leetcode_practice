# %%
import sys
from pathlib import Path
from typing import Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from link_list.list_node import ListNode, link_list_to_list, list_to_link_list
from utils.timer import Timer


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
    head = list_to_link_list([1, 2, 3, 4, 5])
    print(link_list_to_list(head))
    print(solution.detectCycle(head=head))
# %%
