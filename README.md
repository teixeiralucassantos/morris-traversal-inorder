# morris-traversal-inorder

Morris inorder traversal, built entirely from scratch: visits every
node of a binary tree in sorted (inorder) order using O(1) extra
space - no recursion stack, no explicit stack data structure - by
temporarily threading the tree itself and untangling it again
before traversal finishes.

## Decisions worth knowing

- **Each node's inorder predecessor gets a temporary thread back
  to it**, found by walking right from the node's left child until
  hitting a node with no right child (or one that's already
  threaded back to the current node). Following the left child
  after threading naturally dives into the left subtree, and
  eventually following that same thread leads right back to the
  current node - which is how the algorithm knows the entire left
  subtree has now been explored, without any stack recording that
  fact.
- **The thread is removed the moment it's used**, restoring the
  tree to its exact original shape before traversal returns. This
  is the property most worth verifying directly rather than taking
  on faith: the test suite and demo both traverse the same tree
  twice and confirm identical results, and separately inspect
  specific predecessor nodes' right pointers to confirm they're
  `None` again, not left dangling as leftover threads.
- **A node with no left subtree needs no predecessor-finding at
  all** - it's visited immediately and traversal moves right,
  which is also what happens to every node once its left subtree
  (real or already-exhausted) has been fully explored.

## Usage

```python
from morris_traversal_inorder import TreeNode, morris_inorder

root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6))
morris_inorder(root)  # [1, 2, 3, 4, 6]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: an employee-ID binary
search tree traversed in sorted order, direct verification that
the tree's structure is byte-for-byte unchanged after traversal,
degenerate shapes (empty, single node, fully right-skewed), and 300
random trees each traversed twice and matched against a plain
recursive inorder traversal.

- `test_no_thread_pointer_remains_after_traversal` and the demo's
  tree-structure comparison are the most distinctive checks here -
  confirming not just that the *output* is correct, but that the
  technique's entire premise (leaving no trace in the tree) actually
  holds, which a correctness check on the output alone would not
  catch if a thread were accidentally left in place.

## Known limitations

- This implementation mutates (and then restores) the tree's right
  pointers during traversal; running it concurrently with any other
  operation that reads or modifies the same tree is not safe, since
  the tree is briefly in a threaded, non-standard shape partway
  through.
- Only inorder traversal is provided; Morris's technique can be
  adapted for preorder traversal as well, but that variant is not
  included here.
