"""Test the AVLTree class (20.8): insert, delete, sorted input."""
from AVLTree import AVLTree

tree = AVLTree()
for v in [25, 20, 5, 34, 50, 30, 10]:
    tree.insert(v)
print("inorder:", tree.inorder())
print("preorder:", tree.preorder())
print("height:", tree.root.height, "balanced:", tree.is_balanced())
print("search 30:", tree.search(30), "search 99:", tree.search(99))

for v in [5, 25, 34]:
    tree.delete(v)
print("after deletes inorder:", tree.inorder())
print("after deletes preorder:", tree.preorder())
print("balanced:", tree.is_balanced(), "size:", tree.size)

sorted_tree = AVLTree()
for v in range(1, 16):
    sorted_tree.insert(v)
print("sorted 1..15 height:", sorted_tree.root.height,
      "root:", sorted_tree.root.element,
      "balanced:", sorted_tree.is_balanced())
print("duplicate insert 8:", sorted_tree.insert(8), "size:", sorted_tree.size)
print("delete absent 99:", sorted_tree.delete(99))
