class Node:
    def __init__(self, code):
        self.code = code
        self.left = None
        self.right = None


class HubTree:
    def __init__(self):
        self.root = None

    def insert(self, code):
        if self.root is None:
            self.root = Node(code)
            return

        current = self.root
        while True:
            if code < current.code:
                if current.left is None:
                    current.left = Node(code)
                    return
                current = current.left
            elif code > current.code:
                if current.right is None:
                    current.right = Node(code)
                    return
                current = current.right
            else:
                return

    def search(self, code):
        current = self.root
        while current:
            if code == current.code:
                return True
            if code < current.code:
                current = current.left
            else:
                current = current.right
        return False

    def height(self, node):
        if node is None:
            return -1
        left_height = self.height(node.left)
        right_height = self.height(node.right)
        return 1 + max(left_height, right_height)


def main():
    hubs = ["CHN", "BLR", "MUM", "DEL", "HYD", "CBE", "KOC"]
    tree = HubTree()

    for hub in hubs:
        tree.insert(hub)

    print("HUB BINARY SEARCH TREE")
    print("Insertion order:", hubs)
    print("Tree height (edges):", tree.height(tree.root))
    print("Search BLR:", tree.search("BLR"))
    print("Search PUN:", tree.search("PUN"))

    sorted_tree = HubTree()
    sorted_hubs = sorted(hubs)
    for hub in sorted_hubs:
        sorted_tree.insert(hub)

    print("Sorted insertion order:", sorted_hubs)
    print("Height after sorted insertion (edges):", sorted_tree.height(sorted_tree.root))
    print("A sorted insertion order can make a BST unbalanced.")


if __name__ == "__main__":
    main()
