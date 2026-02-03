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
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:
        seen = set()
        while headA:
            seen.add(headA)
            headA = headA.next

        while headB:
            if headB in seen:
                return headB
            headB = headB.next

        return None


if __name__ == "__main__":
    solution = Solution()
    headA = list_to_link_list([1, 2, 3, 4, 5])
    headB = list_to_link_list([6, 7, 8, 9, 10])
    print(link_list_to_list(headA))
    print(link_list_to_list(headB))
    print(solution.getIntersectionNode(headA, headB))

    solution = Solution()
    headA = list_to_link_list([1, 2, 3, 4, 5])
    headB = list_to_link_list([6, 7, 8, 9, 10])
    headC = list_to_link_list([1, 2, 3])
    headA.next = headC
    headB.next = headC
    print(link_list_to_list(headA))
    print(link_list_to_list(headB))
    print(solution.getIntersectionNode(headA, headB))
