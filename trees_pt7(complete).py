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

nodeB1 = TreeNode("1")
nodeB2 = TreeNode("2")
nodeB3 = TreeNode("3")
nodeB.children.append(nodeB1)
nodeB.children.append(nodeB2)
nodeB.children.append(nodeB3)

nodeD4 = TreeNode("4")
nodeD5 = TreeNode("5")
nodeD6 = TreeNode("6")
nodeD7 = TreeNode("7")
nodeD.children.append(nodeD4)
nodeD.children.append(nodeD5)
nodeD.children.append(nodeD6)
nodeD.children.append(nodeD7)

nodeE8 = TreeNode("8")
nodeE.children.append(nodeE8)

nodeF9 = TreeNode("9")
nodeF.children.append(nodeF9)

nodeG10 = TreeNode("10")
nodeG.children.append(nodeG10)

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