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


def test_same():
    assert Solution().isSameTree(build([1, 2, 3]), build([1, 2, 3])) is True


def test_same_inorder_different_shape():
    # broke attempt 1
    assert Solution().isSameTree(build([1, None, 2]), build([2, 1])) is False
    assert Solution().isSameTree(build([1, 2]), build([1, None, 2])) is False


def test_one_side_missing():
    # broke attempt 2 with AttributeError
    assert Solution().isSameTree(build([1, 2]), build([1])) is False


def test_both_empty():
    assert Solution().isSameTree(None, None) is True


def test_different_values():
    assert Solution().isSameTree(build([1, 2, 1]), build([1, 1, 2])) is False
