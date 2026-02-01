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
