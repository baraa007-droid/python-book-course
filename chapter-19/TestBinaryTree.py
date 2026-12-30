# Chapter 19: test insert, search, traversals and delete with names.
from BinaryTree import BinaryTree


def print_tree(tree):
    print("Inorder (sorted):", tree.inorder())
    print("Postorder:", tree.postorder())
    print("Preorder:", tree.preorder())
    print("The number of nodes is", tree.get_size())


def main():
    tree = BinaryTree()
    for name in ["George", "Michael", "Tom", "Adam", "Jones", "Peter", "Daniel"]:
        tree.insert(name)
    print_tree(tree)
    for name in ["George", "Adam", "Michael"]:
        print("\nAfter delete", name + ":")
        tree.delete(name)
        print_tree(tree)


if __name__ == "__main__":
    main()
