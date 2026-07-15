
class BinaryTreeNode:
    def __init__(self, data):
        self.val = data
        self.left = None
        self.right = None



"""
1. Iterative preorder traversal of a binary tree
"""
def preorder(root):
    if root == None: # there is nothing at the root
        return [] # return an empty python list
    else: # there is something in the root (the tree exists)
        PreList = [] # make the preorder list to contain the traversed items, it is empty temporarily
        PreList.append(root.val) # append the value of the root into PreList
        PreList = PreList + preorder(root.left) # use recursion to add the value of the left child node
        PreList = PreList + preorder(root.right) # use recursion to add the value of the right child node
        return PreList # it is just return the PreList


# I come up with another idea, but recursion is not used here. It is shown below.
# because I did not notice that I must use recursion for the homework initially
"""
def preorder1(root):
    if root == None: # there is nothing at the root
        return [] # return an empty python list
    else: # there is something in the root (the tree exists)
        PreList = [] # make the preorder list to contain the traversed items, it is empty temporarily
        TemporaryNode = [root] # the temporary node is [root]
        while TemporaryNode != []: # when TemporaryNode is empty, the traverse stops
            node = TemporaryNode.pop() # pop the item in TemporaryNode
            PreList.append(node.val) # append the value of the node to PreList (the root has already been appended)
            # must append the right child node first!!! Because [right,left], when they are popped, the order is reversed
            if node.right != None: # when the right child node is not None
                TemporaryNode.append(node.right) # append the right child node
            if node.left != None: # when the left child node is not None
                TemporaryNode.append(node.left) # append the left child node
        return PreList
"""


"""
2. Reconstruct Binary Tree
"""
# inorder traversal can be divided as [left-subtree-nodes, root, right-subtree-nodes]
# preorder traversal can be divided as [root, left-subtree-nodes, right-subtree-nodes]
def reconstructBT(preorder, inorder):
    if preorder == [] and inorder == []: # the special case when the two lists are both empty
        return None # return None, the root does not exist
    else: # when the two lists are not empty
        ValueRoot = preorder[0] # the root.val is the first element of the preorder list
        root = BinaryTreeNode(ValueRoot) # define the root of the Binary Tree
        IndexRoot = inorder.index(ValueRoot) # find the index of the root in the inorder list so elements in left and right subtrees can be separated
        # use recursion for the left subtree and right subtree
        """Slicing for preorder of the left subtree should be [1:(1 + IndexRoot)]
            because the number of elements in the left subtree + 1(root) = 1(root) + the number of elements in the left subtree
            Hence, the elements in preorder[1:(IndexRoot + 1)] all belong to the left subtree
            For inorder, it is obvious to know that it is inorder[:IndexRoot] because the index of the root is not included"""
        root.left = reconstructBT(preorder[1:(1 + IndexRoot)], inorder[:IndexRoot])
        """Slicing for preorder of the right subtree should be [(1 + IndexRoot):]
            due to the same reason explained before
            Hence, the elements in preorder[(IndexRoot + 1):] all belong to the right subtree
            For inorder, it is obvious to know that it is inorder[IndexRoot + 1:] because the index of the root is not included"""
        root.right = reconstructBT(preorder[(1 + IndexRoot):], inorder[(IndexRoot + 1):])
        return root # The output is the root of the constructed binary tree



"""
3. Convert Binary Search Tree
"""
def convertBSTtoGST(root):
    if root == None: # if the root is None
        return None # just return None
    else:
        ElementList = [] # make an empty list to contain elements
        node = root # use the variable "node" and it will be the object in the following program
        SumOfNodes = 0 # initialize the value of SumOfNodes
        while ElementList or node is not None: # here, it means that there is no new node any more
            while node is not None: # here, it means that a node has no right child node any more
                ElementList.append(node) # append the root and all its right child nodes into the list
                node = node.right # update the node as the node's right child node.
                                  # if the node has no right child node, the inner while loop stops
            node = ElementList.pop() # pop the last element from the list
            current = node.val # use "current" to express the original current node.val
            node.val = node.val + SumOfNodes # add the value of the node itself to SumOfNodes
            SumOfNodes = SumOfNodes + current # the new SumOfNodes should be added with current
            node = node.left # update the new node in the loop as the left child
        return root # it means return the new GST with the original root at the same postion
