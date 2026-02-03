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
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # case 1: head: [2, 1, None]
        # case 2: head: [3, 2, 1, None]

        # Base case：空 or 只有一個節點, 不是 None 就是 1
        if not head or not head.next:
            return head

        new_head = self.reverseList(head.next)
        # case 1: new_head: [1, None]
        # case 2: head: [1, 2, None]

        head.next.next = head  # case 1: 說明 1 的下一個是在記憶體 2 ...(先不管 2 後面怎麼接). case 2: 說明 2 的下一個是在記憶體 3 ...(先不管 3 後面怎麼接)
        head.next = None  # case 1: 說明 2 的下一個就沒了. case 2: 說明 3 的下一個就沒了
        return new_head  # case 1: 回傳 [1, 2, None]. case 2: 回傳 [1, 2, 3, None]


if __name__ == "__main__":
    solution = Solution()
    head = list_to_link_list([5, 4, 3, 2, 1])
    print(link_list_to_list(head))
    print(solution.reverseList(head))
