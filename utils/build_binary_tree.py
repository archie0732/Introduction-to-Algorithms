class TreeNode:
    """
    表示二元樹中一個節點的類別結構。
    """

    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right

    def __repr__(self):
        return f"Node({self.key})"


def build_tree_from_array(arr: list) -> TreeNode | None:
    n = len(arr)
    if n == 0:
        return None

    def build_recursive(i: int) -> TreeNode | None:
        if i >= n:
            return None

        root = TreeNode(arr[i])
        # 遞迴創建左子樹 (索引 2*i + 1)
        root.left = build_recursive(2 * i + 1)
        # 遞迴創建右子樹 (索引 2*i + 2)
        root.right = build_recursive(2 * i + 2)
        return root

    return build_recursive(0)


# test areas
arr = [1, 2, 3, 4, 5, 6, 7]
root = build_tree_from_array(arr)
