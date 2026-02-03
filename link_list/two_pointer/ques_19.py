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
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 先走完這個link list

        dummy = ListNode(0, head)
        slow = fast = dummy

        # fast 先走 n 步
        for _ in range(n):
            fast = fast.next

        # fast, slow 一起走
        while fast.next:
            fast = fast.next
            slow = slow.next

        # 刪掉目標節點
        slow.next = slow.next.next

        return dummy.next


if __name__ == "__main__":
    head = list_to_link_list([1, 2, 3, 4, 5])
    n = 2
    print(link_list_to_list(Solution().removeNthFromEnd(head, n)))
