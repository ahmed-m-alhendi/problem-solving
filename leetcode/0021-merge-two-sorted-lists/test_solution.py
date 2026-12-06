from solution import ListNode, Solution


def build(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def test_example():
    merged = Solution().mergeTwoLists(build([1, 2, 4]), build([1, 3, 4]))
    assert to_list(merged) == [1, 1, 2, 3, 4, 4]


def test_both_empty():
    assert Solution().mergeTwoLists(None, None) is None


def test_one_empty():
    assert to_list(Solution().mergeTwoLists(None, build([0]))) == [0]


def test_one_list_runs_out_first():
    merged = Solution().mergeTwoLists(build([1, 2]), build([3, 4, 5]))
    assert to_list(merged) == [1, 2, 3, 4, 5]
