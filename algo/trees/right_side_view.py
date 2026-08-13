from collections import deque
from typing import Optional
from algo.trees.tree_node import TreeNode


def right_side_view(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    res: list[int] = []
    q = deque([root])
    while q:
        n = len(q)
        for i in range(n):
            node = q.popleft()
            if i == n - 1:
                res.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return res
