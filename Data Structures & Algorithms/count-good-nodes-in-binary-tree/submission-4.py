# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.res = 0
    def goodNodes(self, root: TreeNode, maxVal = -101) -> int:
        if root.val >= maxVal:
            self.res += 1
            maxVal = root.val
        if root.left:
            left = self.goodNodes(root.left, maxVal)
        if root.right:
            right = self.goodNodes(root.right, maxVal)
        return self.res