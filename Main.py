# A O(n^2) Python3 program for
# construction of BST from preorder traversal

# A binary tree node


class Node():

    # A constructor to create a new node
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# constructTreeUtil.preIndex is a static variable of
# function constructTreeUtil

# Function to get the value of static variable
# constructTreeUtil.preIndex
def getPreIndex():
    return constructTreeUtil.preIndex

# Function to increment the value of static variable
# constructTreeUtil.preIndex


def incrementPreIndex():
    constructTreeUtil.preIndex += 1

# A recursive function to construct Full from pre[]
# preIndex is used to keep track of index in pre[[]]


def constructTreeUtil(pre, low, high):

        # Base Case
    if(low > high):
        return None