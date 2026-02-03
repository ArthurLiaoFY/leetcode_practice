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
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        first = head
        second = head.next

        # 遞迴處理後續節點
        first.next = self.swapPairs(second.next)
        second.next = first

        return second


if __name__ == "__main__":
    solution = Solution()
    print(link_list_to_list(solution.swapPairs(list_to_link_list([1, 2]))))
