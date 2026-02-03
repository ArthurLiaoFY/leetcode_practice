# %%
import sys
from collections import deque
from pathlib import Path
from typing import List, Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from tree.tree import TreeNode


def bfs(root: Optional[TreeNode]) -> List[int]:
    if not root:
        return []

    res = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        res.append(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return res
