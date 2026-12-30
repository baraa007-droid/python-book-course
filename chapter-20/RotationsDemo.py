"""The four imbalance cases, one small tree each (20.2)."""
from AVLTree import AVLTree

for name, values in [
    ("LL", [30, 20, 10]),
    ("RR", [10, 20, 30]),
    ("LR", [30, 10, 20]),
    ("RL", [10, 30, 20]),
]:
    tree = AVLTree()
    for v in values:
        tree.insert(v)
    print(name, values, "root", tree.root.element, "preorder", tree.preorder())
