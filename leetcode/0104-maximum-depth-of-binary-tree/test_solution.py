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


def test_examples():
    assert Solution().maxDepth(build([3, 9, 20, None, None, 15, 7])) == 3
    assert Solution().maxDepth(build([1, None, 2])) == 2


def test_empty():
    assert Solution().maxDepth(None) == 0


def test_single_node():
    assert Solution().maxDepth(build([0])) == 1


def test_skewed():
    assert Solution().maxDepth(build([1, 2, None, 3, None, 4])) == 4
