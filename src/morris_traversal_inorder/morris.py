"""Morris inorder traversal, built from scratch: visits every node
of a binary tree in inorder (left, node, right) using O(1) extra
space - no recursion stack and no explicit stack data structure -
by temporarily threading the tree itself: each node without a left
subtree yet to explore gets a temporary "thread" pointer added from
its inorder predecessor back to itself, which is removed again the
moment it's been used, leaving the original tree structure intact
by the time traversal finishes."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar

__all__ = ["TreeNode", "morris_inorder"]

T = TypeVar("T")


@dataclass
class TreeNode(Generic[T]):
    value: T
    left: "TreeNode[T] | None" = None
    right: "TreeNode[T] | None" = None


def morris_inorder(root: TreeNode[T] | None) -> list[T]:
    """Returns the values of the tree rooted at `root` in inorder,
    using Morris's threading technique rather than recursion or an
    explicit stack.

    For each node with a left subtree, that subtree's rightmost
    node (the current node's inorder predecessor) is found and a
    temporary link is created from it back to the current node.
    Following the left child then naturally leads to exploring the
    left subtree, and eventually following that same temporary
    thread leads right back to the current node - at which point
    the thread is removed (restoring the tree to its original
    shape) and the current node is visited before moving right.
    A node with no left subtree is visited immediately and the
    traversal simply moves right.
    """
    result: list[T] = []
    current = root

    while current is not None:
        if current.left is None:
            result.append(current.value)
            current = current.right
            continue

        predecessor = current.left
        while predecessor.right is not None and predecessor.right is not current:
            predecessor = predecessor.right

        if predecessor.right is None:
            # First visit to this node: thread the predecessor
            # forward to it, then descend into the left subtree.
            predecessor.right = current
            current = current.left
        else:
            # Second visit: the thread led back here, meaning the
            # entire left subtree has now been explored - remove
            # the thread to restore the tree, visit this node, and
            # move on to the right subtree.
            predecessor.right = None
            result.append(current.value)
            current = current.right

    return result
