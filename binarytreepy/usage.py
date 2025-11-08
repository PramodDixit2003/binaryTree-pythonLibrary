from binarytreepy import Tree

# Create a binary tree from a list (level order)
values = [1, 2, 3, 4, 5, 6,7,12,34,56]
root = Tree.create_tree(values)

# Traversals
print("Inorder:", Tree.inorder(root))
print("Preorder:", Tree.preorder(root))
print("Postorder:", Tree.postorder(root))

# Height of the tree
print("Height:", Tree.height(root))
