
class TreeNode:
    def __init__ (self, value):
        self.value = value
        self.left = None
        self.right = None


    def preorder(self):
        result = []

        def visit(node):
            if node is None:
                return

            result.append(node.value)
            visit(node.left)
            visit(node.right)




        visit(self)
        return result


