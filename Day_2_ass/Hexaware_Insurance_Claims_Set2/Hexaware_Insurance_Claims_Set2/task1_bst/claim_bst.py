class Node:
    def __init__(self, claim_id):
        self.claim_id = claim_id
        self.left = None
        self.right = None


class ClaimBST:
    def __init__(self):
        self.root = None

    def insert(self, claim_id):
        if self.root is None:
            self.root = Node(claim_id)
            return
        current = self.root
        while True:
            if claim_id < current.claim_id:
                if current.left is None:
                    current.left = Node(claim_id)
                    return
                current = current.left
            elif claim_id > current.claim_id:
                if current.right is None:
                    current.right = Node(claim_id)
                    return
                current = current.right
            else:
                return

    def search(self, claim_id):
        current = self.root
        while current:
            if claim_id == current.claim_id:
                return True
            if claim_id < current.claim_id:
                current = current.left
            else:
                current = current.right
        return False

    def inorder(self, node, result):
        if node:
            self.inorder(node.left, result)
            result.append(node.claim_id)
            self.inorder(node.right, result)

    def preorder(self, node, result):
        if node:
            result.append(node.claim_id)
            self.preorder(node.left, result)
            self.preorder(node.right, result)

    def postorder(self, node, result):
        if node:
            self.postorder(node.left, result)
            self.postorder(node.right, result)
            result.append(node.claim_id)


def main():
    claim_ids = [105, 102, 110, 101, 104, 108, 115, 103]
    tree = ClaimBST()
    for claim_id in claim_ids:
        tree.insert(claim_id)

    inorder, preorder, postorder = [], [], []
    tree.inorder(tree.root, inorder)
    tree.preorder(tree.root, preorder)
    tree.postorder(tree.root, postorder)

    print("CLAIM BINARY SEARCH TREE")
    print("Inserted claim IDs:", claim_ids)
    print("Inorder:", inorder)
    print("Preorder:", preorder)
    print("Postorder:", postorder)
    print("Inorder gives sorted claim IDs.")
    print("Search 108:", tree.search(108))
    print("Search 999:", tree.search(999))
    print("Search in empty tree:", ClaimBST().search(100))


if __name__ == "__main__":
    main()
