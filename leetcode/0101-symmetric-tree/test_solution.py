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


def test_symmetric():
    assert Solution().isSymmetric(build([1, 2, 2, 3, 4, 4, 3])) is True


def test_not_symmetric():
    assert Solution().isSymmetric(build([1, 2, 2, None, 3, None, 3])) is False


def test_single_node():
    assert Solution().isSymmetric(build([1])) is True


def test_one_child_each_but_mirrored():
    # the case that corrected my "one child = not symmetric" idea
    assert Solution().isSymmetric(build([1, 3, 3, 4, None, None, 4])) is True


def test_same_values_wrong_positions():
    assert Solution().isSymmetric(build([1, 2, 2, 2, None, 2])) is False
