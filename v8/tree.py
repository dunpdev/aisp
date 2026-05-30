
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)


class Tree:
    def __init__(self, root_data):
        self.root = TreeNode(root_data)

    def display(self, node=None, level=0):
        if node is None:
            node = self.root
        print("  " * level + str(node.data))
        for child in node.children:
            self.display(child, level + 1)

    def height(self, node=None):
        if node is None:
            node = self.root
        if not node.children:
            return 1
        return 1 + max(self.height(c) for c in node.children)

    def count_nodes(self, node=None):
        if node is None:
            node = self.root
        return 1 + sum(self.count_nodes(c) for c in node.children)


t = Tree("CEO")
cto = TreeNode("CTO")
cfo = TreeNode("CFO")
coo = TreeNode("COO")
t.root.add_child(cto)
t.root.add_child(cfo)
t.root.add_child(coo)
cto.add_child(TreeNode("Dev Lead"))
cto.add_child(TreeNode("QA Lead"))
cfo.add_child(TreeNode("Accountant"))
print("Tree structure:")
t.display()
print("Height:", t.height())
print("Total nodes:", t.count_nodes())
