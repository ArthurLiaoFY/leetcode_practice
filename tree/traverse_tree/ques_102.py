# %%
import sys
from pathlib import Path
from typing import List, Optional

# Add the parent directory to sys.path to allow importing timer.py
sys.path.append(str(Path(__file__).resolve().parents[2]))
from tree.tree import TreeNode, list_to_tree_node
from utils.timer import Timer


class Solution:
    @Timer
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        root_list = [root]
        while True:
            vals = []
            curr_depth_res = []
            for r in root_list:
                if r is None:
                    r = TreeNode(val=None)
                vals.append(r.val)
                curr_depth_res.append(r.val)
            if all([v is None for v in vals]):
                # 全部都空了就不要 append
                break
            else:
                new_root_list = []
                res.append([a for a in curr_depth_res if a is not None])
                for r in root_list:
                    if r is None:
                        r = TreeNode(val=None)
                    new_root_list.extend([r.left, r.right])
                root_list = new_root_list

        return res

    def levelOrderGPT(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        def dfs(node, depth):
            if not node:
                return
            if depth == len(res):
                res.append([])

            res[depth].append(node.val)
            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)

        dfs(root, 0)
        return res


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.levelOrder(list_to_tree_node([3, 9, 20, None, None, 15, 7]))
    )  # [[3],[9,20],[15,7]]
    print(solution.levelOrder(list_to_tree_node([1])))  # [[1]]
    print(solution.levelOrder(list_to_tree_node([])))  # []
