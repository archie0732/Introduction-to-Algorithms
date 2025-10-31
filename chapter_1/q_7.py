"""
Write an algorithm that determines whether or not an almost complete binary tree is a heap

題目沒寫是什麼的話預設是大根堆 (max-heap)
"""

from utils.build_binary_tree import TreeNode


def is_binary_tree_heap(root: TreeNode) -> bool:
    if root is None:
        return True

    if root.left is not None and root.left.key > root.key:
        return False
    if root.right is not None and root.right.key > root.key:
        return False

    return is_binary_tree_heap(root.left) and is_binary_tree_heap(root.right)
