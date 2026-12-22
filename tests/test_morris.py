import random

from morris_traversal_inorder import TreeNode, morris_inorder


def _recursive_inorder(node: TreeNode | None) -> list:
    if node is None:
        return []
    return _recursive_inorder(node.left) + [node.value] + _recursive_inorder(node.right)


def _insert_bst(root, value):
    if root is None:
        return TreeNode(value)
    if value < root.value:
        root.left = _insert_bst(root.left, value)
    else:
        root.right = _insert_bst(root.right, value)
    return root


def _build_random_bst(values):
    root = None
    for value in values:
        root = _insert_bst(root, value)
    return root


class TestKnownShapes:
    def test_an_empty_tree_returns_an_empty_list(self):
        assert morris_inorder(None) == []

    def test_a_single_node_tree(self):
        assert morris_inorder(TreeNode(5)) == [5]

    def test_a_balanced_tree(self):
        root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, TreeNode(5), TreeNode(7)))
        assert morris_inorder(root) == [1, 2, 3, 4, 5, 6, 7]

    def test_a_left_skewed_tree(self):
        root = TreeNode(3, TreeNode(2, TreeNode(1)))
        assert morris_inorder(root) == [1, 2, 3]

    def test_a_right_skewed_tree(self):
        root = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
        assert morris_inorder(root) == [1, 2, 3]


class TestTreeIsRestoredAfterTraversal:
    def test_traversing_twice_gives_the_same_result(self):
        """The defining correctness property of Morris traversal:
        every temporary thread it adds must be removed again by the
        time traversal finishes, leaving the tree in its exact
        original shape - checked here by traversing the same tree
        twice and confirming both results match, since a leftover
        thread would corrupt the second traversal."""
        root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, TreeNode(5), TreeNode(7)))
        first = morris_inorder(root)
        second = morris_inorder(root)
        assert first == second == [1, 2, 3, 4, 5, 6, 7]

    def test_no_thread_pointer_remains_after_traversal(self):
        """Directly inspects the tree structure after traversal to
        confirm no node's right pointer was left pointing somewhere
        it didn't originally point - the predecessor's right child
        (originally None, since it had no right subtree before
        threading) must be None again afterward."""
        root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, TreeNode(5), TreeNode(7)))
        morris_inorder(root)
        # The predecessor of the root (node 3, the rightmost node
        # of the root's left subtree) must have its right pointer
        # restored to None, not left threaded back to the root.
        assert root.left.right.right is None
        # Likewise for node 2's own predecessor (node 1).
        assert root.left.left.right is None


class TestRandomStressAgainstRecursiveInorder:
    def test_many_random_bsts_match_a_recursive_inorder_traversal(self):
        """The core correctness property: Morris traversal's output
        must exactly match a plain recursive inorder traversal
        across many randomly shaped trees - and traversing the same
        tree a second time must still match, confirming the O(1)-
        space threading trick never leaves the tree corrupted."""
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(0, 30)
            values = rng.sample(range(1000), n)
            tree = _build_random_bst(values)
            expected = _recursive_inorder(tree)
            assert morris_inorder(tree) == expected
            assert morris_inorder(tree) == expected
