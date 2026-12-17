"""
Task 1: E-commerce product categories using a Binary Search Tree.

A BST stores smaller values on the left and larger values on the right.
This example uses category names, so comparisons are alphabetical.
"""

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert a category into the tree."""
        if self.root is None:
            self.root = Node(value)
            return

        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right
            else:
                # Do not insert duplicate category names.
                return

    def search(self, value):
        """Return True if the category is present, otherwise False."""
        current = self.root

        while current is not None:
            if value == current.value:
                return True
            if value < current.value:
                current = current.left
            else:
                current = current.right

        return False

    def inorder(self, node):
        if node is not None:
            self.inorder(node.left)
            print(node.value, end=" | ")
            self.inorder(node.right)

    def preorder(self, node):
        if node is not None:
            print(node.value, end=" | ")
            self.preorder(node.left)
            self.preorder(node.right)

    def postorder(self, node):
        if node is not None:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.value, end=" | ")


def main():
    categories = [
        "Electronics", "Clothing", "Books", "Furniture", "Footwear",
        "Groceries", "Mobiles", "Laptops", "Accessories", "Sports",
        "Beauty", "Toys", "Kitchen", "Watches", "Gaming"
    ]

    tree = BinarySearchTree()

    for category in categories:
        tree.insert(category)

    print("TASK 1 - BINARY SEARCH TREE")
    print("Number of categories inserted:", len(categories))

    print("\nInorder traversal (alphabetical order):")
    tree.inorder(tree.root)

    print("\n\nPreorder traversal:")
    tree.preorder(tree.root)

    print("\n\nPostorder traversal:")
    tree.postorder(tree.root)

    print("\n\nSearch tests:")
    for name in ["Mobiles", "Books", "Stationery"]:
        print(f"{name}: {'Found' if tree.search(name) else 'Not found'}")


if __name__ == "__main__":
    main()
