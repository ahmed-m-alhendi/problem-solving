from solution import TreeNode, Solution


def build(values):
    """Build a tree from LeetCode's level-order list, e.g. [1, None, 2, 3]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def test_example_1():
    assert Solution().inorderTraversal(build([1, None, 2, 3])) == [1, 3, 2]


def test_example_2():
    root = build([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9])
    assert Solution().inorderTraversal(root) == [4, 2, 6, 5, 7, 1, 3, 9, 8]


def test_empty():
    assert Solution().inorderTraversal(None) == []


def test_zero_is_a_real_value():
    assert Solution().inorderTraversal(build([0, None, 2])) == [0, 2]
