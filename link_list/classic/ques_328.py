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
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head  # 空或只有一個節點直接返回

        odd = head  # 奇數頭
        even = head.next  # 偶數頭
        even_head = even  # 偶數頭的副本

        while even and even.next:
            odd.next = even.next  # 奇數接下一個奇數
            odd = odd.next  # 奇數指針移動
            even.next = odd.next  # 偶數接下一個偶數
            even = even.next  # 偶數指針移動

        odd.next = even_head
        return head


if __name__ == "__main__":
    solution = Solution()
    head = list_to_link_list([1, 2, 6, 3, 4, 5, 6])

    print(link_list_to_list(solution.removeElements(head=head, val=6)))
