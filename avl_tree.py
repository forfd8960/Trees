class AVLNode:
    def __init__(self, key: int):
        self.key = key
        self.left = None
        self.right = None
        # Every node tracks its own height to make balance calculations O(1)
        self.height = 1


class AVLTree:
    # --- Helper Methods ---
    
    def _get_height(self, node: AVLNode) -> int:
        """Safely returns the height of a node, handling None."""
        return node.height if node else 0

    def _get_balance_factor(self, node: AVLNode) -> int:
        """
        Calculates the balance factor of a node.
        Positive = Left-heavy, Negative = Right-heavy.
        """
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _update_height(self, node: AVLNode) -> None:
        """Updates a node's height based on its tallest child."""
        if node:
            node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

    # --- Rotation Mechanisms ---

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        """
        Performs a right rotation around node 'y'.
        Used when the left subtree is too deep.
        """
        x = y.left
        T2 = x.right

        # Perform structural rotation
        x.right = y
        y.left = T2

        # Update heights (order matters: update the old root 'y' first)
        self._update_height(y)
        self._update_height(x)

        # Return the new root of this subtree
        return x

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        """
        Performs a left rotation around node 'x'.
        Used when the right subtree is too deep.
        """
        y = x.right
        T2 = y.left

        # Perform structural rotation
        y.left = x
        x.right = T2

        # Update heights (order matters: update the old root 'x' first)
        self._update_height(x)
        self._update_height(y)

        # Return the new root of this subtree
        return y

    # --- Public Insert API ---

    def insert(self, root: AVLNode, key: int) -> AVLNode:
        """
        Recursively inserts a key into the AVL tree and re-balances it.
        Returns the new root of the subtree.
        """
        # 1. Perform standard BST insertion
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root  # Duplicate keys are not allowed in this implementation

        # 2. Update the height of this ancestor node
        self._update_height(root)

        # 3. Get the balance factor to check if it became unbalanced
        balance = self._get_balance_factor(root)

        # 4. If unbalanced, handle one of the 4 balance cases:

        # Case 1: Left-Left (LL) -> Single Right Rotation
        if balance > 1 and key < root.left.key:
            return self._rotate_right(root)

        # Case 2: Right-Right (RR) -> Single Left Rotation
        if balance < -1 and key > root.right.key:
            return self._rotate_left(root)

        # Case 3: Left-Right (LR) -> Left Rotate Child, then Right Rotate Root
        if balance > 1 and key > root.left.key:
            root.left = self._rotate_left(root.left)
            return self._rotate_right(root)

        # Case 4: Right-Left (RL) -> Right Rotate Child, then Left Rotate Root
        if balance < -1 and key < root.right.key:
            root.right = self._rotate_right(root.right)
            return self._rotate_left(root)

        return root

    # --- Utility Traversal ---

    def inorder_traversal(self, root: AVLNode, result=None) -> list:
        """Returns sorted list of elements to verify BST property."""
        if result is None:
            result = []
        if root:
            self.inorder_traversal(root.left, result)
            result.append(root.key)
            self.inorder_traversal(root.right, result)
        return result
    


if __name__ == '__main__':
    tree = AVLTree()
    root = None

    # Insert sorted data
    numbers = [10, 20, 30, 40, 50]
    for num in numbers:
        root = tree.insert(root, num)

    # Print sorted result to ensure it's still a valid BST
    print("Inorder Traversal:", tree.inorder_traversal(root))
    # Output: [10, 20, 30, 40, 50]

    # Inspect the root node to see if it balanced itself
    print("Root Node Key:", root.key)
    # Output: 30
    print("Left Child of Root:", root.left.key)
    # Output: 20
    print("Right Child of Root:", root.right.key)
    # Output: 40