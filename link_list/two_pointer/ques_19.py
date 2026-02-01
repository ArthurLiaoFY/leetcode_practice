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
