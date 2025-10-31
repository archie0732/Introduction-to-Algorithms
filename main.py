from utils.build_binary_tree import TreeNode, build_tree_from_array
from chapter_1.q_7 import is_binary_tree_heap


def main():
    print(f"{'='*10}7{'='*10}")
    a = build_tree_from_array([10, 9, 8, 7, 6, 5, 4])
    print(is_binary_tree_heap(a))


if __name__ == "__main__":
    main()
