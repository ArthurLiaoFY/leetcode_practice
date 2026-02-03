# %%
import sys
from pathlib import Path
from typing import Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from link_list.list_node import ListNode, list_to_link_list
from utils.timer import Timer


class Solution:
    @Timer
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        vals = []
        while head:
            vals.append(head.val)
            head = head.next

        return vals == vals[::-1]


if __name__ == "__main__":
    solution = Solution()
    head = list_to_link_list([1, 2, 2, 1])
    print(solution.isPalindrome(head=head))
    head = list_to_link_list([1, 2])
    print(solution.isPalindrome(head=head))
    head = list_to_link_list([1, 1, 2, 1])
    print(solution.isPalindrome(head=head))
