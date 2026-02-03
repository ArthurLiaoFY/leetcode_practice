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
    head = list_to_link_list([1, 2, 3, 4, 5])
    print(link_list_to_list(head))
    print(solution.hasCycle(head=head))
