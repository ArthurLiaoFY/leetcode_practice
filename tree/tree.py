from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def list_to_tree_node(arr: List[Optional[int]]) -> Optional[TreeNode]:
    if not arr or arr[0] is None:
        return None

    root = TreeNode(arr[0])
    queue = deque([root])
    i = 1

    while queue and i < len(arr):
        node = queue.popleft()

        # left child
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1

        # right child
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1

    return root


def tree_node_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    if not root:
        return []

    res = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node:
            res.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            res.append(None)

    # 移除尾端多餘的 null
    while res and res[-1] is None:
        res.pop()

    return res


if __name__ == "__main__":
    root = list_to_tree_node([1, 2, 3, 4, 5, 6, 7])
    print(tree_node_to_list(root))
