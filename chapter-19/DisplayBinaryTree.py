# Chapter 19.4: display a binary tree (text version + optional Tkinter).
from BinaryTree import BinaryTree


def show_text(node, depth=0):
    """Print the tree rotated 90 degrees: right, node, left."""
    if node is None:
        return
    show_text(node.right, depth + 1)
    print("    " * depth + str(node.element))
    show_text(node.left, depth + 1)


def display_positions(node, x=400, y=30, h_gap=200):
    """Yield (element, x, y) for a graphical display; h_gap halves."""
    if node is None:
        return
    yield node.element, x, y
    yield from display_positions(node.left, x - h_gap, y + 50, h_gap // 2)
    yield from display_positions(node.right, x + h_gap, y + 50, h_gap // 2)


if __name__ == "__main__":
    tree = BinaryTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(value)
    show_text(tree.root)
    print(list(display_positions(tree.root)))
