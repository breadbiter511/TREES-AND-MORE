class TreeNode:
    def __init__(self,data):
        self.data = data
        self.children = []
        #we are referncing multi dimensional thing so we can add as many as we would like
root = TreeNode("A")
nodeB = TreeNode("B")
nodeC = TreeNode("C")
nodeD = TreeNode("D")
nodeE = TreeNode("E")
nodeF = TreeNode("F")
nodeG = TreeNode("G")
root.children.append(nodeB)
root.children.append(nodeC)
root.children.append(nodeD)
root.children.append(nodeE)
root.children.append(nodeF)
root.children.append(nodeG)
def preordertraversal(root):
    if root:
        print(root.data, end =" ")
        for child in root.children:
            preordertraversal(child)
print("preordertraversal of multidimensional tree")
preordertraversal(root)



