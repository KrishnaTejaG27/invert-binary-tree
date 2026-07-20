from solution import TreeNode, Solution


def level_order(root):
    if not root:
        return []

    queue = [root]
    result = []

    while queue:
        node = queue.pop(0)

        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)

    return result


def test_example():
    root = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(7, TreeNode(6), TreeNode(9))
    )

    solution = Solution()

    inverted = solution.invertTree(root)

    assert level_order(inverted) == [4, 7, 2, 9, 6, 3, 1]


def test_single_node():
    root = TreeNode(1)

    solution = Solution()

    inverted = solution.invertTree(root)

    assert level_order(inverted) == [1]


def test_empty_tree():
    solution = Solution()

    assert solution.invertTree(None) is None


if __name__ == "__main__":
    test_example()
    test_single_node()
    test_empty_tree()

    print("All tests passed!")
