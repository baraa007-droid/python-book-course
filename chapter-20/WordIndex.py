"""Mini project: a sorted word index backed by an AVL tree."""
from AVLTree import AVLTree

words = ["python", "tree", "balance", "rotation", "height", "search"]
index = AVLTree()
for w in words:
    index.insert(w)

print("sorted:", index.inorder())
print("root:", index.root.element, "height:", index.root.height)
print("has 'rotation':", index.search("rotation"))
print("has 'graph':", index.search("graph"))
index.delete("balance")
print("after delete:", index.inorder(), "balanced:", index.is_balanced())
